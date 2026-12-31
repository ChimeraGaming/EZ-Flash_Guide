"""Shared evidence-preserving catalog inputs and website fragments.

Technical summaries stay in the existing family data. Reviewed enrichment
supplies classification and filter fields, never inferred support.
"""
from __future__ import annotations

import html
import json
import math
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote
from catalog_traits import normalize_traits

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ('legacy', 'modern', 'ds_gb', 'additional')
IMAGE_LEDGERS = ('legacy_images', 'modern_images', 'ds_gb_images', 'redux_image_candidates', 'community_images')
PLATFORMS = {'gb': 'Game Boy', 'gbc': 'Game Boy Color', 'gba': 'Game Boy Advance', 'nds': 'Nintendo DS', 'ndsi': 'Nintendo DSi', 'n3ds': 'Nintendo 3DS'}
KINDS = {'hardware_revision': 'Hardware revision', 'pcb_revision': 'PCB revision', 'capacity_variant': 'Capacity variant', 'cosmetic_variant': 'Cosmetic variant', 'marketed_variant': 'Marketed edition', 'component_variant': 'Observed component variant'}
FIELDS = [
    ('entry_type', 'Hardware type'),
    ('release', 'Release evidence'), ('native', 'Native software'), ('consoles', 'Compatible hosts and conditions'),
    ('identity', 'Hardware identification'), ('accessory_fit', 'Accessory fit / parent hardware'), ('cartridge_slot', 'Cartridge slot'), ('storage', 'Storage interface'), ('capacity', 'Storage capacity'),
    ('filesystem', 'Filesystems'), ('psram', 'PSRAM'), ('nor', 'NOR'), ('sram', 'SRAM / save-store pSRAM'), ('fram', 'FRAM'), ('save_memory', 'Working save-memory qualification'),
    ('rtc', 'Real-time clock'), ('battery', 'Battery and its function'), ('save_behavior', 'Save behavior'), ('save_backup_requirements', 'Save backup requirements'),
    ('save_location', 'Save directory'), ('save_format', 'Save format'), ('states', 'Real-time save'),
    ('reset', 'Soft reset'), ('cheats', 'Cheats'), ('rumble', 'Rumble'), ('link', 'Link compatibility'),
    ('expansion', 'RAM / expansion functions'), ('kernel', 'Kernel or client'), ('firmware', 'Firmware'),
    ('update_file', 'Update filename'), ('limitations', 'Limitations'), ('issues', 'Known issues'),
    ('repair', 'Maintenance and repair'), ('manufacturing_status', 'Manufacturing and listing status'), ('documentation', 'Documentation availability'), ('gaps', 'Documentation gaps'),
]


def esc(value):
    return html.escape(str(value), quote=True)


def web_path(source):
    p = PurePosixPath(str(source).replace('\\', '/'))
    if p.is_absolute() or '..' in p.parts:
        raise ValueError('Expected a repository-relative path: ' + str(source))
    if p.suffix.lower() == '.md':
        p = p.parent if p.name.lower() in {'readme.md', 'index.md'} else p.with_suffix('')
        result = p.as_posix()
        return '' if result == '.' else quote(result, safe='/') + '/'
    return quote(p.as_posix(), safe='/')


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def normalize_name(value):
    value = re.sub(r'\bez[\s-]*flash\b', '', str(value).lower())
    value = re.sub(r'\boriginal\b', '', value)
    return re.sub(r'[^a-z0-9]+', ' ', value).strip()


def source_image_records():
    return [dict(row, ledger=f'Resources/Research/Claims/{name}.json')
            for name in IMAGE_LEDGERS for row in read_json(f'Resources/Research/Claims/{name}.json')]


