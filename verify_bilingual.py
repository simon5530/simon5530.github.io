#!/usr/bin/env python3
"""Independent source regressions, not rendered/visual/accessibility proof."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from verify_refresh import normalize
ROOT = Path(__file__).resolve().parent
BASE = '7c63b478b79b2b9f29e0f09327534336a79be6c4'
ORIGIN = 'https://simon5530.github.io'
LINKEDIN = 'https://www.linkedin.com/in/shanglun-huang/'
SKILL = 'https://clawhub.ai/simon5530/skills/carbon-accounting-review'
ROUTES = ['', 'resume/', 'gog/', 'work/carbon-accounting-review/']
class Page(HTMLParser):
    def __init__(self, raw):
        super().__init__()
        self.tags = []
        self.feed(raw)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
    def attrs(self, tag):
        return [a for t, a in self.tags if t == tag]
def old(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)
def source(route):
    return (ROOT / route.lstrip('/') / 'index.html').read_text()
for suffix in ROUTES:
    zh, en = '/' + suffix, '/en/' + suffix
    for route, lang, other, other_lang, name in [
        (zh, 'zh-Hant', en, 'en', '黃上倫 (Simon)'),
        (en, 'en', zh, 'zh-Hant', 'Shang-Lun (Simon) Huang')]:
        raw = source(route)
        page = Page(raw)
        assert page.attrs('html')[0]['lang'] == lang, route
        links = page.attrs('link')
        assert [a['href'] for a in links if a.get('rel') == 'canonical'] == [ORIGIN + route], route
        alt = [a for a in links if a.get('rel') == 'alternate']
        assert len(alt) == 3, route
        assert {a.get('hreflang'): a.get('href') for a in alt} == {
            'zh-Hant': ORIGIN + zh, 'en': ORIGIN + en, 'x-default': ORIGIN + zh}, route
        anchors = page.attrs('a')
        assert any(a.get('href') == other and a.get('hreflang') == other_lang
                   and a.get('lang') == other_lang for a in anchors), route
        assert any(a.get('href') == LINKEDIN for a in anchors), route
        if suffix != 'gog/':
            assert name in raw, route
        if lang == 'en':
            for legal in ['/privacy/', '/terms/']:
                matches = [a for a in anchors if a.get('href') == legal]
                assert matches and all(a.get('lang') == 'zh-Hant' for a in matches), route
        assert not any(re.search(r'\.(pdf|pptx?)(?:$|[?#])', a.get('href', ''), re.I) for a in anchors), route
        assert set(re.findall(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', raw)) <= {'simon5530@gmail.com'}, route
        assert not re.search(r'\b09\d{8}\b|\+886[\d -]{8,}|client_secret|refresh_token', raw), route
        print('PASS language/SEO/switch/identity/contact/privacy guards:', route)
credentials = [
    ('DNV ISO 14064-1 Internal Verifier Training Certificate', '2023'),
    ('DNV ISO 14067 Internal Verifier Training Certificate', '2023'),
    ('DNV ISO 14001 Internal Auditor Training Certificate', '2026'),
    ('DNV ISO 45001 Internal Auditor Training Certificate', '2026'),
    ('AWS Certified AI Practitioner', '2025'),
    ('Google Data Analytics Professional Certificate', '2022')]
for route in ['/resume/', '/en/resume/']:
    raw = source(route)
    for title, year in credentials:
        assert re.search(re.escape(title) + r'\s*[（(]' + year + r'[）)]', raw), (route, title)
    for fact in ['2025–2026', '2024–2025', '2021–2024', '2019–2021', '2015–2019', '90%']:
        assert fact in raw, (route, fact)
    assert '甲種職業安全衛生業務主管（2026）' in raw or 'Class A Occupational Safety and Health Affairs Manager (2026)' in raw
    assert 'Training and professional certificates' in raw or '訓練與專業證書' in raw
    print('PASS qualification wording and biography date guards:', route)
for route in ['/', '/en/', '/work/carbon-accounting-review/', '/en/work/carbon-accounting-review/']:
    raw = source(route)
    assert '600+' in raw and '400+' not in raw and 'datetime="2026-12-13"' in raw, route
    assert 'across my two published ClawHub skills' in raw or '兩個 skills 在 ClawHub 累計' in raw, route
    assert 'https://clawhub.ai/simon5530"' in raw, route
    if 'work/carbon-accounting-review' in route:
        assert SKILL in raw, route
    else:
        assert 'href="' + ('/en' if route == '/en/' else '') + '/work/carbon-accounting-review/"' in raw, route
    assert 'professional judgment' in raw or '專業判斷' in raw, route
    assert 'calculator' in raw or '計算器' in raw, route
    print('PASS dated downloads and review-scope guards:', route)
tracked = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASE], cwd=ROOT, text=True).splitlines()
protected = [p for p in tracked if p.startswith('rallypaw/') or p in {
    'privacy/index.html', 'terms/index.html', 'style.css', 'gog/style.css', 'verify_rallypaw.py'}]
for path in protected:
    assert normalize(path, (ROOT / path).read_bytes(), BASE) == old(path), path
print(f'PASS {len(protected)} protected files unchanged except independently pinned, reviewed RallyPaw refresh')
for path in tracked:
    if path == 'talks/ai-enterprise/index.html':
        assert not (ROOT / path).exists(), path
        continue
    assert (ROOT / path).is_file(), f'Original file removed: {path}'
for path in ['index.html', 'resume/index.html', 'gog/index.html']:
    before, after = Page(old(path).decode()), Page((ROOT / path).read_text())
    assert {a['id'] for _, a in before.tags if 'id' in a} - ({'talk-title'} if path == 'index.html' else set()) <= {a['id'] for _, a in after.tags if 'id' in a}, path
    before_anchors = {a['href'] for a in before.attrs('a') if a.get('href', '').startswith('#')}
    after_anchors = {a['href'] for a in after.attrs('a') if a.get('href', '').startswith('#')}
    assert before_anchors <= after_anchors, path
main = lambda text: re.search(r'<main\b[^>]*>.*?</main>', text, re.S).group()
assert main(source('/gog/')) == main(old('gog/index.html').decode())
# Exact authorized counter adaptation of the site validator is checked separately.
subprocess.run(['python3', str(ROOT / 'verify_counter.py')], cwd=ROOT, check=True)
assert 'vWptbs9TVGAVD5e8nt0rIMpBAvX0UxbCE4tjinkKYio' in source('/')
print('PASS remaining original files/IDs/anchors, Gog main and ownership meta retained; exact validator scope checked')
print('SOURCE CHECKS ONLY; browser layout, interactions and print pagination remain separate.')
