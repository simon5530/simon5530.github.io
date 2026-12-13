#!/usr/bin/env python3
"""Exact scoped removal against the last published bilingual payload."""
from pathlib import Path
import re
import subprocess
from verify_refresh import normalize
ROOT = Path(__file__).resolve().parent
BASE = 'ea4228a55341e3356dc9c8808243590b2ae1bb5c'
REMOVED = {'talks/ai-enterprise/index.html', 'en/talks/ai-enterprise/index.html'}
def old(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)
tracked = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASE], cwd=ROOT, text=True).splitlines()
for path in tracked:
    if path in REMOVED:
        assert not (ROOT/path).exists(), path
        continue
    assert (ROOT/path).is_file(), path
    if not path.endswith(('.html', '.css', '.png')):
        continue
    expected = old(path)
    if path in {'index.html', 'en/index.html'}:
        expected, count = re.subn(rb'^<section[^\n]*aria-labelledby="talk-title"[^\n]*\n', b'', expected, flags=re.M)
        assert count == 1
    elif path in {'resume/index.html', 'en/resume/index.html'}:
        expected, count = re.subn(rb'<li><a href="/(?:en/)?talks/ai-enterprise/">.*?</li>', b'', expected)
        assert count == 1
    elif path in {'work/carbon-accounting-review/index.html', 'en/work/carbon-accounting-review/index.html'}:
        text, count = re.subn(r'<a href="/(?:en/)?talks/ai-enterprise/">[^<]*</a>(?:，或 |, or )', '', expected.decode())
        assert count == 1
        expected = text.encode()
    actual = normalize(path, (ROOT/path).read_bytes(), BASE)
    if path in {'index.html', 'en/index.html'}:
        actual, count = re.subn(rb'<div id="site-statistics"[^\n]*</div>\n<script src="/portfolio-counter.js" data-counter-site="simon5530" defer></script>\n', b'', actual)
        assert count == 1
    assert actual == expected, f'Unrelated public change: {path}'
for path in ROOT.rglob('*.html'):
    if '.git' in path.parts:
        continue
    raw = path.read_text()
    assert 'talks/ai-enterprise' not in raw and 'talk-title' not in raw, path
    assert '個人變快' not in raw and 'Faster individuals.' not in raw, path
print('PASS exact scoped removal: 2 deleted pages, 6 minimally edited pages; historical HTML/CSS/PNG oracle retained after exact refresh normalization; zero live HTML references')
