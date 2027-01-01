"""Generate the visual hardware database and canonical reference pages.

No downloads occur here. Originals are hash checked; navigation thumbnails
retain complete compositions and ICC profiles. Existing photo/PDF manifests
and technical family records are not rewritten.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, quote

from hardware_catalog import (ROOT, FAMILIES, FIELDS, KINDS, PLATFORMS, esc,
    read_json, load_inputs, local_photos, source_image_records, normalize_name,
    catalog_fragment, photo_html, photo_credit, web_path, choose_photo)

PHOTO_MODELS = {
    'REF-002':[20100], 'REF-003':[20100], 'REF-004':[20100], 'REF-005':[20200],
    'REF-006':[20200], 'REF-007':[20300], 'REF-008':[20400], 'REF-009':[20400,22000],
    'REF-010':[22100], 'REF-011':[22200], 'REF-012':[20600,20700], 'REF-013':[20600,20700],
    'REF-014':[21300], 'REF-015':[21300], 'REF-016':[21200], 'REF-017':[21100],
    'REF-018':[21000], 'REF-019':[20100], 'REF-020':[20100],
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode_json(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + '\n'


def h(number, title, level=2):
    return f'<a id="{number}"></a>\n{"#" * level} [{number}] {title}\n\n'


def field_label(key):
    label = key.replace('_', ' ').capitalize()
    return re.sub(r'\b(?:pcb|rtc|sram|psram|nor|nand|fram|usb|led|ram|rom|gba|ds|sd|cpld|fpga|ic|os)\b',
                  lambda match: match.group().upper(), label, flags=re.I)


def links(sources, page):
    text = ''
    for source in sources:
        url = source.get('url') if isinstance(source, dict) else source
        label = source.get('locator', url) if isinstance(source, dict) else url
        if not url:
            continue
        if not urlsplit(url).scheme:
            url = relative(url, page)
        text += f'- [{label}]({url})\n'
    return text + '\n'


def relative(target, page):
    import os
    path, sep, fragment = str(target).partition('#')
    return quote(os.path.relpath(ROOT/path, (ROOT/page).parent).replace('\\', '/'), safe='/') + (sep + fragment if sep else '')


def nav(page, model=None):
    text = f'[Hardware catalog]({relative("Hardware/README.md", page)}) | [Identify a cartridge]({relative("Hardware/Identify.md", page)}) | [Compare hardware]({relative("Hardware/Compare.md", page)}) | [Timeline]({relative("Hardware/Timeline.md", page)})'
    if model:
        text += f' | [Complete model documentation]({relative(model["path"], page)})'
    return text + '\n\n'


def source_identity(record):
    return record.get('image_url') or record.get('direct_image_url') or ''


def maker_publication(url):
    """Classify the actual publishing channel, including recorded archive URLs."""
    parsed=urlsplit(url)
    if parsed.hostname=='web.archive.org':
        replay=re.match(r'^/web/[^/]+/(https?://.+)$',parsed.path)
        if replay:parsed=urlsplit(replay[1])
    if parsed.hostname in {'ezflash.cn','www.ezflash.cn','ezflash.com.cn','www.ezflash.com.cn'}:
        return True
    return parsed.hostname in {'github.com','raw.githubusercontent.com'} and parsed.path.split('/')[1:2] in [['ez-flash'],['ezflash-team']]


def make_images(models, variants, accessories, *, check=False):
    try:
        from PIL import Image
    except ImportError as error:
        raise SystemExit('Catalog regeneration needs Pillow with WebP support. Existing generated assets can still build without it. ' + str(error))
    local = local_photos()
    aliases = {row['id']: {normalize_name(n) for n in [row['name'], *row.get('aliases', [])]} for row in models}
    association_review=read_json('Resources/Data/Catalog/image_associations.json')
    if digest((ROOT/association_review['ledger']).read_bytes())!=association_review['ledger_sha256']:
        raise ValueError('Reviewed image associations need a new source-ledger check')
    reviewed_associations={row['image_id']:row for row in association_review['records']}
    associations=defaultdict(set)
    for variant in variants:
        for ident in variant.get('image_ids',[]):associations[ident].add(variant['model_id'])
    for accessory in accessories:
        for ident in accessory.get('image_ids',[]):associations[ident].update(accessory['related_models'])
    known_names={'de b':[20900], 'de original':[20700], 'air and definitive edition':[20800,20700],
                 'omega stock thumbnail conversion':[20600], 'omega and de simple theming':[20600,20700]}
    def ids_for(row):
        if row['image_id'] in reviewed_associations:
            return reviewed_associations[row['image_id']]['model_ids']
        if 'model_ids' in row:
            return row['model_ids']
        explicit = PHOTO_MODELS.get(row['image_id'], []) or sorted(associations[row['image_id']])
        if explicit:
            return explicit
        name = normalize_name(row.get('model', ''))
        return known_names.get(name) or [mid for mid, names in aliases.items() if name in names]
    thumbs = {}
    for record in local:
        source = (ROOT / record['local_path']).resolve()
        if not source.is_relative_to(ROOT/'Assets') or not source.is_file():
            raise ValueError('Local image outside Assets or missing: ' + record['image_id'])
        raw = source.read_bytes()
        if digest(raw) != record['sha256']:
            raise ValueError('Original photograph changed: ' + record['image_id'])
        if not record.get('license_url') or not record.get('permission_checked_on'):
            raise ValueError('Local photograph needs an explicit permission record')
        mids = ids_for(record)
        slug = next((m['slug'] for m in models if mids and m['id'] == mids[0]), 'reference')
        outputs = []
        with Image.open(source) as image:
            if image.size != (record['width'], record['height']) or getattr(image, 'n_frames', 1) != 1:
                raise ValueError('Unexpected photo dimensions or animation')
            image.load()
            icc = image.info.get('icc_profile')
            for width in (320,640):
                resized = image.copy()
                resized.thumbnail((width, round(width * image.height / image.width)), Image.Resampling.LANCZOS)
                if resized.mode not in {'RGB','RGBA'}:
                    resized = resized.convert('RGBA' if 'transparency' in resized.info else 'RGB')
                buffer = BytesIO()
                resized.save(buffer, format='WEBP', quality=90, method=6, icc_profile=icc or b'')
                data = buffer.getvalue()
                path = Path(f'Assets/Hardware/{slug}/thumbnails/{record["image_id"].lower()}-{width}.webp')
                target = ROOT/path
                if check:
                    if not target.is_file() or target.read_bytes() != data:
                        raise ValueError('Thumbnail is stale: ' + str(path))
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if not target.is_file() or target.read_bytes() != data:
                        target.write_bytes(data)
                outputs.append({'path':path.as_posix(),'width':resized.width,'height':resized.height,'bytes':len(data),'sha256':digest(data)})
        thumbs[record['image_id']] = outputs
        if digest(source.read_bytes()) != record['sha256']:
            raise ValueError('Original changed while making navigation thumbnails')
    records = source_image_records()
    by_url = {source_identity(row): row for row in local}
    images = []
    for raw in records + local:
        row = dict(raw)
        published = raw if raw in local else by_url.get(source_identity(raw))
        if published and raw.get('image_sha256') and raw['image_sha256'] != published['sha256']:
            published = None
        if published:
            row['local_path'] = published['local_path']
            row['width'], row['height'] = published['width'], published['height']
            row['thumbnails'] = thumbs[published['image_id']]
            row['permission_asset_id'] = published['image_id']
            row['permission'] = published['license']
            row['permission_url'] = published['license_url']
            if published.get('permission_statement_url'):
                row['permission_statement_url'] = published['permission_statement_url']
            row['original_sha256'] = published['sha256']
        row['image_url'] = source_identity(raw)
        row['model_ids'] = ids_for(raw)
        if raw['image_id'] in reviewed_associations:
            row['association_scope']=reviewed_associations[raw['image_id']]['association_scope']
            row['accessory_ids']=reviewed_associations[raw['image_id']]['accessory_ids']
        row['copyright_holder'] = raw.get('copyright_holder', 'Unknown; see original source and permission terms')
        row['photographer'] = (raw.get('source_author') or raw.get('attribution')
                               or ('Source credit: ' + str(raw['author']) + '; individual photographer not established' if raw.get('author') else 'Unknown'))
        row['official_manufacturer'] = maker_publication(raw.get('source_page',''))
        row['verification_status'] = raw.get('visual_status') or ('Original pixels inspected on ' + raw['visually_inspected_on'] if raw.get('visually_inspected_on') else 'Inspection not established')
        row['archive_url'] = raw.get('archive_image_url') or raw.get('image_access',{}).get('archive_url')
        row['usage_permissions'] = raw.get('license') or raw.get('license_status') or 'Unknown; source link only'
        row['date_accessed'] = raw.get('checked_on') or raw.get('permission_checked_on')
        images.append(row)
    if len({row['image_id'] for row in images}) != len(images):
        raise ValueError('Duplicate consolidated image ID')
    return images


def make_database(*, check=False):
    models, variants, accessories, events = load_inputs()
    images = make_images(models, variants, accessories, check=check)
    image_ids = {i['image_id'] for i in images}
    for row in models:
        row['variant_ids'] = [v['id'] for v in variants if v['model_id'] == row['id']]
        row['documented_hardware_entries'] = sum(v['kind'] in {'hardware_revision','pcb_revision'} for v in variants if v['model_id']==row['id'])
        row['complete_revision_count'] = None
        row['gallery_image_ids'] = [i['image_id'] for i in images if row['id'] in i['model_ids']]
        row['cartridge_slot'] = ', '.join(row['traits']['slot']) or 'Unknown'
        row['manufacturing_status'] = row['availability']['status'].capitalize()+'. '+row['availability']['note']
        row['documentation'] = 'Full 47-category model reference with source-linked findings; complete manufacturing and revision inventories remain unresolved.'
        row['entry_type'] = 'Expansion accessory' if row['catalog_type']=='accessory' else 'Cartridge product'
        row['accessory_fit'] = 'Not applicable; this entry describes the complete product. See console and slot qualifications.'
    details=read_json('Resources/Data/Catalog/comparison_details.json')['models']
    if {row['model_id'] for row in details}!={row['id'] for row in models}:
        raise ValueError('Comparison details must account for all parent models')
    by_model={row['model_id']:row for row in details}
    for row in models:
        detail=by_model[row['id']]
        for key in ('sram','fram','save_backup_requirements'):row[key]=detail[key]
        row['comparison_sources']=detail['sources']
    parent_by_id={row['id']:row for row in models}
    for row in variants:
        override=row.setdefault('technical_overrides',{})
        override.setdefault('entry_type',KINDS[row['kind']])
        override.setdefault('accessory_fit','Parent product: '+parent_by_id[row['model_id']]['name'])
        override.setdefault('save_backup_requirements',row['save_scope'])
        override.setdefault('documentation','Source-linked '+KINDS[row['kind']].lower()+' entry; unresolved attributes remain explicit.')
        memory=override.get('save_memory','')
        if re.search(r'\b(?:sram|psram)\b',memory,re.I):override.setdefault('sram',memory)
        if re.search(r'\bfram\b',memory,re.I):override.setdefault('fram',memory)
    accessory_details=read_json('Resources/Data/Catalog/accessory_details.json')
    shell_details={row['id']:row for row in accessory_details['accessories']}
    for row in accessories:
        override=row.setdefault('technical_overrides',{})
        override.setdefault('entry_type','Physical accessory')
        override.setdefault('accessory_fit','Documented related products: '+', '.join(parent_by_id[mid]['name'] for mid in row['related_models'])+'. '+row['limitations'])
        override.setdefault('manufacturing_status',row['availability']['status'].capitalize()+'. '+row['availability']['note'])
        override.setdefault('documentation','Source-linked accessory identification and photographs where available; no complete hardware inventory is implied.')
        override.setdefault('gaps',row['limitations'])
        if row['id'] in shell_details:
            detail=shell_details[row['id']]
            for key in accessory_details['not_applicable_fields']:
                override.setdefault(key,'Not applicable to a passive replacement cover. Use the matching parent cartridge for electronic, software and save behavior.')
            override['entry_type']=detail['type']
            override['accessory_fit']=detail['fit']
            row['comparison_sources']=detail['sources']
    for row in models + variants + accessories:
        for image_id in row.get('card_image_ids', row.get('image_ids', [])):
            if image_id not in image_ids:
                raise ValueError('Unknown image association: ' + image_id)
    timeline = []
    for row in models:
        timeline.append({'id':'product-'+str(row['id']),'date':row['date'],'title':row['name'],'model_ids':[row['id']],'description':row['date']['note'],'kind':'product','url':row['url'],'image_ids':row.get('card_image_ids',[]),'sources':row['date'].get('sources',[])})
    for row in events:
        row.setdefault('kind','milestone')
        timeline.append(row)
    timeline.sort(key=lambda row: row['date'].get('sort') or '')
    firmware = [dict(row, family=family) for family in FAMILIES for row in read_json(f'Resources/Data/{family}_firmware.json')]
    for record in firmware:
        name=normalize_name(record['model'])
        matched=[m['id'] for m in models if name==normalize_name(m['name'])]
        if not matched:matched=[m['id'] for m in models if name in {normalize_name(n) for n in m.get('aliases',[])}]
        record['model_id']=matched[0] if len(matched)==1 else None
    return {'schema_version':1,'reviewed_on':'2027-01-01','models':models,'variants':variants,'accessories':accessories,'images':images,'timeline':timeline,'firmware':firmware,'comparison_fields':[{'key':k,'label':label} for k,label in FIELDS], 'platforms':PLATFORMS,'limits':'Documented inventory, not a complete manufacturing register. Unknown is not unsupported. Source links, inspected pixels and physical tests are distinct.'}


def catalog_fallback(db, page):
    text = ''
    images = {row['image_id']:row for row in db['images']}
    for model in sorted(db['models'],key=lambda m:m['date'].get('sort') or '',reverse=True):
        text += f'### {model["name"]}\n\n'
        photo = choose_photo(model,images)
        if photo:
            text += f'![{photo["caption"]}]({relative(photo["thumbnails"][0]["path"],page)})\n\nPhoto: [{photo.get("credit_short", "GBASP")}]({photo["source_page"]}). '
        else:
            text += 'No photograph with established reuse permission is published here. '
        text += f'[Model documentation]({relative(model["path"],page)}) | [Photographs and sources]({relative(model["gallery_path"],page)})\n\n'
        text += model['date']['display'] + ': ' + model['date']['note'] + '\n\n'
    return text


def gallery_records_markdown(candidates, page, *, empty_message='No model-specific authenticated image is assigned yet. This is a documented gap, not evidence that photographs never existed.'):
    """Render complete source records, preferring permitted local URL duplicates."""
    grouped={}
    for img in candidates:
        key=img['image_url'] or img['image_id']
        if key not in grouped or img.get('local_path'):
            grouped[key]=img
    text=''
    for img in grouped.values():
        ident=img['image_id']
        text+=f'<!-- hardware-photo:{ident}:start -->\n\n### {img.get("view","Reference")} · {ident}\n\n'
        if img.get('local_path'):
            text+=f'![{img.get("caption",img.get("view","Reference photograph"))}]({relative(img["thumbnails"][-1]["path"],page)})\n\n'
            text+=f'[Open full-resolution original]({relative(img["local_path"],page)}) · '
        else:
            text+='**Source-linked image; no local reuse permission established.** '
        text+=f'[Original source page]({img["source_page"]})'
        if img['image_url']:text+=f' · [{img.get("source_image_label", "Original image")}]({img["image_url"]})'
        if img.get('archive_url'):text+=f' · [Recorded archive]({img["archive_url"]})'
        text+='\n\n'+img.get('caption','Caption not established')+'\n\n'
        text+='**View/revision:** '+img.get('revision','Unknown')+'.\n\n'
        text+='**Credit:** '+img['photographer']+'. **Inspection:** '+img['verification_status']+'\n\n'
        text+='**Limits:** '+img.get('limitations','No additional qualification established.')+'\n\n'
        text+='**Reuse:** '+img.get('permission',img['usage_permissions'])
        reuse_urls=set()
        for key,label in [('permission_url','License'),('license_url','License'),('permission_statement_url','Permission statement')]:
            url=img.get(key)
            if url and url not in reuse_urls:
                text+=f' · [{label}]({url})'
                reuse_urls.add(url)
        text+='\n\n'
        text+=f'<!-- hardware-photo:{ident}:end -->\n\n'
    if not grouped:text+=empty_message+'\n\n'
    return text


def pages(db):
    output = {}
    models = {row['id']:row for row in db['models']}
    images = {row['image_id']:row for row in db['images']}
    page = 'Hardware/README.md'
    text = h(40000,'Visual hardware catalog',1) + nav(page)
    text += 'Identify the cartridge from its real shell, label and board. Native software and compatible consoles are separate filters; conditional compatibility remains qualified in the model documentation. Historical hardware stays in the catalog. A missing image never substitutes a different cartridge.\n\n'
    text += h(40001,'Cartridges and expansion hardware') + '<!-- hardware-app:catalog:start -->\n\n' + catalog_fallback(db,page) + '<!-- hardware-app:catalog:end -->\n\n'
    text += h(40002,'More ways to browse')
    for path,label in [('Hardware/Identify.md','Visual identification'),('Hardware/Compare.md','Interactive model and revision comparison'),('Hardware/Timeline.md','Release and preservation timeline'),('Hardware/Revisions/README.md','Hardware revisions and variants'),('Hardware/Accessories/README.md','Writers, adapters and original accessories'),('Hardware/Research_Gaps.md','Hardware research gaps'),('Hardware/Image_Credits.md','Photograph credits and permissions'),('Hardware/Data.md','Data sources and maintenance')]:
        text += f'- [{label}]({relative(path,page)})\n'
    output[page] = text+'\n'

    page = 'Hardware/Identify.md'
    text = h(40100,'Identify a cartridge',1)+nav(page)
    text += 'Choose the visible details you can verify. Leave uncertain fields at Any. Matching cases and colors are leads, not guaranteed identification; replacements, mixed variant traits and unreadable labels can remain ambiguous. Unknown observations can be included explicitly.\n\n'
    text += h(40101,'Possible matches')+'<!-- hardware-app:identify:start -->\n\n'+catalog_fallback(db,page)+'<!-- hardware-app:identify:end -->\n\n'
    text += h(40102,'Confirm the identification')+'Read the full label, storage interface, cartridge-slot shape and PCB silkscreen. Compare both board sides where available. A seller name, shell color, firmware number or a shared PCB layout does not by itself establish a hardware revision.\n\n'
    output[page]=text

    page = 'Hardware/Compare.md'
    text = h(40200,'Compare models and hardware revisions',1)+nav(page)
    text += 'Select up to four documented models or revision entries. Unresolved technical values remain Unknown. Parent-model descriptions are not silently promoted to qualification of every revision. Different wording does not automatically mean different hardware.\n\n'
    text += h(40201,'Choose hardware')+'<!-- hardware-app:compare:start -->\n\n'
    text += f'The interactive table needs JavaScript. The [complete static comparison charts]({relative("Docs/Comparisons.md",page)}) remain available.\n\n'
    text += 'Fields include release evidence, native software, compatible consoles, storage, filesystems, PSRAM, NOR, save memory, battery, RTC, save handling, features, software and known limits.\n\n<!-- hardware-app:compare:end -->\n\n'
    text += h(40202,'Read the qualifications')+'Use the model and revision source links before choosing firmware. An Unknown memory specification is not zero memory, and unverified support is not the same as confirmed absence. No successful update, downgrade or recovery follows from this comparison alone.\n\n'
    output[page]=text

    page = 'Hardware/Timeline.md'
    text = h(40300,'Product and preservation timeline',1)+nav(page)
    text += 'Dates below distinguish announcements, page publication, availability bounds and later software or preservation events. A January 1 sorting key for a year-only record is not a January 1 release claim. Filenames and archive captures are not silently treated as first-sale dates.\n\n'
    text += '<!-- hardware-timeline:start -->\n\n'
    for event in db['timeline']:
        number = 700000+int(hashlib.sha256(event['id'].encode()).hexdigest()[:8],16)%200000
        event['section_number']=number
        text += h(number,event['date']['display']+' · '+event['title'],2)
        text += event.get('description',event['date'].get('note','Unknown'))+'\n\n'
        text += '**Date evidence:** '+event['date'].get('kind','Unverified')+'.\n\n'
        photo = next((images[i] for i in event.get('image_ids',[]) if i in images and images[i].get('local_path')),None)
        if photo:
            text += f'![{photo["caption"]}]({relative(photo["thumbnails"][0]["path"],page)})\n\nPhoto: [{photo.get("credit_short", "GBASP")}]({photo["source_page"]}); model reference, not a photograph dated to the event.\n\n'
        for mid in event.get('model_ids',[]):
            if mid in models:
                text += f'[Model: {models[mid]["name"]}]({relative(models[mid]["path"],page)})\n\n'
        text += links(event.get('sources',[]),page)
    text += '<!-- hardware-timeline:end -->\n'
    output[page]=text

    page = 'Hardware/Revisions/README.md'
    text=h(40400,'Hardware revisions, editions and variants',1)+nav(page)
    text+='A documented entry is not a complete production inventory. Hardware, PCB, component, capacity, marketed and cosmetic distinctions are identified separately. Firmware versions and operating-mode A/B switches do not create additional hardware revisions.\n\n'
    for mid,model in models.items():
        text+=f'<a id="model-{mid}"></a>\n### {model["name"]}\n\n'
        rows=[v for v in db['variants'] if v['model_id']==mid]
        if rows:
            for v in rows:text+=f'- [{v["name"]}]({relative(v["path"],page)}): {KINDS[v["kind"]]}. {v["period"]}\n'
        else:text+='No separately source-qualified revision entry is available; this does not establish a single-revision product.\n'
        text+=f'\n[Full revision discussion]({relative(model["path"],page)}#{mid+4}) | [Photographs]({relative(model["gallery_path"],page)})\n\n'
    output[page]=text
    for revision in db['variants']:
        page=revision['path'];parent=models[revision['model_id']]
        text=h(revision['number'],revision['name'],1)+nav(page,parent)
        period=revision['period'].rstrip()
        text+=f'**Classification:** {KINDS[revision["kind"]]}. **Period:** {period}'+('' if period.endswith(('.', '?', '!')) else '.')+'\n\n'
        text+='This is an identified distinction within the parent model. Missing attributes remain unknown; appearance alone does not qualify every production unit.\n\n'
        text+=h(revision['number']+1,'Identification')
        for key,value in revision['identification'].items():
            display=', '.join(map(str,value)) if isinstance(value,list) else value
            text+=f'**{field_label(key)}:** {display}\n\n'
        text+=h(revision['number']+2,'Documented differences')+''.join('- '+item+'\n' for item in revision['differences'])+'\n'
        text+=h(revision['number']+3,'Software and save scope')+'**Firmware:** '+revision['firmware_scope']+'\n\n**Saves:** '+revision['save_scope']+'\n\n'
        for key,value in revision.get('technical_overrides',{}).items():text+=f'**{field_label(key)}:** {value}\n\n'
        text+=h(revision['number']+4,'Photographic references')
        for ident in revision.get('image_ids',[]):
            if ident in images:
                img=images[ident];text+=f'- [{img.get("view",ident)} ({ident})]({img.get("archive_url") or img["image_url"] or img["source_page"]}): {img.get("limitations","Scope in source record")}\n'
        text+=f'\n[Parent gallery]({relative(parent["gallery_path"],page)}). A gallery includes other samples; use the image IDs assigned above for this entry.\n\n'
        text+=h(revision['number']+5,'Limits and remaining questions')+revision['limitations']+'\n\n'
        text+=h(revision['number']+6,'Sources')+links(revision['sources'],page)
        output[page]=text

    page='Hardware/Accessories/README.md';text=h(40500,'Writers, adapters and accessories',1)+nav(page)
    text+='These physical accessories are separate from cartridge capacities, firmware releases and cosmetic labels. Compatibility and surviving photographs are recorded per item; no boot-bypass or driver-installation procedure follows from historical identification.\n\n'
    for accessory in db['accessories']:text+=f'- [{accessory["name"]}]({relative(accessory["path"],page)}): {accessory["description"]}\n'
    text+=f'\nThe [3in1 Expansion Pack]({relative(models[21200]["path"],page)}) remains its existing documented product and is classified as expansion hardware; it is not duplicated here.\n'
    output[page]=text
    for accessory in db['accessories']:
        page=accessory['path'];text=h(accessory['number'],accessory['name'],1)+nav(page)
        text+=accessory['description']+'\n\n**Period:** '+accessory['period']+'\n\n'
        text+=h(accessory['number']+1,'Identification and compatibility')
        for key,value in accessory['identification'].items():
            display=', '.join(map(str,value)) if isinstance(value,list) else value
            text+=f'**{field_label(key)}:** {display}\n\n'
        for mid in accessory['related_models']:text+=f'- [Related model: {models[mid]["name"]}]({relative(models[mid]["path"],page)})\n'
        reference_fields = [(key, label, accessory.get('technical_overrides', {}).get(key)) for key, label in FIELDS
                            if key not in {'entry_type', 'accessory_fit', 'manufacturing_status', 'documentation', 'gaps', 'identity', 'release', 'limitations'}]
        reference_fields = [(key, label, value) for key, label, value in reference_fields if value]
        if reference_fields and not accessory.get('technical_overrides', {}).get('entry_type', '').startswith('Passive'):
            text+='\n### Technical reference\n\nThese findings describe this accessory. Inserted cartridges and PC applications retain their own specifications and version histories.\n\n'
            text+='| Field | Accessory-specific finding |\n| --- | --- |\n'
            for key, label, value in reference_fields:
                text+='| '+label+' | '+str(value).replace('|', '\\|').replace('\n', ' ')+' |\n'
            text+='\n'
        text+='\n'+h(accessory['number']+2,'Photographs')
        scope_note=accessory.get('photo_scope_note')
        if isinstance(scope_note,str) and scope_note.strip():
            text+='<p class="photo-scope-note">'+esc(scope_note.strip())+'</p>\n\n'
        text+='<!-- hardware-gallery:start -->\n\n'
        text+=gallery_records_markdown([images[ident] for ident in accessory.get('image_ids',[]) if ident in images],page,
            empty_message='No accessory-specific authenticated image is assigned yet. This is a documented gap, not evidence that photographs never existed.')
        text+='<!-- hardware-gallery:end -->\n\n'
        text+=h(accessory['number']+3,'Limits and sources')+accessory['limitations']+'\n\n'+links(accessory['sources'],page)
        output[page]=text
    for index,model in enumerate(sorted(models.values(),key=lambda row:row['id'])):
        page=model['gallery_path'];number=45000+index*10
        text=h(number,model['name']+' photographs and PCB references',1)+nav(page,model)
        text+='Each view belongs to its identified sample. A shell photograph cannot settle unseen components. Full originals retain their aspect ratio and source annotations; navigation thumbnails are resized copies. Unknown image rights remain original-source links.\n\n'
        text+=h(number+1,'Photographs and source references')+'<!-- hardware-gallery:start -->\n\n'
        candidates=[row for row in db['images'] if model['id'] in row['model_ids']]
        text+=gallery_records_markdown(candidates,page)
        text+='<!-- hardware-gallery:end -->\n\n'+h(number+2,'Missing views and revision limits')
        text+=model['gaps']+f'\n\n[Revision discussion]({relative(model["path"],page)}#{model["id"]+4}) | [PCB identification]({relative(model["path"],page)}#{model["id"]+6})\n'
        output[page]=text

    page='Hardware/Galleries/README.md';text=h(45400,'PCB, shell and packaging galleries',1)+nav(page)
    text+='Open a model gallery for its own shell, PCB, package and accessory references. Only permission-backed photographs are embedded; other authentic references retain original-source links and their inspection limits.\n\n'
    for model in models.values():text+=f'- [{model["name"]}]({relative(model["gallery_path"],page)})\n'
    text+=f'\n[Image origin and permissions]({relative("Hardware/Image_Credits.md",page)}) | [Earlier large-photo companion]({relative("Resources/Images/Photo_Companion.md",page)})\n'
    output[page]=text

    page='Hardware/Research_Gaps.md';text=h(40600,'Hardware research gaps',1)+nav(page)
    text+='This is an active inventory of unresolved information. A filled category or a working link is not a completed technical investigation. The existing family logs preserve attempted avenues and bounded findings.\n\n'
    text+=f'[Complete comparison-field inventory]({relative("Resources/Research/Unknown_Field_Audit.json",page)}). The inventory distinguishes generic placeholders, source-qualified details and remaining proof requirements.\n\n'
    for model in models.values():
        text+=f'### {model["name"]}\n\n'+model['gaps']+'\n\n'
        text+=f'**Image gaps:** [Gallery and missing views]({relative(model["gallery_path"],page)}). **Production status:** {model["availability"]["note"]}\n\n'
        text+=f'[Full model and sources]({relative(model["path"],page)}) | [Revision entries]({relative("Hardware/Revisions/README.md",page)}#model-{model["id"]})\n\n'
    text+=h(40601,'Accessory research')
    text+='Writers, pass-through devices and passive covers have different roles. A cartridge-only field may be inapplicable; an undocumented fitted component or firmware version remains a research gap. Use each accessory\u2019s own source-qualified reference before applying cartridge specifications to it.\n\n'
    for accessory in db['accessories']:
        text+=f'### {accessory["name"]}\n\n'+accessory['limitations']+'\n\n'
        text+=f'[Accessory findings, photographs and sources]({relative(accessory["path"],page)})\n\n'
    text+=h(40602,'Revision and variant research')
    text+='The following open questions belong to the selected entry. A parent-model link supplies context without proving an undocumented revision-specific specification.\n\n'
    for revision in db['variants']:
        text+=f'- [{revision["name"]}]({relative(revision["path"],page)}): '+revision['limitations']+'\n'
    text+='\n'
    text+=f'[Cross-family open questions]({relative("RESEARCH_STATUS.md",page)}#1636). No cartridge was flashed, measured or repaired for this catalog.\n'
    output[page]=text

    page='Hardware/Image_Credits.md';text=h(40700,'Image credits and reuse registry',1)+nav(page)
    text+='Generated from the original source ledgers and permission-backed local photo manifests. Manufacturer publication, copyright ownership and a redistribution grant are different facts. Local assets require a recorded grant; other records remain linked. Some source/local records describe the same image acquisition and are not additional physical specimens.\n\n'
    for img in db['images']:
        text+='### '+img['image_id']+' · '+img.get('model','Reference')+'\n\n'
        text+=f'[{img.get("view","Source view")}]({img["source_page"]}) · '
        if img['image_url']:text+=f'[{img.get("source_image_label", "Original image")}]({img["image_url"]}) · '
        text+=('Manufacturer-hosted source' if img['official_manufacturer'] else 'Publisher or community-hosted source; see posting account and credit below')+'\n\n'
        text+='**Credit:** '+img['photographer']+'. **Copyright holder:** '+img['copyright_holder']+'.\n\n'
        text+='**Permissions:** '+img.get('permission',img['usage_permissions'])+'\n\n'
        text+='**Verification:** '+img['verification_status']+'. **Access date:** '+str(img.get('date_accessed') or 'Unknown')+'.\n\n'
        if img.get('local_path'):text+=f'[Unchanged local original]({relative(img["local_path"],page)}) · SHA256 `{img["original_sha256"]}`. Thumbnails resize the complete composition and retain its ICC profile.\n\n'
        text+='**Limits:** '+img.get('limitations','No additional qualification established.')+'\n\n'
    text+=f'[Machine-readable image registry]({relative("Resources/Data/image-sources.json",page)}). The earlier [twenty-photo companion]({relative("Resources/Images/Photo_Companion.md",page)}) remains a separate unchanged artifact.\n'
    output[page]=text

    page='Hardware/Data.md';text=h(40800,'Hardware data and provenance',1)+nav(page)
    text+='The catalog enriches the existing family summaries rather than maintaining a second set of technical claims. Reviewed classification, chronology, host relationships, visual traits and exact photo IDs live in the family Catalog inputs. Generated records share their identifiers across the catalog, galleries, comparison and timeline.\n\n'
    for name,label in [('hardware.json','Models, revisions, accessories and comparison fields'),('revisions.json','Revision and variant relationships'),('image-sources.json','Image origin, verification and reuse permissions'),('compatibility.json','Native software versus conditional console hosts'),('firmware.json','Firmware and kernel references'),('timeline.json','Date evidence and chronology'),('sources.json','Source URL registry')]:
        text+=f'- [{label}]({relative("Resources/Data/"+name,page)})\n'
    text+='\n'+h(40801,'Maintenance and validation')+'Run `scripts/build_hardware_catalog.py` with Pillow/WebP support after reviewed catalog or image changes, then regenerate the reference and text editions. `--check` compares generated files and thumbnail bytes without changing originals. The source ledgers retain access methods and limitations. Data validation checks relationships and required evidence; it does not create physical qualification or image permissions.\n\n'
    text+=h(40802,'Unknown values and historical compatibility')+'A null complete revision count means the manufacturing inventory is not established. Zero separately documented entries is not proof of a single revision. Historical host compatibility and a manufacturer listing do not authenticate current production. Platform filters keep native software separate from backward, Slot-2 and conditional host support.\n'
    output[page]=text

    from validate_guide import active_markdown
    page='Resources/Sitemap.md';text=h(40950,'Guide sitemap',1)
    text+='[Return to Index](../README.md) | [Visual hardware catalog](../Hardware/README.md) | [Complete numbered section index](Section_Index.md)\n\nAll canonical guide pages remain available alongside the visual tools. Generated from the current active Markdown inventory; archived baseline files have their own archive index.\n\n'
    names={p.relative_to(ROOT).as_posix() for p in active_markdown(ROOT) if not any(part.startswith('.') for part in p.relative_to(ROOT).parts)}|{p for p in output if p.endswith('.md')}|{page}
    groups=defaultdict(list)
    for name in sorted(names):groups[name.split('/')[0] if '/' in name else 'Start here'].append(name)
    for group,entries in sorted(groups.items()):
        text+='## '+group+'\n\n'
        for name in entries:
            body=output.get(name) or ((ROOT/name).read_text(encoding='utf-8') if (ROOT/name).is_file() else '')
            title=re.search(r'^#\s+(.+)$',body,re.M)
            label=title.group(1) if title else ('Guide sitemap' if name==page else Path(name).stem)
            text+=f'- [{label}]({relative(name,page)})\n'
        text+='\n'
    output[page]=text
    return output


def make_sources(db):
    refs=defaultdict(set)
    def visit(value,owner):
        if isinstance(value,dict):
            for key,item in value.items():
                if key=='url' and isinstance(item,str) and not urlsplit(item).scheme and (ROOT/item.split('#',1)[0]).is_file():refs[item].add(owner)
                visit(item,owner)
        elif isinstance(value,list):
            for item in value:visit(item,owner)
        elif isinstance(value,str) and re.fullmatch(r'https?://\S+',value):refs[value].add(owner)
    for key in ('models','variants','accessories','images','timeline','firmware'):
        for row in db[key]:visit(row,str(row.get('catalog_id') or row.get('image_id') or row.get('id') or row.get('model')))
    for name in ('legacy','modern','ds_gb','community_and_visuals','torii'):
        for row in read_json(f'Resources/Research/Claims/{name}.json'):visit(row,'claim:'+row['claim_id'])
    for name in ('legacy_packages','modern_packages','ds_gb_packages'):
        for i,row in enumerate(read_json(f'Resources/Research/Claims/{name}.json')):visit(row,f'{name}:{i+1}')
    return [{'source_id':'SRC-'+digest(url.encode())[:16],'url':url,'referenced_by':sorted(owners),'verification':'Consult the claim, image or package record for actual access and inspection scope.'} for url,owners in sorted(refs.items())]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    db=make_database(check=args.check)
    generated=pages(db)
    generated['Resources/Data/hardware.json']=encode_json(db)
    image_fields={'image_id','model','revision','view','caption','limitations','width','height','source_page','local_path','thumbnails','permission','permission_url','original_sha256','usage_permissions','photographer','official_manufacturer','credit_short','model_ids','verification_status','date_accessed','photographed_on','checked_on','visual_checked_on','visually_inspected_on','permission_checked_on'}
    ui={key:value for key,value in db.items() if key!='firmware'}
    ui['images']=[{key:value for key,value in image.items() if key in image_fields} for image in db['images'] if image.get('local_path')]
    generated['Resources/Data/hardware-ui.json']=encode_json(ui)
    generated['Resources/Data/revisions.json']=encode_json(db['variants'])
    generated['Resources/Data/image-sources.json']=encode_json(db['images'])
    generated['Resources/Data/timeline.json']=encode_json(db['timeline'])
    from build_firmware_packages import observation_id
    packages=[dict(row,dataset=name,catalog_observation_id=observation_id(row,name)) for name in ('legacy_packages','modern_packages','ds_gb_packages') for row in read_json(f'Resources/Research/Claims/{name}.json')]
    generated['Resources/Data/firmware.json']=encode_json({'schema_version':1,'model_references':db['firmware'],'package_acquisitions':packages,'meaning':'Acquisition observations are not unique releases. No firmware is mirrored; source, archive and selected-member identities retain their original limits.'})
    generated['Resources/Data/compatibility.json']=encode_json([{'model_id':m['id'],'native_platforms':m['native_platforms'],'hosts':m['hosts'],'source_refs':m['source_refs']} for m in db['models']])
    generated['Resources/Data/sources.json']=encode_json(make_sources(db))
    changed=[]
    for name,body in generated.items():
        path=ROOT/name
        if not path.is_file() or path.read_text(encoding='utf-8')!=body:
            changed.append(name)
            if not args.check:
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_text(body,encoding='utf-8')
    if args.check and changed:raise SystemExit('Stale generated files:\n'+'\n'.join(changed))
    print(('Checked' if args.check else 'Generated')+f' {len(db["models"])} parent products, {len(db["variants"])} variant/revision entries, {len(db["accessories"])} accessories and {len(db["images"])} image-registry records; {len(generated)} files.')


if __name__=='__main__':
    main()
