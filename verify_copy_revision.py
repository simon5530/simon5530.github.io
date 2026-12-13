#!/usr/bin/env python3
"""Exact follow-up copy/layout changes authorized 2026-12-13; no public asset exceptions."""
from pathlib import Path
import json, subprocess
ROOT = Path(__file__).resolve().parent
BASE = '529a5fc0e8b97978a2b07d468b2687f7a5d835e9'
CHANGES = json.loads(r'''{"index.html":[["我是黃上倫 (Simon)，",""],["我發布的兩個 skills 在 ClawHub","ClawHub"],["<p class=\"note\">下載量不等於使用者數或有效性證明。這是文字審查程序，不是計算器、排放係數資料庫、查證意見或認證，不能取代專業判斷。</p>",""],["Deloitte<br>2024–2026</dt><dd>Manager（2025–2026）／Senior Consultant（2024–2025），Strategy, Risk &amp; Transactions Sustainability。","Deloitte<br>2024–2026<br><small>Strategy, Risk &amp; Transactions Sustainability</small></dt><dd>Manager（2025–2026）<br>Senior Consultant（2024–2025）<br>"]],"en/index.html":[["I’m Shang-Lun (Simon) Huang, combining","Combining"],["600+ total downloads across my two published ClawHub skills","600+ total downloads on ClawHub"],["<p class=\"note\">Downloads are not users or evidence of effectiveness. This is a text review procedure, not a calculator, factor database, audit opinion or certification. It cannot replace professional judgment.</p>",""],["Deloitte<br>2024–2026</dt><dd>Manager (2025–2026) / Senior Consultant (2024–2025), Strategy, Risk &amp; Transactions Sustainability. ","Deloitte<br>2024–2026<br><small>Strategy, Risk &amp; Transactions Sustainability</small></dt><dd>Manager (2025–2026)<br>Senior Consultant (2024–2025)<br>"]],"work/carbon-accounting-review/index.html":[["我發布的兩個 skills 在 ClawHub","ClawHub"]],"en/work/carbon-accounting-review/index.html":[["600+ total downloads across my two published ClawHub skills","600+ total downloads on ClawHub"]],"resume/index.html":[["<h3>Deloitte｜Manager / Senior Consultant</h3><p>Manager 2025–2026；Senior Consultant 2024–2025<br><span lang=\"en\">Strategy, Risk &amp; Transactions Sustainability</span></p>","<h3>Deloitte</h3><p><span lang=\"en\">Strategy, Risk &amp; Transactions Sustainability</span><br>Manager 2025–2026<br>Senior Consultant 2024–2025</p>"]],"en/resume/index.html":[["<h3>Deloitte | Manager / Senior Consultant</h3><p>Manager 2025–2026; Senior Consultant 2024–2025<br>Strategy, Risk &amp; Transactions Sustainability</p>","<h3>Deloitte</h3><p>Strategy, Risk &amp; Transactions Sustainability<br>Manager 2025–2026<br>Senior Consultant 2024–2025</p>"]]}''')
# 20:29 follow-up: ordinary profile links only; no Instagram embed or tracking query.
CHANGES["index.html"].append(json.loads(r'''["白色玩具貴賓一起陪伴日常。</p>","白色玩具貴賓一起陪伴日常。<br><a href=\"https://www.instagram.com/moomin_thepoodle/\" rel=\"noreferrer\">Moomin 的 Instagram：@moomin_thepoodle</a></p>"]'''))
CHANGES["en/index.html"].append(json.loads(r'''["A white toy poodle keeps me company beside the desk.</p>","A white toy poodle keeps me company beside the desk.<br><a href=\"https://www.instagram.com/moomin_thepoodle/\" rel=\"noreferrer\">Moomin on Instagram: @moomin_thepoodle</a></p>"]'''))
def apply_copy(path, value):
    for before, after in CHANGES.get(path, []):
        assert value.count(before) == 1, (path, before)
        value = value.replace(before, after, 1)
    return value
if __name__ == '__main__':
    paths = subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()
    checked = 0
    for path in paths:
        if Path(path).suffix not in {'.html','.css','.png','.js','.svg','.webp','.jpg'}: continue
        previous = subprocess.check_output(['git','show',f'{BASE}:{path}'],cwd=ROOT)
        expected = apply_copy(path, previous.decode()).encode() if path in CHANGES else previous
        assert (ROOT/path).read_bytes() == expected, path
        checked += 1
    assert set(CHANGES).issubset(paths)
    print(f'PASS exact copy revision: 6 HTML files; {checked} public files checked against published baseline; all other public bytes unchanged')
