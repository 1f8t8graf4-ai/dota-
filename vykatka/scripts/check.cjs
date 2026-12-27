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
const run=vm.createContext({THREE:require('../dist/assets/three.min.js'),document,window,history:{replaceState(){}},innerWidth:width,innerHeight:height+74,location:{hash:''},console:logs,setTimeout,clearTimeout,localStorage:{getItem(k){return this[k]},setItem(k,v){this[k]=v}},matchMedia:()=>({matches:true}),devicePixelRatio:1,IntersectionObserver:class{observe(){}},ResizeObserver:class{observe(){}},requestAnimationFrame:cb=>{call=cb;return 1},cancelAnimationFrame(){}})
window.scrollTo=()=>{}
const exec=(code)=>vm.runInContext(code,run)
for(let sc of all('script'))if(!sc.src.includes('three.min'))exec(fs.readFileSync(sc.src,'utf-8'))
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
still('initial')
log(width,all('.callout').map(b=>[b.textContent,b.style.display,b.style.transform]));
const hit=s=>{assert.ok($(s),s);$(s).click()}
const go=s=>{run.location.hash='#'+s;exec('route()')}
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
