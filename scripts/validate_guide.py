#!/usr/bin/env python3
"""Validate this Markdown guide with Python's standard library.

This is a repository integrity check, not a Markdown renderer or a fact checker.
It intentionally accepts both GitHub-style and Python-Markdown-style heading
slugs. See PARSER_LIMITATIONS in the JSON report for the supported subset.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

EXCLUDED_PARTS = {'.git', '.guide-tools', '.site-build', '__pycache__', 'node_modules', '.venv', 'venv', 'Archive'}
PARSER_LIMITATIONS = [
    'Parses ordinary inline links, images, reference links/definitions, autolinks, and quoted HTML href/src attributes; it is not a full CommonMark renderer.',
    'Fenced code and inline code are ignored for links. Indented code blocks, HTML block parsing, Liquid templates, and dynamically generated links are not fully interpreted.',
    'Fragments are checked for Markdown files using explicit HTML anchors and permissive GitHub/Python-Markdown heading slugs; PDF/image fragment semantics are not checked.',
    'Tables are checked structurally; escaped pipes and pipes inside code spans are treated as cell content. Renderer-specific handling can differ.',
    'Reachable links, a populated model category, and a reviewed date do not establish technical accuracy or completed hardware testing.',
]
CATEGORIES = [
    'Overview', 'Product History', 'Release Date', 'Hardware Revisions',
    'Cartridge Identification', 'PCB Identification', 'Supported Consoles',
    'Supported Game Systems', 'Technical Specifications', 'Hardware Components',
    'Memory Specifications', 'Storage Compatibility', 'Battery Information',
    'Power Consumption', 'Real-Time Clock', 'Firmware History', 'Kernel History',
    'Official Downloads', 'Required Software', 'Initial Setup', 'Firmware Installation',
    'Firmware Recovery', 'Directory Structure', 'Installing Games', 'Launching Games',
    'Save Management', 'Save File Formats', 'Save Backup and Restoration',
    'Cheat Support', 'Theme Support', 'Thumbnail Support', 'Save State Support',
    'Soft Reset Support', 'Sleep Mode Support', 'Rumble Support',
    'Link and Multiplayer Compatibility', 'Emulation Support', 'Homebrew Compatibility',
    'Additional Features', 'Known Issues', 'Limitations', 'Troubleshooting',
    'Hardware Repairs', 'Frequently Asked Questions', 'Related Guides', 'Sources',
    'Last Verified Date',
]
MODEL_FIELDS = set('name path id release identity consoles native emulated psram nor save_memory battery rtc power storage filesystem capacity kernel firmware update_file save_behavior save_location save_format cheats themes thumbnails states reset sleep rumble link expansion homebrew limitations issues repair tools sources gaps'.split())
FIRMWARE_FIELDS = set('model kernel firmware date filename hardware download changelog installation known_issues recovery archived_versions verified status'.split())
REF_DEF = re.compile(r'^ {0,3}\[([^\]\n]+)\]:\s*(?:<([^>\n]+)>|(\S+))', re.M)
HEADING = re.compile(r'^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$', re.M)
ANCHOR = re.compile(r'<(?:a|[a-z][a-z0-9]*)\b[^>]*\b(?:id|name)\s*=\s*[\"\']([^\"\']+)[\"\']', re.I)
NUMBERED = re.compile(r'^\[(\d+)\]\s+(.+)$')


@dataclass(frozen=True)
class Link:
    destination: str
    line: int
    kind: str = 'link'


def active_markdown(root: Path):
    return sorted(p for p in root.rglob('*.md') if not any(part in EXCLUDED_PARTS for part in p.relative_to(root).parts))


def without_fences(text: str) -> str:
    """Replace fenced blocks by blank lines while retaining source line numbers."""
    out, fence, width = [], None, 0
    for line in text.splitlines(keepends=True):
        m = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence is None and m:
            fence, width = m.group(1)[0], len(m.group(1))
            out.append('\n' if line.endswith('\n') else '')
        elif fence is not None:
            if re.match(r'^ {0,3}' + re.escape(fence) + '{' + str(width) + r',}\s*$', line):
                fence = None
            out.append('\n' if line.endswith('\n') else '')
        else:
            out.append(line)
    return ''.join(out)


def mask_inline_code(text: str) -> str:
    """Blank matched backtick spans without changing offsets or line numbers."""
    pattern = re.compile(r'(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)')
    return pattern.sub(lambda m: ''.join('\n' if c == '\n' else ' ' for c in m.group()), text)


def ref_key(value: str) -> str:
    return re.sub(r'\s+', ' ', value.strip()).casefold()


def _closing(text: str, start: int, opening: str, closing: str):
    depth, i = 1, start + 1
    while i < len(text):
        if text[i] == '\\':
            i += 2
            continue
        if text[i] == opening:
            depth += 1
        elif text[i] == closing:
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return None


def _destination(value: str):
    value = value.strip()
    if value.startswith('<'):
        end = value.find('>')
        return value[1:end] if end >= 0 else value[1:]
    out, depth, i = [], 0, 0
    while i < len(value):
        c = value[i]
        if c == '\\' and i + 1 < len(value):
            out.append(value[i + 1]); i += 2; continue
        if c.isspace() and depth == 0:
            break
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        out.append(c); i += 1
    return ''.join(out)


def parse_links(text: str):
    """Return (links, undefined explicit references, reference definitions)."""
    body = without_fences(text)
    definitions = {ref_key(m.group(1)): html.unescape(m.group(2) or m.group(3)) for m in REF_DEF.finditer(body)}
    body = REF_DEF.sub(lambda m: ' ' * len(m.group()), body)
    body = mask_inline_code(body)
    links, missing, i = [], [], 0
    while i < len(body):
        if body[i] == '\\':
            i += 2; continue
        if body[i] != '[':
            i += 1; continue
        end = _closing(body, i, '[', ']')
        if end is None:
            i += 1; continue
        label = body[i + 1:end]
        line = body.count('\n', 0, i) + 1
        kind = 'image' if i and body[i - 1] == '!' else 'link'
        next_i = end + 1
        if next_i < len(body) and body[next_i] == '(':
            dest_end = _closing(body, next_i, '(', ')')
            if dest_end is not None:
                links.append(Link(html.unescape(_destination(body[next_i + 1:dest_end])), line, kind))
                i = dest_end + 1; continue
        elif next_i < len(body) and body[next_i] == '[':
            ref_end = body.find(']', next_i + 1)
            if ref_end >= 0:
                key = ref_key(body[next_i + 1:ref_end] or label)
                if key in definitions:
                    links.append(Link(definitions[key], line, kind))
                else:
                    missing.append((line, key))
                i = ref_end + 1; continue
        elif ref_key(label) in definitions:
            links.append(Link(definitions[ref_key(label)], line, kind))
        i = end + 1
    for m in re.finditer(r'<(?:a|img)\b[^>]*?\b(href|src)\s*=\s*[\"\']([^\"\']+)[\"\'][^>]*>', body, re.I):
        links.append(Link(html.unescape(m.group(2)), body.count('\n', 0, m.start()) + 1, 'image' if m.group(1).lower() == 'src' else 'link'))
    for m in re.finditer(r'<(https?://[^\s<>]+)>', body):
        links.append(Link(html.unescape(m.group(1)), body.count('\n', 0, m.start()) + 1))
    return links, missing, definitions


def heading_text(text: str):
    text = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', text)
    return html.unescape(re.sub(r'<[^>]+>', '', text).replace('`', '').strip())


def slug(text: str, mode: str):
    text = heading_text(text).lower()
    if mode == 'mkdocs':
        text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('ascii')
        text = re.sub(r'[^\w\s-]', '', text)
        return re.sub(r'[-\s]+', '-', text).strip('-')
    return ''.join(c for c in text if c.isalnum() or c in '_- ' or c.isspace()).replace(' ', '-').replace('\t', '-')


def anchors(text: str):
    body = without_fences(text)
    result = {html.unescape(m.group(1)) for m in ANCHOR.finditer(body)}
    for mode in ('github', 'mkdocs'):
        counts = Counter()
        for m in HEADING.finditer(body):
            key = slug(m.group(2), mode)
            result.add(key if counts[key] == 0 else f'{key}-{counts[key]}')
            counts[key] += 1
    return result


def table_cells(line: str):
    """Split a table row while retaining escaped pipes and code-span pipes."""
    out, cell, i, backticks = [], [], 0, 0
    while i < len(line):
        c = line[i]
        if c == '\\' and i + 1 < len(line):
            cell.extend(line[i:i + 2]); i += 2; continue
        if c == '`':
            end = i
            while end < len(line) and line[end] == '`':
                end += 1
            width = end - i
            if backticks == 0:
                backticks = width
            elif backticks == width:
                backticks = 0
            cell.extend(line[i:end]); i = end; continue
        if c == '|' and backticks == 0:
            out.append(''.join(cell).strip()); cell = []
        else:
            cell.append(c)
        i += 1
    out.append(''.join(cell).strip())
    if out and out[0] == '':
        out.pop(0)
    if out and out[-1] == '':
        out.pop()
    return out


def normalize_title(title: str):
    return re.sub(r'[^a-z0-9]', '', heading_text(title).casefold())


def validate(root: Path):
    problems, warnings = [], []
    def error(code, path, detail, line=None):
        item = {'code': code, 'path': str(path), 'detail': detail}
        if line is not None:
            item['line'] = line
        problems.append(item)
    files = active_markdown(root)
    texts = {p: p.read_text(encoding='utf-8-sig') for p in files}
    anchor_cache = {p: anchors(s) for p, s in texts.items()}
    numeric_owners = defaultdict(set)
    numeric_count, link_count, table_count = 0, 0, 0
    parsed = {}
    for path, text in texts.items():
        rel = path.relative_to(root).as_posix()
        body = without_fences(text)
        links, missing, _ = parse_links(text)
        parsed[path] = links
        for line, reference in missing:
            error('undefined_reference', rel, reference, line)
        explicit = [m.group(1) for m in ANCHOR.finditer(body)]
        for key, count in Counter(explicit).items():
            if count > 1:
                error('duplicate_anchor', rel, key)
        for key in explicit:
            if key.isdecimal():
                numeric_owners[key].add(rel)
        heading_ids = []
        for m in HEADING.finditer(body):
            number = NUMBERED.match(heading_text(m.group(2)))
            if not number:
                continue
            key = number.group(1)
            heading_ids.append(key)
            numeric_count += 1
            numeric_owners[key].add(rel)
            if key not in explicit:
                error('heading_missing_explicit_id', rel, key, body.count('\n', 0, m.start()) + 1)
        for key, count in Counter(heading_ids).items():
            if count > 1:
                error('numeric_heading_reused_in_file', rel, key)
        if '.github' not in path.relative_to(root).parts:
            for line_no, line in enumerate(body.splitlines(), 1):
                if re.search('[\u2014\u2190-\u21ff\u27f0-\u27ff]', line):
                    error('prohibited_style_character', rel, 'Em dash or arrow symbol', line_no)
        lines = body.splitlines()
        for i in range(1, len(lines)):
            separator = table_cells(lines[i])
            if len(separator) < 2 or not all(re.fullmatch(r':?-{3,}:?', c.replace(' ', '')) for c in separator):
                continue
            table_count += 1
            width = len(separator)
            if len(table_cells(lines[i - 1])) != width:
                error('table_column_count', rel, f'Header does not match {width} separator columns', i)
            j = i + 1
            while j < len(lines) and lines[j].strip() and '|' in lines[j]:
                if len(table_cells(lines[j])) != width:
                    error('table_column_count', rel, f'Expected {width}, found {len(table_cells(lines[j]))}', j + 1)
                j += 1
        for link in links:
            link_count += 1
            dest = link.destination.strip()
            if not dest:
                error('empty_link', rel, 'Empty destination', link.line); continue
            split = urlsplit(dest)
            if split.scheme or split.netloc:
                continue
            decoded = unquote(split.path).replace('\\', '/')
            target = (root / decoded.lstrip('/') if decoded.startswith('/') else path.parent / decoded).resolve() if decoded else path
            if target.is_dir():
                target = next((target / name for name in ('README.md', 'index.md', 'readme.md') if (target / name).is_file()), target)
            if not target.exists() or target.is_dir():
                error('missing_local_target', rel, dest, link.line); continue
            fragment = unquote(split.fragment)
            if fragment and target.suffix.lower() == '.md':
                if target not in anchor_cache:
                    anchor_cache[target] = anchors(target.read_text(encoding='utf-8-sig'))
                if fragment not in anchor_cache[target]:
                    error('missing_fragment', rel, dest, link.line)
    for key, owners in numeric_owners.items():
        if len(owners) > 1:
            error('numeric_id_reused_across_files', ', '.join(sorted(owners)), key)

    model_rows, data_counts, model_paths, model_ids, model_names = [], {}, [], [], []
    for name in ('legacy', 'modern', 'ds_gb', 'additional'):
        data_path = root / 'Resources' / 'Data' / f'{name}.json'
        if not data_path.is_file():
            error('missing_model_dataset', data_path.relative_to(root), name); continue
        try:
            data = json.loads(data_path.read_text(encoding='utf-8-sig'))
        except (ValueError, OSError) as exc:
            error('invalid_json', data_path.relative_to(root), str(exc)); continue
        if not isinstance(data, list):
            error('invalid_model_dataset', data_path.relative_to(root), 'Expected array'); continue
        data_counts[name] = len(data)
        for row in data:
            if not isinstance(row, dict):
                error('invalid_model_record', data_path.relative_to(root), 'Expected object'); continue
            absent = MODEL_FIELDS - row.keys()
            if absent:
                error('model_fields_missing', data_path.relative_to(root), f'{row.get("name", "?")}: {sorted(absent)}'); continue
            for field in MODEL_FIELDS - {'id', 'sources'}:
                if not isinstance(row[field], str) or not row[field].strip():
                    error('invalid_model_field', data_path.relative_to(root), f'{row["name"]}: {field} must be nonempty text')
            if not isinstance(row['id'], int):
                error('invalid_model_id', data_path.relative_to(root), str(row['name'])); continue
            if not isinstance(row['sources'], list) or not row['sources'] or not all(isinstance(u, str) and urlsplit(u).scheme in ('http', 'https') for u in row['sources']):
                error('invalid_model_sources', data_path.relative_to(root), str(row['name']))
            model_path = (root / str(row['path'])).resolve()
            if not model_path.is_relative_to(root):
                error('model_path_outside_repository', data_path.relative_to(root), str(row['path']))
            model_paths.append(model_path.as_posix().casefold()); model_ids.append(row['id']); model_names.append(str(row['name']).casefold())
            model_rows.append(row)
    for label, values in [('path', model_paths), ('id', model_ids), ('name', model_names)]:
        for value, count in Counter(values).items():
            if count > 1:
                error('duplicate_model_' + label, 'Resources/Data', str(value))
    coverage = []
    for row in model_rows:
        path = (root / row['path']).resolve()
        rel, base = row['path'], row['id']
        if path not in texts:
            error('model_page_missing', rel, row['name']); continue
        body = without_fences(texts[path])
        headings = [(m.start(), m.group(1), heading_text(m.group(2))) for m in HEADING.finditer(body)]
        if not any(level == '#' and title.startswith(f'[{base}] ') for _, level, title in headings):
            error('model_base_heading_missing', rel, f'Expected H1 identifier [{base}]')
        categories = [(offset, title) for offset, level, title in headings if level == '##']
        if len(categories) != 47:
            error('model_category_count', rel, f'Expected 47, found {len(categories)}')
        for i, expected in enumerate(CATEGORIES, 1):
            if i > len(categories):
                break
            actual = NUMBERED.match(categories[i - 1][1])
            if actual is None or actual.group(1) != str(base + i) or normalize_title(actual.group(2)) != normalize_title(expected):
                error('model_category_order', rel, f'{i}: expected [{base+i}] {expected}; found {categories[i-1][1]}')
            start = categories[i - 1][0]
            end = categories[i][0] if i < len(categories) else len(body)
            content = re.sub(r'<a\b[^>]*>\s*</a>', '', body[start:end])
            content = content.split('\n', 1)[1].strip() if '\n' in content else ''
            if not content:
                error('model_empty_category', rel, expected)
        first_section = categories[0][0] if categories else len(body)
        toc_links = parse_links(body[:first_section])[0]
        toc_ids = [unquote(urlsplit(l.destination).fragment) for l in toc_links if not urlsplit(l.destination).path and not urlsplit(l.destination).scheme]
        required = {str(base + i) for i in range(1, 48)}
        missing_toc = sorted(required - set(toc_ids), key=int)
        if missing_toc:
            error('model_contents_missing', rel, ', '.join(missing_toc))
        if len(categories) >= 46:
            source_start = categories[45][0]
            source_end = categories[46][0] if len(categories) > 46 else len(body)
            # Reference definitions are usually at EOF, outside this section.
            definitions = '\n'.join(m.group() for m in REF_DEF.finditer(body))
            source_links = [l for l in parse_links(body[source_start:source_end] + '\n' + definitions)[0] if urlsplit(l.destination).scheme in ('http', 'https')]
            if not source_links:
                error('model_sources_empty', rel, 'Sources section has no external resource links')
        if len(categories) >= 47:
            date_match = re.search(r'\b20\d\d-\d\d-\d\d\b', body[categories[46][0]:])
            if not date_match:
                error('model_review_date_missing', rel, 'Last Verified Date has no ISO date')
            else:
                try:
                    datetime.fromisoformat(date_match.group())
                except ValueError:
                    error('model_review_date_invalid', rel, date_match.group())
        coverage.append({'name': row['name'], 'path': rel, 'id': base, 'categories': len(categories), 'contents_ids_present': len(required & set(toc_ids)), 'source_urls_in_dataset': len(row['sources'])})
    firmware_counts = {}
    for name in ('legacy', 'modern', 'ds_gb', 'additional'):
        path = root / 'Resources' / 'Data' / f'{name}_firmware.json'
        if not path.is_file():
            warnings.append({'code':'missing_firmware_dataset','path':str(path.relative_to(root))}); continue
        try:
            data = json.loads(path.read_text(encoding='utf-8-sig'))
            if not isinstance(data, list):
                raise ValueError('Expected array')
            firmware_counts[name] = len(data)
            for row in data:
                absent = FIRMWARE_FIELDS - row.keys() if isinstance(row, dict) else FIRMWARE_FIELDS
                if absent:
                    error('firmware_fields_missing', path.relative_to(root), str(sorted(absent)))
                elif not all(isinstance(row[k], str) and row[k].strip() for k in FIRMWARE_FIELDS):
                    error('invalid_firmware_field', path.relative_to(root), str(row.get('model')))
        except (ValueError, OSError) as exc:
            error('invalid_json', path.relative_to(root), str(exc))
    return {
        'generated_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'status': 'passed' if not problems else 'failed',
        'scope': 'Active repository Markdown and model/firmware datasets; no technical source verification or hardware testing',
        'counts': {'markdown_files':len(files), 'parsed_links':link_count, 'tables':table_count, 'numbered_headings':numeric_count, 'models':len(model_rows), 'model_categories_evaluated':sum(item['categories'] for item in coverage), 'model_datasets':data_counts, 'firmware_datasets':firmware_counts, 'errors':len(problems), 'warnings':len(warnings)},
        'model_coverage': coverage, 'errors':problems, 'warnings':warnings,
        'parser_limitations': PARSER_LIMITATIONS,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path, default=Path('Resources/Research/validation.json'))
    args = parser.parse_args()
    root = args.root.resolve()
    report = validate(root)
    output = args.output if args.output.is_absolute() else root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'{report["status"]}: {report["counts"]["markdown_files"]} Markdown files, {report["counts"]["models"]} models, {len(report["errors"])} errors; {output.relative_to(root)}')
    for item in report['errors'][:30]:
        print(f'{item["code"]}: {item["path"]}:{item.get("line", "")} {item["detail"]}')
    return 0 if report['status'] == 'passed' else 1


if __name__ == '__main__':
    sys.exit(main())
