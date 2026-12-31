"""Explicit local-search reference tags and accessible, server-rendered facets.

Tags identify references, never hardware/firmware compatibility. Source text and
locations remain untouched. Short Roman numerals and generic revision labels
are not treated as globally unique model identifiers.
"""
from __future__ import annotations

import copy
import html
from html.parser import HTMLParser
from pathlib import PurePosixPath
import re
import unicodedata
from urllib.parse import unquote, urlsplit

UNKNOWN = 'unknown'
CATEGORIES = {
    'models': 'Model reference', 'hardware': 'Hardware identification and specifications',
    'revisions': 'Revisions and variants', 'accessories': 'Accessories',
    'gallery': 'Photographs and image references', 'comparison': 'Hardware comparison',
    'history': 'History and timeline', 'compatibility': 'Console and software compatibility',
    'storage': 'Storage and file layout', 'battery': 'Battery, power and RTC',
    'firmware': 'Firmware and kernels', 'setup': 'Installation and setup',
    'saves': 'Saves and backups', 'gameplay': 'Launching and gameplay',
    'features': 'Runtime features', 'cheats': 'Cheats', 'themes': 'Themes and artwork',
    'homebrew': 'Homebrew and emulation', 'troubleshooting': 'Issues, repair and recovery',
    'community': 'Community projects', 'tools': 'Tools', 'research': 'Research and sources',
    'index': 'Guide navigation', UNKNOWN: 'Unknown / not tagged',
}
SECTION_CATEGORIES = {
    **{n: 'history' for n in (2, 3)},
    **{n: 'hardware' for n in (4, 5, 6, 9, 10, 11)},
    **{n: 'compatibility' for n in (7, 8, 36)},
    **{n: 'battery' for n in (13, 14, 15)},
    **{n: 'firmware' for n in (16, 17, 18, 19, 21, 22)},
    **{n: 'storage' for n in (12, 23, 24)}, 20: 'setup', 25: 'gameplay',
    **{n: 'saves' for n in (26, 27, 28, 32)}, 29: 'cheats',
    **{n: 'themes' for n in (30, 31)},
    **{n: 'features' for n in (33, 34, 35, 39)},
    **{n: 'homebrew' for n in (37, 38)},
    **{n: 'troubleshooting' for n in (40, 41, 42, 43, 44)},
    **{n: 'research' for n in (45, 46, 47)},
}


def _fold(value):
    value = unicodedata.normalize('NFKD', str(value)).casefold()
    value = ''.join(c for c in value if not unicodedata.category(c).startswith('M'))
    return ' '.join(''.join(c if c.isalnum() else ' ' for c in value).split())


def _route(value):
    """Canonical route identity, retaining subpath safety without slug guesses."""
    path = unquote(urlsplit(str(value)).path).replace('\\', '/')
    path = path.lstrip('./').strip('/')
    p = PurePosixPath(path)
    if p.suffix.lower() == '.md':
        path = str(p.parent) if p.name.lower() in ('readme.md', 'index.md') else str(p.with_suffix(''))
    elif p.name.lower() == 'index.html':
        path = str(p.parent)
    return '' if path == '.' else path.casefold().strip('/')


def _phrase_pattern(value):
    folded = _fold(value)
    return re.compile(r'(?<!\w)' + re.escape(folded) + r'(?!\w)') if folded else None


def _longest_spans(spans):
    """Discard strictly contained aliases for other identities in linear scans.

    Tracking the furthest endpoint per identity avoids quadratic work on long
    source indexes while preserving separate, repeated and ambiguous mentions.
    """
    seen = {}
    result = []
    for start, end, key in sorted(set(spans), key=lambda s: (s[0], -s[1], s[2])):
        if not any(other != key and (finish > end or (finish == end and first < start))
                   for other, (finish, first) in seen.items()):
            result.append((start, end, key))
        previous = seen.get(key)
        if previous is None or end > previous[0]: seen[key] = (end, start)
    return result


def _model_aliases(row):
    values = [row.get('name', ''), *row.get('aliases', [])]
    short = re.sub(r'^ez[\s-]*flash\s*', '', row.get('name', ''), flags=re.I).strip()
    if short and _fold(short) not in {'i', 'ii', 'iii', 'iv', 'v', 'de'}:
        values.append(short)
    # These are ambiguous prose/Roman abbreviations, not unique model names.
    return {_fold(v) for v in values if _fold(v) not in {'', 'i', 'ii', 'iii', 'iv', 'v', 'de', 'ez', 'ez flash'}}


