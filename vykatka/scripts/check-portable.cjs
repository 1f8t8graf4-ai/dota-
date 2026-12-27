// Exercise the final HTML from a clean home page with no external asset loader.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const {parseHTML}=require('linkedom'),{createCanvas}=require('@napi-rs/canvas');
const {window,document}=parseHTML(fs.readFileSync(process.argv[2],'utf8'));
const all=q=>[...document.querySelectorAll(q)],one=q=>document.querySelector(q);
const el=window.HTMLElement.prototype;
el.showModal=function(){this.open=true};el.close=function(){this.open=false};
window.scrollTo=el.scrollIntoView=()=>{};
const create=document.createElement.bind(document);
document.createElement=(n,...a)=>n==='canvas'?createCanvas(4,4):create(n,...a);
const frame=createCanvas(390,750);let draw;
one('#flight').getContext=k=>k==='2d'?frame.getContext('2d'):null;
one('.scene').clientWidth=390;one('.scene').clientHeight=750;
let errors=[];
const sandbox=vm.createContext({window,document,location:{hash:''},history:{replaceState(){}},console:{log(){},warn(){},error:e=>errors.push(e)},innerWidth:390,innerHeight:812,devicePixelRatio:1,matchMedia:()=>({matches:true}),IntersectionObserver:class{observe(){}},ResizeObserver:class{observe(){}},setTimeout,clearTimeout,requestAnimationFrame:cb=>{draw=cb;return 1},cancelAnimationFrame(){}});
const exec=src=>vm.runInContext(src,sandbox);
for(const node of all('script')){assert(!node.src);exec(node.textContent)}
const route=id=>{sandbox.location.hash='#'+id;exec('route()')};
function assets(){
 for(const i of all('img'))assert(i.getAttribute('src').startsWith('data:image/'),i.alt);
 assert.deepEqual(errors,[]);
}
assert.equal(exec('currentPage'),'museum');
assert.equal(all('#collection a').length,9);
assert.equal(Object.keys(window.localPictures).length,11);
for(let i=0;i<4;i++){exec('jumpTour('+i+')');assets()}
route('catalog');assert.equal(all('#vehicleList a').length,420);one('#models').click();
assert.equal(all('#modelResults a').length,8);assert.equal(all('#vehicleList a').length,0);
route('games');assert.equal(all('#challenges a').length,3);assets();
for(let id of ['machine/t64/part/rack','machine/t72/part/rack','machine/ka','su-25','machine/mig']){
 route(id);draw(1000);
 assert(one('.stage').classList.contains('ready'));
 if(id.endsWith('/rack')){one('[data-solo]').click();draw(1050);assert(exec('view.isSeparate()'))}
 assets()
}
route('keys');assert(all('.bindLine').length);route('armory');assets();
console.log('Portable HTML OK');
