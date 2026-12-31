#!/usr/bin/env python3
"""Check external-resource reachability without downloading binary payloads.

Uses HEAD first, then a GET header/text-prefix fallback for servers rejecting
HEAD. A successful request means reachable, not technically verified or safe.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import socket
import ssl
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urldefrag, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from validate_guide import active_markdown, mask_inline_code, parse_links, without_fences


def collect_urls(root):
    sources = defaultdict(set)
    def add(value, source):
        if not isinstance(value, str):
            return
        value = html.unescape(value.strip())
        split = urlsplit(value)
        if split.scheme in ('http', 'https') and split.netloc and split.hostname not in ('localhost', '127.0.0.1', '::1'):
            sources[urldefrag(value)[0]].add(source)
    for path in active_markdown(root):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding='utf-8-sig')
        links, _, definitions = parse_links(text)
        for link in links:
            add(link.destination, f'{rel}:{link.line}')
        for value in definitions.values():
            add(value, rel + ':reference')
        # Include bare prose URLs, but leave fenced examples alone.
        prose = mask_inline_code(without_fences(text))
        for m in re.finditer(r'https?://[^\s<>\"\']+', prose):
            if prose[max(0, m.start() - 2):m.start()] == '](':
                continue
            value = m.group().rstrip('.,;')
            # A bare regex also sees Markdown delimiters; parsed links above
            # are the authority for those occurrences.
            if '](' in value or value.endswith(')') or ']:' in value:
                continue
            if ']' not in value:
                add(value, rel + ':prose')
    def walk(value, source):
        if isinstance(value, dict):
            for nested in value.values():
                walk(nested, source)
        elif isinstance(value, list):
            for nested in value:
                walk(nested, source)
        elif isinstance(value, str) and value.startswith(('https://', 'http://')) and not any(c.isspace() for c in value):
            add(value, source)
    datasets = list((root/'Resources'/'Data').glob('*.json'))
    datasets.extend((root/'Resources'/'Research'/'Claims').glob('*.json'))
    for path in sorted(datasets):
        try:
            walk(json.loads(path.read_text(encoding='utf-8-sig')), path.relative_to(root).as_posix())
        except (OSError, ValueError):
            pass
    return sources


def status_class(code):
    if 200 <= code < 400:
        return 'accessible'
    if code in (401,403,429):
        return 'blocked'
    if code in (404,410):
        return 'missing'
    if code >= 500:
        return 'server_error'
    return 'client_error'


def check_one(url, source_locations, timeout):
    started = time.monotonic()
    result = {'url':url, 'sources':sorted(source_locations), 'classification':'unchecked', 'attempts':[]}
    for method in ('HEAD', 'GET'):
        request = Request(url, method=method, headers={'User-Agent':'ChimeraGuideLinkCheck/1.0', 'Accept':'*/*'})
        try:
            with urlopen(request, timeout=timeout) as response:
                code = response.status
                mime = response.headers.get('Content-Type','').split(';')[0].lower()
                # HEAD retrieves no body. GET only reads a tiny text prefix;
                # archives, PDFs, images, audio and video are never read.
                read_bytes = 0
                if method == 'GET' and (mime.startswith('text/') or mime in ('application/json','application/xhtml+xml')):
                    read_bytes = len(response.read(1024))
                result.update(http_status=code, final_url=response.geturl(), content_type=mime, classification=status_class(code))
                result['attempts'].append({'method':method,'status':code,'bytes_read':read_bytes})
                break
        except HTTPError as exc:
            code = exc.code
            result['attempts'].append({'method':method,'status':code,'bytes_read':0})
            result.update(http_status=code, final_url=exc.geturl(), classification=status_class(code))
            exc.close()
            if method == 'HEAD' and code in (403,405,501):
                continue
            break
        except (TimeoutError, socket.timeout) as exc:
            result.update(classification='timeout', error=str(exc)); break
        except ssl.SSLError as exc:
            result.update(classification='tls_error', error=str(exc)); break
        except URLError as exc:
            reason=exc.reason
            classification='timeout' if isinstance(reason,(TimeoutError,socket.timeout)) else 'tls_error' if isinstance(reason,ssl.SSLError) else 'network_error'
            result.update(classification=classification,error=str(reason)); break
        except (OSError, ValueError) as exc:
            result.update(classification='network_error', error=str(exc)); break
    result['elapsed_seconds']=round(time.monotonic()-started,2)
    result['checked_at_utc']=datetime.now(timezone.utc).isoformat(timespec='seconds')
    return result


TRANSIENT_AUTH_QUERY_FIELDS = {
    'x-amz-algorithm', 'x-amz-credential', 'x-amz-date', 'x-amz-expires',
    'x-amz-security-token', 'x-amz-signature', 'x-amz-signedheaders',
    'awsaccesskeyid', 'signature', 'expires', 'security-token',
}


def sanitize_final_url_record(record):
    """Remove transient redirect authorization while retaining stable source facts."""
    value = record.get('final_url')
    if not isinstance(value, str):
        return record
    split = urlsplit(value)
    pairs = parse_qsl(split.query, keep_blank_values=True)
    names = {key.lower() for key, _ in pairs}
    if not ({'x-amz-credential', 'x-amz-signature', 'x-amz-security-token'} & names
            or {'awsaccesskeyid', 'signature'} <= names):
        return record
    removed = sorted({key for key, _ in pairs if key.lower() in TRANSIENT_AUTH_QUERY_FIELDS})
    if removed:
        kept = [(key, value) for key, value in pairs if key.lower() not in TRANSIENT_AUTH_QUERY_FIELDS]
        record['final_url'] = urlunsplit((split.scheme, split.netloc, split.path, urlencode(kept), split.fragment))
        record['final_url_redacted_parameters'] = sorted(set(record.get('final_url_redacted_parameters', [])) | set(removed))
    return record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output',type=Path,default=Path('Resources/Research/External_Links.json'))
    parser.add_argument('--timeout',type=float,default=10)
    parser.add_argument('--workers',type=int,default=8)
    parser.add_argument('--limit',type=int,default=0,help='Diagnostic subset; zero checks all URLs')
    parser.add_argument('--incremental',action='store_true',help='Retain dated results for unchanged URLs and request only newly added URLs')
    args=parser.parse_args()
    root=args.root.resolve()
    output=args.output if args.output.is_absolute() else root/args.output
    urls=collect_urls(root)
    results=[]
    if args.incremental and output.is_file():
        try:
            previous=json.loads(output.read_text(encoding='utf-8'))
            for record in previous.get('results',[]):
                if record.get('url') in urls:
                    record['sources']=sorted(urls[record['url']])
                    record.setdefault('checked_at_utc',previous.get('generated_at_utc'))
                    results.append(record)
        except (OSError,ValueError):
            pass
    reused=len(results)
    known={record['url'] for record in results}
    selected=sorted(set(urls)-known)
    if args.limit:
        selected=selected[:args.limit]
    print(f'Checking {len(selected)} unique external URLs with HEAD/text-header fallback.',flush=True)
    if reused:
        print(f'Reusing {reused} dated results for unchanged URLs.',flush=True)
    with ThreadPoolExecutor(max_workers=max(1,min(args.workers,24))) as pool:
        futures={pool.submit(check_one,url,urls[url],args.timeout):url for url in selected}
        checked=0
        for future in as_completed(futures):
            results.append(future.result())
            checked+=1
            if checked%25==0 or checked==len(selected):
                print(f'{checked}/{len(selected)} checked',flush=True)
    # Sanitize both newly requested and incrementally retained results.
    results = [sanitize_final_url_record(record) for record in results]
    results.sort(key=lambda r:r['url'])
    counts=dict(Counter(r['classification'] for r in results))
    report={
        'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'scope':'Active Markdown links/images/reference destinations and URL-valued model, claim, package and image-candidate fields',
        'meaning':'Accessibility is not verification of a technical claim, file identity, download compatibility, licensing, safety, or binary contents.',
        'complete_url_inventory':len(results)==len(urls),
        'unique_urls_discovered':len(urls),'urls_checked':len(results),'counts':counts,
        'dated_results_reused':reused,'urls_requested_this_run':len(selected),
        'request_policy':{'methods':'HEAD, with GET fallback only on HEAD 403/405/501','timeout_seconds':args.timeout,'workers':args.workers,'maximum_text_prefix_bytes':1024,'binary_body_bytes_read':0},
        'limitations':['Servers can return soft error pages with HTTP200; those are not automatically detected.','403/429, TLS/network errors and timeouts remain access limitations rather than proof of a broken resource.','No firmware archive, image, PDF, audio or video payload was downloaded or validated.','Redirect destinations and Content-Type are recorded, not authenticated.'],
        'results':results,
    }
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(counts,sort_keys=True),flush=True)
    return 1 if counts.get('missing',0) else 0


if __name__=='__main__':
    sys.exit(main())