def _variant_aliases(row, parent):
    values = {_fold(row.get('name', '')), _fold(row.get('id', ''))}
    revision = re.search(r'\brev(?:ision)?[\s.\-]*([a-z0-9]+)\b', row.get('name', ''), re.I)
    if revision:
        code = revision.group(1)
        values.update(_fold(prefix + separator + code) for prefix in ('rev', 'revision') for separator in ('', ' '))
    # Remove only an actual parent-name form to expose a scoped qualifier.
    for parent_name in sorted(_model_aliases(parent), key=len, reverse=True):
        name = _fold(row.get('name', ''))
        if name.startswith(parent_name + ' '):
            short = name[len(parent_name):].strip()
            short = re.sub(r'\s+(?:package|hardware revision|save store variant)$', '', short)
            if short: values.add(short)
    for key, value in row.get('identification', {}).items():
        if not isinstance(value, str) or not re.search(r'marking|hardware_field|hardware_id', key, re.I):
            continue
        if re.fullmatch(r'[A-Za-z0-9]+(?:[-_][A-Za-z0-9]+)*', value) and any(c.isdigit() for c in value):
            values.add(_fold(value))
            if re.fullmatch(r'[A-Za-z]\d{3,}', value):
                values.add(_fold(value[0] + ' ' + value[1:]))
    return {v for v in values if v and v != 'unknown'}


def _options(database):
    models = sorted(database.get('models', []), key=lambda r: str(r.get('name', '')).casefold())
    parents = {str(r['id']): r for r in models}
    revisions = sorted(database.get('variants', []), key=lambda r: str(r.get('name', '')).casefold())
    return {
        'models': [{'value': str(r['id']), 'label': r['name']} for r in models] + [{'value': UNKNOWN, 'label': CATEGORIES[UNKNOWN]}],
        'revisions': [{'value': r['id'], 'label': r['name'], 'model': str(r['model_id'])} for r in revisions if str(r['model_id']) in parents] + [{'value': UNKNOWN, 'label': CATEGORIES[UNKNOWN], 'model': ''}],
        'categories': [{'value': key, 'label': label} for key, label in CATEGORIES.items()],
    }


def _categories(doc, direct_models, models):
    route = _route(doc.get('location', ''))
    title = str(doc.get('title', ''))
    categories = set()
    if '/kernel_updates/' in '/' + route + '/': return {'firmware'}
    if route.startswith('hardware/revisions'): return {'revisions', 'hardware'}
    if route.startswith('hardware/accessories'): return {'accessories', 'hardware'}
    if route.startswith('hardware/galleries') or route.startswith('resources/images'): return {'gallery'}
    if route.startswith('hardware/compare'): return {'comparison'}
    if route.startswith('hardware/timeline'): return {'history'}
    if route.startswith('hardware/identify'): return {'hardware'}
    if route.startswith('models/'):
        match = re.match(r'\s*\[(\d+)\]', title)
        if match:
            number = int(match.group(1))
            for mid in direct_models:
                offset = number - int(mid)
                if 1 <= offset <= 47: categories.add(SECTION_CATEGORIES.get(offset, 'models'))
        return categories or {'models'}
    paths = [
        ('resources/research', 'research'), ('research_status', 'research'),
        ('resources/community', 'community'), ('resources/recommended', 'tools'),
        ('docs/recommended_tools', 'tools'), ('troubleshooting', 'troubleshooting'), ('faq', 'troubleshooting'),
        ('docs/firmware', 'firmware'), ('docs/setup', 'setup'), ('docs/save', 'saves'),
        ('docs/batter', 'battery'), ('docs/directory', 'storage'), ('docs/gameplay', 'gameplay'),
        ('docs/homebrew', 'homebrew'), ('tutorials/emulat', 'homebrew'), ('tutorials/cheat', 'cheats'),
        ('tutorials/creating_theme', 'themes'), ('tutorials/thumbnail', 'themes'), ('tutorials/patch', 'tools'),
    ]
    for prefix, category in paths:
        if route.startswith(prefix): categories.add(category)
    if not categories and (not route or route in {'hardware', 'models', 'docs', 'tutorials', 'resources'} or 'section_index' in route): categories.add('index')
    return categories or {UNKNOWN}


