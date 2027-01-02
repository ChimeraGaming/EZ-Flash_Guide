"""Build a readable index of recorded package evidence without fetching files."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'Docs/Firmware_Packages.md'
FAMILIES = (
    ('0531', 'Legacy GBA clients, loaders and source', 'legacy_packages'),
    ('0532', 'Modern GBA packages', 'modern_packages'),
    ('0533', 'Game Boy and DS packages', 'ds_gb_packages'),
)


def clean(value):
    return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '\\|').replace('\n', ' ')


def heading(number, title, level=2):
    return f'<a id="{number}"></a>\n{"#" * level} [{number}] {title}\n\n'


def url(value):
    parsed = urlsplit(value)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        raise ValueError(f'Invalid package source URL: {value}')
    return value


def selected_members(record):
    members = record.get('selected_members') or record.get('members') or []
    names = []
    for item in members:
        name = item if isinstance(item, str) else item.get('name') or item.get('member')
        if name and name not in names:
            names.append(name)
    return names


def member_highlights(names):
    def priority(name):
        leaf = name.rsplit('/', 1)[-1].lower()
        if leaf.endswith(('.bin', '.dat', '.nds', '.gba', '.gb')):
            return 0
        if re.search(r'read.?me|changelog|^logs?\.', leaf):
            return 1
        if leaf.endswith('.exe'):
            return 2
        if leaf.endswith(('.mht', '.pdf', '.txt', '.htm', '.html')):
            return 3
        return 4
    files = [name for name in names if '.' in name.rsplit('/', 1)[-1]]
    return sorted(files or names, key=priority)[:8]


def observation_id(record, dataset):
    """Stable navigation identity for an acquisition, separate from its checksum."""
    identity = {
        'dataset': dataset,
        'filename': record.get('filename') or record.get('file'),
        'original_url': record.get('original_url') or record.get('source_url'),
        'archive_url': record.get('archive_url') or '',
        'capture': str(record.get('capture') or ''),
        'sha256': str(record.get('sha256') or '').lower(),
        'observation_id': record.get('observation_id') or '',
    }
    serialized = json.dumps(identity, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return hashlib.sha256(serialized.encode('utf-8')).hexdigest()[:12]


def package_entry(record, dataset):
    filename = record.get('filename') or record.get('file')
    if not filename:
        raise ValueError('Package record has no filename')
    original = record.get('original_url') or record.get('source_url')
    if not original:
        raise ValueError(f'Missing package source: {filename}')
    original = url(original)
    archive = record.get('archive_url')
    digest = record.get('sha256')
    if digest and not re.fullmatch(r'[0-9a-fA-F]{64}', digest):
        raise ValueError(f'Invalid SHA-256 record: {filename}')
    size = record.get('size', record.get('bytes'))
    raw_binary = record.get('artifact_type', '').endswith('_binary')
    text = f'### `{clean(filename)}` (observation {observation_id(record, dataset)})\n\n'
    target = record.get('target_scope') or record.get('model')
    if target:
        text += '**Recorded target:** ' + clean(target) + '\n\n'
    else:
        text += '**Target:** use the matching model history and original package documentation; this record alone does not establish every supported board.\n\n'
    labels = []
    for field in ('kernel', 'firmware'):
        if record.get(field):
            labels.append(field + ' ' + clean(record[field]))
    if labels:
        text += '**Recorded version labels:** ' + '; '.join(labels) + '.\n\n'
    history = record.get('publisher_history_pairing')
    if history:
        text += '**Manufacturer history pairing:** kernel ' + clean(history['kernel']) + ' / firmware ' + clean(history['firmware'])
        text += ' in the [manufacturer changelog](' + url(history['source_url']) + '). '
        text += clean(history['scope']) + '\n\n'
    text += f'[Original address]({original})'
    if archive:
        text += f' | [Recorded archive copy]({url(archive)})'
    if record.get('source_page'):
        text += f' | [Source page]({url(record["source_page"])})'
    text += '\n\n'
    if size is not None:
        size_label = 'Recorded file size' if raw_binary else 'Recorded archive size'
        text += '**' + size_label + ':** ' + clean(f'{size:,}' if isinstance(size, int) else size) + ' bytes.\n\n'
    hash_label = 'File SHA-256' if raw_binary else 'Archive SHA-256'
    text += '**' + hash_label + ':** ' + (f'`{digest.lower()}`' if digest else 'not recorded in this ledger') + '\n\n'
    if record.get('capture'):
        text += '**Archive capture:** `' + clean(record['capture']) + '` (archive timestamp, not a release date).\n\n'
    text += '**Record checked:** ' + clean(record.get('checked_on', 'not recorded')) + '.\n\n'
    if record.get('observed_format'):
        format_label = 'Observed file format' if raw_binary else 'Observed container'
        text += '**' + format_label + ':** ' + clean(record['observed_format']) + '.\n\n'
    members = selected_members(record)
    if members:
        highlights = member_highlights(members)
        text += '**File highlights:** ' + '; '.join(f'`{clean(name)}`' for name in highlights) + '.\n\n'
        if len(members) > len(highlights):
            text += f'The detailed ledger retains all {len(members)} recorded member names and any per-member fingerprints.\n\n'
    inspection = record.get('inspection_scope') or record.get('inspection')
    if inspection:
        text += '**Inspection:** ' + clean(inspection) + '\n\n'
    notes = []
    for key in ('mutable_url_note', 'date_limit', 'timestamp_limit', 'limitations'):
        note = record.get(key)
        if note and str(note) not in notes:
            notes.append(str(note))
    for note in notes:
        text += '**Limit:** ' + clean(note) + '\n\n'
    return text


def render():
    datasets = []
    for number, title, name in FAMILIES:
        path = ROOT / 'Resources/Research/Claims' / (name + '.json')
        records = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(records, list):
            raise ValueError(f'Expected package-record list: {path.name}')
        datasets.append((number, title, name, records))
    total = sum(len(records) for _, _, _, records in datasets)
    text = heading('0530', 'Recorded firmware, kernel and client packages', 1)
    text += '[Return to Index](../README.md#0000) | [Previous Section: firmware directory](Firmware.md) | [Next Section: storage](Directory_Structure.md) | [Related Guides: models](../Models/README.md)\n\n'
    text += f'This index makes {total} recorded package observations readable beside their original links. It covers retrieved archives and selected contents, not every release ever published. Repeated filenames can represent different captures or changed bytes. Some records are supporting manuals or source bundles; the total is not a count of installable kernels. Individual entries retain their inspection dates.\n\n'
    text += 'Observation IDs provide stable navigation locators; file comparisons use the separate full Archive SHA-256 recorded below.\n\n'
    text += '[0531 Legacy GBA](#0531) | [0532 Modern GBA](#0532) | [0533 GB and DS](#0533) | [0534 Compare a download](#0534) | [0535 Limits and missing versions](#0535)\n\n'
    text += '**Start with the [model-specific firmware directory](Firmware.md#0502).** Select the cartridge and hardware revision before choosing a file here. A matching filename or hash does not establish that a package is safe for another model. Community kernels have their own [project profiles](../Resources/Community/README.md). No firmware binary is rehosted in this repository.\n\n'
    seen_observations = set()
    for number, title, name, records in datasets:
        text += heading(number, title)
        text += f'[Detailed package records](../Resources/Research/Claims/{name}.json). Use Ctrl+F for an exact filename. Original addresses and archive captures have different availability; a live request failure does not invalidate an independently inspected historical copy.\n\n'
        for record in records:
            identity = observation_id(record, name)
            if identity in seen_observations:
                raise ValueError('Duplicate package navigation identity; provide a distinct stable observation_id')
            seen_observations.add(identity)
            text += package_entry(record, name)
    text += heading('0534', 'Compare a download with a recorded package')
    text += '1. Keep the downloaded archive intact and confirm the exact filename, target model and source address. Do not execute an updater to identify it.\n'
    text += '2. Compare the archive size and SHA-256 with the same recorded observation. A member hash describes the extracted member, not the surrounding ZIP/RAR archive.\n'
    text += '3. If bytes differ, preserve both copies and check the original release notes, capture and version. A changed download is not automatically malicious or compatible.\n'
    text += '4. Read the matching model’s prerequisites, save-backup, installation and recovery sections before any device update. A successful static extraction does not demonstrate a successful cartridge update.\n\n'
    text += 'On Windows, use the built-in PowerShell command below on your own archive. Replace the example path with its actual location.\n\n'
    text += "```powershell\nGet-FileHash -Algorithm SHA256 -LiteralPath 'C:\\Downloads\\package.zip'\n```\n\n"
    text += heading('0535', 'Limits and missing versions')
    text += 'These hashes identify the bytes inspected by the guide; they are not manufacturer signatures or proof of untouched first-release bytes. Member timestamps, PE version resources, client title strings and bundled loader identifiers can disagree. Keep each observation attached to its exact file and capture. Mutable original download URLs are especially important in the III 2.09 history.\n\n'
    text += 'Some retrieved packages contain source or PC tools rather than an SD kernel. Others include drivers and multiple loader generations. The selected-content list is not a recommendation to copy every listed file to a card. Full metadata and specific extraction limits remain in the detailed records.\n\n'
    text += 'Missing historical payloads, board-specific downgrade qualification and untested update/recovery combinations remain documented in the [research status](../RESEARCH_STATUS.md) and [family research logs](../Resources/Research/Completion_Report.md). Read the [save guide](Save.md) before replacing an installation.\n'
    return text.rstrip() + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    expected = render()
    if check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding='utf-8') != expected:
            raise SystemExit('Stale firmware package index; run scripts/build_reference.py')
    else:
        OUTPUT.write_text(expected, encoding='utf-8')
    print('Firmware package index ' + ('current' if check else 'built'))


if __name__ == '__main__':
    main()
