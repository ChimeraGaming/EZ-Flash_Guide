"""Validate hardware relationships and local assets, without network or image writes.

Running this command writes a dated JSON report; importing it writes nothing.
Pillow is optional. Standard-library PNG/JPEG/GIF/WebP header checks remain
available without it. A pass is not source authentication, permission proof,
electrical testing, compatibility certification or an exhaustive inventory.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
from datetime import date, datetime, timezone
import hashlib
import html
import json
import math
from pathlib import Path
import re
import runpy
from urllib.parse import quote, unquote, urlsplit

verify_reviewed_ledger = runpy.run_path(
    str(Path(__file__).resolve().with_name('reviewed_text.py'))
)['verify_reviewed_ledger']

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ('legacy', 'modern', 'ds_gb', 'additional')
IMAGE_LEDGERS = ('legacy_images', 'modern_images', 'ds_gb_images', 'redux_image_candidates', 'community_images')
TRAITS = ('slot', 'form', 'shell', 'colors', 'storage', 'markings', 'switch')
PLATFORMS = {'gb', 'gbc', 'gba', 'nds', 'ndsi', 'n3ds'}
RELATIONS = {'native', 'backward', 'slot2', 'conditional'}
KINDS = {'hardware_revision', 'pcb_revision', 'capacity_variant', 'cosmetic_variant', 'marketed_variant', 'component_variant'}
DATE_KINDS = {'announcement', 'publication', 'availability_bound', 'year', 'unknown'}
MAKER_HOSTS = {'ezflash.cn', 'www.ezflash.cn', 'cn.ezflash.cn', 'ezflash.com.cn', 'www.ezflash.com.cn'}
HEX = re.compile(r'[0-9a-f]{64}\Z')
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def normative_contract():
    """Load pure normalization/schema by file path, without importing a build."""
    directory = Path(__file__).resolve().parent
    normalize = runpy.run_path(str(directory / 'catalog_traits.py'))['normalize_traits']
    tree = ast.parse((directory / 'hardware_catalog.py').read_text(encoding='utf-8-sig'))
    constants = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {'FIELDS', 'KINDS'}:
                    constants[target.id] = ast.literal_eval(node.value)
    return normalize, constants['FIELDS'], constants['KINDS']


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def strings(value):
    if isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, str):
        yield value


def structured_urls(value):
    """Source records can use local references as well as public URLs."""
    if isinstance(value, dict):
        if isinstance(value.get('url'), str):
            yield value['url']
        for child in value.values():
            yield from structured_urls(child)
    elif isinstance(value, list):
        for child in value:
            yield from structured_urls(child)


def document_url(path):
    path = Path(path)
    if path.suffix.lower() == '.md':
        path = path.parent if path.name.lower() in {'readme.md', 'index.md'} else path.with_suffix('')
        return quote(path.as_posix(), safe='/').rstrip('/') + '/'
    return quote(path.as_posix(), safe='/')


def image_header(raw):
    """Return actual format/dimensions/animation flag; extensions are not trusted."""
    if raw.startswith(b'\x89PNG\r\n\x1a\n') and len(raw) >= 24:
        if raw[12:16] != b'IHDR' or int.from_bytes(raw[8:12], 'big') != 13:
            raise ValueError('PNG must begin with a 13-byte IHDR chunk')
        pos, animated = 8, False
        while pos + 12 <= len(raw):
            size = int.from_bytes(raw[pos:pos+4], 'big')
            if pos + size + 12 > len(raw):
                raise ValueError('truncated PNG chunk')
            tag = raw[pos+4:pos+8]
            animated = animated or tag == b'acTL'
            pos += size + 12
            if tag == b'IEND':
                break
        return 'PNG', int.from_bytes(raw[16:20], 'big'), int.from_bytes(raw[20:24], 'big'), animated
    if raw[:6] in (b'GIF87a', b'GIF89a') and len(raw) >= 10:
        return 'GIF', int.from_bytes(raw[6:8], 'little'), int.from_bytes(raw[8:10], 'little'), None
    if raw.startswith(b'RIFF') and raw[8:12] == b'WEBP':
        pos = 12
        while pos + 8 <= len(raw):
            tag = raw[pos:pos+4]
            size = int.from_bytes(raw[pos+4:pos+8], 'little')
            data = raw[pos+8:pos+8+size]
            if len(data) != size:
                raise ValueError('truncated WebP chunk')
            if tag == b'VP8X' and size >= 10:
                return 'WebP', 1+int.from_bytes(data[4:7], 'little'), 1+int.from_bytes(data[7:10], 'little'), bool(data[0] & 2)
            if tag == b'VP8L' and size >= 5 and data[0] == 0x2f:
                bits = int.from_bytes(data[1:5], 'little')
                return 'WebP', (bits & 0x3fff)+1, ((bits >> 14) & 0x3fff)+1, False
            if tag == b'VP8 ' and size >= 10 and data[3:6] == b'\x9d\x01\x2a':
                return 'WebP', int.from_bytes(data[6:8], 'little') & 0x3fff, int.from_bytes(data[8:10], 'little') & 0x3fff, False
            pos += 8 + size + (size & 1)
        raise ValueError('WebP dimensions not found')
    if raw.startswith(b'\xff\xd8'):
        pos = 2
        while pos < len(raw):
            if raw[pos] != 0xff:
                pos += 1
                continue
            while pos < len(raw) and raw[pos] == 0xff:
                pos += 1
            if pos >= len(raw):
                break
            marker = raw[pos]
            pos += 1
            if marker in {0xd8, 0xd9, 0x01, *range(0xd0, 0xd8)}:
                continue
            if pos + 2 > len(raw):
                break
            size = int.from_bytes(raw[pos:pos+2], 'big')
            if size < 2 or pos + size > len(raw):
                raise ValueError('invalid JPEG segment')
            if marker in {0xc0, 0xc1, 0xc2, 0xc3, 0xc5, 0xc6, 0xc7, 0xc9, 0xca, 0xcb, 0xcd, 0xce, 0xcf} and size >= 7:
                return 'JPEG', int.from_bytes(raw[pos+5:pos+7], 'big'), int.from_bytes(raw[pos+3:pos+5], 'big'), False
            if marker == 0xda:
                break
            pos += size
        raise ValueError('JPEG dimensions not found')
    raise ValueError('unsupported/malformed image header')


class Audit:
    def __init__(self, root, *, source_only=False, pillow=True, max_thumbnail_bytes=524288):
        self.root = Path(root).resolve()
        self.source_only = source_only
        self.max_thumbnail_bytes = max_thumbnail_bytes
        self.errors, self.warnings = [], []
        self.fingerprints, self.file_cache, self.directory_cache, self.asset_cache = {}, {}, {}, {}
        self.source_checks, self.asset_checks = Counter(), Counter()
        self.generated_checked = False
        self.pillow = None
        if pillow:
            try:
                from PIL import Image
                self.pillow = Image
            except ImportError:
                pass

    def issue(self, code, where, message, *, warning=False):
        (self.warnings if warning else self.errors).append({'code': code, 'location': where, 'message': message})

    def text(self, value, where):
        if not isinstance(value, str) or not value.strip():
            self.issue('required_text', where, 'Expected non-empty text; Unknown may be explicit.')
            return False
        return True

    def read(self, path):
        path = Path(path)
        if path not in self.file_cache:
            raw = path.read_bytes()
            self.file_cache[path] = raw
            self.fingerprints[path.relative_to(self.root).as_posix()] = {'bytes': len(raw), 'sha256': sha256(raw)}
        return self.file_cache[path]

    def json(self, relative, expected=None):
        try:
            value = json.loads(self.read(self.root / relative).decode('utf-8-sig'))
        except (OSError, UnicodeError, ValueError) as error:
            self.issue('json_read', relative, str(error))
            return None
        if expected is not None and not isinstance(value, expected):
            self.issue('json_type', relative, 'Unexpected top-level JSON type.')
            return None
        return value

    def path(self, reference, where, *, asset=False):
        if not isinstance(reference, str) or not reference:
            self.issue('path', where, 'Missing repository-relative path.')
            return None
        try:
            parts = urlsplit(reference)
        except ValueError as error:
            self.issue('path', where, str(error))
            return None
        if parts.scheme or parts.netloc:
            self.issue('path', where, 'Expected a repository-relative path, not an absolute URI.')
            return None
        decoded = unquote(parts.path).replace('\\', '/')
        if not decoded or decoded.startswith('/') or '..' in Path(decoded).parts:
            self.issue('path', where, 'Empty, absolute or parent-traversing path.')
            return None
        path = (self.root / decoded).resolve()
        if not path.is_relative_to(self.root) or (asset and not path.is_relative_to(self.root / 'Assets')):
            self.issue('path_scope', where, 'Resolved path is outside repository/Assets.')
            return None
        if not path.is_file():
            self.issue('missing_file', where, decoded)
            return None
        current = self.root
        for part in Path(decoded).parts:
            if current not in self.directory_cache:
                self.directory_cache[current] = {p.name for p in current.iterdir()}
            if part not in self.directory_cache[current]:
                self.issue('path_case', where, 'Stored path spelling/case differs: ' + decoded)
                break
            current /= part
        if parts.fragment:
            self.fragment(path, unquote(parts.fragment), where)
        return path

    def fragment(self, path, fragment, where):
        if path.suffix.lower() == '.md':
            body = self.read(path).decode('utf-8-sig')
            body = re.sub(r'(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', body)
            explicit = set(re.findall(r'\bid\s*=\s*[\"\']([^\"\']+)[\"\']', body))
            if fragment in explicit:
                self.source_checks['explicit_local_fragments'] += 1
                return
            slugs = set()
            for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*\s*$', body, re.M):
                plain = html.unescape(re.sub(r'<[^>]+>|[`*_]', '', heading)).lower()
                plain = re.sub(r'[^\w\s-]', '', plain)
                slugs.add(re.sub(r'\s+', '-', plain.strip()))
            if fragment not in slugs:
                self.issue('local_fragment', where, 'No matching explicit anchor/simple native heading: ' + fragment)
            else:
                self.source_checks['simple_native_fragments'] += 1
        elif path.suffix.lower() == '.json':
            value = self.json(path.relative_to(self.root).as_posix())
            if fragment not in set(strings(value)):
                self.issue('local_fragment', where, 'JSON locator not found: ' + fragment)
        else:
            self.source_checks['unchecked_non_markdown_fragments'] += 1

    def source(self, value, where, *, structured=False):
        if isinstance(value, dict):
            reference, locator = value.get('url'), value.get('locator')
            self.text(locator, where + '.locator')
        elif isinstance(value, str) and not structured:
            reference, locator = value, None
        else:
            self.issue('source', where, 'Expected reference and, for structured fields, a precise locator.')
            return
        if not self.text(reference, where + '.url'):
            return
        try:
            parsed = urlsplit(reference)
        except ValueError as error:
            self.issue('source_url', where, str(error))
            return
        if parsed.scheme:
            if parsed.scheme not in {'http', 'https'} or not parsed.netloc:
                self.issue('source_url', where, 'Use HTTP(S) or repository-relative source references.')
            else:
                self.source_checks['external_references_syntax_only'] += 1
            return
        path = self.path(reference, where)
        if path:
            self.source_checks['local_references'] += 1
            if locator and path.suffix.lower() == '.json':
                ids = re.findall(r'\b(?:REDUX|LEG|DSGB|REF|CATIMG|COMM)[A-Z0-9_-]*-[A-Z0-9_-]+\b', locator)
                values = set(strings(self.json(path.relative_to(self.root).as_posix())))
                for ident in ids:
                    if ident not in values:
                        self.issue('source_locator', where, 'Named JSON identifier absent: ' + ident)
                    else:
                        self.source_checks['local_json_named_locators'] += 1

    def sources(self, values, where, *, allow_empty=False, structured=False):
        if not isinstance(values, list) or (not values and not allow_empty):
            self.issue('sources', where, 'Expected a source list' + ('.' if allow_empty else ' with evidence.'))
            return
        for index, value in enumerate(values):
            self.source(value, f'{where}[{index}]', structured=structured)

    def checked_date(self, value, where):
        try:
            if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
                raise ValueError('use YYYY-MM-DD')
            parsed = date.fromisoformat(value)
            if parsed > datetime.now(timezone.utc).date():
                raise ValueError('future date')
        except (TypeError, ValueError) as error:
            self.issue('date', where, 'Expected nonfuture ISO date: ' + str(error))

    def date_record(self, value, where, *, allow_unknown=False):
        if value is None and allow_unknown:
            return
        if not isinstance(value, dict):
            self.issue('date_record', where, 'Expected display/kind/note and a nullable ISO sorting key.')
            return
        for key in ('display', 'kind', 'note'):
            self.text(value.get(key), where + '.' + key)
        if value.get('kind') not in DATE_KINDS:
            self.issue('date_kind', where, 'Unrecognized date-evidence kind.')
        if 'sort' not in value:
            self.issue('date_sort', where, 'Missing nullable sort field.')
        elif value['sort'] is not None:
            self.checked_date(value['sort'], where + '.sort')
        if value.get('kind') == 'unknown' and value.get('sort') is not None:
            self.issue('date_precision', where, 'Unknown date must not gain an exact sorting day.')
        if 'sources' in value:
            self.sources(value['sources'], where + '.sources', allow_empty=value.get('sort') is None)

    def unique(self, rows, field, where, *, slug=False, numeric=False):
        seen = set()
        for index, row in enumerate(rows):
            if not isinstance(row, dict):
                self.issue('record_type', f'{where}[{index}]', 'Expected an object.')
                continue
            value = row.get(field)
            valid = isinstance(value, int) and not isinstance(value, bool) and value > 0 if numeric else isinstance(value, str) and bool(value)
            if not valid:
                self.issue('identifier', f'{where}[{index}]', 'Missing/invalid ' + field)
                continue
            if slug and not SLUG.fullmatch(value):
                self.issue('identifier', where, 'Unsafe slug/identifier: ' + value)
            if value in seen:
                self.issue('duplicate_id', where, f'Duplicate {field}: {value}')
            seen.add(value)
        return seen

    def traits_hosts(self, row, where):
        native, hosts, traits = row.get('native_platforms'), row.get('hosts'), row.get('traits')
        if not isinstance(native, list) or any(p not in PLATFORMS for p in native):
            self.issue('native_platform', where, 'Expected supported platform tokens, separate from hosts.')
            native = []
        if not isinstance(hosts, list):
            self.issue('hosts', where, 'Expected host relationship list.')
            hosts = []
        for index, host in enumerate(hosts):
            loc = f'{where}.hosts[{index}]'
            if not isinstance(host, dict):
                self.issue('host', loc, 'Expected host object.')
                continue
            if host.get('platform') not in PLATFORMS or host.get('relation') not in RELATIONS:
                self.issue('host', loc, 'Unknown platform/relation enum.')
            self.text(host.get('note'), loc + '.note')
            if host.get('relation') == 'native' and host.get('platform') not in native:
                self.issue('host_native_scope', loc, 'Native host relationship contradicts declared native software.')
            if host.get('platform') in {'ndsi', 'n3ds'} and native == ['nds'] and host.get('relation') == 'native':
                self.issue('host_native_scope', loc, 'DS compatibility on later hosts must not become native DSi/3DS software.')
        if not isinstance(traits, dict):
            self.issue('traits', where, 'Missing trait object.')
            return
        for key in TRAITS:
            if not isinstance(traits.get(key), list) or any(not isinstance(v, str) or not v.strip() for v in traits.get(key, [])):
                self.issue('traits', where + '.' + key, 'Expected text list; empty means undocumented, not absence.')

    def records(self, value, where):
        if not isinstance(value, list):
            self.issue('record_list', where, 'Expected a list of objects.')
            return []
        result = []
        for index, row in enumerate(value):
            if isinstance(row, dict):
                result.append(row)
            else:
                self.issue('record_type', f'{where}[{index}]', 'Expected an object.')
        return result

    def reviewed_image_associations(self):
        relative = 'Resources/Data/Catalog/image_associations.json'
        review = self.json(relative, dict)
        if review is None:
            return
        ledger = self.path(review.get('ledger'), relative + '.ledger')
        if ledger is None:
            return
        try:
            verify_reviewed_ledger(self.read(ledger), review)
        except (OSError, TypeError, ValueError, UnicodeError) as error:
            self.issue('association_ledger_hash', relative, str(error))
        else:
            self.source_checks['reviewed_text_ledger_bindings'] += 1

    def inputs(self):
        self.reviewed_image_associations()
        try:
            comparison_fields = {key for key, _ in normative_contract()[1]}
        except (OSError, ValueError, TypeError, KeyError, SyntaxError) as error:
            self.issue('source_schema', 'normative comparison fields', str(error))
            comparison_fields = set()
        self.base, self.enrichment = [], {'models': [], 'variants': [], 'accessories': [], 'timeline_events': []}
        self.family_counts = {}
        self.base_firmware, self.packages, self.original_images = [], [], []
        self.package_datasets = []
        for family in FAMILIES:
            base = self.records(self.json(f'Resources/Data/{family}.json', list), family)
            self.base += [dict(row, family=family) for row in base]
            fw = self.records(self.json(f'Resources/Data/{family}_firmware.json', list), family + '_firmware')
            self.base_firmware += [dict(row, family=family) for row in fw]
            group = self.json(f'Resources/Data/Catalog/{family}.json', dict) or {}
            self.family_counts[family] = {}
            for key in self.enrichment:
                rows = self.records(group.get(key), f'Catalog/{family}.{key}')
                self.enrichment[key] += rows
                self.family_counts[family][key] = len(rows)
        for name in IMAGE_LEDGERS:
            self.original_images += self.records(self.json(f'Resources/Research/Claims/{name}.json', list), name)
        for family in ('legacy', 'modern', 'ds_gb'):
            rows = self.records(self.json(f'Resources/Research/Claims/{family}_packages.json', list), family + '_packages')
            self.packages += rows
            self.package_datasets += [family + '_packages'] * len(rows)
        self.local = self.records(self.json('Resources/Images/manifest.json', list), 'photo manifest')
        for path in sorted((self.root / 'Resources/Images').glob('catalog_*additions.json')):
            self.local += self.records(self.json(path.relative_to(self.root).as_posix(), list), path.name)
        self.local_ids = self.unique(self.local, 'image_id', 'local photos')
        self.source_image_ids = self.unique(self.original_images, 'image_id', 'source images')
        if self.local_ids & self.source_image_ids:
            self.issue('image_id_collision', 'images', 'Source/local identifiers must be distinct acquisition records.')
        all_images = self.local_ids | self.source_image_ids
        ids = self.unique(self.base, 'id', 'base models', numeric=True)
        enriched_ids = self.unique(self.enrichment['models'], 'model_id', 'catalog models', numeric=True)
        self.unique(self.enrichment['models'], 'slug', 'model slugs', slug=True)
        if ids != enriched_ids:
            self.issue('model_coverage', 'catalog models', f'Parent IDs differ; missing {sorted(ids-enriched_ids)}, extra {sorted(enriched_ids-ids)}.')
        self.parents = {r['id']: r for r in self.base if isinstance(r.get('id'), int)}
        for row in self.base:
            for key in ('name', 'path'):
                self.text(row.get(key), f'base[{row.get("id")}].{key}')
            if row.get('path'):
                self.path(row['path'] + '#' + str(row.get('id')), f'base[{row.get("id")}].path')
        for row in self.enrichment['models']:
            where = f'model[{row.get("model_id")}]'
            self.date_record(row.get('date'), where + '.date')
            self.traits_hosts(row, where)
            self.sources(row.get('source_refs'), where + '.source_refs', structured=True)
            self.text(row.get('identification_notes'), where + '.identification_notes')
            if not isinstance(row.get('aliases'), list) or any(not isinstance(x, str) for x in row.get('aliases', [])):
                self.issue('aliases', where, 'Expected textual aliases.')
            if not isinstance(row.get('historical'), bool):
                self.issue('historical', where, 'Historical status must be explicit boolean, not a discontinued inference.')
            availability = row.get('availability')
            if not isinstance(availability, dict):
                self.issue('availability', where, 'Missing status/note/source object.')
            else:
                status = availability.get('status')
                if status not in {'listed', 'discontinued', 'unknown'}:
                    self.issue('availability', where, 'Invalid production/listing status.')
                self.text(availability.get('note'), where + '.availability.note')
                self.sources(availability.get('sources'), where + '.availability.sources', allow_empty=status == 'unknown')
                if status == 'discontinued':
                    urls = [x.get('url', '') if isinstance(x, dict) else x for x in availability.get('sources', [])]
                    if not any(any(host in url for host in MAKER_HOSTS) for url in urls if isinstance(url, str)):
                        self.issue('discontinuation_basis', where, 'Official-discontinued filter needs a manufacturer source, not historical age alone.')
            self.image_refs(row.get('card_image_ids'), all_images, where)
            self.card_view(row, where)
        typed = self.enrichment['variants'] + self.enrichment['accessories']
        self.unique(typed, 'id', 'typed/accessory records', slug=True)
        self.unique(typed, 'number', 'typed/accessory records', numeric=True)
        self.unique([{'number': row.get('id')} for row in self.base] + typed, 'number', 'parent/typed/accessory anchor numbers', numeric=True)
        self.unique(self.enrichment['timeline_events'], 'id', 'timeline events', slug=True)
        for row in self.enrichment['variants']:
            where = 'variant[' + str(row.get('id')) + ']'
            parent = self.parents.get(row.get('model_id'))
            if not parent:
                self.issue('parent_relationship', where, 'Unknown parent model ID.')
            if row.get('kind') not in KINDS:
                self.issue('variant_kind', where, 'Unknown kind; typed entries must not all become electrical revisions.')
            for key in ('name', 'period', 'firmware_scope', 'save_scope', 'limitations'):
                self.text(row.get(key), where + '.' + key)
            if not isinstance(row.get('identification'), dict) or not row['identification']:
                self.issue('identification', where, 'Expected explicit attributes, with Unknown where unresolved.')
            if not isinstance(row.get('differences'), list) or not row['differences'] or any(not isinstance(x, str) or not x for x in row['differences']):
                self.issue('differences', where, 'Expected useful, qualified differences.')
            overrides = row.get('technical_overrides')
            if not isinstance(overrides, dict):
                self.issue('technical_overrides', where, 'Expected qualified override object; empty is valid.')
            else:
                for key, value in overrides.items():
                    if parent and key not in parent and key not in comparison_fields:
                        self.issue('override_field', where, 'No such parent or registered comparison field: ' + key)
                    self.text(value, where + '.technical_overrides.' + key)
            self.sources(row.get('sources'), where + '.sources', structured=True)
            self.image_refs(row.get('image_ids'), all_images, where)
            self.card_view(row, where)
        for row in self.enrichment['accessories']:
            where = 'accessory[' + str(row.get('id')) + ']'
            overrides = row.get('technical_overrides', {})
            if not isinstance(overrides, dict):
                self.issue('technical_overrides', where, 'Expected qualified override object; empty is valid.')
            else:
                for key, value in overrides.items():
                    if key not in comparison_fields:
                        self.issue('override_field', where, 'No such registered comparison field: ' + key)
                    self.text(value, where + '.technical_overrides.' + key)
            for key in ('name', 'period', 'description', 'limitations'):
                self.text(row.get(key), where + '.' + key)
            self.date_record(row.get('date'), where + '.date', allow_unknown=True)
            related = row.get('related_models')
            if not isinstance(related, list) or not related or any(mid not in ids for mid in related):
                self.issue('accessory_relationship', where, 'Expected known related parent IDs.')
            if not isinstance(row.get('identification'), dict) or not row['identification']:
                self.issue('identification', where, 'Expected accessory identity/scope.')
            self.sources(row.get('sources'), where + '.sources', structured=True)
            self.image_refs(row.get('image_ids'), all_images, where)
            self.card_view(row, where)
        for row in self.enrichment['timeline_events']:
            where = 'timeline[' + str(row.get('id')) + ']'
            self.date_record(row.get('date'), where + '.date')
            for key in ('title', 'description'):
                self.text(row.get(key), where + '.' + key)
            if not isinstance(row.get('model_ids'), list) or any(mid not in ids for mid in row.get('model_ids', [])):
                self.issue('timeline_relationship', where, 'Invalid model IDs.')
            self.sources(row.get('sources'), where + '.sources', structured=True)
        self.counts = {'family_inputs': self.family_counts, 'parent_products': len(self.base),
                       'parent_accessories': sum(r.get('catalog_type') == 'accessory' for r in self.enrichment['models']),
                       'typed_entries': len(self.enrichment['variants']), 'typed_classes': dict(Counter(r.get('kind') for r in self.enrichment['variants'])),
                       'additional_accessories': len(self.enrichment['accessories']), 'source_image_records': len(self.original_images),
                       'local_original_records': len(self.local), 'package_acquisition_observations': len(self.packages)}

    def image_refs(self, values, known, where):
        if not isinstance(values, list) or any(not isinstance(x, str) or x not in known for x in values):
            self.issue('image_relationship', where, 'Image IDs must reference existing source/local registry entries; an empty list is an explicit gap.')

    def asset(self, row, where, *, thumbnail=False):
        path = self.path(row.get('path') if thumbnail else row.get('local_path'), where, asset=True)
        if not path:
            return None
        if path not in self.asset_cache:
            try:
                raw = self.read(path)
                fmt, width, height, animated = image_header(raw)
                info = {'bytes': len(raw), 'sha256': sha256(raw), 'format': fmt,
                        'width': width, 'height': height, 'animated': animated, 'icc': None}
                if self.pillow:
                    with self.pillow.open(path) as image:
                        image.load()
                        if image.size != (width, height):
                            self.issue('decoder_dimensions', where, 'Pillow and header dimensions differ.')
                        info['animated'] = getattr(image, 'n_frames', 1) != 1
                        info['icc'] = sha256(image.info.get('icc_profile') or b'')
                    self.asset_checks['pillow_decoded_unique_assets'] += 1
                self.asset_cache[path] = info
                self.asset_checks['header_checked_unique_assets'] += 1
            except (OSError, ValueError, SyntaxError) as error:
                self.issue('image_decode', where, str(error))
                return None
        info = self.asset_cache[path]
        expected_hash = row.get('sha256') if thumbnail else row.get('sha256', row.get('original_sha256'))
        if not isinstance(expected_hash, str) or not HEX.fullmatch(expected_hash):
            self.issue('image_hash', where, 'Missing full SHA256 identity.')
        elif expected_hash != info['sha256']:
            self.issue('image_hash', where, 'Actual file differs from recorded SHA256.')
        expected_bytes = row.get('bytes') if thumbnail else row.get('bytes', row.get('image_bytes'))
        if expected_bytes is not None and expected_bytes != info['bytes']:
            self.issue('image_bytes', where, 'Recorded byte count differs from actual file.')
        for key in ('width', 'height'):
            if not isinstance(row.get(key), int) or isinstance(row.get(key), bool) or row[key] != info[key] or row[key] <= 0:
                self.issue('image_dimensions', where + '.' + key, 'Expected positive actual header dimensions.')
        if info['animated']:
            self.issue('animated_photo', where, 'Expected a single-frame hardware photograph/thumbnail.')
        if thumbnail and info['bytes'] > self.max_thumbnail_bytes:
            self.issue('thumbnail_budget', where, f'Thumbnail exceeds configured {self.max_thumbnail_bytes}-byte budget.')
        return info

    def permission(self, row, where):
        for key in ('source_page', 'image_url', 'attribution', 'license', 'license_url', 'permission_checked_on', 'caption', 'limitations', 'alterations'):
            self.text(row.get(key), where + '.' + key)
        for key in ('source_page', 'image_url', 'license_url'):
            if row.get(key):
                self.source(row[key], where + '.' + key)
        self.checked_date(row.get('permission_checked_on'), where + '.permission_checked_on')
        if re.search(r'^(?:unknown|unverified)|permission (?:unknown|not established)|link.only|source.only', str(row.get('license', '')), re.I):
            self.issue('image_permission', where, 'A source-only/unknown-rights record cannot authorize a local published original.')
        elif not re.search(r'permits|permission granted|with permission|licensed|CC[ -]?BY|CC0|public domain', str(row.get('license', '')), re.I):
            self.issue('image_permission', where, 'No explicit reuse grant or named open/public-domain terms are recorded; source publication alone is insufficient.')
        if row.get('official_manufacturer') is True and 'gbasp.ru' in str(row.get('source_page', '')):
            self.issue('image_origin', where, 'GBASP publication/permission is not manufacturer imagery.')

    def card_view(self, row, where):
        """A browser detail viewport must refer to an unchanged permitted original."""
        photos = {photo.get('image_id'): photo for photo in self.local}
        choices = row.get('card_image_ids', row.get('image_ids', []))
        selected = next((photos[ident] for ident in choices if ident in photos), {})
        note = row.get('photo_scope_note')
        if selected.get('association_role') == 'family_context' and (not isinstance(note, str) or not note.strip()):
            self.issue('image_scope_note', where + '.photo_scope_note', 'A selected family-context photo needs a visible qualification of its exact-product limits.')
        view = row.get('card_view')
        if view is None:
            return
        if not isinstance(view, dict):
            self.issue('image_focus', where, 'Expected an explicit image ID, rectangle, alt and label.')
            return
        photo = next((item for item in self.local if item.get('image_id') == view.get('image_id')), None)
        choices = row.get('card_image_ids', row.get('image_ids', []))
        if photo is None or view.get('image_id') not in choices:
            self.issue('image_focus', where, 'Focused card view must select a permission-backed image assigned to this entry.')
            return
        for field in ('alt', 'label'):
            self.text(view.get(field), where + '.card_view.' + field)
        rect = view.get('rect')
        if not isinstance(rect, list) or len(rect) != 4 or any(isinstance(n, bool) or not isinstance(n, (int, float)) or not math.isfinite(n) for n in rect):
            self.issue('image_focus', where, 'Expected four finite pixel coordinates: x, y, width, height.')
            return
        x, y, width, height = rect
        if min(x, y) < 0 or min(width, height) <= 0 or x + width > photo['width'] or y + height > photo['height']:
            self.issue('image_focus', where, 'Product detail rectangle leaves the original image bounds.')
        if abs(width * 3 - height * 4) > .01:
            self.issue('image_focus', where, 'Card detail view must retain the reserved 4:3 frame without stretching.')

    def local_assets(self):
        for row in self.local:
            where = 'local image[' + str(row.get('image_id')) + ']'
            self.permission(row, where)
            self.asset(row, where)
            mids = row.get('model_ids')
            if mids is not None and (not isinstance(mids, list) or any(mid not in self.parents for mid in mids)):
                self.issue('image_model_scope', where, 'Unknown explicit model association.')

    def published_images(self, rows):
        local_by_id = {r['image_id']: r for r in self.local if 'image_id' in r}
        raw_by_id = {r['image_id']: r for r in self.original_images if 'image_id' in r}
        known_models = set(self.parents)
        self.unassigned_images = []
        for row in rows:
            where = 'image[' + str(row.get('image_id')) + ']'
            original = raw_by_id.get(row.get('image_id'), local_by_id.get(row.get('image_id'), {}))
            self.equal_fields(row, original, where, excluded=('image_url', 'model_ids', 'copyright_holder', 'photographer', 'official_manufacturer', 'verification_status', 'archive_url', 'usage_permissions', 'date_accessed'))
            if isinstance(original.get('model_ids'), list) and row.get('model_ids') != original['model_ids']:
                self.issue('image_model_scope', where, 'Explicit source/local model associations changed during generation.')
            for key in ('source_page', 'caption', 'limitations', 'verification_status', 'usage_permissions', 'copyright_holder', 'photographer'):
                self.text(row.get(key), where + '.' + key)
            self.source(row.get('source_page'), where + '.source_page')
            if row.get('image_url'):
                self.source(row['image_url'], where + '.image_url')
            mids = row.get('model_ids')
            if not isinstance(mids, list) or any(mid not in known_models for mid in mids):
                self.issue('image_model_scope', where, 'Expected valid model IDs; empty is permitted for unresolved/context-only material.')
                mids = []
            if not mids:
                self.unassigned_images.append(row.get('image_id'))
            page = str(row.get('source_page', ''))
            if not isinstance(row.get('official_manufacturer'), bool):
                self.issue('image_origin', where, 'Publishing-channel classification must be an explicit boolean; it does not establish copyright ownership.')
            hosts = re.findall(r'https?://([^/:]+)', page.lower())
            if hosts and hosts[-1] in MAKER_HOSTS and row.get('official_manufacturer') is not True:
                self.issue('image_origin', where, 'Recorded original manufacturer publishing channel is mislabeled as non-manufacturer; archive wrapping does not change the publisher.')
            if 'gbasp.ru' in page and row.get('official_manufacturer') is not False:
                self.issue('image_origin', where, 'GBASP image must not be labeled manufacturer-published.')
            author = row.get('author')
            if author and str(row.get('photographer', '')).lower().startswith('unknown'):
                self.issue('source_credit_display', where, 'Known source author/credit survives in metadata but is omitted from the displayed credit; retain it without inventing a photographer.', warning=True)
            if not row.get('local_path'):
                if row.get('thumbnails'):
                    self.issue('image_permission', where, 'Thumbnails require a permission-backed local original.')
                continue
            permission = local_by_id.get(row.get('permission_asset_id'))
            if not permission:
                self.issue('image_permission', where, 'No matching permission-backed local manifest record.')
                continue
            for key, value in [('local_path', permission['local_path']), ('original_sha256', permission['sha256']), ('permission_url', permission['license_url'])]:
                if row.get(key) != value:
                    self.issue('permission_identity', where, 'Published original/grant identity differs: ' + key)
            raw = raw_by_id.get(row.get('image_id'), {})
            if raw.get('image_sha256') and raw['image_sha256'] != permission['sha256']:
                self.issue('permission_identity', where, 'Source acquisition and local original have different full hashes.')
            original = self.asset(dict(permission), where + '.original')
            thumbs = row.get('thumbnails')
            if not isinstance(thumbs, list) or not thumbs:
                self.issue('thumbnails', where, 'Published local image needs explicit thumbnail metadata.')
                continue
            seen = set()
            for index, thumb in enumerate(thumbs):
                loc = f'{where}.thumbnails[{index}]'
                if not isinstance(thumb, dict):
                    self.issue('thumbnails', loc, 'Expected thumbnail object.')
                    continue
                if thumb.get('path') in seen:
                    self.issue('thumbnails', loc, 'Duplicate thumbnail path.')
                seen.add(thumb.get('path'))
                actual = self.asset(thumb, loc, thumbnail=True)
                if actual and original:
                    if actual['width'] > original['width'] or actual['height'] > original['height']:
                        self.issue('thumbnail_upscale', loc, 'Navigation thumbnail must not enlarge the original.')
                    if abs(actual['width'] * original['height'] - actual['height'] * original['width']) > max(original['width'], original['height']):
                        self.issue('thumbnail_aspect', loc, 'Aspect ratio differs beyond one-pixel rounding tolerance.')
                    if actual['width'] > 640:
                        self.issue('thumbnail_dimensions', loc, 'Navigation thumbnail exceeds 640 pixels wide.')
                    if self.pillow and actual['icc'] != original['icc']:
                        self.issue('thumbnail_icc', loc, 'Original ICC profile bytes were not preserved.')

    def equal_fields(self, actual, expected, where, *, excluded=()):
        for key, value in expected.items():
            if key not in excluded and actual.get(key) != value:
                self.issue('generated_preservation', where + '.' + key, 'Generated value differs from its canonical input.')

    def derived_overrides(self, key, source, kinds, where):
        """Expected comparison additions, qualified by their canonical inputs."""
        canonical = source.get('technical_overrides', {})
        if not isinstance(canonical, dict):
            self.issue('technical_overrides', where, 'Canonical override object is invalid.')
            canonical = {}
        expected = dict(canonical)
        if key == 'variants':
            kind = kinds.get(source.get('kind'), 'Unknown')
            parent = self.parents.get(source.get('model_id'), {})
            expected.setdefault('entry_type', kind)
            expected.setdefault('accessory_fit', 'Parent product: ' + parent.get('name', 'Unknown'))
            expected.setdefault('save_backup_requirements', source.get('save_scope'))
            expected.setdefault('documentation', 'Source-linked ' + kind.lower() + ' entry; unresolved attributes remain explicit.')
            memory = expected.get('save_memory', '')
            if isinstance(memory, str):
                if re.search(r'\b(?:sram|psram)\b', memory, re.I):
                    expected.setdefault('sram', memory)
                if re.search(r'\bfram\b', memory, re.I):
                    expected.setdefault('fram', memory)
        else:
            availability = source.get('availability', {'status': 'unknown', 'note': 'Production status and official discontinuation date are not established.', 'sources': []})
            if not isinstance(availability, dict):
                self.issue('availability', where, 'Canonical accessory availability must be an object.')
                availability = {}
            related = ', '.join(self.parents.get(mid, {}).get('name', 'Unknown') for mid in source.get('related_models', []))
            expected.setdefault('entry_type', 'Physical accessory')
            expected.setdefault('accessory_fit', 'Documented related products: ' + related + '. ' + source.get('limitations', ''))
            expected.setdefault('manufacturing_status', str(availability.get('status', 'unknown')).capitalize() + '. ' + str(availability.get('note', 'Unknown')))
            expected.setdefault('documentation', 'Source-linked accessory identification and photographs where available; no complete hardware inventory is implied.')
            expected.setdefault('gaps', source.get('limitations'))
            details = self.json('Resources/Data/Catalog/accessory_details.json', dict) or {}
            detail = next((row for row in self.records(details.get('accessories'), 'accessory_details.accessories') if row.get('id') == source.get('id')), None)
            if detail:
                fields = details.get('not_applicable_fields')
                if not isinstance(fields, list) or any(not isinstance(field, str) for field in fields):
                    self.issue('source_schema', 'accessory_details.not_applicable_fields', 'Expected comparison-field names.')
                    fields = []
                for field in fields:
                    expected.setdefault(field, 'Not applicable to a passive replacement cover. Use the matching parent cartridge for electronic, software and save behavior.')
                expected['entry_type'] = detail.get('type')
                expected['accessory_fit'] = detail.get('fit')
        return expected

    def generated(self):
        db = self.json('Resources/Data/hardware.json', dict)
        if not db:
            return
        required = ('models', 'variants', 'accessories', 'images', 'timeline', 'firmware')
        if any(not isinstance(db.get(key), list) for key in required):
            self.issue('database_schema', 'hardware.json', 'Missing array section.')
            return
        try:
            normalize, fields, kinds = normative_contract()
        except (OSError, ValueError, TypeError, KeyError, SyntaxError) as error:
            self.issue('source_schema', 'normative catalog helpers', str(error))
            return
        known_fields = {key for key, _ in fields}
        if db.get('comparison_fields') != [{'key': key, 'label': label} for key, label in fields]:
            self.issue('comparison_fields_schema', 'hardware.comparison_fields', 'Generated field names/labels differ from the authoritative source schema.')
        self.generated_checked = True
        generated_models = self.records(db['models'], 'hardware.models')
        model_ids = self.unique(generated_models, 'id', 'hardware.models', numeric=True)
        images = self.records(db['images'], 'hardware.images')
        image_ids = self.unique(images, 'image_id', 'hardware.images')
        by_image = {r['image_id']: r for r in images if 'image_id' in r}
        by_model = {r['id']: r for r in generated_models if 'id' in r}
        enrich = {r['model_id']: r for r in self.enrichment['models'] if 'model_id' in r}
        if model_ids != set(self.parents):
            self.issue('model_coverage', 'hardware.models', 'Generated parent IDs differ from base data.')
        if image_ids != self.local_ids | self.source_image_ids:
            self.issue('image_coverage', 'hardware.images', 'Consolidated image entries differ from source/local registry identities.')
        for mid, base in self.parents.items():
            actual = by_model.get(mid, {})
            self.equal_fields(actual, base, f'hardware.model[{mid}]')
            if mid in enrich:
                # Reader filter labels are normalized; preserve their exact
                # source wording separately instead of equating the two views.
                self.equal_fields(actual, enrich[mid], f'hardware.model[{mid}]', excluded=('traits',))
                self.equal_fields(actual, {'source_traits': enrich[mid].get('traits')}, f'hardware.model[{mid}]')
                try:
                    normalized = normalize(enrich[mid].get('traits'))
                except (AttributeError, TypeError, KeyError, ValueError) as error:
                    self.issue('traits', f'hardware.model[{mid}]', 'Canonical traits cannot be normalized: ' + str(error))
                else:
                    self.equal_fields(actual, {'traits': normalized}, f'hardware.model[{mid}]')
                self.traits_hosts(actual, f'hardware.model[{mid}].normalized')
            if actual.get('model_id') != mid or actual.get('catalog_id') != 'model-' + str(mid):
                self.issue('stable_id', f'hardware.model[{mid}]', 'Inconsistent model/catalog identifier.')
            if actual.get('complete_revision_count') is not None:
                self.issue('revision_count', f'hardware.model[{mid}]', 'Catalog is not a complete manufacturing register; typed-entry count must not become an exhaustive revision count.')
            for key in ('path', 'gallery_path'):
                if actual.get(key):
                    self.path(actual[key], f'hardware.model[{mid}].{key}')
                else:
                    self.issue('document_path', f'hardware.model[{mid}]', 'Missing ' + key)
            for key, path_key in [('url', 'path'), ('gallery_url', 'gallery_path')]:
                if actual.get(path_key) and actual.get(key) != document_url(actual[path_key]):
                    self.issue('document_url', f'hardware.model[{mid}].{key}', 'Website destination does not match the canonical Markdown path.')
            expected_variants = [r['id'] for r in self.enrichment['variants'] if r.get('model_id') == mid]
            if actual.get('variant_ids') != expected_variants:
                self.issue('variant_relationship', f'hardware.model[{mid}]', 'Parent variant references differ from input entries.')
            for ident in actual.get('card_image_ids', []):
                image = by_image.get(ident, {})
                if image.get('model_ids') and mid not in image['model_ids']:
                    self.issue('image_model_scope', f'hardware.model[{mid}]', 'Card image belongs to a different declared model scope: ' + ident)
            galleries = actual.get('gallery_image_ids', [])
            expected_gallery = [r['image_id'] for r in images if mid in r.get('model_ids', [])]
            if galleries != expected_gallery:
                self.issue('gallery_relationship', f'hardware.model[{mid}]', 'Gallery list differs from explicit image associations.')
        for key, prefix, folder in [('variants', 'revision-', 'Revisions'), ('accessories', 'accessory-', 'Accessories')]:
            rows = self.records(db[key], 'hardware.' + key)
            expected = {r['id']: r for r in self.enrichment[key] if 'id' in r}
            found = self.unique(rows, 'id', 'hardware.' + key, slug=True)
            if found != set(expected):
                self.issue('generated_coverage', key, 'Generated identities differ from family inputs.')
            for row in rows:
                ident = row.get('id')
                where = f'hardware.{key}[{ident}]'
                source = expected.get(ident, {})
                excluded = ['technical_overrides']
                if key == 'accessories' and source.get('date') is None:
                    excluded.append('date')
                self.equal_fields(row, source, where, excluded=excluded)
                # Generated applicability/type labels augment, never replace,
                # the source-qualified technical overrides.
                overrides = row.get('technical_overrides')
                if not isinstance(overrides, dict):
                    self.issue('technical_overrides', where, 'Generated qualified override object is missing.')
                else:
                    canonical = source.get('technical_overrides', {})
                    if isinstance(canonical, dict):
                        self.equal_fields(overrides, canonical, where + '.technical_overrides')
                    else:
                        canonical = {}
                    derived = self.derived_overrides(key, source, kinds, where)
                    self.equal_fields(overrides, derived, where + '.technical_overrides')
                    for field, value in overrides.items():
                        if field not in known_fields and field not in canonical:
                            self.issue('override_field', where, 'Unknown generated comparison field: ' + field)
                        elif field not in derived:
                            self.issue('derived_override', where + '.technical_overrides.' + field, 'Added comparison value has no reviewed source-backed derivation.')
                        self.text(value, where + '.technical_overrides.' + field)
                    for field in ('entry_type', 'accessory_fit', 'documentation'):
                        self.text(overrides.get(field), where + '.technical_overrides.' + field)
                if row.get('catalog_id') != prefix + str(ident):
                    self.issue('stable_id', where, 'Inconsistent catalog ID.')
                expected_path = f'Hardware/{folder}/{ident}.md'
                if row.get('path') != expected_path or row.get('url') != document_url(expected_path):
                    self.issue('document_path', where, 'Generated path/URL differs from stable identity.')
                self.path(expected_path + '#' + str(row.get('number')), where)
                if key == 'accessories':
                    self.date_record(row.get('date'), where + '.date')
                    self.traits_hosts(row, where)
                else:
                    for field in self.parents.get(row.get('model_id'), {}):
                        if field not in {'id', 'name', 'path', 'sources', 'family'} and field not in expected.get(ident, {}) and field in row:
                            self.issue('unqualified_inheritance', where, 'Parent technical field silently copied into a typed entry: ' + field)
                    for image_id in row.get('image_ids', []):
                        image = by_image.get(image_id, {})
                        if image.get('model_ids') and row.get('model_id') not in image['model_ids']:
                            self.issue('image_model_scope', where, 'Typed-entry image declares a different parent: ' + image_id)
        self.published_images(images)
        for name, expected in [('revisions', db['variants']), ('image-sources', images), ('timeline', db['timeline'])]:
            actual = self.json(f'Resources/Data/{name}.json', list)
            if actual != expected:
                self.issue('projection_sync', name + '.json', 'Projection differs from hardware.json.')
        compatibility = self.json('Resources/Data/compatibility.json', list)
        expected_compat = [{k: m['id'] if k == 'model_id' else m.get(k) for k in ('model_id', 'native_platforms', 'hosts', 'source_refs')} for m in generated_models]
        if compatibility != expected_compat:
            self.issue('projection_sync', 'compatibility.json', 'Native/conditional host projection differs from parent data.')
        for row in db['timeline']:
            self.date_record(row.get('date'), 'generated timeline[' + str(row.get('id')) + ']')
            if any(mid not in model_ids for mid in row.get('model_ids', [])):
                self.issue('timeline_relationship', 'generated timeline', 'Unknown model.')
        self.unique(db['timeline'], 'id', 'generated timeline')
        self.firmware_and_sources(db)
        self.ui_projection(db)
        self.check_hardware_anchors()
        self.counts.update({'consolidated_image_records': len(images), 'timeline_entries': len(db['timeline']),
                            'generated_parent_accessories': sum(r.get('catalog_type') == 'accessory' for r in generated_models)})

    def firmware_and_sources(self, db):
        references = db['firmware']
        if len(references) != len(self.base_firmware):
            self.issue('firmware_coverage', 'hardware.firmware', 'Reference count differs from base family records.')
        for index, expected in enumerate(self.base_firmware):
            actual = references[index] if index < len(references) else {}
            self.equal_fields(actual, expected, f'firmware[{index}]')
            mid = actual.get('model_id')
            parent = self.parents.get(mid, {})
            extra = next((r for r in self.enrichment['models'] if r.get('model_id') == mid), {})
            names = [parent.get('name', '')] + extra.get('aliases', [])
            if mid not in self.parents or str(actual.get('model', '')).casefold() not in {name.casefold() for name in names}:
                self.issue('firmware_relationship', f'firmware[{index}]', 'Model reference does not identify the expected parent.')
        document = self.json('Resources/Data/firmware.json', dict) or {}
        if document.get('model_references') != references:
            self.issue('projection_sync', 'firmware.json', 'Model references differ from the full database.')
        acquisitions = document.get('package_acquisitions')
        if not isinstance(acquisitions, list):
            self.issue('package_coverage', 'firmware.json', 'Missing acquisition-observation list.')
            acquisitions = []
        if len(acquisitions) != len(self.packages):
            self.issue('package_coverage', 'firmware.json', 'Package observations differ from the three original ledgers.')
        self.unique(acquisitions, 'catalog_observation_id', 'package observations')
        for index, expected in enumerate(self.packages):
            actual = acquisitions[index] if index < len(acquisitions) else {}
            self.equal_fields(actual, expected, f'package[{index}]')
            dataset = self.package_datasets[index]
            identity = {'dataset': dataset, 'filename': expected.get('filename') or expected.get('file'),
                        'original_url': expected.get('original_url') or expected.get('source_url'),
                        'archive_url': expected.get('archive_url') or '', 'capture': str(expected.get('capture') or ''),
                        'sha256': str(expected.get('sha256') or '').lower(), 'observation_id': expected.get('observation_id') or ''}
            stable_id = sha256(json.dumps(identity, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode())[:12]
            if actual.get('dataset') != dataset or actual.get('catalog_observation_id') != stable_id:
                self.issue('package_id', f'package[{index}]', 'Dataset/stable observation locator differs from its original-address, capture and byte-identity inputs; checked date/order are not identity.')
        registry = self.records(self.json('Resources/Data/sources.json', list), 'source registry')
        self.unique(registry, 'source_id', 'source registry')
        found = set()
        for row in registry:
            url = row.get('url', '')
            self.source(url, 'sources.json[' + str(row.get('source_id')) + ']')
            if not isinstance(url, str) or not url:
                continue
            if url in found:
                self.issue('duplicate_source', 'sources.json', url)
            found.add(url)
            if row.get('source_id') != 'SRC-' + sha256(url.encode())[:16]:
                self.issue('source_id', 'sources.json', 'Source ID differs from its deterministic URL identity.')
            if not isinstance(row.get('referenced_by'), list) or not row['referenced_by']:
                self.issue('source_owners', 'sources.json', 'Missing source-reference owners.')
        expected_urls = {s for s in strings(db) if re.fullmatch(r'https?://\S+', s)}
        expected_urls.update(structured_urls(self.enrichment))
        expected_urls.update(s for s in strings(document) if re.fullmatch(r'https?://\S+', s))
        for path in sorted((self.root / 'Resources/Research/Claims').glob('*.json')):
            value = self.json(path.relative_to(self.root).as_posix())
            if isinstance(value, list) and any(isinstance(r, dict) and 'claim_id' in r for r in value):
                expected_urls.update(s for s in strings(value) if re.fullmatch(r'https?://\S+', s))
        for url in sorted(expected_urls - found):
            self.issue('source_coverage', 'sources.json', 'Referenced URL is absent: ' + url)

    def ui_projection(self, db):
        ui = self.json('Resources/Data/hardware-ui.json', dict)
        if not ui:
            return
        for key in ('schema_version', 'reviewed_on', 'models', 'variants', 'accessories', 'timeline', 'comparison_fields', 'platforms', 'limits'):
            if ui.get(key) != db.get(key):
                self.issue('ui_projection', 'hardware-ui.json.' + key, 'Runtime values differ from the complete database.')
        expected = {r['image_id']: r for r in db['images'] if r.get('local_path')}
        images = self.records(ui.get('images'), 'hardware-ui.images')
        ids = self.unique(images, 'image_id', 'hardware-ui.images')
        if ids != set(expected):
            self.issue('ui_image_coverage', 'hardware-ui.images', 'Runtime image projection must preserve local image IDs and exclude source-only imagery.')
        for row in images:
            original = expected.get(row.get('image_id'), {})
            for key, value in row.items():
                if original.get(key) != value:
                    self.issue('ui_image_projection', str(row.get('image_id')) + '.' + key, 'Runtime display field differs from full image metadata.')
        self.counts['runtime_image_records_including_aliases'] = len(images)
        self.counts['runtime_json_bytes'] = (self.root / 'Resources/Data/hardware-ui.json').stat().st_size

    def check_hardware_anchors(self):
        required = ['README.md', 'Identify.md', 'Compare.md', 'Timeline.md', 'Revisions/README.md',
                    'Accessories/README.md', 'Galleries/README.md', 'Research_Gaps.md',
                    'Image_Credits.md', 'Data.md', 'Inventory_Audit.md']
        for name in required:
            self.path('Hardware/' + name, 'hardware navigation')
        anchors = {}
        for path in sorted((self.root / 'Hardware').rglob('*.md')):
            body = self.read(path).decode('utf-8-sig')
            for value in re.findall(r'<a\s+id=[\"\'](\d+)[\"\']\s*>', body):
                if value in anchors:
                    self.issue('duplicate_anchor', path.relative_to(self.root).as_posix(), f'{value} also occurs in {anchors[value]}')
                anchors[value] = path.relative_to(self.root).as_posix()
        self.counts['hardware_markdown_files'] = len(list((self.root / 'Hardware').rglob('*.md')))
        self.counts['hardware_numeric_anchors'] = len(anchors)

    def run(self):
        self.inputs()
        self.local_assets()
        source_inputs_passed = not self.errors
        if not self.source_only:
            self.generated()
        matrices = {'native': {}, 'host': {}}
        for platform in sorted(PLATFORMS):
            matrices['native'][platform] = [r.get('model_id') for r in self.enrichment['models'] if isinstance(r.get('native_platforms'), list) and platform in r['native_platforms']]
            matrices['host'][platform] = [{'model_id': r.get('model_id'), 'relations': [h.get('relation') for h in r.get('hosts', []) if isinstance(h, dict) and h.get('platform') == platform]} for r in self.enrichment['models'] if isinstance(r.get('hosts'), list) and any(isinstance(h, dict) and h.get('platform') == platform for h in r['hosts'])]
        return {
            'generated_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'scope': 'Catalog inputs, canonical-summary preservation, generated relationships/paths, recorded source/grant metadata, local original identities and navigation thumbnails. No network, source-authenticity or hardware test.',
            'status': 'failed' if self.errors else ('passed' if self.generated_checked else 'inputs_only'),
            'passed': (not self.errors) if self.generated_checked else None,
            'source_inputs_passed': source_inputs_passed,
            'generated_outputs_checked': self.generated_checked,
            'counts': self.counts,
            'filter_metadata_matrix': matrices,
            'source_checks': dict(self.source_checks),
            'asset_checks': dict(self.asset_checks),
            'pillow_decoder_available': self.pillow is not None,
            'thumbnail_byte_budget': self.max_thumbnail_bytes,
            'unassigned_source_or_context_image_ids': getattr(self, 'unassigned_images', []),
            'errors': self.errors, 'warnings': self.warnings,
            'input_and_asset_fingerprints': self.fingerprints,
            'limitations': [
                'A valid source URL/locator is not proof of the claim or an authenticated historical publication. External references are not requested.',
                'Local Markdown fragments use explicit anchors/simple heading slugs, not a complete CommonMark/MkDocs parser; remote anchors and PDF page fragments are not verified.',
                'Recorded permissions are checked for explicit grant/source/date metadata, not legal ownership or continuing authorization.',
                'Dimensions/aspect ratio and hashes cannot establish photographic identity, chip markings, physical behavior or absence of content cropping; captions still need human review.',
                'Without optional Pillow, decoder/ICC and GIF frame-count checks are unavailable; actual format/dimensions and file identities still use standard-library headers.',
                'Typed entries can overlap on one unit and include capacities, components, bundles and cosmetics. Counts are not exhaustive electrical-revision totals.',
                'This report does not test browser filtering, keyboard behavior, responsive layout, search, deployment, firmware writes or recovery.',
            ],
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='Repository root; useful for isolated validation fixtures.')
    parser.add_argument('--output', type=Path, help='Report destination; default Resources/Research/hardware_validation.json under root.')
    parser.add_argument('--source-only', action='store_true', help='Check reviewed inputs/assets without claiming generated outputs passed.')
    parser.add_argument('--no-pillow', action='store_true', help='Use standard-library dimension/header checks only.')
    parser.add_argument('--max-thumbnail-bytes', type=int, default=524288, help='Per-thumbnail budget, default 512 KiB; originals have no such limit.')
    args = parser.parse_args(argv)
    if args.max_thumbnail_bytes < 1:
        parser.error('thumbnail budget must be positive')
    audit = Audit(args.root, source_only=args.source_only, pillow=not args.no_pillow, max_thumbnail_bytes=args.max_thumbnail_bytes)
    report = audit.run()
    output = args.output or args.root / 'Resources/Research/hardware_validation.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    counts = report['counts']
    print(f'{report["status"]}: {counts["parent_products"]} parent products, {counts["typed_entries"]} typed entries, {counts["additional_accessories"]} additional accessories; {len(report["errors"])} errors, {len(report["warnings"])} warnings')
    for error in report['errors']:
        print(f'{error["code"]}: {error["location"]}: {error["message"]}')
    print('Report: ' + str(output))
    return 1 if report['errors'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
