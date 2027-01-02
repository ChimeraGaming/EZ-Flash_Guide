"""Explicit LF text bindings for reviewed ledgers; never use for binary assets.

Only CRLF/LF encoding differs under this contract. Whitespace, BOMs, Unicode,
JSON formatting and content remain significant. Unknown or missing modes fail.
"""
from __future__ import annotations

import hashlib
import hmac


MODE = 'utf8-lf-sha256-v1'


def canonical_text_bytes(raw: bytes) -> bytes:
    if not isinstance(raw, bytes):
        raise TypeError('The reviewed ledger must be supplied as file bytes')
    raw.decode('utf-8', errors='strict')
    result = raw.replace(b'\r\n', b'\n')
    if b'\r' in result:
        raise ValueError('Only LF and CRLF newlines are supported')
    return result


def text_digest(raw: bytes, mode: str) -> str:
    if mode != MODE:
        raise ValueError('An explicit supported text-hash mode is required')
    return hashlib.sha256(canonical_text_bytes(raw)).hexdigest()


def verify_reviewed_ledger(raw: bytes, review: dict) -> str:
    expected = review.get('ledger_sha256')
    if (not isinstance(expected, str) or len(expected) != 64
            or any(c not in '0123456789abcdef' for c in expected)):
        raise ValueError('The reviewed ledger digest must be lowercase SHA256 hex')
    actual = text_digest(raw, review.get('ledger_hash_mode'))
    if not hmac.compare_digest(actual, expected):
        raise ValueError('Reviewed image associations need a new source-ledger check')
    return actual