def annotate_search_index(index: dict, database: dict) -> dict:
    if not isinstance(index, dict) or not isinstance(index.get('docs'), list):
        raise ValueError('Search index must contain a document array')
    result = copy.deepcopy(index)
    models = {str(row['id']): row for row in database.get('models', [])}
    direct_routes = {}
    model_aliases = {mid: _model_aliases(row) for mid, row in models.items()}
    # A longer official sibling name retains its qualifier when a documented
    # shorter parent alias is used: e.g. an abbreviated parent plus suffix B.
    # This prevents the shorter alias from claiming the qualified sibling.
    for child, row in models.items():
        name = _fold(row.get('name', ''))
        for parent, other in models.items():
            prefix = _fold(other.get('name', ''))
            if child != parent and name.startswith(prefix + ' '):
                suffix = name[len(prefix):].strip()
                for alias in _model_aliases(other):
                    model_aliases[child].add(alias + ' ' + suffix)
                    if len(suffix) == 1 and suffix.isalpha(): model_aliases[child].add(alias + suffix)
    for mid, row in models.items():
        for value in (row.get('url'), row.get('path'), row.get('gallery_url'), row.get('gallery_path')):
            if value is not None: direct_routes.setdefault(_route(value), set()).add(mid)
        if row.get('path'):
            p = PurePosixPath(row['path'])
            direct_routes.setdefault(_route(p.parent / 'Kernel_Updates' / p.name), set()).add(mid)
    # Only structured, uniquely associated markings supplement model names.
    marking_models = {}
    for mid, row in models.items():
        for value in row.get('traits', {}).get('markings', []):
            if re.search(r'[A-Za-z]', value) and re.search(r'\d', value): marking_models.setdefault(_fold(value), set()).add(mid)
    for alias, mids in marking_models.items():
        if len(mids) == 1: model_aliases[next(iter(mids))].add(alias)
    alias_models = {}
    for mid, aliases in model_aliases.items():
        for alias in aliases: alias_models.setdefault(alias, set()).add(mid)
    alias_pattern = re.compile(r'(?<!\w)(?=(' + '|'.join(re.escape(a) for a in sorted(alias_models, key=len, reverse=True)) + r')(?!\w))') if alias_models else None
    variants = database.get('variants', [])
    revision_routes = {_route(row.get('url') or row.get('path') or 'Hardware/Revisions/' + row['id'] + '/'): row for row in variants}
    variant_patterns = {row['id']: [_phrase_pattern(v) for v in _variant_aliases(row, models[str(row['model_id'])])] for row in variants if str(row['model_id']) in models}
    images = {row['image_id']: row for row in database.get('images', []) if row.get('image_id')}
    image_aliases = {}
    for image_id in images: image_aliases.setdefault(_fold(image_id), set()).add(image_id)
    image_pattern = re.compile(r'(?<!\w)(?=(' + '|'.join(re.escape(a) for a in sorted(image_aliases, key=len, reverse=True)) + r')(?!\w))') if image_aliases else None
    for doc in result['docs']:
        if not isinstance(doc, dict): raise ValueError('Invalid search document')
        route = _route(doc.get('location', ''))
        raw_text = str(doc.get('title', '')) + ' ' + str(doc.get('text', ''))
        text = _fold(raw_text)
        direct = set(direct_routes.get(route, set()))
        dedicated = revision_routes.get(route)
        mids = set(direct)
        rids = set()
        if dedicated:
            mids.add(str(dedicated['model_id'])); direct.add(str(dedicated['model_id'])); rids.add(dedicated['id'])
        # A bare color word is not necessarily a product alias. Require its
        # literal uppercase alias (or a longer named form such as Rev.BLUE).
        colors = {'blue', 'black', 'white', 'pink', 'green', 'red', 'gray', 'grey'}
        spans = [(m.start(), m.start() + len(m.group(1)), mid) for m in alias_pattern.finditer(text)
                 if m.group(1) not in colors or re.search(r'(?<!\w)' + re.escape(m.group(1).upper()) + r'(?!\w)', raw_text)
                 for mid in alias_models[m.group(1)]] if alias_pattern else []
        # An explicitly named longer sibling consumes the nested shorter name,
        # e.g. II vs I, Lite Deluxe vs Lite, original DE vs BLUE (EZODE-B).
        spans = _longest_spans(spans)
        mids.update(s[2] for s in spans)
        image_spans = [(m.start(), m.start() + len(m.group(1)), key) for m in image_pattern.finditer(text) for key in image_aliases[m.group(1)]] if image_pattern else []
        hit_images = {s[2] for s in _longest_spans(image_spans)}
        image_mids = {str(mid) for key in hit_images for mid in images[key].get('model_ids', []) if str(mid) in models}
        mids.update(image_mids)
        for row in variants:
            mid = str(row['model_id'])
            if mid not in mids: continue
            if hit_images.intersection(row.get('image_ids', [])):
                rids.add(row['id']); continue
            for pattern in variant_patterns.get(row['id'], []):
                hits = list(pattern.finditer(text))
                if hits and (mid in direct or mid in image_mids or any(abs(a - m.start()) <= 180 or abs(b - m.end()) <= 180 for m in hits for a, b, parent in spans if parent == mid)):
                    rids.add(row['id']); break
        categories = _categories(doc, direct, models)
        doc['guide_facets'] = {'models': sorted(mids) or [UNKNOWN], 'revisions': sorted(rids) or [UNKNOWN], 'categories': sorted(categories)}
    result['guide_facets_options'] = _options(database)
    return result


