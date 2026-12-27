const fs=require("fs"),{parseHTML}=require('linkedom'),vm=require('vm'), assert=require("node:assert/strict"), {createCanvas}=require('@napi-rs/canvas');
process.chdir('dist')
const {document,window}=parseHTML(fs.readFileSync('index.html','utf-8'))
const width=+process.argv[2]||1440,height=+process.argv[3]||826;
const log=console.log;
const el=window.HTMLElement.prototype;
el.scrollIntoView=()=>{}
el.showModal=function(){this.open=true}
el.close=function(){this.open=false}
const child=document.createElement.bind(document);
document.createElement=(n,...a)=> n==='canvas'?createCanvas(4,4):child(n,...a)
const frameBuffer=createCanvas(width,height);
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)]
let canvas=$('#flight');canvas.getContext=m=>m==='2d'?frameBuffer.getContext('2d'):null;
canvas.getBoundingClientRect=()=>({top:0,left:0})
let scene=$('.scene');scene.clientWidth=width;scene.clientHeight=height;
Object.defineProperty(el,'offsetWidth',{get(){return this.textContent.length*8.15}})
Object.defineProperty(el,'offsetHeight',{get(){return 30}})
Object.defineProperty(window.HTMLSelectElement.prototype,'value',{get(){return this.firstElementChild.value}})
let call,err=[],logs={log,warn:console.warn,error:e=>{err.push(e);console.error(e)}}
// A valid toolbar alone is insufficient. Verify the actual model transforms on every frame.
const run=vm.createContext({THREE:require('../dist/assets/three.min.js'),document,window,history:{replaceState(){}},innerWidth:width,innerHeight:height+74,location:{hash:'#su-25'},console:logs,setTimeout,clearTimeout,localStorage:{getItem(k){return this[k]},setItem(k,v){this[k]=v}},matchMedia:()=>({matches:true}),devicePixelRatio:1,IntersectionObserver:class{observe(){}},ResizeObserver:class{observe(){}},requestAnimationFrame:cb=>{call=cb;return 1},cancelAnimationFrame(){}})
window.scrollTo=()=>{}
const exec=(code)=>vm.runInContext(code,run)
for(let sc of all('script'))if(!sc.src.includes('three.min'))exec(fs.readFileSync(sc.src,'utf-8'))
exec(`const checkedCPU=renderCPU;
 renderCPU=(ctx,root,...args)=>{
    let count=0;root.updateMatrixWorld(true);
    root.traverseVisible(o=>{if(o.isMesh){
      if(!o.matrixWorld.elements.every(Number.isFinite))throw Error('Non-finite pose for '+machine+' '+o.parent.name)
      count++
    }});
    if(!count)throw Error('Invisible model '+machine);
    return checkedCPU(ctx,root,...args)
 }`)
