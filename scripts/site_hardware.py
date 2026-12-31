"""Website-only hardware controls; canonical Markdown and evidence stay intact."""
from __future__ import annotations

import re
from hardware_catalog import catalog_fragment, esc, model_intro, web_path


def _base(source: str) -> str:
    return '../' * web_path(source).count('/')


def _comparison_fragment(database: dict, base: str) -> str:
    return (
        '<section class="hardware-compare" data-hardware-app="compare" data-base="' + esc(base) + '">'
        '<div class="comparison-picker"><label>Model, revision or accessory'
        '<select data-comparison-picker disabled><option value="">Choose hardware</option></select></label>'
        '<button type="button" data-comparison-add disabled>Add hardware</button></div>'
        '<p class="comparison-status" data-comparison-status role="status" aria-live="polite">'
        'Choose up to four entries. Interactive comparison needs JavaScript and the local catalog data.</p>'
        '<div class="comparison-selections" data-comparison-selections></div>'
        '<label class="comparison-differences"><input type="checkbox" data-comparison-differences disabled>'
        ' Hide rows with identical wording</label>'
        '<p>Different wording does not prove a hardware difference. Revision values are qualified separately; '
        'unresolved technical details remain Unknown with a link to the parent model.</p>'
        '<div class="comparison-table-wrap" data-comparison-output></div>'
        '<p><a href="' + esc(base + 'Docs/Comparisons/') + '">Complete static comparison charts</a> '
        'remain available with or without JavaScript.</p></section>'
    )


def render_tool_markdown(markdown: str, source: str, database: dict) -> str:
    """Replace only explicit tool fallback blocks in the staged Markdown copy."""
    base = _base(source)
    pattern = re.compile(
        r'(?P<start><!-- hardware-app:(?P<kind>catalog|identify|compare):start -->)'
        r'.*?(?P<end><!-- hardware-app:(?P=kind):end -->)', re.DOTALL,
    )
    def replace(match):
        kind = match['kind']
        if kind == 'compare':
            fragment = _comparison_fragment(database, base)
        else:
            fragment = catalog_fragment(database, base, identify=kind == 'identify')
            # Canonical numbered H2 immediately outside this block already
            # names the tool. The homepage calls catalog_fragment directly.
            fragment = re.sub(r'(<div class="catalog-heading">)<h2>.*?</h2>', r'\1', fragment, count=1)
        return match['start'] + '\n\n' + fragment + '\n\n' + match['end']
    return pattern.sub(replace, markdown)


def _body_class(rendered: str, name: str) -> str:
    def replace(match):
        opening = match.group(0)
        found = re.search(r'\bclass=(["\'])(.*?)\1', opening)
        if found:
            values = found.group(2).split()
            if name not in values:
                opening = opening[:found.start(2)] + ' '.join(values + [name]) + opening[found.end(2):]
        else:
            opening = opening[:-1] + ' class="' + esc(name) + '">'
        return opening
    return re.sub(r'<body\b[^>]*>', replace, rendered, count=1)


def _gallery(rendered: str, database: dict, base: str) -> str:
    images = {row['image_id']: row for row in database['images']}
    block = re.search(r'<!-- hardware-gallery:start -->(.*?)<!-- hardware-gallery:end -->', rendered, re.DOTALL)
    if not block or 'class="hardware-gallery-grid"' in block.group(1):
        return rendered
    views = set()
    count = 0
    def photo(match):
        nonlocal count
        image_id = match['ident']
        record = images.get(image_id)
        if not record:
            raise ValueError('Unknown gallery photograph: ' + image_id)
        count += 1
        view = str(record.get('view') or 'Unclassified view')
        views.add(view)
        local = bool(record.get('local_path'))
        body = match['body']
        selection = ''
        if local:
            full = base + web_path(record['local_path'])
            def image_tag(found):
                tag = found.group(0)
                for name, value in (('loading', 'lazy'), ('decoding', 'async')):
                    if not re.search(r'\b' + name + r'\s*=', tag):
                        tag = re.sub(r'\s*/?>$', ' ' + name + '="' + value + '">', tag)
                for attr in ('width', 'height'):
                    if not re.search(r'\b' + attr + r'\s*=', tag):
                        value = int(record[attr])
                        if value <= 0:
                            raise ValueError('Invalid photograph dimension')
                        tag = re.sub(r'\s*/?>$', ' ' + attr + '="' + str(value) + '">', tag)
                return '<a href="' + esc(full) + '" data-photo-open data-photo-id="' + esc(image_id) + '">' + tag + '</a>'
            # Generated gallery Markdown has one unlinked thumbnail. All
            # original caption/source/rights prose below it remains untouched.
            body = re.sub(r'<img\b[^>]*>', image_tag, body, count=1)
            selection = ('<label class="gallery-photo-select"><input type="checkbox" data-photo-select="'
                         + esc(image_id) + '" disabled> Compare this photograph</label>')
        return (match['start'] + '<article class="gallery-item" data-photo-id="' + esc(image_id)
                + '" data-photo-source="' + ('local' if local else 'source')
                + '" data-photo-view="' + esc(view) + '">' + body + selection + '</article>' + match['end'])
    pattern = re.compile(
        r'(?P<start><!-- hardware-photo:(?P<ident>[^\r\n<>]+):start -->)'
        r'(?P<body>.*?)(?P<end><!-- hardware-photo:(?P=ident):end -->)', re.DOTALL,
    )
    body = pattern.sub(photo, block.group(1))
    options = ''.join('<option value="' + esc(view) + '">' + esc(view) + '</option>' for view in sorted(views, key=str.casefold))
    toolbar = ('<div class="gallery-toolbar"><label>Reference type<select data-gallery-source disabled>'
               '<option value="">All references</option><option value="local">Local photographs</option>'
               '<option value="source">Original-source links</option></select></label>'
               '<label>View<select data-gallery-view disabled><option value="">All views</option>' + options + '</select></label>'
               '<button type="button" data-gallery-compare disabled>Compare two photographs</button>'
               '<button type="button" data-gallery-clear disabled>Clear photo selection</button>'
               '<p data-gallery-status role="status" aria-live="polite">' + str(count) + ' source records. '
               'Only permitted local photographs can be enlarged or selected for comparison.</p></div>')
    replacement = ('<!-- hardware-gallery:start -->' + toolbar + '<div class="hardware-gallery-grid">'
                   + body + '</div><!-- hardware-gallery:end -->')
    return rendered[:block.start()] + replacement + rendered[block.end():]


