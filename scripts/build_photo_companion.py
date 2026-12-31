"""Build and verify the lossless, source-captioned local photo companion.

Optional dependencies: PyMuPDF and pypdf here; Pillow with WebP support in
the decoder Python. These are independent of the MkDocs/text guide build.
"""
from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import textwrap

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
pdf = None
PdfReader = None

if not __debug__:
    raise SystemExit('Run without -O: the preservation assertions must remain enabled.')

PAGE_W, PAGE_H = 595.275590551, 841.88976378
MARGIN = 36.0
WIDTH = PAGE_W-2*MARGIN
BODY = 10.0
LEADING = 12.0
BLACK = (0,0,0)
MANIFEST = ROOT/'Resources/Images/manifest.json'
ASCII = ROOT/'Assets/ASCII/main.txt'
TEXT_LICENSE = 'https://github.com/ChimeraGaming/EZ-Flash_Guide/blob/main/LICENSE'
REPOSITORY = 'https://github.com/ChimeraGaming/EZ-Flash_Guide'
PHOTO_PERMISSION = 'https://gbasp.ru/rules-en.html'


def digest(body):
    return hashlib.sha256(body).hexdigest()


def width(text, size=BODY, font='cour'):
    return pdf.get_text_length(text,fontname=font,fontsize=size)


def wrap(text, size=BODY, limit=WIDTH, font='cour'):
    # All current local manifest text is ASCII. Fixed-width wrap preserves every
    # non-whitespace character; long source URLs are allowed to wrap unaltered.
    assert text.isascii(), 'Do not silently substitute missing glyphs.'
    columns = max(1,int(limit/width('M',size,font)))
    return textwrap.wrap(text,width=columns,break_long_words=True,
                         break_on_hyphens=False,replace_whitespace=False,
                         drop_whitespace=True) or ['']


def text_line(page, text, x, baseline, size=BODY, font='cour', uri=None, target=None):
    assert size >= 10
    page.insert_text((x,baseline),text,fontname=font,fontsize=size,color=BLACK)
    measured = width(text,size,font)
    assert x >= MARGIN-0.1 and x+measured <= PAGE_W-MARGIN+0.3, (text,x,measured)
    rectangle = pdf.Rect(x,baseline-size, min(PAGE_W-MARGIN,x+measured),baseline+3)
    if uri:
        page.insert_link({'kind':pdf.LINK_URI,'from':rectangle,'uri':uri})
        page.draw_line((x,baseline+1.5),(x+measured,baseline+1.5),color=BLACK,width=.3)
    elif target is not None:
        page.insert_link({'kind':pdf.LINK_GOTO,'from':rectangle,'page':target,'to':pdf.Point(0,0)})
    return rectangle


def paragraph(page, text, baseline, size=BODY, font='cour', gap=6, uri=None):
    for line in wrap(text,size,font=font):
        text_line(page,line,MARGIN,baseline,size,font,uri=uri)
        baseline += size*1.2
    return baseline+gap


def rule(page,y):
    page.draw_line((MARGIN,y),(PAGE_W-MARGIN,y),color=BLACK,width=.6)


def footer(page, number, total, ident='PHOTO COMPANION', index_target=True):
    y = PAGE_H-38
    rule(page,y-9)
    text_line(page,'[INDEX]' if index_target else ident,MARGIN,y+5,10,
              target=1 if index_target else None)
    right = f'{number:02d} / {total:02d}'
    text_line(page,right,PAGE_W-MARGIN-width(right,10),y+5,10)