const dir=process.env.QA_DIR||'..';
function still(name){
 call(1024);
 assert(!err.length);
 if(name&&process.env.QA_DIR){
  const c=createCanvas(width,height),g=c.getContext('2d');
  g.fillStyle=name==='xray'?'#15202b':'#f5f6f5';g.fillRect(0,0,width,height);g.drawImage(frameBuffer,0,0);
  fs.writeFileSync(dir+'/'+width+name+'.jpg',c.toBuffer('image/jpeg',90))
 }
}
const hit=s=>{assert.ok($(s),s);$(s).click()}
const go=s=>{run.location.hash='#'+s;exec('route()')}
if(!process.argv.includes('--games')){
still('initial')
log(width,all('.callout').map(b=>[b.textContent,b.style.display,b.style.transform]));
assert(exec('view'))
assert.equal(all('#slots button').length,10)
for(let i=0;i<4;i++){hit('[data-preset="'+i+'"]');assert(exec('!weights(kit).error'));assert(exec('kit.every((id,i)=>id===-1||AIR.stores[id][2].includes(i+1))'))}
for(let i=0;i<10;i++){hit('[data-slot="'+i+'"]');assert(!$('#diff').innerHTML.includes('undefined'))}
hit('[data-preset="0"]')
for(let id of ['cut','xray','parts','draft']){go(id);still(id);if(id==='xray'){hit('[data-system="engine"]');still('engines')}}
for(let i=0;i<23;i++){go('item-'+i);assert(!$('#part').hidden);assert($('#part h3').textContent);if(i===11)still('bomb')}
for(let id of exec('Object.keys(guide)')){go('unit-'+id);hit('#more');assert(!panelError())}
function panelError(){return /undefined|NaN/.test($('#part').textContent)}
go('paint');still('return')
for(let id=0;id<23;id++){
 exec('slot=AIR.stores['+id+'][2][0]-1;kit=Array(10).fill(-1);kit[slot]='+id+';loadUI()')
 let check=$('[data-practice-load]');
 assert.equal(check.hidden,id===20);
 assert(all('[data-versus]').every(b=>exec('AIR.stores['+b.dataset.versus+'][2].includes(slot+1)')));
 if(id===20)continue
 hit('[data-practice-load]');
 const label=exec('shorts['+id+']')
 assert.equal($('#inside h2').textContent,label)
 hit('#inside [data-train]')
 assert.equal($('#inside h2').textContent,label)
 if(id===22)assert(!$('#practice').textContent.includes('Х-25МЛ'))
 go('weapons')
}
hit('[data-preset="0"]')
assert.equal(all('[data-versus]').length,3)
assert.equal($('[data-versus]').dataset.versus,'3')
assert($('.pairing').textContent.includes('Х-25МЛ'))
hit('[data-slot="2"]')
assert($('.pairing').textContent.includes('Х-29Л'))
assert.equal($('[data-versus]').dataset.versus,'17')
for(let i=0;i<6;i++){go('lessons');hit('[data-demo="'+i+'"]');hit('[data-train="'+i+'"]');for(let k of exec('tasks['+i+'][1]'))hit('[data-press="'+k+'"]');assert($('#practice').textContent.includes('Готово'))}
for(let id of exec('Object.keys(modalPages)')){go(id);assert($('#inside h2'));assert(!$('#inside').textContent.includes('undefined'))}
go('su-25');canvas.onpointerdown&&exec('view.reset()');still()
for(let i of exec('Object.keys(mech)')){exec('view.toggle("'+i+'")');still();exec('view.toggle("'+i+'")')}
log('OK')
if(process.argv.includes('--museum')){
  go('home')
  assert.equal(all('#collection a').length,9);
  go('catalog')
  assert.equal(all('#modelResults a').length+all('#vehicleList a').length,428)
  $('#find').value='шилка';$('#find').oninput();assert.equal(all('#modelResults a').length,1)
  $('#find').value='грач';$('#find').oninput();assert.equal(all('#modelResults a').length,1)
  for(let id of ['t64','mig','engine','zsu','bmp','btr','ka','t72']){
     go('machine/'+id);still(id)
     assert.equal(exec('machine'),id)
     assert(exec('view.parts().every(k=>component(machine,k))'))
     for(let k of exec('view.parts()')){
         go('machine/'+id+'/part/'+k)
         assert(!$('#part').hidden,k+' empty')
         hit('#more');assert(!panelError(),k)
         hit('[data-solo]');assert(exec('view.isSeparate()'));
         if(k==='rack'&&['t64','t72'].includes(id)){
            hit('#part [data-mech=cycle]');still(id+'rack')
         }
         hit('[data-solo]');assert(!exec('view.isSeparate()'))
     }
     for(let m of ['cut','xray','parts','draft']){
        go('machine/'+id+'/'+m)
        if(width<500)still(id+m)
     }
     go('machine/'+id);
     for(let m of exec('Object.keys(mechanismsFor(machine))'))exec('view.toggle("'+m+'")')
     still()
     log(id,exec('view.parts().length'))
  }
  for(let i=0;i<20;i++)go(i%2?'machine/mig':'machine/t64')
  go('su-25');still()
  go('games');go('lesson-2');assert.equal(exec('currentPage'),'training');hit('#dismiss')
  assert.equal(exec('returnAddress'),'#games')
  go('armory');assert.equal(all('.armLinks a').length,8);hit('#dismiss')
}
}
if(process.argv.includes('--museum')||process.argv.includes('--games'))checkGames().catch(e=>{console.error(e);process.exitCode=1});
async function checkGames(){
  const {loadImage}=require('@napi-rs/canvas');
  let gameCanvas=createCanvas(width,height);
  run.innerHeight=height;
  const make=document.createElement;
  let sprite;
  document.createElement=(n,...a)=>n==='img'&&sprite?sprite:make(n,...a);
  Object.getPrototypeOf(canvas).getContext=function(){return gameCanvas.getContext('2d')}
  window.HTMLElement.prototype.getBoundingClientRect=function(){return {width,height,left:0,top:0}}
  for(let id of ['flight','range','guess']){
    sprite=undefined;
    if(id!=='guess'){
       const path='assets/show-play-'+(id==='flight'?'mig':'t64')+'.webp';
       sprite=await loadImage(fs.readFileSync(path));
       Object.defineProperty(sprite,'src',{get(){return path},set(v){assert.equal(v,path)}})
    }
    go('games');go('play-'+id);assert.equal(exec('currentPage'),'game')
    assert($('#begin'));hit('#begin')
    if(id==='guess'){
       for(let i=0;i<8;i++){
          let mid=$('#quiz img').src.split('show-')[1].split('.')[0];hit('[data-answer="'+mid+'"]');hit('#advance')
       }
    }else{
       hit('#pause');assert.equal($('#gameCard h2').textContent,'Пауза');hit('#begin');
       for(let i=0;i<555;i++){
          if(id==='flight'){
             let gate=Number($('#tally').textContent.split(' ')[1])-1;
             $('#surface').onpointermove({clientX:width*(.5+.398*.716*Math.sin(.53+gate*1.444)),clientY:height*(.5+.29*.529*Math.sin(1.934+gate*2.25))});
          }else{
             let turn=Number($('#tally').textContent.split(' ')[1])-1;
             let a=.802*Math.sin((i*.06+.3)*(.61+turn*.054)+turn*2.31),b=.367+.281*Math.sin(turn*4.22);
             $('#surface').onpointermove({clientX:width*(.5+.398*a),clientY:height*(.566+.247*b)});
          }
          call(1000+i*60)
          if(i===17&&process.env.QA_DIR)fs.writeFileSync(dir+'/'+width+id+'.jpg',gameCanvas.toBuffer('image/jpeg',90))
          if(id==='range'&&i%19===15)hit('#trigger')
          if(!$('#gameCard').hidden)break
       }
    }
    assert(!$('#gameCard').hidden,id)
    log(id,$('#gameCard h2').textContent)
    const n=exec('recordFor("'+id+'")');
    if(id==='range')assert(n>=6);else assert.equal(n,id==='guess'?8:10);
    hit('#begin');go('games');assert.equal(exec('recordFor("'+id+'")'),n)
  }
  assert(!err.length)
  log('MUSEUM OK')
}
