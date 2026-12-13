#!/usr/bin/env python3
"""Source invariants for the authorized homepage counter; no live tracking requests."""
from pathlib import Path
import re
import subprocess
from verify_refresh import normalize
ROOT = Path(__file__).resolve().parent
BASE = '35675a827ecd32d5c190cc312cc5186978c75a75'
def old(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, text=True)
for path in ['index.html', 'en/index.html']:
    raw = normalize(path, (ROOT/path).read_bytes(), BASE).decode()
    prefix, addition = raw.split('<div id="site-statistics"', 1)
    assert prefix + '</body></html>\n' == old(path), path
    assert addition.endswith('<script src="/portfolio-counter.js" data-counter-site="simon5530" defer></script>\n</body></html>\n')
    assert raw.count('<script') == 1 and raw.count('id="portfolio-view-count"') == 1
    assert '2026-12-11' in addition and 'https://www.goatcounter.com/privacy' in addition
    assert '4 小時' in addition or '4 hours' in addition
for path in subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASE], cwd=ROOT, text=True).splitlines():
    if path.endswith(('.html', '.css', '.png')) and path not in {'index.html', 'en/index.html'}:
        assert normalize(path, (ROOT/path).read_bytes(), BASE) == subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT), path
expected = old('verify_site.py')
expected = expected.replace('def __init__(self):\n        super().__init__()', 'def __init__(self, allow_counter=False):\n        super().__init__()\n        self.allow_counter = allow_counter; self.scripts = []')
expected = expected.replace('assert tag not in {"script", "iframe", "form", "input", "object", "embed"}, tag', 'assert tag not in {"iframe", "form", "input", "object", "embed"}, tag\n        if tag == "script":\n            assert self.allow_counter and a == {"src": "/portfolio-counter.js", "data-counter-site": "simon5530", "defer": None}, a\n            self.scripts.append(a)')
expected = expected.replace('page = Page(); page.feed(path.read_text()); return page', 'page = Page(allow_counter=path in {ROOT/"index.html", ROOT/"en/index.html"}); page.feed(path.read_text()); return page')
expected = expected.replace('assert page.lang in {"zh-Hant", "en"}, path', 'assert len(page.scripts) == (1 if path in {ROOT/"index.html", ROOT/"en/index.html"} else 0), path\n    assert page.lang in {"zh-Hant", "en"}, path')
assert (ROOT/'verify_site.py').read_text() == expected, 'Validator changed beyond exact counter exception'
js = (ROOT/'portfolio-counter.js').read_text()
for forbidden in ['localStorage.', 'sessionStorage.', 'document.cookie', 'innerHTML', 'eval(', 'document.referrer', 'location.search']:
    assert forbidden not in js, forbidden
assert "const path = '/portfolio-home'" in js
assert "credentials: 'omit'" in js and "referrerPolicy: 'no-referrer'" in js
print('PASS counter source: only two homepage additions; historical byte oracle retained after exact refresh normalization; exact validator exception; privacy guards')
