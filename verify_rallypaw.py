"""Dependency-free draft checks. Not legal, rendering or deployed-site proof."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
ROOT=Path(__file__).resolve().parent
SITE=ROOT/'rallypaw'
class Page(HTMLParser):
 def __init__(self, allow_counter=False):
  super().__init__(); self.links=[]; self.ids=[]; self.h1=0; self.allow_counter=allow_counter; self.scripts=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  assert tag not in {'iframe','form','input'},tag
  if tag=='script':
   assert self.allow_counter and a=={'src':'/portfolio-counter.js?v=20261219','data-counter-site':'simon5530','defer':None},a
   self.scripts.append(a)
  assert not any(k.startswith('on') for k in a),'handler'
  self.h1+=tag=='h1'
  if 'id' in a:self.ids.append(a['id'])
  for k in ['href','src']:
   if k in a:self.links.append(a[k])
pages=list(SITE.rglob('*.html'));assert len(pages)==6
for p in pages:
 t=p.read_text(); a=Page(allow_counter=p in {SITE/'index.html',SITE/'zh-Hant/index.html'});a.feed(t)
 assert len(a.scripts)==(1 if a.allow_counter else 0),p
 assert a.h1==1 and len(a.ids)==len(set(a.ids)),p
 assert 'viewport' in t and 'index,follow' in t,p
 assert 'Unpublished draft' not in t and '未發布草稿' not in t,p
 assert 'pending owner confirmation' not in t and '發布前待核實' not in t,p
 if p.parent.name=='privacy':
  assert 'SHANG LUN HUANG' in t and 'e34034069@gmail.com' in t,p
  assert ('no in-app server-data deletion feature' in t) or ('App 內目前沒有服務端資料刪除功能' in t),p
 assert 'Count every rally. Every rally counts.' in t,p
 for link in a.links:
  u=urlsplit(link);assert u.scheme in ('','https','mailto'),link
  if u.scheme:continue
  target=(ROOT/u.path.lstrip('/')) if u.path else p
  if target.is_dir():target=target/'index.html'
  assert target.is_file(),(p,link)
  if u.fragment:
   b=Page(allow_counter=target in {SITE/'index.html',SITE/'zh-Hant/index.html'});b.feed(target.read_text());assert unquote(u.fragment) in b.ids,(p,link)
 print('PASS',p.relative_to(ROOT),'structure, local links, anchors, exact homepage-only counter allowance')
css=(SITE/'site.css').read_text()
defs=dict(re.findall(r'(--[\w-]+)\s*:\s*([^;}]+)',css))
refs=set(re.findall(r'var\((--[\w-]+)\)',css));assert refs<=defs.keys(),refs-defs.keys()
def check(k,seen):
 assert k not in seen,'token cycle'
 for child in re.findall(r'var\((--[\w-]+)\)',defs[k]):check(child,seen|{k})
for k in defs:check(k,set())
assert 'focus-visible' in css and 'prefers-reduced-motion' in css and '100vw' not in css
assert '@import' not in css and 'url(' not in css
# WCAG contrast for actual declared text/background combinations.
def lum(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 rgb=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
 return sum(x*w for x,w in zip(rgb,[.2126,.7152,.0722]))
for fg,bg in [('cream','navy'),('muted','navy'),('lime','navy'),('orange','navy'),('navy','lime'),('cream','surface')]:
 x,y=sorted([lum(defs['--'+fg]),lum(defs['--'+bg])]);ratio=(y+.05)/(x+.05)
 assert ratio>=4.5,(fg,bg,ratio)
 print('PASS contrast',fg,bg,round(ratio,2))
print('PASS tokens resolved, no cycles, focus/reduced-motion source guards')
