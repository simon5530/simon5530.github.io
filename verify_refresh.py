#!/usr/bin/env python3
"""Exact 2026-12-13 public-copy scope; historical oracles remain enforced.
Downloads: user dashboard screenshot and public profile both show 628 on 2026-12-13.
No new claim about users, effectiveness, certification or physical Watch performance.
"""
from pathlib import Path
import hashlib, json, subprocess
from verify_copy_revision import apply_copy
ROOT = Path(__file__).resolve().parent
BASE = '07129f380a446cab26be37c792a9f9ccac9acb21'
CHANGES = json.loads(r'''{"index.html":[["400+ 次下載，截至 <time datetime=\"2026-12-10\">2026-12-10</time>；<a href=\"https://clawhub.ai/simon5530/skills/carbon-accounting-review\">ClawHub 公開統計</a>","我發布的兩個 skills 在 ClawHub 累計 600+ 次下載，截至 <time datetime=\"2026-12-13\">2026-12-13</time>；<a href=\"https://clawhub.ai/simon5530\">ClawHub 個人頁面</a>"]],"work/carbon-accounting-review/index.html":[["400+ 次下載，截至 <time datetime=\"2026-12-10\">2026-12-10</time>；<a href=\"https://clawhub.ai/simon5530/skills/carbon-accounting-review\">ClawHub 公開統計</a>","我發布的兩個 skills 在 ClawHub 累計 600+ 次下載，截至 <time datetime=\"2026-12-13\">2026-12-13</time>；<a href=\"https://clawhub.ai/simon5530\">ClawHub 個人頁面</a>"]],"en/index.html":[["400+ downloads as of <time datetime=\"2026-12-10\">10 Dec 2026</time>, <a href=\"https://clawhub.ai/simon5530/skills/carbon-accounting-review\">ClawHub public statistics</a>","600+ total downloads across my two published ClawHub skills, as of <time datetime=\"2026-12-13\">13 Dec 2026</time>; <a href=\"https://clawhub.ai/simon5530\">ClawHub profile</a>"]],"en/work/carbon-accounting-review/index.html":[["400+ downloads as of <time datetime=\"2026-12-10\">10 Dec 2026</time>, <a href=\"https://clawhub.ai/simon5530/skills/carbon-accounting-review\">ClawHub public statistics</a>","600+ total downloads across my two published ClawHub skills, as of <time datetime=\"2026-12-13\">13 Dec 2026</time>; <a href=\"https://clawhub.ai/simon5530\">ClawHub profile</a>"]],"resume/index.html":[["主導 Deloitte Taiwan 近期與淨零目標策略","執行 Deloitte Taiwan 近期與淨零目標策略"],["<p class=\"note\">以上為顧問支援與策略／稽核經驗，不表示本人簽發第三方查證聲明，亦非未來結果保證。</p>",""],["<p class=\"note\">數字限於過往特定工作經驗，不代表所有專案或未來 AI 導入的預期成效。</p>",""],["<p class=\"note\">DNV 項目為訓練證書，不宣稱為 ISO 認證的外部稽核員或由 ISO 組織核發的認證。</p>",""]],"en/resume/index.html":[["Led Deloitte Taiwan’s near-term and net-zero target strategies","Implemented Deloitte Taiwan’s near-term and net-zero target strategies"],["<p class=\"note\">These describe consulting support, strategy and audit experience, not personal issuance of third-party assurance statements or guaranteed future outcomes.</p>",""],["<p class=\"note\">Figures describe specific past work, not all projects or expected results from future AI implementations.</p>",""],["<p class=\"note\">The DNV items are training certificates, not ISO-certified external-auditor status or certifications issued by ISO.</p>",""]]}''')
RALLY = {'rallypaw/index.html', 'rallypaw/zh-Hant/index.html', 'rallypaw/site.css'}
# Existing remote HEAD 07129f3 added Game Center policies before this request.
# Require those exact published bytes, then replay older historical oracles.
PRIOR_POLICIES = {'rallypaw/privacy/index.html', 'rallypaw/zh-Hant/privacy/index.html'}
def old(path, base=BASE):
    return subprocess.check_output(['git', 'show', f'{base}:{path}'], cwd=ROOT)
def expected(path):
    value = old(path).decode()
    for before, after in CHANGES[path]:
        assert value.count(before) == 1, (path, before)
        value = value.replace(before, after, 1)
    return apply_copy(path, value).encode()
def load_manifest():
    rows = [line.split(None, 1) for line in (ROOT/'refresh-reviewed-assets.tsv').read_text().splitlines() if line and not line.startswith('#')]
    hashes = {path: digest for digest, path in rows}
    assert len(hashes) == len(rows), 'Duplicate manifest path'
    return {'sha256': hashes, 'new_assets': sorted(set(hashes) - RALLY)}
def normalize(path, actual, base=BASE):
    if path in PRIOR_POLICIES:
        assert actual == old(path), f'Previously published policy changed: {path}'
        return old(path, base)
    if path in CHANGES:
        assert actual == expected(path), f'Outside exact portfolio request: {path}'
        return old(path)
    if path in RALLY:
        manifest = load_manifest()
        assert hashlib.sha256(actual).hexdigest() == manifest['sha256'][path], path
        return old(path, base)
    return actual
if __name__ == '__main__':
    manifest = load_manifest()
    for path in CHANGES:
        assert (ROOT/path).read_bytes() == expected(path), path
    for path, digest in manifest['sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == digest, path
    tracked = subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()
    for path in tracked:
        if path.endswith(('.html','.css','.png','.js','.svg','.webp','.jpg')):
            assert normalize(path,(ROOT/path).read_bytes()) == old(path), path
    new_public = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts and '.openclaw' not in p.relative_to(ROOT).parts and p.suffix in {'.html','.css','.png','.js','.svg','.webp','.jpg'} and str(p.relative_to(ROOT)) not in tracked}
    assert new_public == set(manifest['new_assets']), new_public
    assert set(manifest['sha256']) == RALLY | set(manifest['new_assets'])
    print('PASS exact 6 portfolio transformations, 3 reviewed RallyPaw files, pinned new assets; all unrelated public assets unchanged')
