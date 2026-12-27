const gameBook={
 flight:['Сквозь кольца','mig','Проведи МиГ через 10 колец. Подведи нос к центру каждого кольца.','Веди мышью, пальцем или стрелками.','10 колец'],
 range:['Танковый биатлон','t64','Попади в 8 движущихся мишеней. Цель движется, пока снаряд летит. Выстрели чуть впереди неё.','Веди прицел мышью или пальцем. Выстрел по кнопке или пробелу.','8 мишеней'],
 guess:['Чей силуэт?','ka','Узнай восемь машин по контуру. После ответа увидишь характерную деталь.','Выбери название под силуэтом.','8 машин']
};
function recordFor(id,score=0){
 try{
   const key='vykatka-score-'+id,record=Number(localStorage.getItem(key))||0;
   if(score>record)localStorage.setItem(key,score);
   return Math.max(score,record)
 }catch{return score}
}
function renderGames(){
 $('#challenges').innerHTML=Object.entries(gameBook).map(([id,[title,pic,tip,,length]])=>'<a class="machineCard" href="#play-'+id+'"><small>'+length+'<span>Рекорд · '+recordFor(id)+'</span></small><img alt="" src="'+pictureFor(pic)+'"><strong>'+title+'</strong><p>'+tip+'</p><div class="bottomLine">Играть<i>↗</i></div></a>').join('');
 $('#trainingLinks').innerHTML=tasks.map(([name,seq],i)=>'<a class="row" href="#lesson-'+i+'"><strong>'+name+'</strong><span>'+seq.join(' → ')+'</span></a>').join('')
}
function scramble(a){let b=a.slice();for(let i=b.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[b[i],b[j]]=[b[j],b[i]]}return b}
function play(kind){
 const root=$('#game'),[title,pic,tip,keysHelp]=gameBook[kind],flight=kind==='flight',quiz=kind==='guess',count=flight?10:8;
 root.innerHTML='<canvas id="surface" aria-label="'+title+'"></canvas><div id="gameHead"><a class="escape" href="#games" aria-label="Выйти на полигон">×</a><div><b>'+title+'</b><span id="tally"></span></div><button id="pause" aria-label="Пауза">Ⅱ</button></div><div id="quiz" hidden></div><div class="signal" aria-live="polite"></div><button id="trigger" class="burn" hidden>Огонь</button><div id="gameCard"></div>';
 const cv=$('#surface'),c=cv.getContext('2d'),card=$('#gameCard'),tally=$('#tally'),flash=$('.signal'),questions=$('#quiz'),fire=$('#trigger'),pause=$('#pause');
 const player=document.createElement('img');
 if(!quiz)player.src=pictureFor('play-'+pic);
 let W=1,H=1,scale=1,raf,mode='intro',time=0,last=0,score=0,round=0,tx=0,ty=0,x=0,y=0,roll=0,fx=-2,delay=0,bullet,drift=0,keysDown={},order;
 let recoil=-2;
 let rand=311,noise=()=>((rand=Math.imul(48271,rand)>>>0)/4294967296);
 const forest=Array.from({length:246},()=>[noise(),noise(),noise()]);
 const clouds=Array.from({length:23},()=>[noise(),noise(),noise()]);
 const confine=(q,max=1)=>Math.min(max,Math.max(-max,q));
 function updateTally(){
   tally.textContent='Этап '+Math.min(round+1,count)+' / '+count+'   ·   Очки '+score;
   fire.hidden=flight||quiz||mode!=='play';pause.hidden=mode!=='play'||quiz
 }
 function showCard(heading,body,action){
   card.hidden=false;
   card.innerHTML='<div class="stamp"><span></span>Полигон / СССР</div><h2>'+heading+'</h2><p>'+body+'</p><button id="begin" class="burn">'+action+' <span>→</span></button><a href="#games">Все игры</a>';
   $('#begin').onclick=begin;updateTally()
 }
 function begin(){
   const resume=mode==='paused';
   if(!resume){
     time=score=round=roll=x=y=tx=ty=drift=0;fx=delay=recoil=-2;keysDown={};bullet=null;
     order=scramble(Object.keys(exhibits).filter(k=>k!=='engine'))
   }
   mode='play';last=0;card.hidden=true;flash.textContent='';updateTally();
   if(quiz)ask();else{cancelAnimationFrame(raf);raf=requestAnimationFrame(loop)}
 }
 function stop(){
   if(mode!=='play'||quiz)return;
   mode='paused';keysDown={};cancelAnimationFrame(raf);showCard('Пауза',keysHelp,'Продолжить')
 }
 pause.onclick=stop;
 function finish(){
   mode='end';questions.hidden=true;flash.textContent='';cancelAnimationFrame(raf);
   showCard(score+' из '+count,(score===count?'Без ошибок. ':'')+'Лучший результат в этом браузере — '+recordFor(kind,score)+'.','Ещё раз')
 }
 function ask(){
   if(round===count)return finish();
   const id=order[round],model=exhibits[id],options=scramble([id,...scramble(order.filter(k=>k!==id)).slice(0,2)]);
   questions.hidden=false;updateTally();
   questions.innerHTML='<img class="silhouette" src="'+pictureFor(id)+'" alt="Угадай машину"><div class="answers">'+options.map(k=>'<button data-answer="'+k+'">'+exhibits[k][1]+'</button>').join('')+'</div><div id="feedback"></div>';
   for(let b of all('[data-answer]'))b.onclick=()=>{
     const ok=b.dataset.answer===id;if(ok)score++;
     for(let q of all('[data-answer]')){q.disabled=true;if(q.dataset.answer===id)q.classList.add('right');else if(q===b)q.classList.add('wrong')}
     questions.querySelector('img').classList.remove('silhouette');
     $('#feedback').innerHTML='<p><b>'+(ok?'Верно. ':'Это ')+model[1]+'.</b> '+model[4]+'</p><button id="advance" class="burn">'+(round+1===count?'Итоги':'Дальше')+' →</button>';
     updateTally();$('#advance').onclick=()=>{round++;ask()}
   }
 }
 function position(e){
    if(mode!=='play'||quiz)return;
    const rect=cv.getBoundingClientRect();
    tx=confine(((e.clientX-rect.left)/rect.width-.5)/.398);
    ty=confine(((e.clientY-rect.top)/rect.height-(flight?.5:.566))/(flight?.29:.247))
 }
 cv.onpointerdown=e=>{if(cv.setPointerCapture)cv.setPointerCapture(e.pointerId);position(e)};
 cv.onpointermove=position;
 function fireShot(){
   if(mode!=='play'||time<delay||bullet||flight||quiz)return;
   bullet={x,y,end:time+.21};recoil=time;
 }
 fire.onclick=fireShot;
 function keyboard(e){
   if(e.code==='Escape'&&e.type==='keydown'){
     if(mode==='play'&&!quiz)stop();else go('games');return
   }
   if(!['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','KeyW','KeyS','KeyA','KeyD','Space'].includes(e.code))return;
   if(mode!=='play'||quiz)return;
   e.preventDefault();keysDown[e.code]=e.type==='keydown';
   if(e.code==='Space'&&!e.repeat&&keysDown.Space)fireShot()
 }
 function poly(coords,fill){
   c.fillStyle=fill;c.beginPath();for(let i=0;i<coords.length;i+=2)c.lineTo(coords[i],coords[i+1]);c.closePath();c.fill()
 }
 function dot(x,y,r,fill){c.fillStyle=fill;c.beginPath();c.arc(x,y,r,0,2*Math.PI);c.fill()}
 function line(x,y,a,b,color,width){c.beginPath();c.moveTo(x,y);c.lineTo(a,b);c.strokeStyle=color;c.lineWidth=width;c.stroke()}
 function sky(){
   const h=H*.507;
   const grad=c.createLinearGradient(0,0,0,H);
   ['#274a70','#5d94be','#e6ceaf','#a6b090','#617a57','#364831'].forEach((a,i)=>grad.addColorStop([0,.26,.48,.51,.72,1][i],a));
   c.fillStyle=grad;c.fillRect(0,0,W,H);
   let glow=c.createRadialGradient(W*.744,H*.264,0,W*.744,H*.264,W*.327);
   glow.addColorStop(0,'#fffae7ba');glow.addColorStop(1,'#ffda9800');c.fillStyle=glow;c.fillRect(0,0,W,H*.51);
   dot(W*.744,H*.264,scale*.042,'#fff6d8');
   for(let [a,b,z] of clouds){
      c.fillStyle='#fffbef26';c.beginPath();c.ellipse(a*W,(.1+.334*b)*H,W*z*.131,scale*.011,0,0,Math.PI*2);c.fill()
   }
   for(let i=0;i<4;i++){
     let p=[0,h];
     for(let j=0;j<=96;j++){
       let v=j/96,t=11*v+i*3.71+drift*.223;
       let high=(.054+.046*Math.cos(t)+.019*Math.sin(t*2.39)+.009*Math.cos(t*7)+.004*Math.cos(j*4))*(4-i)*.287*Math.min(1,.94*W/H+.13);
       p.push(v*W,h-H*(high+.045*(3-i)))
     }
     p.push(W,h);poly(p,['#a6b3be','#8498a2','#647f83','#4b6865'][i])
   }
   if(flight){
     const river=(q)=>W*(.54+.082*Math.sin(6/(q+.41)+time*.412)-drift*.15);
     const pos=mod=>mod-Math.floor(mod);
     for(let i=0;i<24;i++){
       let a=pos((i+time*2.8)/24),b=Math.min(1.13,a+.042);
       let y1=h+H*.5*a*a,y2=h+H*.5*b*b;
       for(let j=-5;j<6;j++){
         let col=['#84915e','#6d8753','#455f46','#a49a5e','#75845b','#506645'][Math.abs((i+3)*17+j*31)%6];
         poly([W*(.5+j*a*.32),y1,W*(.5+(j+1)*a*.32),y1,W*(.5+(j+1)*b*.32),y2,W*(.5+j*b*.32),y2],col)
       }
     }
     const field=[];
     for(let i=0;i<=80;i++){let k=i/80;field.push(river(k)-W*k*.079,h+H*k*.52)}
     for(let i=80;i>=0;i--){let k=i/80;field.push(river(k)+W*k*.079,h+H*k*.52)}
     poly(field,'#86b4c3');let mist=c.createLinearGradient(0,h,0,H);
     mist.addColorStop(0,'#e1e7d6cf');mist.addColorStop(1,'#a4bbc114');c.fillStyle=mist;c.fillRect(0,h,W,H-h)
   }else{
     for(let [a,b,z] of forest){
       let r=(.011+z*.047)*scale,xx=a*W,yy=h-.054*H+b*.08*H;
       poly([xx-r*.32,yy+r*.48,xx,yy-r,xx+r*.32,yy+r*.48],b>.54?'#344f42':'#526755')
     }
     for(let i=0;i<75;i++){
       let [u,v,z]=forest[i],k=.25+.75*v;
       line(W*u,H*(.58+.42*v),W*u+scale*.062*z*k,H*(.58+.42*v),'#e3ce9f24',scale*.003*k)
     }
     for(let i=0;i<13;i++)line(0,H*(.545+i*.04),W,H*(.546+i*.041),'#191d1833',scale*.003);
     for(let n=0;n<6;n++)line(W*(.22+n*.11),H*.55,W*(-.26+n*.306),H,'#ecdd9d4f',scale*.008)
   }
 }
 // Project consecutive gates on the optical axis. The near gate and the plane share coordinates at crossing.
 const path=n=>[.716*Math.sin(.53+n*1.444),.529*Math.sin(1.934+n*2.25)];
 function fly(){
   let interval=3.08;
   const tolerance=Math.max(.086*scale,24);
   for(let j=Math.min(count-1,round+3);j>=round;j--){
     let along=(j+1)*interval-time;
     let [a,b]=path(j),z=1/(1+Math.max(0,along)*.83),cx=W*(.5+a*.398*z),cy=H*(.5+b*.29*z),radius=(tolerance+12)*z;
     c.save();c.globalAlpha=confine(.29+z*1.6);c.lineWidth=(j===round?10:5)*z+1;
     c.strokeStyle=j===round?'#fd5915':'#e6f4f3';c.beginPath();c.arc(cx,cy,radius,0,Math.PI*2);c.stroke();
     c.strokeStyle='#fff4c9';c.setLineDash([.268*radius,.5174*radius]);c.stroke();c.restore();
     if(j===round){
       dot(cx,cy,3,'#fff');
       const hx=W*(.5+.398*a),hy=H*(.5+.29*b);
       line(cx,cy,hx,hy,'#ffead29c',1.8);
       dot(hx,hy,6,'#fff');dot(hx,hy,3.8,'#f45418')
     }
   }
   c.save();c.translate(W*(.5+.398*x),H*(.5+.29*y));c.rotate(roll);
   if(player.naturalWidth){
     const d=scale*.348;
     c.drawImage(player,-d*.5,-d*.388,d,d*.645);
     let flame=c.createRadialGradient(0,0,0,0,0,d*.055);
     flame.addColorStop(0,'#fff9cf');flame.addColorStop(.24,'#ffb83b');flame.addColorStop(.54,'#ec561dce');flame.addColorStop(1,'#fb651000');
     dot(0,0,d*.055,flame);
   }else{
   let s=scale*.00119;c.scale(s,s);
   // Rear projection of the player's swept-wing aircraft.
   for(let d of [-1,1]){
     c.save();c.scale(d,1);
     poly([0,-10,111,12,107,17,0,9],'#d2dce4');poly([0,5,109,14,107,19,0,12],'#48535a');
     poly([0,2,52,15,44,21,0,14],'#89959d');
     line(65,13,65,21,'#364145',3);
     c.restore()
   }
   poly([-5,0,-1,-50,4,-49,7,0],'#555e61');line(0,-39,0,-25,'#db3f22',4);
   dot(0,0,14,'#939c9e');dot(0,0,10,'#20272d');dot(0,0,6,'#ff811c');dot(0,0,3,'#fff9cf');
   }
   c.restore();
   if(time>=(round+1)*interval){let [a,b]=path(round);result(Math.hypot((a-x)*W*.398,(b-y)*H*.29)<tolerance)}
 }
 const goalAt=t=>[.802*Math.sin(t*(.61+round*.054)+round*2.31),.367+.281*Math.sin(round*4.22)];
 function result(ok){
   flash.textContent=ok?'+1 · '+(flight?'Пройдено':'Попадание'):'Мимо';fx=time;
   score+=Number(ok);round++;delay=time+.47;updateTally();
   if(round>=count)finish()
 }
 function shoot(){
   const d=Math.min(H*.415,scale*.68),kick=Math.max(0,1-(time-recoil)/.23),px=W*(.5+x*.136),py=H-d*.55+kick*d*.036;
   let mouthX=px, mouthY=py;
   if(player.naturalWidth){
      const theta=Math.atan2(W*(.5+x*.398)-px,Math.max(d*.3,H*(.434-y*.247)))*.56;
      c.save();c.translate(px,py+d*.39);c.rotate(theta);
      c.shadowColor='#182310a6';c.shadowBlur=d*.038;c.shadowOffsetX=-d*.024;
      c.drawImage(player,-d*.5,-d*.39,d,d*.645);
      c.restore();
      mouthX+=Math.sin(theta)*d*.39;mouthY+=d*.39*(1-Math.cos(theta));
      if(kick>0){
        const r=d*.29*kick,g=c.createRadialGradient(mouthX,mouthY,0,mouthX,mouthY,r);
        g.addColorStop(0,'#fffce2');g.addColorStop(.22,'#ffcd68c0');g.addColorStop(1,'#ffac1f00');dot(mouthX,mouthY,r,g)
      }
   }
   const [a,b]=goalAt(time),cx=W*(.5+.398*a),cy=H*(.566+.247*b),r=Math.max(22,scale*.058);
   if(time>delay){
     line(cx,cy,cx,cy+r*1.42,'#4e4734',r*.132);
     for(let j=5;j;j--)dot(cx,cy,r*j/5,j%2?'#f25920':'#fff7e2');
     if(bullet&&time>=bullet.end){
        let hit=Math.hypot((a-bullet.x)*W*.398,(b-bullet.y)*H*.247)<r;
        bullet=null;result(hit)
     }
   }
   if(bullet){let t=confine((bullet.end-time)/.21);const aimX=W*(.5+.398*bullet.x),aimY=H*(.566+.247*bullet.y);line(mouthX,mouthY,aimX,aimY,'#f8e69670',2);dot(mouthX*t+aimX*(1-t),mouthY*t+aimY*(1-t),4,'#fff7c0')}
   let X=W*(.5+x*.398),Y=H*(.566+y*.247);
   for(let i of [-1,1]){
     for(let j=1;j<=7;j++)line(X+j*i*12,Y-4,X+j*i*12,Y+4,'#101819',1.3);
     line(X+6*i,Y,X+104*i,Y,'#101819',1.5);line(X,Y+6*i,X,Y+56*i,'#101819',1.5)
   }
   dot(X,Y,2,'#fb541b')
 }
 function draw(){
   sky();if(flight)fly();else if(!quiz)shoot()
 }
 function loop(ts){
   if(mode!=='play')return;
   let dt=last?Math.max(0,Math.min(.06,(ts-last)/1000)):0;last=ts;time+=dt;
   const h=Number(!!(keysDown.ArrowRight||keysDown.KeyD))-Number(!!(keysDown.ArrowLeft||keysDown.KeyA)),v=Number(!!(keysDown.ArrowDown||keysDown.KeyS))-Number(!!(keysDown.ArrowUp||keysDown.KeyW));
   tx=confine(tx+h*dt*1.155);ty=confine(ty+v*dt*1.48);
   x+=(tx-x)*(1-Math.exp(-dt*12));y+=(ty-y)*(1-Math.exp(-dt*12));roll+=(-confine(x-tx)*.82-roll)*dt*6;drift=x;
   draw();
   if(time-fx>.64)flash.textContent='';
   if(mode==='play')raf=requestAnimationFrame(loop)
 }
 function size(){
   W=cv.clientWidth||innerWidth;H=cv.clientHeight||innerHeight;scale=Math.min(W,H);
   let d=Math.min(1.65,devicePixelRatio);cv.width=Math.round(W*d);cv.height=Math.round(H*d);c.setTransform(d,0,0,d,0,0);
   if(mode==='intro'||mode==='paused')draw()
 }
 const events=[['keydown',keyboard],['keyup',keyboard],['blur',stop],['resize',size]];
 for(let [e,fn] of events)window.addEventListener(e,fn);
 player.onload=()=>{if(mode==='intro')draw()};
 size();showCard(title,tip+' '+(flight?'Белая точка на конце линии показывает, куда сместится кольцо. ':'')+keysHelp,'Начать');
 return ()=>{player.onload=null;cancelAnimationFrame(raf);for(let [e,fn] of events)window.removeEventListener(e,fn);root.replaceChildren()}
}
