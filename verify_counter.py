#!/usr/bin/env python3
"""Four-route counter expansion from the last published site; no real analytics calls.
The old Dec11 historical normalizer already failed on the Dec19 App Store CTA
before this task. Its original oracle remains in Git; this test pins current049911f
and permits only the requested footer/counter and truthful website-policy changes.
"""
from pathlib import Path
import json, re, subprocess
ROOT = Path(__file__).resolve().parent
BASE = '049911fbf31ca752f68e9b93a05674f7ad9139e4'
COPY = json.loads(r'''{"zh":"累計瀏覽：<span id=\"portfolio-view-count\" aria-live=\"polite\">載入中…</span> 次（個人網站與 RallyPaw 中英文首頁合計）<br><small>自 <time datetime=\"2026-12-11\">2026-12-11</time> 起累計；RallyPaw 自 <time datetime=\"2026-12-19\">2026-12-19</time> 起納入。這是瀏覽次數，非不重複人數；數字可能延遲最多 4 小時。尊重瀏覽器隱私偏好，可能漏計。<a href=\"https://www.goatcounter.com/privacy\" rel=\"noreferrer\">GoatCounter 無 Cookie 統計與隱私說明</a></small><noscript><br>需啟用 JavaScript 才能顯示計數。</noscript>","en":"Total page views: <span id=\"portfolio-view-count\" aria-live=\"polite\">Loading…</span> (portfolio + RallyPaw homepages, both languages)<br><small>Counting since <time datetime=\"2026-12-11\">11 Dec 2026</time>; RallyPaw included from <time datetime=\"2026-12-19\">19 Dec 2026</time>. Page views, not unique people; updates may take up to 4 hours. Browser privacy preferences are respected, so some views may be missed. <a href=\"https://www.goatcounter.com/privacy\" rel=\"noreferrer\">Cookie-free analytics by GoatCounter · privacy</a></small><noscript><br>Enable JavaScript to display the count.</noscript>","src":"/portfolio-counter.js?v=20261219"}''')
POLICIES = json.loads(r'''{"rallypaw/privacy/index.html":"The English and Traditional Chinese portfolio and RallyPaw homepages share a cookie-free <a href=\"https://www.goatcounter.com/privacy\" rel=\"noreferrer\">GoatCounter page-view counter</a>. They contribute to one public aggregate, not a unique-person count; RallyPaw visits are included from December 19, 2026, with no historical backfill. The counter respects browser Global Privacy Control and Do Not Track signals and sends no cookies, referrer, URL query parameters, actual page title or screen dimensions. GoatCounter still processes connection metadata such as IP addresses under its own policy. Privacy and support pages do not load the counter. Website counting is separate from the app’s optional TelemetryDeck analytics and does not change that consent setting. This website includes no advertising, forms, external fonts or application cookies.","rallypaw/zh-Hant/privacy/index.html":"個人網站與 RallyPaw 的中英文首頁共用無 Cookie 的 <a href=\"https://www.goatcounter.com/privacy\" rel=\"noreferrer\">GoatCounter 瀏覽計數</a>，合併顯示一個累計數字，並非不重複人數；RallyPaw 自 2026 年 12 月 19 日起納入，不補算過往瀏覽。計數尊重瀏覽器的 Global Privacy Control 與 Do Not Track 訊號，不傳送 Cookie、來源頁、網址查詢參數、實際頁面標題或螢幕尺寸；GoatCounter 仍依其政策處理 IP 等連線資料。隱私與支援頁不載入計數程式。網站計數與 App 內選擇性的 TelemetryDeck 統計分開，不變更 App 的同意設定。網站不含廣告、表單、外部字型或應用程式 Cookie。"}''')
HOMES = {'index.html':'zh','en/index.html':'en','rallypaw/index.html':'en','rallypaw/zh-Hant/index.html':'zh'}
def old(path):
    return subprocess.check_output(['git','show',f'{BASE}:{path}'],cwd=ROOT)
def replace_once(value,before,after):
    assert value.count(before)==1,before
    return value.replace(before,after,1)