def cover(doc,total):
    page = doc[0]
    banner = ASCII.read_text(encoding='utf-8').strip('\n').splitlines()
    font_size = min(12.5,WIDTH/max(width(line,1) for line in banner))
    assert font_size >= 10
    y = 50.0
    for line in banner:
        x = (PAGE_W-width(line,font_size))/2
        text_line(page,line,x,y,font_size)
        y += font_size*1.2
    y += 27
    y = paragraph(page,'PHOTO REFERENCE COMPANION',y,18,'cobo',gap=10)
    y = paragraph(page,'20 local photographs with documented reuse terms',y,11,'cobo',gap=16)
    y = paragraph(page,'This companion adds large, uncropped photographs to the canonical text guide. Each photo retains its actual caption, revision description, source credit and evidence limits. A photograph is per-sample evidence, not a complete production bill of materials or a hardware-health test.',y,10.5,gap=12)
    y = paragraph(page,'Camera dates are Unknown in the local photo records. Permission and visual-review dates are not manufacturing or camera dates. No cartridge or repair was tested for this companion.',y,10.5,gap=12)
    y = paragraph(page,'Image rights are separate from the guide text license. GBASP permits noncommercial photo use with an active link to the original page. The photographer is not individually named on these source pages. Only the 20 local photographs with documented reuse terms are included; unknown-rights source references are excluded.',y,10.5,gap=12)
    y = paragraph(page,'Inputs are hash-checked. Source images are not cropped, enhanced or resampled. Display scaling changes the printed size; it adds no photographic detail. Decoded embedded pixels are checked against the original local image.',y,10.5,gap=12)
    y = paragraph(page,'Photo permission: '+PHOTO_PERMISSION,y,10,uri=PHOTO_PERMISSION,gap=7)
    y = paragraph(page,'Guide text license: '+TEXT_LICENSE,y,10,uri=TEXT_LICENSE,gap=7)
    y = paragraph(page,'Original guide: '+REPOSITORY,y,10,uri=REPOSITORY,gap=13)
    text_line(page,'[OPEN CLICKABLE PHOTO INDEX]',MARGIN,y,11,'cobo',target=1)
    y += 13.2
    assert y < PAGE_H-65, ('cover overflow',y)
    footer(page,1,total,index_target=False)


def index(doc,records,total):
    page = doc[1]
    y = 46.0
    y = paragraph(page,'CLICKABLE PHOTO INDEX',y,16,'cobo',gap=8)
    y = paragraph(page,'Each entry opens the full photo page. Page numbers refer to this companion. Source/permission links are active on every photo page.',y,10,gap=12)
    rule(page,y-3)
    y += 12
    for i,record in enumerate(records):
        number = i+3
        label = f'{record["image_id"]}  {record["model"]} - {record["view"]}'
        lines = wrap(label,10,WIDTH-45)
        row_start = y-10
        for line in lines:
            text_line(page,line,MARGIN,y,10)
            y += 12
        number_label = f'{number:02d}'
        text_line(page,number_label,PAGE_W-MARGIN-width(number_label,10),row_start+10,10)
        page.insert_link({'kind':pdf.LINK_GOTO,'from':pdf.Rect(MARGIN,row_start,PAGE_W-MARGIN,y+1),'page':i+2,'to':pdf.Point(0,0)})
        y += 8
    assert y < PAGE_H-65, ('index overflow',y)
    footer(page,2,total,index_target=False)


def metadata_rows(record):
    fields = [
        ('Revision',record['revision'],None),
        ('Caption',record['caption'],None),
        ('Limits',record['limitations'],None),
        ('Credit',record['attribution'],None),
        ('Photo rights',record['license'],None),
        ('Camera date',record['photographed_on'],None),
        ('Reviewed',f'visual {record["visually_inspected_on"]}; permission {record["permission_checked_on"]}',None),
        ('Original',f'{record["width"]} x {record["height"]} px; {record["bytes"]:,} bytes; {record["alterations"]}',None),
        ('Page',record['source_page'],record['source_page']),
        ('Image',record['image_url'],record['image_url']),
        ('Permission',record['license_url'],record['license_url']),
    ]
    if record.get('_guide_lookup'):
        fields.insert(0, ('Guide lookup', record['_guide_lookup'], None))
    rows = []
    for name,value,uri in fields:
        lines = wrap(name+': '+value)
        for line in lines:
            rows.append({'text':line,'uri':uri})
    return rows


def stable_image_name(doc, page, xref, image_id):
    """Normalize only the PDF resource alias, never image or ICC samples."""
    image = next(item for item in page.get_images(full=True) if item[0] == xref)
    old = '/' + image[7]
    new = '/Photo_' + image_id.replace('-', '_')
    kind, value = doc.xref_get_key(page.xref, 'Resources')
    assert kind == 'xref', 'Expected an indirect page resource dictionary'
    resource_xref = int(value.split()[0])
    resources = doc.xref_object(resource_xref)
    assert resources.count(old) == 1, 'Image alias must be unambiguous'
    doc.update_object(resource_xref, resources.replace(old, new))
    marker = (old + ' Do').encode('ascii')
    replacement = (new + ' Do').encode('ascii')
    changed = 0
    for content_xref in page.get_contents():
        content = doc.xref_stream(content_xref)
        if marker in content:
            changed += content.count(marker)
            doc.update_stream(content_xref, content.replace(marker, replacement))
    assert changed == 1, 'Expected one image placement on this photo page'


