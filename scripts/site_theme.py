"""Add the reader theme control without changing canonical guide Markdown."""
from __future__ import annotations

import re


THEME_TOGGLE = '''<button id="guide-theme-toggle" class="guide-theme-toggle" type="button" aria-label="Dark mode" aria-pressed="false" title="Switch to dark mode" hidden>
<span class="theme-scene" aria-hidden="true">
<span class="theme-stars"></span>
<svg class="theme-sun" viewBox="0 0 32 32" focusable="false"><circle cx="16" cy="16" r="6"/><path d="M16 2v4m0 20v4M2 16h4m20 0h4M6.1 6.1l2.8 2.8m14.2 14.2 2.8 2.8M6.1 25.9l2.8-2.8M23.1 8.9l2.8-2.8"/></svg>
<svg class="theme-moon" viewBox="0 0 32 32" focusable="false"><path d="M25.4 20.4A11.2 11.2 0 0 1 11.6 6.6 11.3 11.3 0 1 0 25.4 20.4Z"/></svg>
<span class="theme-horizon"></span>
</span></button>'''


def decorate_theme(rendered: str) -> str:
    """Move the path-aware theme script before CSS and add one visible control."""
    scripts = list(re.finditer(r'<script\b[^>]*src="(?:[^"]*/)?guide-theme\.js"[^>]*></script>', rendered))
    if len(scripts) != 1:
        raise ValueError('Expected exactly one reader theme script')
    script = scripts[0].group(0)
    rendered = rendered[:scripts[0].start()] + rendered[scripts[0].end():]
    rendered, count = re.subn(
        r'<link\b(?=[^>]*\brel="stylesheet")[^>]*>',
        lambda match: script + '\n        ' + match.group(0), rendered, count=1,
    )
    if count != 1:
        raise ValueError('Reader stylesheet insertion point changed')
    rendered, count = re.subn(
        r'(<a\b[^>]*class="[^"]*\bnavbar-brand\b[^"]*"[^>]*>.*?</a>)',
        lambda match: match.group(0) + '\n                ' + THEME_TOGGLE,
        rendered, count=1, flags=re.DOTALL,
    )
    if count != 1:
        raise ValueError('Reader theme-control insertion point changed')
    return rendered
