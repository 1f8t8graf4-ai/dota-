const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');const http=require('http'),path=require('path');
const dir=__dirname;const V=path.join(dir,'../../../vendor/three147/');for(const f of ['three.min.js','GLTFLoader.js'])if(!fs.existsSync(path.join(dir,f)))fs.copyFileSync(V+f,path.join(dir,f));
if(!fs.existsSync(path.join(dir,'Xbot.glb')))require('child_process').execSync('curl -sSL -o '+path.join(dir,'Xbot.glb')+' https://raw.githubusercontent.com/mrdoob/three.js/r147/examples/models/gltf/Xbot.glb');const srv=http.createServer((q,r)=>{const f=path.join(dir,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(8771,async()=>{
 const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await br.newPage();p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('E:',e.message));
 await p.goto('http://127.0.0.1:8771/page.html');await p.waitForFunction('window.DONE',null,{timeout:240000});
 const err=await p.evaluate('window.ERR');if(err){console.log(err);}
 const S=await p.evaluate('window.SHOTS')||[];fs.mkdirSync(dir+'/out',{recursive:true});const meta=[];
 for(const s of S){fs.writeFileSync(dir+'/out/'+s.name+'.png',Buffer.from(s.url.split(',')[1],'base64'));delete s.url;meta.push(s);}
 fs.writeFileSync(dir+'/out/meta.json',JSON.stringify(meta));console.log('shots',S.length);await br.close();srv.close();});