def photo_page(doc,record,number,total,source_bytes,icc_profile=None):
    page = doc[number-1]
    y = 44.0
    y = paragraph(page,f'[{record["image_id"]}] {record["model"]}',y,13,'cobo',gap=3)
    y = paragraph(page,record['view'],y,11,gap=5)
    rule(page,y-2)
    image_top = y+9
    rows = metadata_rows(record)
    meta_bottom = PAGE_H-66
    metadata_height = len(rows)*LEADING
    meta_top = meta_bottom-metadata_height
    image_bottom = meta_top-13
    available = pdf.Rect(MARGIN+1,image_top,PAGE_W-MARGIN-1,image_bottom)
    assert available.height >= 240, (record['image_id'],'insufficient large-photo area',available.height,len(rows))
    factor = min(available.width/record['width'],available.height/record['height'])
    w,h = record['width']*factor,record['height']*factor
    x = available.x0+(available.width-w)/2
    iy = available.y0+(available.height-h)/2
    rectangle = pdf.Rect(x,iy,x+w,iy+h)
    xref = page.insert_image(rectangle,stream=source_bytes,keep_proportion=True)
    if icc_profile:
        icc_xref=doc.get_new_xref()
        doc.update_object(icc_xref,'<< /N 3 /Alternate /DeviceRGB >>')
        doc.update_stream(icc_xref,icc_profile)
        doc.xref_set_key(xref,'ColorSpace',f'[/ICCBased {icc_xref} 0 R]')
    # Current PyMuPDF creates random XObject names. Stable aliases make
    # equivalent builds byte-repeatable with the same inputs and dependencies.
    stable_image_name(doc, page, xref, record['image_id'])
    frame = pdf.Rect(rectangle.x0-1,rectangle.y0-1,rectangle.x1+1,rectangle.y1+1)
    page.draw_rect(frame,color=BLACK,width=.35)
    baseline = meta_top+BODY
    for row in rows:
        text_line(page,row['text'],MARGIN,baseline,uri=row['uri'])
        baseline += LEADING
    assert baseline <= PAGE_H-52
    footer(page,number,total)
    return {'image_id':record['image_id'],'page':number,'xref':xref,
            'image_rect':[round(v,4) for v in rectangle],
            'metadata_lines':len(rows),'image_box_height_pt':round(available.height,3),
            'image_drawn_size_pt':[round(w,3),round(h,3)],
            'source_aspect':record['width']/record['height'],
            'drawn_aspect':w/h,
            'icc_profile_sha256':digest(icc_profile) if icc_profile else None}


def normal(text):
    return re.sub(r'\s+','',text)


