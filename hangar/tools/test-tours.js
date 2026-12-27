// настоящими руками: мышь и кнопки, каждый шаг экскурсии. node tools/test-tours.js radar 860 640 [3-9]
const {chromium}=require('playwright');(async()=>{const [,,k,w,h,only]=process.argv,[A,Z]=(only||'0-99').split('-').map(Number);const b=await chromium.launch();const c=await b.newContext({viewport:{width:+w,height:+h}});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message.slice(0,300)+(e.stack||'').split('\n')[1]));
await p.goto('http://127.0.0.1:8140/#l/'+k);await p.waitForFunction('window.__g&&__g.info',{timeout:15000});await p.waitForTimeout(400);console.log('tall',await p.evaluate(()=>{const e=document.querySelector('.tut');return e.offsetHeight}));
const G=(f,a)=>p.evaluate(f,a),won=async(t=60)=>{for(let i=0;i<t;i++){if((await G(()=>__g.info())).won)return true;await p.waitForTimeout(100)}return false};
const mp=k=>G(k=>{const t=__g.byId(k),q=__g.mp(t.x,t.y);return [q.x,q.y,t.x,t.y,t.h]},k),ps=n=>G(n=>{const q=__g.pos(n);return q&&[q.x+q.w/2,q.y+q.h/2]},n);
const go=n=>G(n=>__g.set(n-1),n),out=[];const T=async(n,name,f)=>{if(n<A||n>Z)return;await go(n);await p.waitForTimeout(250);await f();out.push(name+': '+(await won()?'да':'НЕТ '+JSON.stringify(await G(()=>{const S=__g.S;return [S.m,S.sel&&S.sel.k,S.lock&&S.lock.k,S.spun,S.ntc,S.nt,S.me.h]}))))};
const drag=async(k,pts)=>{const a=await mp(k);await p.mouse.move(a[0],a[1]);await p.mouse.down();for(const q of pts){const z=await G(q=>{const r=__g.mp(q[0],q[1]);return [r.x,r.y]},q);await p.mouse.move(z[0],z[1],{steps:6});await p.waitForTimeout(120)}await p.mouse.up()};
if(k==='radar'){
await T(3,'потаскать',()=>drag('a',[[0,6],[2,34]]));await T(5,'за край',()=>drag('a',[[20,14],[17,3]]));
await T(6,'окно',async()=>{for(let i=0;i<3;i++){await p.click('.gk [data-k=zone]');await p.waitForTimeout(400)}});
await T(7,'высота',async()=>{for(let i=0;i<6;i++){await p.click('.gk [data-k=up]');await p.waitForTimeout(300)}});
await T(8,'враг',async()=>{await p.waitForTimeout(1600);const q=await ps('t:a');await p.mouse.click(q[0],q[1])});
await T(9,'выбор',async()=>{await p.waitForTimeout(1800);for(let i=0;i<4;i++){if(await G(()=>__g.S.sel&&__g.S.sel.k==='b'))break;await p.keyboard.press('t');await p.waitForTimeout(300)}});
await T(10,'захват',async()=>{await p.waitForTimeout(1600);const q=await ps('title');await p.mouse.move(q[0],q[1]);await p.mouse.click(q[0],q[1],{button:'middle'})});
await T(11,'пуск',async()=>{await p.keyboard.press(' ');await p.waitForTimeout(200);console.log('рано:',await p.textContent('.tuq'));await p.waitForFunction(()=>Math.hypot(__g.S.T[0].x,__g.S.T[0].y)<14,{timeout:20000});await p.keyboard.press(' ')});
await T(15,'БВБ',async()=>{await p.keyboard.press('b');for(let i=0;i<50;i++){const a=await mp('a');await p.mouse.move(a[0],a[1]);await p.waitForTimeout(60);if(await G(()=>__g.S.lock))break}});
await T(16,'нотч',async()=>{const a=await mp('a');await p.mouse.move(a[0],a[1]+8);await p.mouse.down();await p.mouse.move(a[0]+50,a[1],{steps:8});await p.waitForTimeout(3200);await p.mouse.up()});
if(Z>=17)await go(17);for(const q of Z<17?[]:['t:f1','t:a','km','el','lz','title']){await p.waitForTimeout(1900);const z=await ps(q);if(!z){out.push('нет места '+q);continue}await p.mouse.click(z[0],z[1]);await p.waitForTimeout(150);out.push(q+' → '+(await p.textContent('.tuq')));await p.waitForTimeout(2000)}
}else{
await T(1,'крутить',async()=>{const o=await G(()=>{const q=__g.mp(0,0);return [q.x,q.y]});for(let i=0;i<70;i++){const a=i*.35;await p.mouse.move(o[0]+Math.sin(a)*90,o[1]-Math.cos(a)*90);await p.waitForTimeout(70)}});
await T(8,'боком',async()=>{const o=await G(()=>{const q=__g.mp(0,0);return [q.x,q.y]}),a=(12+90)*Math.PI/180;await p.mouse.move(o[0]+Math.sin(a)*100,o[1]-Math.cos(a)*100);await p.waitForTimeout(3400)});
await go(10);for(const q of [1,1,2,0,1]){await p.waitForTimeout(400);await p.click('.tch [data-o="'+(q===1?0:1)+'"]');await p.waitForTimeout(200);const bad=await p.textContent('.tuq');await p.click('.tch [data-o="'+q+'"]');await p.waitForTimeout(150);out.push(bad.slice(0,24)+' → '+(await p.textContent('.tuq')));await p.waitForTimeout(2000)}}
await p.waitForTimeout(700);out.push('конец: '+(await p.textContent('.tov')).slice(0,70)+' done='+(await G(()=>localStorage.getItem('vk3_done'))));console.log(out.join('\n'));console.log(er.join('\n')||'без ошибок');await b.close()})();