def _controls(scope, database):
    options = _options(database)
    labels = [('model', 'Model', 'models'), ('revision', 'Revision / variant', 'revisions'), ('category', 'Documentation category', 'categories')]
    helper = 'guide-' + scope + '-facet-help'
    text = '<details class="search-facet-panel"><summary>Refine search</summary><fieldset class="search-facets" data-search-facets="' + scope + '"><legend>Filter references</legend><div class="search-facet-controls">'
    for key, label, group in labels:
        ident = 'guide-' + scope + '-filter-' + key
        text += '<label for="' + ident + '">' + label + '<select id="' + ident + '" data-search-filter="' + key + '" aria-describedby="' + helper + '"><option value="">All ' + ('models' if key == 'model' else 'revisions / variants' if key == 'revision' else 'categories') + '</option>'
        for row in options[group]:
            extra = ' data-model-id="' + html.escape(row.get('model', ''), quote=True) + '"' if key == 'revision' else ''
            text += '<option value="' + html.escape(row['value'], quote=True) + '"' + extra + '>' + html.escape(row['label']) + '</option>'
        text += '</select></label>'
    return text + '</div><p id="' + helper + '" class="search-facet-help">Filters narrow references, not hardware compatibility. Unknown means no matching tag was established.</p><p data-search-facet-status role="status" aria-live="polite"></p><div class="search-facet-actions"><button type="button" data-search-facets-reset>Reset filters</button><button type="button" data-search-facets-clear>Clear search</button></div></fieldset></details>'


class _Targets(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source; self.lines = [0]; self.stack = []; self.targets = {}; self.controls = set()
        self.lines += [m.end() for m in re.finditer('\n', source)]
    def position(self):
        line, column = self.getpos(); return self.lines[line - 1] + column
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs); pos = self.position()
        if attrs.get('data-search-facets'): self.controls.add(attrs['data-search-facets'])
        if attrs.get('id') == 'mkdocs-search-results':
            if any(r[1] == 'mkdocs_search_modal' for r in self.stack): self.targets['modal'] = pos
        if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:
            self.stack.append((tag, attrs.get('id')))
    def handle_endtag(self, tag):
        for n in range(len(self.stack) - 1, -1, -1):
            if self.stack[n][0] == tag:
                closing = self.stack[n:]; del self.stack[n:]
                for _, ident in closing:
                    if ident == 'guide-search-form': self.targets['home'] = self.position()
                    elif ident == 'mkdocs_search_modal': self.targets.setdefault('modal', self.position())
                break


def decorate_search_facets(rendered: str, database: dict) -> str:
    parser = _Targets(rendered); parser.feed(rendered)
    insertions = [(position, _controls(scope, database)) for scope, position in parser.targets.items() if scope not in parser.controls]
    for position, controls in sorted(insertions, reverse=True):
        rendered = rendered[:position] + controls + rendered[position:]
    return rendered