def local_photos():
    rows = read_json('Resources/Images/manifest.json')
    for p in sorted((ROOT / 'Resources/Images').glob('catalog_*additions.json')):
        rows += json.loads(p.read_text(encoding='utf-8'))
    ids = [row['image_id'] for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate local photo identifier')
    return rows


def load_inputs():
    base = [dict(row, family=family) for family in FAMILIES for row in read_json(f'Resources/Data/{family}.json')]
    extras = [read_json(f'Resources/Data/Catalog/{family}.json') for family in FAMILIES]
    all_reviewed = [row for group in extras for row in group['models']]
    reviewed = {row['model_id']: row for row in all_reviewed}
    if len(all_reviewed) != len(reviewed) or set(reviewed) != {row['id'] for row in base}:
        raise ValueError('Enrichment must account for every parent model exactly once')
    models = []
    for row in base:
        extra = reviewed[row['id']]
        if not re.fullmatch(r'[a-z0-9-]+', extra['slug']):
            raise ValueError('Unsafe model slug')
        model = dict(row, **{k: v for k, v in extra.items() if k not in {'id', 'name', 'path'}})
        model['catalog_id'] = 'model-' + str(row['id'])
        model['catalog_type'] = extra.get('catalog_type', 'cartridge')
        model['source_traits'] = extra['traits']
        model['traits'] = normalize_traits(extra['traits'])
        model['url'] = web_path(row['path'])
        model['gallery_path'] = f'Hardware/Galleries/{extra["slug"]}.md'
        model['gallery_url'] = web_path(model['gallery_path'])
        models.append(model)
    variants = [dict(row) for group in extras for row in group.get('variants', [])]
    accessories = [dict(row) for group in extras for row in group.get('accessories', [])]
    events = [dict(row) for group in extras for row in group.get('timeline_events', [])]
    ids = [row['id'] for row in variants + accessories]
    if len(ids) != len(set(ids)) or any(not re.fullmatch(r'[a-z0-9-]+', value) for value in ids):
        raise ValueError('Duplicate or unsafe revision/accessory identifier')
    numbers = [row['number'] for row in variants + accessories]
    if len(numbers) != len(set(numbers)):
        raise ValueError('Duplicate revision/accessory section number')
    parent_ids = {row['id'] for row in models}
    for row in variants:
        if row['model_id'] not in parent_ids or row['kind'] not in KINDS:
            raise ValueError('Invalid revision relationship or kind')
        row['catalog_id'] = 'revision-' + row['id']
        row['path'] = 'Hardware/Revisions/' + row['id'] + '.md'
        row['url'] = web_path(row['path'])
    for row in accessories:
        if not set(row['related_models']).issubset(parent_ids):
            raise ValueError('Invalid accessory relationship')
        row['catalog_id'] = 'accessory-' + row['id']
        row['path'] = 'Hardware/Accessories/' + row['id'] + '.md'
        row['url'] = web_path(row['path'])
        row['gallery_url'] = row['url'] + '#section-' + str(row['number'] + 2)
        if not isinstance(row.get('date'), dict):
            row['date'] = {'sort': None, 'display': 'Date unverified', 'kind': 'unknown', 'note': row['period'], 'sources': row['sources']}
        row.setdefault('native_platforms', [])
        row.setdefault('hosts', [])
        row.setdefault('traits', {key: [] for key in ('slot','form','shell','colors','storage','markings','switch')})
        row['catalog_type'] = 'accessory'
        row.setdefault('availability', {'status':'unknown','note':'Production status and official discontinuation date are not established.','sources':[]})
    return models, variants, accessories, events


def platform_text(model):
    return ' / '.join(PLATFORMS.get(p, p) for p in model.get('native_platforms', [])) or 'See compatibility notes'


def choose_photo(item, images):
    choices = item.get('card_image_ids', item.get('image_ids', []))
    return next((images[i] for i in choices if i in images and images[i].get('local_path')), None)


def validated_card_view(photo, view):
    """Accept a display-only window for this exact local original, or fall back."""
    if not isinstance(photo, dict) or not isinstance(view, dict):
        return None
    if (not isinstance(photo.get('local_path'), str) or not photo['local_path']
            or not isinstance(photo.get('image_id'), str) or not photo['image_id']
            or view.get('image_id') != photo['image_id']):
        return None
    rect = view.get('rect')
    if not isinstance(rect, (list, tuple)) or len(rect) != 4:
        return None
    values = [photo.get('width'), photo.get('height'), *rect]
    try:
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in values):
            return None
        full_width, full_height, x, y, width, height = values
        if (full_width <= 0 or full_height <= 0 or x < 0 or y < 0 or width <= 0 or height <= 0
                or x + width > full_width or y + height > full_height):
            return None
        percentages = [-x / width * 100, -y / height * 100, full_width / width * 100, full_height / height * 100]
        if not all(math.isfinite(v) for v in percentages):
            return None
    except (OverflowError, ZeroDivisionError):
        return None
    if any(not isinstance(view.get(key), str) or not view[key].strip() for key in ('alt', 'label')):
        return None
    return dict(zip(('left', 'top', 'width', 'height'), percentages), alt=view['alt'].strip(), label=view['label'].strip())


