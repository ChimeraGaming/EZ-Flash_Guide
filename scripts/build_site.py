"""Build a local MkDocs preview from canonical repository Markdown."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys
import logging
import re
import html
from html.parser import HTMLParser
from urllib.parse import unquote

from site_home import render_homepage
from site_theme import decorate_theme
from hardware_catalog import web_path
from site_hardware import render_tool_markdown, decorate_hardware
from site_search_facets import annotate_search_index, decorate_search_facets

ROOT = Path(__file__).resolve().parents[1]
# Optional local dependency directory used during documentary validation.
LOCAL = ROOT / '.guide-tools' / 'packages'
if LOCAL.is_dir():
    sys.path.insert(0, str(LOCAL))


def label_package_table(match):
    """Retain actual column labels when archive tables stack on phones."""
    table = match.group(0)
    headers = [
        ' '.join(html.unescape(re.sub(r'<[^>]+>', '', value)).split())
        for value in re.findall(r'<th(?:\s[^>]*)?>(.*?)</th>', table, re.DOTALL)
    ]

    def label_row(row_match):
        row = row_match.group(0)
        cells = re.findall(r'<td(?:\s[^>]*)?>', row)
        if len(cells) != len(headers):
            raise ValueError('Archive table header/cell count mismatch')
        labels = iter(headers)
        return re.sub(
            r'<td(?:\s[^>]*)?>',
            lambda cell: cell.group(0)[:-1] + ' data-label="' + html.escape(next(labels), quote=True) + '">',
            row,
        )

    table = re.sub(r'<tbody>.*?</tbody>', lambda body: re.sub(r'<tr>.*?</tr>', label_row, body.group(0), flags=re.DOTALL), table, flags=re.DOTALL)
    return table.replace('<table>', '<table class="package-identities" role="table">', 1)


class _MainTableSpans(HTMLParser):
    """Locate complete, nonnested tables in the reader's main region."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0] + [match.end() for match in re.finditer('\n', source)]
        self.main_depth = 0
        self.table_depth = 0
        self.tables = []
        self.start = None
        self.nested = False

    def source_offset(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if tag == 'div':
            if self.main_depth:
                self.main_depth += 1
            elif dict(attrs).get('role') == 'main':
                self.main_depth = 1
        if tag == 'table' and self.main_depth:
            if self.table_depth == 0:
                self.start = self.source_offset()
                self.nested = False
            else:
                self.nested = True
            self.table_depth += 1

    def handle_endtag(self, tag):
        if tag == 'table' and self.table_depth:
            self.table_depth -= 1
            if self.table_depth == 0 and not self.nested:
                self.tables.append((self.start, self.source.index('>', self.source_offset()) + 1))
        if tag == 'div' and self.main_depth:
            self.main_depth -= 1


class _HeaderText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag == 'br':
            self.parts.append(' ')


def _label_plain_reader_table(table):
    """Add actual labels without changing any header or body cell content."""
    opener = re.match(r'<table\b[^>]*>', table)
    if opener is None:
        return table
    opening = opener.group(0)
    classes = re.search(r'\bclass\s*=\s*(["\'])(.*?)\1', opening, re.DOTALL)
    allowed = {'table', 'table-striped', 'table-hover', 'table-bordered'}
    if classes and not set(html.unescape(classes.group(2)).split()) <= allowed:
        return table
    if re.search(r'\bclass\s*=', opening) and classes is None:
        return table
    role = re.search(r'\brole\s*=\s*(["\'])(.*?)\1', opening, re.DOTALL)
    if role and role.group(2) != 'table':
        return table
    if re.search(r'\brole\s*=', opening) and role is None:
        return table
    if re.search(r'<(?:th|td)\b[^>]*\b(?:colspan|rowspan|data-label)\s*=', table):
        return table
    if re.search(r'<(?:tfoot|colgroup|col)\b', table):
        return table
    heads = list(re.finditer(r'<thead\b[^>]*>(.*?)</thead>', table, re.DOTALL))
    bodies = list(re.finditer(r'<tbody\b[^>]*>(.*?)</tbody>', table, re.DOTALL))
    if len(heads) != 1 or len(bodies) != 1:
        return table
    header_rows = re.findall(r'<tr\b[^>]*>(.*?)</tr>', heads[0].group(1), re.DOTALL)
    if len(header_rows) != 1 or re.search(r'<td\b', header_rows[0]):
        return table
    headers = re.findall(r'<th(?:\s[^>]*)?>(.*?)</th>', header_rows[0], re.DOTALL)
    if not 2 <= len(headers) <= 4:
        return table
    labels = []
    for header in headers:
        parser = _HeaderText()
        parser.feed(header)
        labels.append(' '.join(''.join(parser.parts).split()))
    if not all(labels):
        return table
    body = bodies[0].group(0)
    rows = re.findall(r'<tr\b[^>]*>.*?</tr>', body, re.DOTALL)
    if not rows or re.search(r'<th\b', body):
        return table
    if any(len(re.findall(r'<td(?:\s[^>]*)?>', row)) != len(labels) for row in rows):
        return table

    def label_row(match):
        actual_labels = iter(labels)
        return re.sub(
            r'<td(?:\s[^>]*)?>',
            lambda cell: cell.group(0)[:-1] + ' data-label="'
            + html.escape(next(actual_labels), quote=True) + '">',
            match.group(0),
        )

    labelled_body = re.sub(r'<tr\b[^>]*>.*?</tr>', label_row, body, flags=re.DOTALL)
    table = table[:bodies[0].start()] + labelled_body + table[bodies[0].end():]
    table = re.sub(
        r'<th(?:\s[^>]*)?>',
        lambda cell: cell.group(0) if re.search(r'\bscope\s*=', cell.group(0))
        else cell.group(0)[:-1] + ' scope="col">',
        table,
    )
    added_classes=' guide-labelled-table'
    if labels in (['ID','Section'],['ID','Section','Canonical page']):
        added_classes+=' guide-section-index'
    if classes:
        opening = opening[:classes.end(2)] + added_classes + opening[classes.end(2):]
    else:
        opening = opening[:-1] + ' class="' + added_classes.strip() + '">'
    if role is None:
        opening = opening[:-1] + ' role="table">'
    return opening + table[opener.end():]


def label_reader_tables(rendered):
    """Stack only simple reader tables; preserve custom, modal and sidebar tables."""
    parser = _MainTableSpans(rendered)
    parser.feed(rendered)
    for start, end in reversed(parser.tables):
        rendered = rendered[:start] + _label_plain_reader_table(rendered[start:end]) + rendered[end:]
    return rendered

def decorate_website(rendered, *, home=False, model=False):
    """Website presentation only; keep every canonical numerical destination."""
    if home or model:
        page_class = 'guide-home' if home else 'guide-model'
        def home_body(match):
            body = match.group(0)
            if re.search(r'\bclass="[^"]*"', body):
                return re.sub(r'\bclass="([^"]*)"', lambda m: 'class="' + m.group(1) + ' ' + page_class + '"', body, count=1)
            return body[:-1] + ' class="' + page_class + '">'
        rendered, bodies = re.subn(r'<body\b[^>]*>', home_body, rendered, count=1)
        if bodies != 1:
            raise ValueError('Website body marker changed')
    if home:
        rendered = re.sub(
            r'<table>(?=\s*<thead>\s*<tr>\s*<th>ID</th>\s*<th>Section</th>).*?</table>',
            lambda m: '<details class="complete-chapters"><summary>Complete chapter index</summary>' + m.group(0) + '</details>',
            rendered, count=1, flags=re.DOTALL,
        )
    if model:
        contents = re.compile(r'<p>(?:<strong>)?(?:Page contents:|Contents)(?:</strong>)?</p>\s*(<ul>.*?</ul>)', re.DOTALL)
        def collapse_contents(match):
            if len(re.findall(r'<li\b', match.group(1))) != 47:
                raise ValueError('Model contents must retain all 47 links')
            return '<details class="page-contents"><summary>On this page</summary>' + match.group(1) + '</details>'
        rendered, count = contents.subn(collapse_contents, rendered, count=1)
        if count == 0:
            # Redux's canonical contents list has no introductory label.
            candidates = [m for m in re.finditer(r'<ul>.*?</ul>', rendered, re.DOTALL)
                          if len(re.findall(r'<li\b', m.group(0))) == 47
                          and len(re.findall(r'href="#section-\d{5}"', m.group(0))) == 47]
            if len(candidates) == 1:
                match = candidates[0]
                rendered = (rendered[:match.start()] + '<details class="page-contents"><summary>On this page</summary>'
                            + match.group(0) + '</details>' + rendered[match.end():])
                count = 1
        if count != 1:
            raise ValueError('Model contents marker changed; review website presentation')
    rendered = re.sub(r'(<h[1-6]\b[^>]*>)(\[\d+\])\s*', r'\1<span class="section-id">\2</span> ', rendered)
    rendered = re.sub(r'(<[a-z0-9]+\b[^>]*\brole="main")', r'\1 id="guide-content"', rendered, count=1)
    if 'id="guide-content"' in rendered:
        rendered = re.sub(r'(<body\b[^>]*>)', r'\1\n<a class="skip-link" href="#guide-content">Skip to content</a>', rendered, count=1)
    # Keep the compact global header; page-specific navigation stays in the footer.
    auxiliary = re.search(r'<ul class="nav navbar-nav ms-md-auto">.*?</ul>', rendered, re.DOTALL)
    if auxiliary:
        items = re.findall(r'<li\b.*?</li>', auxiliary.group(0), re.DOTALL)
        search_items = [item for item in items if 'data-bs-target="#mkdocs_search_modal"' in item]
        page_items = [item for item in items if item not in search_items]
        if len(search_items) != 1:
            raise ValueError('Global search navigation marker changed')
        rendered = rendered[:auxiliary.start()] + '<ul class="nav navbar-nav ms-md-auto">' + ''.join(search_items) + '</ul>' + rendered[auxiliary.end():]
        if page_items:
            reader_nav = '<nav class="reader-page-nav" aria-label="Page navigation"><ul>' + ''.join(page_items) + '</ul></nav>'
            rendered, footer = re.subn(r'(<footer\b[^>]*>)', lambda m:m[0]+reader_nav, rendered, count=1)
            if footer != 1:
                raise ValueError('Page navigation footer marker changed')
    # The replacement client serves both the homepage bar and the normal modal.
    rendered = re.sub(r'<script\b[^>]*src="[^"]*search/main\.js"[^>]*></script>\s*', '', rendered)
    # The extra theme control needs room before the full navigation expands.
    rendered, navbar = re.subn(r'(class="navbar fixed-top )navbar-expand-lg\b', r'\1navbar-expand-xl', rendered, count=1)
    if navbar != 1:
        raise ValueError('Reader navigation breakpoint marker changed')
    return decorate_theme(rendered)


def build():
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve', action='store_true', help='Serve the completed preview at localhost:8000')
    args = parser.parse_args()
    try:
        import yaml
        from mkdocs.config import load_config
        from mkdocs.commands.build import build as mkdocs_build
    except ImportError:
        raise SystemExit('Install documentation dependencies: python -m pip install -r requirements-docs.txt')
    stage = ROOT / '.site-build'
    database = json.loads((ROOT / 'Resources/Data/hardware.json').read_text(encoding='utf-8'))
    docs = stage / 'docs'
    docs.mkdir(parents=True, exist_ok=True)
    # Python imports can create ignored bytecode beside the helper scripts.
    # It is not a website asset; remove only known generated cache files.
    for stale in docs.rglob('*'):
        if stale.is_file() and ('__pycache__' in stale.parts or stale.suffix in {'.pyc', '.pyo'}):
            if not stale.resolve().is_relative_to(docs.resolve()):
                raise ValueError('Generated cache path escapes the staging directory')
            stale.unlink()
    # No recursive delete is needed: only canonical source paths are copied.
    selected = [ROOT / 'README.md', ROOT / 'FAQ.md', ROOT / 'CHANGELOG.md', ROOT / 'CONTRIBUTING.md', ROOT / 'RESEARCH_STATUS.md', ROOT / 'LICENSE', ROOT / 'requirements-docs.txt']
    photo_pdf = ROOT / 'output/pdf/Chimera_EZ_Flash_Photo_Reference.pdf'
    if photo_pdf.is_file():
        selected.append(photo_pdf)
    for folder in ('Models', 'Hardware', 'Docs', 'Tutorials', 'Troubleshooting', 'Resources', 'Assets', 'scripts'):
        source = ROOT / folder
        if source.exists():
            selected.extend(p for p in source.rglob('*')
                            if p.is_file() and '__pycache__' not in p.parts
                            and p.suffix not in {'.pyc', '.pyo'})
    expected = {source.relative_to(ROOT).as_posix() for source in selected}
    # A removed source page must not survive as stale searchable website text.
    # Only generated files absent from this exact input list are unlinked.
    for stale in docs.rglob('*'):
        if stale.is_file() and stale.relative_to(docs).as_posix() not in expected:
            if not stale.resolve().is_relative_to(docs.resolve()):
                raise ValueError('Generated stale-file path escapes the staging directory')
            stale.unlink()
    page_sources = {}
    for source in selected:
        dest = docs / source.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix == '.md':
            source_name = source.relative_to(ROOT).as_posix()
            page_sources[(stage / 'site' / unquote(web_path(source_name)) / 'index.html').resolve()] = source_name
            body = source.read_text(encoding='utf-8')
            # Keep browser/search titles descriptive when an anchor precedes H1.
            title = re.search(r'^# (.+)$', body, re.MULTILINE)
            if source == ROOT / 'README.md':
                body = render_homepage(body, ROOT)
            body = render_tool_markdown(body, source_name, database)
            # Classic ASCII belongs to GitHub and the complete text edition.
            body = re.sub(r'<!-- banner:start -->.*?<!-- banner:end -->\s*', '', body, flags=re.DOTALL)
            if title and not body.startswith('---\n'):
                label = re.sub(r'^\[\d+\]\s*', '', title.group(1))
                body = '---\ntitle: ' + json.dumps(label, ensure_ascii=False) + '\n---\n\n' + body
            # CSS selectors used by the theme require a nonnumeric prefix.
            # Keep legacy numeric aliases while using safe links in the preview.
            body = re.sub(r'<a id="(\d+)"></a>', r'<a id="section-\1"></a><a id="\1"></a>', body)
            body = re.sub(r'\]\(([^\s():#]*?)#(\d+)\)', r'](\1#section-\2)', body)
            dest.write_text(body, encoding='utf-8')
        else:
            shutil.copyfile(source, dest)
    css = docs / 'Assets' / 'guide.css'
    css.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / 'Assets' / 'guide.css', css)
    config = {
        'site_name': 'Chimera EZ-Flash Guide',
        'site_description': 'ChimeraGaming cartridge reference, model documentation, saves, firmware, and community projects.',
        'site_url': 'https://chimeragaming.github.io/EZ-Flash_Guide/',
        'repo_url': 'https://github.com/ChimeraGaming/EZ-Flash_Guide',
        'edit_uri': 'edit/main/',
        'docs_dir': str(docs),
        'site_dir': str(stage / 'site'),
        'theme': {'name': 'mkdocs'},
        'markdown_extensions': ['tables', 'fenced_code', 'toc'],
        'extra_css': ['Assets/guide.css', 'Assets/guide-theme.css', 'Assets/hardware-catalog.css'],
        'extra_javascript': ['Assets/guide-theme.js', 'Assets/guide-search-core.js', 'Assets/guide-web.js', 'Assets/hardware-catalog.js'],
        'plugins': ['search'],
        'nav': [
            {'Index': 'README.md'},
            {'Hardware': 'Hardware/README.md'},
            {'Compare': 'Hardware/Compare.md'},
            {'Setup': 'Docs/Setup.md'},
            {'Firmware': 'Docs/Firmware.md'},
            {'Saves': 'Docs/Save.md'},
            {'Troubleshooting': 'Troubleshooting/README.md'},
            {'Community': 'Resources/Community/README.md'},
            {'Sources': 'Resources/README.md'},
        ],
        'validation': {'links': {'not_found': 'warn', 'anchors': 'warn', 'unrecognized_links': 'warn'}},
    }
    cfg = stage / 'mkdocs.yml'
    cfg.write_text(yaml.safe_dump(config, sort_keys=False), encoding='utf-8')
    configuration = load_config(str(cfg), strict=True)
    from markdown.extensions.toc import slugify
    def safe_slug(value, separator):
        result = slugify(value, separator)
        return 'section-' + result if result[:1].isdigit() else result
    configuration['mdx_configs'].setdefault('toc', {})['slugify'] = safe_slug
    mkdocs_build(configuration)
    model_pages = set()
    for filename in ('legacy', 'modern', 'ds_gb', 'additional'):
        for model in json.loads((ROOT / 'Resources/Data' / (filename + '.json')).read_text(encoding='utf-8')):
            model_pages.add((stage / 'site' / model['path'][:-3] / 'index.html').resolve())
    for page in (stage / 'site').rglob('*.html'):
        rendered = page.read_text(encoding='utf-8')
        rendered = re.sub(r'(<!-- banner:start -->\s*)<pre>', r'\1<pre class="ascii-banner">', rendered)
        rendered = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>Model / evidence</th>)', '<table class="model-comparison">', rendered)
        rendered = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>Field</th>\s*<th>Reference</th>)', '<table class="field-reference" role="table">', rendered)
        rendered = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>(?:Hardware or task|Needed view)</th>\s*<th>(?:Reference|What it would help resolve)</th>)', '<table class="field-reference photo-reference" role="table">', rendered)
        rendered = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>Tool and original source</th>)', '<table class="tool-directory" role="table">', rendered)
        rendered = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*(?:<th>Archive</th>\s*<th>ZIP bytes</th>|<th>Original filename and recorded replay</th>\s*<th>Literal kernel label</th>)).*?</table>', label_package_table, rendered, flags=re.DOTALL)
        rendered = decorate_website(rendered, home=page == stage / 'site/index.html', model=page.resolve() in model_pages)
        rendered = decorate_hardware(rendered, page_sources.get(page.resolve(), '404.html'), database)
        rendered = decorate_search_facets(rendered, database)
        rendered = label_reader_tables(rendered)
        page.write_text(rendered, encoding='utf-8')
    search_index = stage / 'site/search/search_index.json'
    indexed = json.loads(search_index.read_text(encoding='utf-8'))
    search_index.write_text(json.dumps(annotate_search_index(indexed, database), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    # MkDocs 1.6.1 normally opens its modal for ?q=. Homepage queries belong in
    # the visible bar; other pages retain the bundled modal-opening behavior.
    base_js = stage / 'site/js/base.js'
    behavior = base_js.read_text(encoding='utf-8')
    original = 'if (search_term) {'
    if behavior.count(original) != 1:
        raise ValueError('Review the pinned theme search behavior before upgrading MkDocs')
    base_js.write_text(behavior.replace(original, "if (search_term && !document.getElementById('guide-search-form')) {", 1), encoding='utf-8')
    print('Preview built:', stage / 'site' / 'index.html')
    if args.serve:
        import functools
        import http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(stage / 'site'))
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 8000), handler)
        print('Serving http://127.0.0.1:8000 (Ctrl+C to stop)', flush=True)
        server.serve_forever()


if __name__ == '__main__':
    build()
