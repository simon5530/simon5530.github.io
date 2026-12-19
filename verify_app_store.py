"""Offline launch-link regressions; QR decoding and rendering checked separately."""
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parent
URL = 'https://apps.apple.com/tw/app/rallypaw%E5%8C%B9%E5%85%8B%E7%90%83%E5%A4%A5%E4%BC%B4/id6844888401'
QR = '/rallypaw/assets/app-store-qr.png'
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.apple=[]; self.qr=[]; self.anchors=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='a':
            self.anchors.append(a.get('href'))
            if 'apps.apple.com' in a.get('href',''): self.apple.append(a['href'])
        if tag=='img' and a.get('src')==QR:
            self.qr.append(a)
            assert self.anchors[-1]==URL, 'QR must be clickable to the same destination'
    def handle_endtag(self, tag):
        if tag=='a': self.anchors.pop()
for name in ['index.html','en/index.html','rallypaw/index.html','rallypaw/zh-Hant/index.html']:
    text=(ROOT/name).read_text(); p=Page(); p.feed(text)
    assert len(p.apple)>=2 and set(p.apple)=={URL}, name
    assert len(p.qr)==1 and p.qr[0].get('alt') and p.qr[0]['width']=='376', name
    assert 'Available on iOS' in text, name
    for stale in ['Not yet on the public App Store','Preparing the first release','preparing its first release','尚未於 App Store','首次發布準備中','正準備首次發布']:
        assert stale not in text, (name,stale)
    print('PASS download CTA + linked accessible local QR + current availability:',name)
for name in ['rallypaw/support/index.html','rallypaw/zh-Hant/support/index.html']:
    p=Page();p.feed((ROOT/name).read_text());assert p.apple and set(p.apple)=={URL},name
    print('PASS official download FAQ:',name)
assert (ROOT/QR.lstrip('/')).read_bytes().startswith(bytes([137,80,78,71,13,10,26,10]))
print('PASS local PNG asset; no third-party QR service or redirect')