def photo_html(photo, base='', *, eager=False, class_name='hardware-photo', card_view=None):
    """Keep the full composition by default; an explicit valid card window uses original bytes."""
    if not photo:
        return '<span class="photo-unavailable"><span>Photo unavailable for reuse</span><small>Open the source references</small></span>'
    focus = validated_card_view(photo, card_view)
    if focus:
        style = ';'.join(key + ':' + format(focus[key], '.12g') + '%' for key in ('left', 'top', 'width', 'height'))
        return ('<span class="reference-photo-focus"><img class="' + esc(class_name)
                + ' reference-photo-focused-image" src="' + esc(base + web_path(photo['local_path']))
                + '" width="' + str(photo['width']) + '" height="' + str(photo['height'])
                + '" alt="' + esc(focus['alt']) + '" style="' + esc(style) + '" loading="'
                + ('eager' if eager else 'lazy') + '" decoding="async"></span>')
    thumbs = photo.get('thumbnails', [])
    src = base + web_path(thumbs[0]['path'] if thumbs else photo['local_path'])
    srcset = ', '.join(base + web_path(t['path']) + ' ' + str(t['width']) + 'w' for t in thumbs)
    attrs = (' srcset="' + esc(srcset) + '" sizes="(min-width:1400px) 190px, (min-width:992px) 240px, (min-width:600px) 240px, (min-width:360px) 46vw, 90vw"') if thumbs else ''
    return '<img class="' + esc(class_name) + '" src="' + esc(src) + '"' + attrs + ' width="' + str(photo['width']) + '" height="' + str(photo['height']) + '" alt="' + esc(photo.get('alt') or photo.get('caption') or photo.get('view', 'Authentic hardware photograph')) + '" loading="' + ('eager' if eager else 'lazy') + '" decoding="async">'


def photo_credit(photo, base=''):
    if not photo:
        return ''
    return '<a class="photo-credit" href="' + esc(photo['source_page']) + '">Photo: ' + esc(photo.get('credit_short', 'GBASP')) + '</a>'


def card_html(item, images, base='', eager=False):
    photo = choose_photo(item, images)
    note = item.get('photo_scope_note')
    scope_note = '<p class="photo-scope-note">' + esc(note.strip()) + '</p>' if isinstance(note, str) and note.strip() else ''
    ident = item['catalog_id']
    date = item.get('date', {})
    if not isinstance(date, dict):
        date = {'display': 'Date unverified'}
    year = date.get('display', 'Date unverified')
    platform = platform_text(item) if item.get('model_id') else 'Accessory'
    source_link = ''
    if not photo:
        first = next((images.get(i) for i in item.get('card_image_ids', item.get('image_ids', [])) if i in images), None)
        if first:
            source_link = '<a class="photo-credit" href="' + esc(first['source_page']) + '">View original photo source</a>'
    return ('<article class="hardware-card" data-catalog-id="' + esc(ident) + '">'
            '<a class="hardware-card-main" href="' + esc(base + item['url']) + '"><span class="hardware-photo-frame">' + photo_html(photo, base, eager=eager, card_view=item.get('card_view')) + '</span>' + scope_note
            + '<h3>' + esc(item.get('name', 'Unknown')) + '</h3><p class="hardware-card-meta">' + esc(year) + ' · ' + esc(platform) + '</p></a>'
            '<div class="hardware-card-footer"><label><input type="checkbox" data-compare-id="' + esc(ident) + '" aria-label="Compare ' + esc(item.get('name','hardware')) + '"> Compare</label>'
            + (('<a aria-label="Photographs of ' + esc(item['name']) + '" href="' + esc(base + item['gallery_url']) + '">Photos</a>') if item.get('gallery_url') else '') + '</div>'
            + photo_credit(photo, base) + source_link + '</article>')


def platform_options():
    text = '<option value="">All platforms</option><optgroup label="Native software">'
    for key in ('gb', 'gbc', 'gba', 'nds', 'n3ds'):
        text += '<option value="native:' + key + '">' + PLATFORMS[key] + ' software</option>'
    text += '</optgroup><optgroup label="Compatible consoles; conditions apply">'
    for key, label in PLATFORMS.items():
        text += '<option value="host:' + key + '">' + label + ' consoles</option>'
    return text + '</optgroup>'


