// «Завтра» · пять секунд начала в декабрьском рисунке (canvas, всё кодом).
// node render.mjs <папка кадров>                 — 150 кадров 1080×1920, 30 к/с (NW потоков, по умолчанию 3)
// node render.mjs <папка> shots 0.2,2.5,…       — отдельные кадры по времени
// Корни: / — эта папка, /f/ — tools/tt_demo_fonts (Montserrat, OFL).
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require(process.env.PW||'/opt/node-tools/node_modules/playwright');
const here=path.dirname(fileURLToPath(import.meta.url));
const fonts=path.resolve(here,'../../../../../tools/tt_demo_fonts');
const MAP=[['/f/',fonts],['/',here]];
const MIME={'.html':'text/html','.js':'text/javascript','.ttf':'font/ttf','.png':'image/png','.jpg':'image/jpeg'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);
  for(const [p,d] of MAP){if(!u.startsWith(p))continue;const f=path.join(d,u.slice(p.length));
    if(!f.startsWith(d)||!fs.existsSync(f)||fs.statSync(f).isDirectory())break;
    r.writeHead(200,{'content-type':MIME[path.extname(f).toLowerCase()]||'application/octet-stream'});fs.createReadStream(f).pipe(r);return;}
  r.writeHead(404);r.end();});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));
const port=srv.address().port,[out,mode,list]=process.argv.slice(2);
const N=+(process.env.N||150),NW=+(process.env.NW||3),FPS=30;
const br=await chromium.launch();
async function page(){const pg=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  pg.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log('console:',m.text());});
  pg.on('pageerror',e=>console.log('pageerror:',e.message));
  await pg.goto(`http://127.0.0.1:${port}/index.html`);
  await pg.waitForFunction(()=>window.READY!==undefined,null,{timeout:120000});
  if(await pg.evaluate(()=>window.READY)!==true)throw new Error('не загрузилось');return pg;}
async function grab(pg,i,file){const d=await pg.evaluate(i=>{window.F(i);return document.getElementById('c').toDataURL('image/png');},i);
  fs.writeFileSync(file,Buffer.from(d.split(',')[1],'base64'));}
const t0=Date.now();fs.mkdirSync(out,{recursive:true});
if(mode==='shots'){const pg=await page();
  for(const s of list.split(',')){const t=+s;await grab(pg,Math.round(t*FPS),path.join(out,`t${t.toFixed(2).padStart(5,'0')}.png`));}}
else{const pages=await Promise.all(Array.from({length:NW},page));let done=0;
  await Promise.all(pages.map(async(pg,w)=>{for(let i=w;i<N;i+=NW){const f=path.join(out,`${String(i+1).padStart(4,'0')}.png`);
    if(fs.existsSync(f))continue;await grab(pg,i,f);if(++done%25===0)process.stdout.write(done+' ');}}));}
console.log(`\nготово за ${((Date.now()-t0)/1000).toFixed(1)} с`);
await br.close();srv.close();