def _timeline(rendered: str, database: dict) -> str:
    block = re.search(r'<!-- hardware-timeline:start -->(.*?)<!-- hardware-timeline:end -->', rendered, re.DOTALL)
    if not block or 'class="hardware-timeline"' in block.group(1):
        return rendered
    body = block.group(1)
    entries = database.get('timeline', [])
    starts = []
    for entry in entries:
        number = entry.get('section_number')
        if number is None:
            # Optional enhancement: never guess heading associations.
            return rendered
        found = re.search(r'(?:<p>\s*)?<a\b[^>]*\bid="(?:section-)?' + str(int(number)) + r'"[^>]*>', body)
        if not found:
            return rendered
        starts.append((found.start(), entry))
    if not starts:
        return rendered
    starts.sort(key=lambda row: row[0])
    if len({position for position, _ in starts}) != len(starts):
        raise ValueError('Duplicate timeline section association')
    content = body[:starts[0][0]]
    for i, (position, entry) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(body)
        year = str((entry.get('date') or {}).get('sort') or '')[:4]
        year = year if re.fullmatch(r'\d{4}', year) else 'unknown'
        kind = str(entry.get('kind') or 'milestone')
        content += ('<section class="timeline-event hardware-timeline-entry" data-timeline-year="' + esc(year)
                    + '" data-timeline-kind="' + esc(kind) + '">' + body[position:end] + '</section>')
    toolbar = ('<div class="timeline-controls hardware-timeline-controls"><label>Year<select data-timeline-year-filter disabled>'
               '<option value="">All years</option></select></label><label>Event kind'
               '<select data-timeline-kind-filter disabled><option value="">All event kinds</option></select></label>'
               '<button type="button" data-timeline-reset disabled>Reset timeline filters</button>'
               '<p data-timeline-status role="status" aria-live="polite">All dated records are shown. Date qualifications remain with each event.</p></div>')
    replacement = '<!-- hardware-timeline:start -->' + toolbar + '<div class="hardware-timeline">' + content + '</div><!-- hardware-timeline:end -->'
    return rendered[:block.start()] + replacement + rendered[block.end():]


def _accessory_reference(rendered: str) -> str:
    """Keep GitHub's reference table as a simpler website definition list."""
    pattern = (r'<table\b[^>]*>\s*<thead>\s*<tr>\s*<th\b[^>]*>Field</th>\s*'
               r'<th\b[^>]*>Accessory-specific finding</th>\s*</tr>\s*</thead>\s*'
               r'<tbody>(.*?)</tbody>\s*</table>')
    def replace(match):
        rows = re.findall(r'<tr>\s*<td\b[^>]*>(.*?)</td>\s*<td\b[^>]*>(.*?)</td>\s*</tr>', match[1], re.DOTALL)
        if not rows or len(rows) != len(re.findall(r'<tr\b', match[1])):
            raise ValueError('Review the accessory technical-reference table structure')
        return '<dl class="hardware-reference">' + ''.join('<div><dt>' + label + '</dt><dd>' + value + '</dd></div>' for label, value in rows) + '</dl>'
    return re.sub(pattern, replace, rendered, flags=re.DOTALL)


def decorate_hardware(rendered: str, source: str, database: dict) -> str:
    """Decorate only known model introductions and explicit generated markers."""
    source = str(source).replace('\\', '/').removeprefix('./')
    base = _base(source)
    if source.startswith('Hardware/'):
        rendered = _body_class(rendered, 'guide-hardware')
    if source.startswith('Hardware/Accessories/'):
        rendered = _accessory_reference(rendered)
    model = next((m for m in database['models'] if m['path'] == source), None)
    if model and 'class="model-visual-intro"' not in rendered:
        main = re.search(r'<(?:main|div)\b[^>]*\brole=["\']main["\'][^>]*>', rendered)
        if not main:
            raise ValueError('Model main reading region missing')
        heading = re.search(r'<h1\b[^>]*>.*?</h1>', rendered[main.end():], re.DOTALL)
        if not heading:
            raise ValueError('Model H1 missing')
        at = main.end() + heading.end()
        rendered = rendered[:at] + model_intro(model, database, base) + rendered[at:]
    rendered = _gallery(rendered, database, base)
    return _timeline(rendered, database)
