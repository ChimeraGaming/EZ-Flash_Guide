"""Decode the local photo manifest to lossless RGB PNGs and retain original ICC bytes.

Requires optional Pillow with WebP support. This helper never downloads media,
changes source files, converts color modes, resizes, crops or enhances a photo.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'Resources/Images/manifest.json'
WORK = ROOT / '.guide-tools/photo-companion-public'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=WORK / 'tmp/pdfs/decoded')
    parser.add_argument('--report', type=Path, default=WORK / 'decoder-report.json')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run without -O: preservation assertions must remain enabled.')
    try:
        from PIL import Image, features
    except ImportError as error:
        parser.error('Photo decoding requires optional Pillow with WebP support: ' + str(error))
    if not features.check('webp'):
        parser.error('This Pillow build has no WebP decoder; choose a suitable --decoder-python in the builder.')
    directory = args.output_dir.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    records = json.loads(MANIFEST.read_text(encoding='utf-8'))
    assert len(records) == len({r['image_id'] for r in records}), 'Duplicate local photo IDs'
    checks = []
    for record in records:
        ident = record['image_id']
        assert re.fullmatch(r'REF-\d{3}', ident), 'Unexpected local photo ID'
        source = (ROOT / record['local_path']).resolve()
        assert ROOT in source.parents, 'Photo path must stay within the repository'
        raw = source.read_bytes()
        assert len(raw) == record['bytes'] and digest(raw) == record['sha256'], ident
        target = directory / (ident + '.png')
        assert target != source, 'Decoder output must not replace an original'
        with Image.open(source) as image:
            assert image.format == 'WEBP' and image.mode == 'RGB', (ident, image.format, image.mode)
            assert image.n_frames == 1, 'Animated sources require a separate review'
            metadata_keys = list(image.info)
            icc = image.info.get('icc_profile')
            image.load()
            assert image.size == (record['width'], record['height']), ident
            pixels = image.tobytes()
            image.save(target, format='PNG')
        icc_path = directory / (ident + '.icc') if icc else None
        if icc_path:
            icc_path.write_bytes(icc)
        with Image.open(target) as reopened:
            assert reopened.mode == 'RGB' and reopened.tobytes() == pixels, ident
            assert reopened.info.get('icc_profile') == icc, (ident, 'PNG ICC mismatch')
        assert digest(source.read_bytes()) == record['sha256'], (ident, 'Original changed')
        checks.append({
            'image_id': ident, 'source_sha256': record['sha256'],
            'source_format': 'WEBP', 'filename_extension': source.suffix,
            'source_metadata_keys': metadata_keys,
            'icc_profile_path': str(icc_path) if icc_path else None,
            'icc_profile_sha256': digest(icc) if icc else None,
            'decoded_path': str(target), 'decoded_png_sha256': digest(target.read_bytes()),
            'decoded_RGB_sha256': digest(pixels),
            'width': record['width'], 'height': record['height'],
            'source_decoded_pixels_equal_lossless_PNG': True})
    report = {
        'manifest_sha256': digest(MANIFEST.read_bytes()),
        'python': sys.version, 'executable': sys.executable,
        'Pillow': Image.__version__, 'Pillow_module': Image.__file__,
        'webp_enabled': True, 'images': checks,
        'operation': 'Decode only. No color-mode conversion, crop, resize, resampling or enhancement.'}
    target_report = args.report.resolve()
    target_report.parent.mkdir(parents=True, exist_ok=True)
    target_report.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'WebP_images': len(checks), 'Pillow': Image.__version__,
                      'python': sys.version.split()[0]}))


if __name__ == '__main__':
    main()
