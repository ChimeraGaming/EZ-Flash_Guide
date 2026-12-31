"""Validate claim-record structure, not the truth of the recorded claims.

Image candidates and package metadata have separate schemas. This check selects
only JSON arrays containing claim_id records and never requests remote URLs.
"""
from __future__ import annotations

from collections import Counter
from datetime import date, datetime, timezone
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'Resources' / 'Research' / 'Claims'
REQUIRED = (
    'claim_id', 'model', 'category', 'statement', 'evidence_class',
    'source_url', 'source_locator', 'source_access', 'checked_on', 'limitations',
)
CLASSES = {
    'Officially Documented', 'Independently Verified', 'Community Reported',
    'Unverified', 'Unknown', 'Not Applicable',
}


def main():
    errors = []
    seen = {}
    files = {}
    classes = Counter()
    access = Counter()
    indexed = []
    for path in sorted(FOLDER.glob('*.json')):
        records = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(records, list) or not any(
            isinstance(record, dict) and 'claim_id' in record for record in records
        ):
            continue
        files[path.name] = len(records)
        for number, record in enumerate(records, 1):
            location = f'{path.name}:{number}'
            if not isinstance(record, dict):
                errors.append(f'{location}: expected a claim object')
                continue
            for field in REQUIRED:
                if not isinstance(record.get(field), str) or not record[field].strip():
                    errors.append(f'{location}: missing/non-text {field}')
            ident = record.get('claim_id')
            if ident in seen:
                errors.append(f'{location}: duplicate {ident}; first at {seen[ident]}')
            seen[ident] = location
            classification = record.get('evidence_class')
            classes[str(classification)] += 1
            if classification not in CLASSES:
                errors.append(f'{location}: nonstandard evidence class {classification!r}')
            try:
                value = urlsplit(record.get('source_url', ''))
                if value.scheme not in ('http', 'https') or not value.netloc:
                    raise ValueError('expected an HTTP(S) source URL')
            except ValueError as exc:
                errors.append(f'{location}: {exc}')
            try:
                reviewed = date.fromisoformat(record.get('checked_on', ''))
                if reviewed > datetime.now(timezone.utc).date():
                    errors.append(f'{location}: future review date')
            except ValueError:
                errors.append(f'{location}: invalid ISO review date')
            status = record.get('source_access')
            access[str(status)] += 1
            if status == 'indexed':
                indexed.append({'claim_id': ident, 'file': path.name})
    if not files:
        errors.append('No claim ledgers found')
    report = {
        'generated_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'scope': 'Claim JSON structure, unique IDs, standard evidence labels, source locators, dates and explicit access status',
        'meaning': 'A pass confirms record structure only. It does not verify a source, claim, hardware test, payload, licensing or completeness.',
        'files': files,
        'claim_count': sum(files.values()),
        'classifications': dict(classes),
        'source_access': dict(access),
        'index_only_records': indexed,
        'errors': errors,
        'passed': not errors,
    }
    destination = FOLDER.parent / 'evidence_validation.json'
    destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'{"passed" if not errors else "failed"}: {sum(files.values())} claims in {len(files)} ledgers; {len(errors)} structural errors; {len(indexed)} index-only records')
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