def verify_and_render(path,records,layouts,originals,render_directory):
    doc = pdf.open(path)
    reader = PdfReader(str(path))
    assert len(doc)==len(reader.pages)==22
    assert len(doc.get_toc())==22
    checks, expected_external, all_internal, page_text_checks = [],[],[],[]
    for page_number,page in enumerate(doc):
        assert abs(page.rect.width-PAGE_W)<.1 and abs(page.rect.height-PAGE_H)<.1
        spans=[span for block in page.get_text('dict')['blocks'] if 'lines' in block for line in block['lines'] for span in line['spans']]
        assert spans and min(span['size'] for span in spans)>=9.999
        assert all(span['color']==0 for span in spans)
        assert all(span['bbox'][0]>=MARGIN-.5 and span['bbox'][2]<=PAGE_W-MARGIN+.5 and span['bbox'][1]>=20 and span['bbox'][3]<=PAGE_H-20 for span in spans),page_number+1
        page_text_checks.append({'page':page_number+1,'minimum_font_pt':min(span['size'] for span in spans),'text_within_margins':True,'all_authored_text_black':True})
        for link in page.get_links():
            if link['kind']==pdf.LINK_GOTO:
                assert 0 <= link['page'] < len(doc)
                all_internal.append({'from':page_number+1,'to':link['page']+1})
    index_targets = sorted(link['page'] for link in doc[1].get_links() if link['kind']==pdf.LINK_GOTO)
    assert index_targets==list(range(2,22))
    assert len(all_internal)==41
    assert [link['page'] for link in doc[0].get_links() if link['kind']==pdf.LINK_GOTO]==[1]
    assert set(link['uri'] for link in doc[0].get_links() if link['kind']==pdf.LINK_URI)=={PHOTO_PERMISSION,TEXT_LICENSE,REPOSITORY}
    toc=doc.get_toc()
    assert [entry[2] for entry in toc]==list(range(1,23))
    index_text=normal(reader.pages[1].extract_text())
    for record in records:
        assert normal(f'{record["image_id"]} {record["model"]} - {record["view"]}') in index_text
    fields = ['image_id','model','view','revision','caption','limitations','attribution','license',
              'photographed_on','permission_checked_on','visually_inspected_on','alterations']
    for i,record in enumerate(records):
        page = doc[i+2]
        extracted = reader.pages[i+2].extract_text()
        for key in fields:
            assert normal(str(record[key])) in normal(extracted), (record['image_id'],'missing field',key)
        if record.get('_guide_lookup'):
            assert normal(record['_guide_lookup']) in normal(extracted), (record['image_id'], 'missing guide lookup')
        uris = [link.get('uri') for link in page.get_links() if link['kind']==pdf.LINK_URI]
        expected = [record[k] for k in ('source_page','image_url','license_url')]
        assert set(uris)==set(expected), (record['image_id'],'URI mismatch',uris,expected)
        expected_external.extend(expected)
        images = page.get_images(full=True)
        assert len(images)==1
        xref,smask = images[0][0],images[0][1]
        embedded = pdf.Pixmap(doc,xref)
        if smask:
            embedded = pdf.Pixmap(embedded,pdf.Pixmap(doc,smask))
        original = originals[record['image_id']]
        assert (embedded.width,embedded.height,embedded.n)==(original.width,original.height,original.n)
        assert embedded.samples==original.samples, (record['image_id'],'decoded pixel mismatch')
        icc_hash=layouts[i]['icc_profile_sha256']
        if icc_hash:
            colorspace=doc.xref_get_key(xref,'ColorSpace')
            match=re.fullmatch(r'\[/ICCBased\s+(\d+)\s+0\s+R\]',colorspace[1])
            assert match,colorspace
            assert digest(doc.xref_stream(int(match.group(1))))==icc_hash
        assert [link['page'] for link in page.get_links() if link['kind']==pdf.LINK_GOTO]==[1]
        spans = [span for block in page.get_text('dict')['blocks'] if 'lines' in block for line in block['lines'] for span in line['spans']]
        assert spans and min(span['size'] for span in spans)>=9.999
        assert all(span['bbox'][0] >= MARGIN-.5 and span['bbox'][2] <= PAGE_W-MARGIN+.5 and span['bbox'][1]>=20 and span['bbox'][3]<=PAGE_H-20 for span in spans),record['image_id']
        checks.append({'image_id':record['image_id'],'page':i+3,'required_text_fields':len(fields),
                       'text_fields_present':True,'expected_unique_external_URIs':len(set(expected)),
                       'actual_URI_annotations':len(uris),'URIs_match_manifest':True,
                       'embedded_image_dimensions':[embedded.width,embedded.height],
                       'source_decoded_pixel_sha256':digest(original.samples),
                       'embedded_decoded_pixel_sha256':digest(embedded.samples),
                       'decoded_pixels_identical':True,'original_ICC_profile_sha256':icc_hash,'original_ICC_profile_retained':bool(icc_hash),
                       'text_minimum_pt':min(span['size'] for span in spans)})
    # Independent pypdf URI strings agree with the authoring/rendering engine.
    pypdf_uris=[]
    for page in reader.pages:
        for reference in page.get('/Annots',[]):
            annotation=reference.get_object()
            action=annotation.get('/A',{})
            if action.get('/S')=='/URI':
                pypdf_uris.append(str(action['/URI']))
    assert set(expected_external).issubset(set(pypdf_uris))
    assert len(pypdf_uris)==63
    render_directory.mkdir(parents=True,exist_ok=True)
    renders=[]
    for i,page in enumerate(doc):
        target=render_directory/f'page-{i+1:02d}.png'
        pix=page.get_pixmap(matrix=pdf.Matrix(150/72,150/72),alpha=False)
        pix.save(target)
        renders.append({'page':i+1,'path':str(target),'width':pix.width,'height':pix.height,'bytes':target.stat().st_size,'sha256':digest(target.read_bytes())})
    return {'page_count':len(doc),'A4_portrait_all_pages':True,'toc_entries':len(doc.get_toc()),'all_page_text_checks':page_text_checks,
            'index_targets_exactly_photo_pages':True,'internal_links':all_internal,
            'independent_pypdf_URI_annotations':len(pypdf_uris),'photo_checks':checks,'renders':renders,
            'visual_review':'Pending local inspection of all 22 rendered pages; automated checks are not a visual review.'}