def footer(path):
    rally=path.startswith('rallypaw/')
    return '<div id="site-statistics" class="'+('shell' if rally else 'container screen-only')+'"><p class="'+('availability' if rally else 'note')+'">'+COPY[HOMES[path]]+'</p></div>'+chr(10)+'<script src="'+COPY['src']+'" data-counter-site="simon5530" defer></script>'+chr(10)
checked=0
for path in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines():
    if Path(path).suffix not in {'.html','.css','.png','.js','.svg','.webp','.jpg'}:continue
    expected=old(path)
    if path in HOMES:
        value=expected.decode()
        if path.startswith('rallypaw/'):
            value=replace_once(value,'</body></html>',footer(path)+'</body></html>')
        else:
            prefix,existing=value.split('<div id="site-statistics"',1)
            assert existing.count('<script ')==1 and existing.endswith('</body></html>'+chr(10))
            value=prefix+footer(path)+'</body></html>'+chr(10)
        expected=value.encode()
        raw=(ROOT/path).read_text()
        assert raw.count('id="portfolio-view-count"')==1 and raw.count('<script ')==1,path
        assert '2026-12-11' in COPY[HOMES[path]] and '2026-12-19' in COPY[HOMES[path]]
    elif path in POLICIES:
        value=expected.decode();zh='zh-Hant' in path
        before='本靜態網站不含分析程式、廣告、表單、外部字型或應用程式 Cookie。' if zh else 'This static website includes no analytics script, advertising, form, external font or application cookie.'
        value=replace_once(value,before,POLICIES[path])
        value=replace_once(value,'修訂日期：2026 年 12 月 17 日' if zh else 'Updated December 17, 2026','修訂日期：2026 年 12 月 19 日' if zh else 'Updated December 19, 2026')
        expected=value.encode()
        assert 'Global Privacy Control' in value and 'Do Not Track' in value and 'TelemetryDeck' in value
        assert '<script' not in value,path
    elif path=='portfolio-counter.js':
        value=expected.decode()
        for before,after in [('Shared homepage pageview counter.','Shared portfolio + RallyPaw homepage pageview counter.'),('No requests from previews, child pages, frames, or automated verification.','Only the four authorized homepages; no preview, child-page, frame or automated requests.'),("!['/', '/en/'].includes(location.pathname)","!['/', '/en/', '/rallypaw/', '/rallypaw/zh-Hant/'].includes(location.pathname)"),('One shared bucket for the two homepages only.','Keep the existing shared bucket and historical total; four homepages only.'),("t: 'Portfolio homepages'","t: 'Portfolio + RallyPaw homepages'")]:
            value=replace_once(value,before,after)
        expected=value.encode()
    assert (ROOT/path).read_bytes()==expected,('Out-of-scope public change',path)
    checked+=1
js=(ROOT/'portfolio-counter.js').read_text()
for forbidden in ['localStorage.','sessionStorage.','document.cookie','innerHTML','eval(','document.referrer','location.search']:
    assert forbidden not in js,forbidden
for required in ["const path = '/portfolio-home'","credentials: 'omit'","referrerPolicy: 'no-referrer'",'navigator.globalPrivacyControl',"navigator.doNotTrack === '1'",'navigator.webdriver','window.self !== window.top']:
    assert required in js,required
# Existing general validator stays strict: only expand the exact route set and
# script cache version, without touching any other source check.
expected=old('verify_site.py').decode().replace('"src": "/portfolio-counter.js"','"src": "/portfolio-counter.js?v=20261219"').replace('{ROOT/"index.html", ROOT/"en/index.html"}','{ROOT/"index.html", ROOT/"en/index.html", ROOT/"rallypaw/index.html", ROOT/"rallypaw/zh-Hant/index.html"}')
assert (ROOT/'verify_site.py').read_text()==expected,'General validator changed beyond exact counter allowance'
print(f'PASS four shared homepages, original bucket, dates, privacy guards; {checked} public files exact to scoped published baseline')
