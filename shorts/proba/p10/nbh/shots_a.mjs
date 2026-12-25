// Руки nightB целиком (nbh/arms.py): запись, где c2arm клала руку, и сборка кадра с готовыми руками.
// node nbh/shots_a.mjs <клип> <стиль> <папка> 10.6,11.6 (или FR=312:405) → <t>.png и <t>.json (все вызовы c2arm).
// DRAW=1 — старые руки тоже рисуются («было»). SPR=1 (+P10A=<папка спрайтов arms.py>) — вместо старых рук рисуем готовые:
// одна картинка на человека, в его координатах, после стола (рука лежит на столе и закрывает бок торса).
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require(process.env.PW||'/opt/node-tools/node_modules/playwright');
const here=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),shorts=path.resolve(here,'../..'),fonts=path.resolve(shorts,'../tools/tt_demo_fonts');
const MAP=[['/f/',fonts],['/s/',shorts],['/a/',process.env.P10A||''],['/',here]];
const MIME={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2','.ttf':'font/ttf','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.json':'application/json'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);
  for(const [p,d] of MAP){if(!d||!u.startsWith(p))continue;const f=path.join(d,u.slice(p.length));
    if(!f.startsWith(d)||!fs.existsSync(f)||fs.statSync(f).isDirectory())break;
    r.writeHead(200,{'content-type':MIME[path.extname(f).toLowerCase()]||'application/octet-stream'});fs.createReadStream(f).pipe(r);return;}
  r.writeHead(404);r.end();});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));
const port=srv.address().port,[clip,style,out,list]=process.argv.slice(2);
const br=await chromium.launch({args:['--disable-web-security']});
const pg=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
pg.on('console',m=>{if(m.type()==='error')console.log('console:',m.text());});pg.on('pageerror',e=>console.log('pageerror:',e.message));
await pg.goto(`http://127.0.0.1:${port}/stage.html?clip=${clip}&style=${style}${process.env.QX||''}`);
await pg.waitForFunction(()=>window.READY!==undefined,null,{timeout:180000});
await pg.evaluate(ns=>{if(ns&&window.c1subs)window.c1subs=function(){};},!!process.env.NOSUB);
// запись: каждая c2arm — кто, стол, цель кисти H, покой R, цвета, матрица холста. DRAW=1 — старые руки тоже рисуются
await pg.evaluate(draw=>{window.__H=[];const oa=window.c2arm;
  window.c2arm=function(c,S,F,ty,k,H,cl,R){const m=c.getTransform(),who=(F.sk||'p').replace('#','');
    window.__H.push({kind:'arm',who,k,ty,H:H?{...H}:null,R:{...R,w:[...R.w]},cl:{...cl},F:{...F},m:[m.a,m.b,m.c,m.d,m.e,m.f]});
    const sp=(window.__SP||[]).find(e=>e.who===who);
    if(sp){if(!sp.done&&sp.img){c.drawImage(sp.img,sp.x,sp.y,sp.w,sp.h);sp.done=1;}return;}
    if(draw)return oa.apply(this,arguments);};},!!process.env.DRAW);
fs.mkdirSync(out,{recursive:true});
const items=process.env.FR?(()=>{const [a,b]=process.env.FR.split(':').map(Number);return Array.from({length:b-a},(_,k)=>[a+k,'f'+String(a+k).padStart(4,'0')]);})():list.split(',').map(s=>[Math.round(+s*30),(+s).toFixed(2)]);
for(const [i,tag] of items){
  let sp=[];if(process.env.SPR){const f=path.join(process.env.P10A,tag+'.json');if(fs.existsSync(f))sp=JSON.parse(fs.readFileSync(f,'utf8'));}
  const d=await pg.evaluate(async([i,sp])=>{window.__H=[];
    window.__SP=await Promise.all(sp.map(async e=>{const im=new Image();im.src='/a/'+e.file+'?'+Date.now();await im.decode().catch(()=>{});return {img:im,who:e.who,x:e.x,y:e.y,w:e.w,h:e.h};}));
    if(window.PRE)await window.PRE(i);window.F(i);return {img:document.getElementById('c').toDataURL('image/png'),H:window.__H};},[i,sp]);
  fs.writeFileSync(path.join(out,`${tag}.png`),Buffer.from(d.img.split(',')[1],'base64'));
  if(!process.env.SPR)fs.writeFileSync(path.join(out,`${tag}.json`),JSON.stringify(d.H,null,1));}
await br.close();srv.close();