def model_lookups():
    """Map exact model names only; mixed-family/writer labels stay unmapped."""
    names = {}
    hashes = {}
    for family in ('legacy', 'modern', 'ds_gb', 'additional'):
        source = ROOT / 'Resources' / 'Data' / (family + '.json')
        hashes[source.relative_to(ROOT).as_posix()] = digest(source.read_bytes())
        for model in json.loads(source.read_text(encoding='utf-8')):
            names.setdefault(model['name'].casefold(), []).append(model)
    return {key: f'[{items[0]["id"]}] {items[0]["name"]}'
            for key, items in names.items() if len(items) == 1}, hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=ROOT / 'output/pdf/Chimera_EZ_Flash_Photo_Reference.pdf')
    parser.add_argument('--work-dir', type=Path,
                        default=ROOT / '.guide-tools/photo-companion-public',
                        help='Private decode, render and verification receipt directory')
    parser.add_argument('--decoder-python', type=Path, default=Path(sys.executable),
                        help='Python with Pillow/WebP support; defaults to this interpreter')
    parser.add_argument('--date', type=date.fromisoformat,
                        default=datetime.now(timezone.utc).date(),
                        help='ISO build date; set explicitly for reproducible metadata')
    args = parser.parse_args()
    global pdf, PdfReader
    try:
        import pymupdf as pdf
        from pypdf import PdfReader
    except ImportError as error:
        parser.error('Photo companion requires optional PyMuPDF and pypdf packages: ' + str(error))

    output = args.output.resolve()
    assert output.suffix.lower() == '.pdf', 'Output must have a .pdf extension'
    work = args.work_dir.resolve()
    work.mkdir(parents=True, exist_ok=True)
    decoded_dir = work / 'tmp/pdfs/decoded'
    render_dir = work / 'tmp/pdfs/rendered'
    decoder_report_path = work / 'decoder-report.json'
    manifest_bytes = MANIFEST.read_bytes()
    manifest_hash = digest(manifest_bytes)
    ascii_hash = digest(ASCII.read_bytes())
    records = json.loads(manifest_bytes)
    assert len(records) == 20 and len({r['image_id'] for r in records}) == 20, 'Expected 20 reviewed local photo records'
    assert all(r['license_url'] == PHOTO_PERMISSION for r in records), 'Review any changed photo-reuse terms before building'
    assert output not in {(ROOT / r['local_path']).resolve() for r in records}, 'Output must not overwrite an original photo'
    lookups, model_hashes = model_lookups()
    for record in records:
        record['_guide_lookup'] = lookups.get(record['model'].casefold())
    subprocess.run([str(args.decoder_python), str(HERE / 'photo_decode.py'),
                    '--output-dir', str(decoded_dir), '--report', str(decoder_report_path)], check=True)
    decoder_report = json.loads(decoder_report_path.read_text(encoding='utf-8'))
    assert decoder_report['manifest_sha256'] == manifest_hash
    decoded = {entry['image_id']: entry for entry in decoder_report['images']}
    assert set(decoded) == {r['image_id'] for r in records}
    originals, inputs, source_data = {}, {}, {}
    for record in records:
        path = (ROOT / record['local_path']).resolve()
        assert ROOT in path.parents
        raw = path.read_bytes()
        assert len(raw) == record['bytes'] and digest(raw) == record['sha256'], record['image_id']
        decoded_path = Path(decoded[record['image_id']]['decoded_path']).resolve()
        assert decoded_dir.resolve() in decoded_path.parents
        decoded_raw = decoded_path.read_bytes()
        assert digest(decoded_raw) == decoded[record['image_id']]['decoded_png_sha256']
        pix = pdf.Pixmap(decoded_raw)
        assert digest(pix.samples) == decoded[record['image_id']]['decoded_RGB_sha256']
        assert (pix.width, pix.height, pix.n, pix.alpha) == (record['width'], record['height'], 3, 0), record['image_id']
        originals[record['image_id']] = pix
        source_data[record['image_id']] = decoded_raw
        inputs[record['image_id']] = {
            'path': record['local_path'], 'bytes': len(raw), 'sha256': digest(raw),
            'width': pix.width, 'height': pix.height, 'channels': pix.n,
            'alpha': pix.alpha, 'colorspace': pix.colorspace.name,
            'guide_lookup': record['_guide_lookup']}
    doc = pdf.open()
    for unused in range(22):
        doc.new_page(width=PAGE_W, height=PAGE_H)
    cover(doc, 22)
    index(doc, records, 22)
    layouts = []
    for i, record in enumerate(records):
        profile_path = decoded[record['image_id']]['icc_profile_path']
        icc = None
        if profile_path:
            profile = Path(profile_path).resolve()
            assert decoded_dir.resolve() in profile.parents
            icc = profile.read_bytes()
            assert digest(icc) == decoded[record['image_id']]['icc_profile_sha256']
        layouts.append(photo_page(doc, record, i + 3, 22,
                                  source_data[record['image_id']], icc))
    doc.set_toc([[1, 'Cover', 1], [1, 'Clickable photo index', 2]] + [
        [1, f'{r["image_id"]} {r["model"]} - {r["view"]}', i + 3]
        for i, r in enumerate(records)])
    pdf_date = args.date.strftime('D:%Y%m%d000000Z')
    doc.set_metadata({
        'title': 'Chimera EZ-Flash Photo Reference', 'author': 'ChimeraGaming',
        'subject': 'Local photographs with documented reuse terms and per-sample evidence limits',
        'creator': 'ChimeraGaming guide photo-companion builder',
        'producer': 'PyMuPDF ' + str(pdf.__version__),
        'creationDate': pdf_date, 'modDate': pdf_date})
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output, garbage=4, deflate=True, deflate_images=True,
             deflate_fonts=True, no_new_id=True)
    doc.close()
    checks = verify_and_render(output, records, layouts, originals, render_dir)
    assert all(digest((ROOT / r['local_path']).read_bytes()) == r['sha256'] for r in records)
    assert digest(MANIFEST.read_bytes()) == manifest_hash, 'Photo manifest changed during the build'
    assert digest(ASCII.read_bytes()) == ascii_hash, 'ASCII header changed during the build'
    assert all(digest((ROOT / path).read_bytes()) == sha for path, sha in model_hashes.items()), 'Model lookup data changed during the build'
    report = {
        'built_on': args.date.isoformat(), 'output': str(output),
        'bytes': output.stat().st_size, 'sha256': digest(output.read_bytes()),
        'manifest_sha256': manifest_hash,
        'ASCII_header_sha256': ascii_hash, 'model_data_sha256': model_hashes,
        'builder_sha256': digest(Path(__file__).read_bytes()),
        'decoder_sha256': digest((HERE / 'photo_decode.py').read_bytes()),
        'dependencies': {'python': sys.version, 'executable': sys.executable,
                         'pymupdf': str(pdf.__version__), 'module_path': pdf.__file__,
                         'pypdf': __import__('pypdf').__version__, 'decoder': decoder_report},
        'input_images': inputs, 'layouts': layouts, 'verification': checks,
        'limits': 'Only 20 local manifest images with documented reuse terms. No new media download, crop, enhancement or resampling. Decoded embedded pixels and original ICC streams are checked. Original WebP container files remain separate and unchanged. Unknown camera dates, separate text/photo rights and per-sample limits remain. No hardware, native printing, PDF/A or tagged-accessibility certification.'}
    (work / 'build-report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'output': str(output), 'bytes': report['bytes'],
                      'sha256': report['sha256'], 'pages': checks['page_count'],
                      'decoded_pixel_checks': len(checks['photo_checks']),
                      'original_ICC_profiles': sum(bool(x['icc_profile_sha256']) for x in layouts),
                      'rendered_pages': len(checks['renders']),
                      'guide_lookups': sum(bool(r['_guide_lookup']) for r in records),
                      'visual_review': 'Pending inspection of the latest rendered pages'}, indent=2))


if __name__ == '__main__':
    main()
