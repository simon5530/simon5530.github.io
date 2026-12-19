import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const src=fs.readFileSync(new URL('./portfolio-counter.js',import.meta.url),'utf8');
async function run(opts={}) {
 const calls=[],pixels=[],out={textContent:'Loading'},listeners={};
 const window={};window.self=window;window.top=opts.frame?{}:window;
 const document={currentScript:{dataset:{counterSite:opts.site??'simon5530'}},getElementById:()=>out,documentElement:{lang:opts.lang??'en'},visibilityState:opts.hidden?'hidden':'visible',addEventListener:(k,v)=>listeners[k]=v,removeEventListener:(k)=>delete listeners[k]};
 const navigator={webdriver:!!opts.bot,globalPrivacyControl:!!opts.gpc,doNotTrack:opts.dnt?'1':'0'};
 const context={window,document,navigator,location:{hostname:opts.host??'simon5530.github.io',pathname:opts.path??'/'},Image:class{set src(u){pixels.push(u)}},URLSearchParams,AbortSignal,fetch:async(u,o)=>{if(u.includes('/count?')){pixels.push(u);assert.equal(o.credentials,'omit');assert.equal(o.mode,'no-cors');assert.equal(o.referrerPolicy,'no-referrer');return {};}calls.push({u,o});if(opts.fail)throw Error('network');return {ok:!(opts.status>=400),status:opts.status??200,json:async()=>({count:opts.count??'1,234'})}}};
 vm.runInNewContext(src,context);await new Promise(setImmediate);
 return {calls,pixels,out,document,listeners};
}
let n=0;
const routes=['/','/en/','/rallypaw/','/rallypaw/zh-Hant/'];
const en=await run({path:'/en/'});
for(const path of routes){const r=await run({path,lang:path==='/en/'||path==='/rallypaw/'?'en':'zh-Hant'});assert.equal(r.pixels.length,1);assert.equal(r.calls.length,1);assert.equal(r.pixels[0].split('&rnd=')[0],en.pixels[0].split('&rnd=')[0]);assert.equal(r.out.textContent,'1,234');assert.equal(new URL(r.pixels[0]).searchParams.get('p'),'/portfolio-home');n++;
 for(const privacy of [{gpc:true},{dnt:true}]){const privateView=await run({path,...privacy});assert.equal(privateView.pixels.length,0);assert.equal(privateView.out.textContent,'1,234');n++;}}
for(const opts of [{host:'127.0.0.1'},{host:'preview.example.com'},{path:'/resume/'},{path:'/en/resume/'},{path:'/rallypaw/support/'},{path:'/rallypaw/privacy/'},{path:'/rallypaw/zh-Hant/support/'},{path:'/rallypaw/zh-Hant/privacy/'},{path:'/rallypaw/other/'},{path:'/rallypaw'},{bot:true},{frame:true}]){let r=await run(opts);assert.equal(r.calls.length,0);assert.equal(r.pixels.length,0);n++;}
assert.equal((await run({gpc:true})).pixels.length,0);n++;
assert.equal((await run({dnt:true})).pixels.length,0);n++;
assert.equal((await run({fail:true,lang:'zh-Hant'})).out.textContent,'暫時無法取得');n++;
assert.equal((await run({count:'<script>alert(1)</script>'})).out.textContent,'Unavailable');n++;
assert.equal((await run({site:'bad.evil/path'})).calls.length,0);n++;
assert.equal((await run({status:404,count:'0'})).out.textContent,'0');n++;
assert.equal((await run({status:404,count:'123'})).out.textContent,'Unavailable');n++;
assert.equal((await run({status:403,count:'0'})).out.textContent,'Unavailable');n++;
let hidden=await run({hidden:true});assert.equal(hidden.pixels.length,0);hidden.document.visibilityState='visible';hidden.listeners.visibilitychange();await new Promise(setImmediate);assert.equal(hidden.pixels.length,1);assert.equal(hidden.listeners.visibilitychange,undefined);n++;
const query=new URL(en.pixels[0]).searchParams;assert.deepEqual([...query.keys()],['p','t','ns','rnd']);assert.equal(query.get('ns'),'1');assert.equal(en.calls[0].o.credentials,'omit');assert.equal(en.calls[0].o.referrerPolicy,'no-referrer');n++;
console.log('PASS '+n+' mocked counter checks; zero real analytics requests');