def catalog_fragment(database, base='', *, home=False, identify=False):
    items = database['models'] + database['accessories']
    items = sorted(items, key=lambda x: (x.get('date') or {}).get('sort') or '', reverse=True)
    images = {row['image_id']: row for row in database['images']}
    mode = 'identify' if identify else 'catalog'
    title = 'Possible matches' if identify else 'Find your cartridge'
    extra = ''
    if identify:
        names = [('slot', 'Console cartridge slot'), ('form', 'Cartridge shape'), ('shell', 'Transparent or opaque'), ('colors', 'Shell color'), ('storage', 'Storage card'), ('markings', 'Visible marking'), ('switch', 'Physical switch or button')]
        extra = '<div class="identification-controls">' + ''.join('<label>' + esc(label) + '<select data-trait="' + key + '" disabled><option value="">Any / not sure</option></select></label>' for key, label in names) + '</div><label class="unknown-traits"><input type="checkbox" data-include-unknown checked disabled> Include candidates with undocumented details</label><p class="catalog-caution">These are possible matches. Traits can differ between variants; the same color or case does not guarantee a model. Confirm the full label and PCB markings in its documentation.</p>'
    if home:
        result = catalog_fragment(database, base, home=False)
        sort = re.search(r'<label>Sort<select data-catalog-sort.*?</select></label>', result).group(0)
        result = result.replace(sort, '', 1)
        result = result.replace('<a href="' + esc(base + 'Hardware/Revisions/') + '">Revisions and variants</a>', sort.replace('<label>Sort', '<label class="catalog-sort-control"><span class="visually-hidden">Sort hardware</span>'), 1)
        platform = re.search(r'<label>Platform<select data-catalog-platform.*?</select></label>', result).group(0)
        result = result.replace(platform, '', 1).replace('<summary>More filters</summary>', '<summary>Filter hardware</summary>' + platform, 1)
        result = result.replace('data-hardware-app="catalog"', 'data-hardware-app="catalog" data-hardware-home="true"', 1)
        result = re.sub(r'(<p class="catalog-status"[^>]*>).*?(</p>)', lambda m:m[1]+str(len(items))+' documented hardware entries'+m[2], result, count=1)
        return result
    return ('<section class="hardware-catalog" data-hardware-app="' + mode + '" data-base="' + esc(base) + '">'
            '<div class="catalog-heading"><h2>' + title + '</h2><a href="' + esc(base + 'Hardware/Revisions/') + '">Revisions and variants</a></div>'
            + extra + '<div class="catalog-controls"><label>Platform<select data-catalog-platform disabled>' + platform_options() + '</select></label>'
            '<label>Sort<select data-catalog-sort disabled><option value="newest">Newest first</option><option value="oldest">Oldest first</option><option value="name">Model name</option><option value="platform">Native platform</option></select></label>'
            '<details class="catalog-more-filters"><summary>More filters</summary><label>Hardware<select data-catalog-kind disabled><option value="">All hardware</option><option value="cartridge">Cartridges</option><option value="accessory">Accessories</option></select></label><label>Availability<select data-catalog-status disabled><option value="">All availability</option><option value="listed">Currently listed</option><option value="historical">Historical hardware</option><option value="discontinued">Officially discontinued</option><option value="unknown">Production status unknown</option></select></label><button type="button" data-catalog-reset disabled>Reset filters</button></details></div>'
            '<p class="catalog-status" role="status" aria-live="polite">' + str(len(items)) + ' documented products and accessories. Dates retain their announcement, publication or availability limits.</p>'
            '<div class="hardware-card-grid">' + ''.join(card_html(row, images, base, n < 6) for n, row in enumerate(items)) + '</div>'
            '<p class="catalog-empty" hidden>No candidates match these filters. Try fewer details or include undocumented traits.</p>'
            '<div class="catalog-compare-tray" hidden><span data-selection-count>0 selected</span><a data-compare-link href="' + esc(base + 'Hardware/Compare/') + '">Compare selected hardware</a><button type="button" data-clear-selection>Clear</button></div>'
            '<noscript><p>All hardware links remain available. Filtering, sorting and interactive comparison need JavaScript.</p></noscript></section>')


def model_intro(model, database, base):
    images = {r['image_id']: r for r in database['images']}
    photo = choose_photo(model, images)
    text = '<div class="model-visual-intro">'
    if photo:
        focus = validated_card_view(photo, model.get('card_view'))
        label = focus['label'] if focus else photo.get('view', 'Reference photograph')
        text += '<figure><a href="' + esc(base + web_path(photo['local_path'])) + '" data-photo-open data-photo-id="' + esc(photo['image_id']) + '">' + photo_html(photo, base, eager=True, card_view=model.get('card_view')) + '</a><figcaption>' + esc(label) + ' · ' + photo_credit(photo, base) + '</figcaption></figure>'
    text += '<div><p>' + esc(model['identification_notes']) + '</p><nav aria-label="Hardware references"><a href="' + esc(base + model['gallery_url']) + '">Photographs and PCB views</a><a href="' + esc(base + 'Hardware/Revisions/#model-' + str(model['id'])) + '">Revision references</a><a href="' + esc(base + 'Hardware/Compare/?models=' + model['catalog_id']) + '">Compare hardware</a></nav></div></div>'
    return text
