function createViewer(el,onPart,initial="su"){
 const stage=el.closest('.stage'),canvas=el.querySelector('canvas'),notes=el.querySelector('.notes');
 function build(key){
    if(key==='su'){let plane=aircraft();loadStores(plane,kit);return plane}
    return batch(key==='mig'?interceptor():key==='engine'?turbine(factory(),true):key==='ka'?rotorcraft():armor(key))
 }
 let keyId=initial,f=build(initial);
 const scene=new T.Scene,cam=new T.OrthographicCamera(-1,1,1,-1,.1,120),ray=new T.Raycaster;
 const base=plinth(),key=lights(scene),clip=new T.Plane(V(0,0,-1),0);
 scene.add(f.root,base);
 let solo=false,isolate=null,Web,ctx,buf,mode=0,stopped=false,visible=true,start=true,stamp=0,previous=0,selected=null,filter='',cut=0,amount=.52,labels=true,req=0,lastPaint=0,low=innerWidth<700,lines=new T.Group;
 let W=1,H=1,spin=0,rate=0,down=null,didDrag=false;
 let targets={gear:false,control:false,flaps:false,engine:false,canopy:false,brake:false};
 let state={},spots=[],pickables=[],list=[],used=new Set();
 const neutral=()=>({yaw:keyId==='engine'?-.47:keyId==='mig'?-.84:-.63,el:isGround(keyId)?.298:.257,mag:keyId==='engine'?1.26:1,center:isGround(keyId)?V(-.56,.092,0):V(),explode:0});
 function setBase(){
   base.children.slice(-3).forEach(o=>o.visible=keyId==='su');
   base.scale.setScalar(1);
   f.root.userData.display=keyId
 }
 setBase();
 let now=neutral(),goal=neutral();
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const activate=()=>{if(!req&&!stopped&&visible)req=requestAnimationFrame(paint)};
 const dataOf=o=>{while(o&&!o.userData.id)o=o.parent;return o};
 function init(){
    try{
      const gl=canvas.getContext('webgl2',{alpha:true,antialias:true,premultipliedAlpha:true});
      if(!gl)throw Error('WebGL2');
      Web=new T.WebGLRenderer({canvas,context:gl,alpha:true,antialias:true});
      Web.localClippingEnabled=true;Web.shadowMap.enabled=true;Web.shadowMap.type=T.PCFSoftShadowMap;
    } catch(e){
      ctx=canvas.getContext('2d');if(!ctx)throw e;buf=makeCanvas(1,1)
    }
 }
 function resize(){
    W=el.clientWidth||1;H=el.clientHeight||1;
    let dpr=Math.min(devicePixelRatio,low?1.38:1.75);
    if(Web){Web.setPixelRatio(dpr);Web.setSize(W,H,false)}
    else {canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr)}
    activate()
 }
 function redrawParts(){
    list=[];pickables=[];lines.clear();
    f.root.traverse(o=>{
      if(!o.isMesh)return;
      if(!o.userData.orig)o.userData.orig=o.material;
      let p=dataOf(o);list.push([o,p]);pickables.push(o);used.add(o.userData.orig)
    });
    let groups=[['canopy','Фонарь',[-3.97,.955,.24],-1,-1],['intake','Двигатель',[-2.284,.063,1.24],-1,1],['wing','Крыло',[.859,.445,4.18],1,-1],['store','Р-60М',[.7,-.27,6.34],1,1]];
    
    if(keyId!=='su'){
       const which=isGround(keyId)?['barrel','running','turret',keyId==='zsu'?'dish':'hatch']:keyId==='ka'?['canopy','rotor','wing','fin']:keyId==='engine'?['rotor','cover','hot']:['radar','canopy','wing','fin'];
       f.root.updateMatrixWorld(true);
       groups=which.map((id,n)=>{
         let p=f.parts.find(p=>p.name===id);
         return [id,component(keyId,id)[0],p?new T.Box3().setFromObject(p).getCenter(V()).toArray():[0,0,0],1,n%2?1:-1]
       })
    }
    spots=groups.map(([id,text,pos,s,t])=>{
      let p=f.parts.find(p=>p.name===id&&(id!='store'||p.userData.slot===0));
      if(!p)return null;
      let pt=V(...pos);
      let button=document.createElement('button');button.className='callout';button.textContent=id==='store'?shorts[p.userData.store]:text;
      button.onclick=()=>select(p,pt);
      let line=document.createElementNS('http://www.w3.org/2000/svg','svg');
      line.innerHTML='<path fill="none" stroke="currentColor"/><circle r="4" fill="#ef5b23" stroke="white" stroke-width="1.5"/>';
      return {p,pt,button,line,s,t}
    }).filter(Boolean);
    notes.replaceChildren(...spots.flatMap(k=>[k.line,k.button]));
    apply()
 }
 let accents=new Map;
 function material(k,fn){if(!accents.has(k))accents.set(k,fn());return accents.get(k)}
 function apply(){
   stage.dataset.mode=mode;
   base.visible=mode===0;
   lines.visible=mode===1;
   let lit=!!selected;
   for(let [o,p] of list){
     let {system,skin}=p.userData, orig=o.userData.orig;
     o.visible=!solo||p===selected;
     let act=lit&&!isolate&&p===selected,ghost=mode===3&&(skin||!!filter&&filter!==system);
     if(solo){
       o.material=orig;if(o.userData.outline)o.userData.outline.visible=false;continue
     }
     if(act)o.material=material('select',()=>new T.MeshPhongMaterial({color:0xff853c,emissive:0x7d2c06,side:T.DoubleSide}));
     else if(mode===3){
       o.material=material(ghost?'glass':system,()=>new T.MeshPhongMaterial({color:ghost?0x9fc6dc:colors[system],transparent:!!ghost,opacity:ghost?.095:1,emissive:ghost?0:colors[system],emissiveIntensity:.3,depthWrite:!ghost,side:ghost?T.FrontSide:T.DoubleSide}))
     }else if(mode===1){
       o.material=material('paper',()=>new T.MeshBasicMaterial({color:0xf1f6f7,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1,side:T.DoubleSide}));
       if(Web&&!o.userData.outline){
         let edge=new T.LineSegments(new T.EdgesGeometry(o.geometry,18),material('ink',()=>new T.LineBasicMaterial({color:0x215174})));
         edge.raycast=()=>{};o.add(edge);o.userData.outline=edge
       }
     }else o.material=orig;
     if(o.userData.outline)o.userData.outline.visible=mode===1;
     if(mode===2&&skin&&!act){
       o.material=material('cut'+orig.uuid,()=>orig.clone())
     }
     let planes=mode===2&&skin?[clip]:null;
     if(!!o.material.clippingPlanes!==!!planes){o.material.clippingPlanes=planes;o.material.needsUpdate=true}
     o.castShadow=mode===0&&!orig.transparent;
   }
   activate()
 }
 function changeMode(n){
   mode=n;filter='';amount=.52;clip.constant=cut=-.17;
   reset();goal.explode=mode===4?amount:0;
   if(mode===2||mode===3){goal.yaw=-.28;goal.el=.157}
   if(mode===1){goal.yaw=0;goal.el=1.566}
   if(mode===4){goal.yaw=keyId==='engine'?-.29:-.7;goal.el=.39}
   apply()
 }
 function range(v){amount=v;if(mode===2)clip.constant=cut=7.44*(1-2*v);else goal.explode=v;activate()}
 function exhibit(id){
   reset();changeMode(0);
   let temp=factory();temp.mounts=[temp.part('pylon','weapons')];temp.mounts[0].userData.slot=0;
   loadStores(temp,[id]);isolate=temp.mounts[0].children[0];
   f.root.visible=false;scene.add(isolate);isolate.updateMatrixWorld();
   goal.center.copy(cen(isolate));goal.yaw=-.38;goal.el=.265;goal.mag=id<=1?4.75:id===20?3.12:id===22?2.99:id===11||id>11&&id<17?4.26:3.28;
   selected=isolate;onPart(isolate,true);apply()
 }
 function reset(focus=null){
   if(isolate){
     let tex=new Set;scene.remove(isolate);isolate.traverse(o=>{if(o.isMesh){o.geometry.dispose();tex.add(o.material)}});
     tex.forEach(m=>m.dispose());isolate=null;f.root.visible=true
   }
   solo=false;selected=null;goal=neutral();goal.explode=mode===4?amount:0;
   now.yaw=((now.yaw+pi)%(2*pi)+2*pi)%(2*pi)-pi;
   if(focus)goal.center.copy(focus);
   onPart(null);apply()
 }
 const cen=p=>new T.Box3().setFromObject(p).getCenter(V());
 function select(p,pt,focus=false){
   if(!p)return;
   solo=false;selected=p;let c=pt||cen(p);
   goal.center.copy(c);
   let w=new T.Box3().setFromObject(p).getSize(V()).length();
   goal.mag=Math.min(focus?6:4,Math.max(1.34,8.35/Math.max(1,w)));
   if(p.name==='engine'||p.name==='rotor'){goal.yaw=-.47;goal.el=.19}
   if(p.name==='store'&&mode===0)goal.el=-.27;
   onPart(p);apply()
 }
 function separate(){
   if(!selected||isolate)return false;
   solo=!solo;
   let bounds=new T.Box3().setFromObject(selected);
   let size=bounds.getSize(V()).length();
   goal.center.copy(bounds.getCenter(V()));
   goal.mag=solo?T.MathUtils.clamp((W<=750?12:9.6)/Math.max(size,.12),.7,9):Math.min(4,Math.max(1.34,8.35/Math.max(1,size)));
   apply();return solo
 }
 function toggle(name){
   targets[name]=!targets[name];activate();return targets[name]
 }
 function axes(){
   let x=Math.cos(now.el),t=now.center;
   cam.position.set(Math.sin(now.yaw)*x,Math.sin(now.el),Math.cos(now.yaw)*x).multiplyScalar(36).add(t);
   cam.lookAt(t);
   let small=W<=750,available=H-(small?245:184);
   let span=Math.max(small?16.8:17.65,(mode===1?15.6:8.71)*W/Math.max(218,available));
   if(isGround(keyId))span=Math.max(16.6,(mode===1?10:7.85)*W/Math.max(260,available));
   if(keyId==='engine')span=Math.max(17,7.88*W/Math.max(260,available));
   if(mode===4)span*=1+now.explode*(keyId==='engine'?1.25:.595);
   let w=span/now.mag,h=w*H/W;
   let dx=selected&&W>750?Math.min(.185,195/W)*w:0;
   let dy=(selected&&W<=750?-.132:small?.012:.006)*h;
   if(mode!==0&&!selected)dy=(mode===3&&W<=750?-.061:-.02)*h;
   cam.left=-w/2+dx;cam.right=w/2+dx;cam.top=h/2+dy;cam.bottom=-h/2+dy;
   cam.updateProjectionMatrix();cam.updateMatrixWorld();
   base.visible=mode===0&&keyId!=='engine'&&now.el>.045&&!targets.gear&&!selected;
 }
 function annotate(){
   notes.hidden=!(labels&&mode===0&&!selected&&now.mag<1.6&&now.el>-.15&&now.el<1.1&&!targets.canopy);
   if(notes.hidden)return;
   let placed=[],compact=W<660;
   for(let {p,pt,button,line,s,t} of spots){
     let v=pt.clone().project(cam),x=(v.x+1)*W/2,y=(1-v.y)*H/2;
     let side=x>W*.5?1:-1;
     let w=button.offsetWidth,h=button.offsetHeight;
     let X=Math.min(W-w-(compact?14:84),Math.max(compact?12:40,x+side*(compact?30:67)-(side<0?w:0)));
     let Y=y+t*(compact?67:Math.min(96,H*.107))-h/2;
     if(p.name==='intake')Y+=compact?35:26;
     if(p.name==='canopy'&&keyId==='su')Y-=compact?34:49;
     if(p.name==='wing'&&keyId==='su')Y-=compact?43:53;
     let hide=Y<((X<W*.42)?(compact?143:154):72)||Y>H-(compact?102:118)||placed.some(([a,b])=>Math.abs(X-a)<w+21&&Math.abs(Y-b)<33)||compact&&p.name==='store'||Math.abs(x-X)>w+192||x<0||x>W||Math.abs(now.yaw+.63)>1.05;
     line.style.display=button.style.display=hide?'none':'block';
     if(hide)continue;
     placed.push([X,Y]);button.style.transform='translate('+X+'px,'+Y+'px)';
     let ex=side<0?X+w+5:X-5,ey=Y+h/2;
     line.firstChild.setAttribute('d','M'+x+' '+y+' L'+(ex-side*19)+' '+ey+' H'+ex);
     line.lastChild.setAttribute('cx',x);line.lastChild.setAttribute('cy',y);
     ray.setFromCamera(v,cam);let hit=ray.intersectObjects(pickables,false)[0];
     let op=hit&&hit.point.distanceTo(pt)>.65?.34:1;button.style.opacity=line.style.opacity=op
   }
 }
 function paint(ts){
   req=0;if(!visible||stopped)return;
   let dt=Math.min(.085,Math.max(.001,(ts-previous)*.001));previous=ts;
   let k=reduced.matches||start?1:1-Math.exp(-dt*17),moving=false;
   function step(x,y){if(Math.abs(x-y)<.0008)return y;moving=true;return x+(y-x)*k}
   for(let key of ['yaw','el','mag','explode'])now[key]=step(now[key],goal[key]);
   for(let axis of ['x','y','z'])now.center[axis]=step(now.center[axis],goal.center[axis]);
   for(let name in targets)state[name]=step(state[name]||0,+targets[name]);
   for(let {name,g,axis,max} of f.actuators)g.rotation[axis]=max*(state[name]??0);
   if(f.carousel)f.carousel.rotation.y=(state.cycle||0)*f.slotAngle;
   if(f.turn)f.turn.rotation.y=(state.turn||0)*1.084;
   if(f.recoil&&kick>0){kick=Math.max(0,kick-dt*2.7);for(let o of f.recoil)o.position.x=Math.sin(kick*pi)*.318;moving=true}
   if(state.engine>.01){
     spin+=dt*state.engine*7;for(let g of f.rotors)g.rotation[g.userData.axis||'x']=spin*(g.userData.dir||1)*(isGround(keyId)?.32:1);moving=!!f.rotors.length||moving;
   }
   for(let p of f.parts)p.position.copy(p.userData.base).addScaledVector(p.userData.delta,now.explode);
   axes();f.root.updateMatrixWorld();
   if(Web){
     Web.shadowMap.autoUpdate=!low||!moving||start;Web.render(scene,cam)
   }else{
     let scale=Math.min(canvas.width/W,(moving||down)?590/W:1580/W);
     buf.width=Math.round(W*scale);buf.height=Math.round(H*scale);
     renderCPU(buf.getContext('2d'),isolate||f.root,cam,solo?0:mode,isolate||solo?null:selected,solo?'':filter,cut,moving,base.visible);
     ctx.clearRect(0,0,canvas.width,canvas.height);ctx.drawImage(buf,0,0,canvas.width,canvas.height)
   }
   annotate();stage.classList.add('ready');start=false;
   if(moving)activate()
 }
 const zoom=k=>{goal.mag=T.MathUtils.clamp(goal.mag*k,.62,9);activate()};
 function point(ev,focus=false){if(isolate||solo){if(focus)zoom(1.3);return}
    let b=canvas.getBoundingClientRect();ray.setFromCamera({x:(ev.clientX-b.left)/W*2-1,y:1-(ev.clientY-b.top)/H*2},cam);
    let hit=ray.intersectObjects(pickables,false).find(a=>{
      let p=dataOf(a.object).userData;
      return !(mode===2&&p.skin&&a.point.z>cut||mode===3&&(p.skin||filter&&p.system!==filter))
    });
    if(hit)select(dataOf(hit.object),hit.point,focus);
    else if(selected)reset()
 }
 const touches=new Map;let pinch;
 const gap=()=>{let [a,b]=[...touches.values()];return Math.hypot(a[0]-b[0],a[1]-b[1])};
 canvas.onpointerdown=e=>{
    canvas.setPointerCapture(e.pointerId);touches.set(e.pointerId,[e.clientX,e.clientY]);didDrag=false;
    down=[e.clientX,e.clientY,goal.yaw,goal.el];if(touches.size===2)pinch=[gap(),goal.mag]
 };
 canvas.onpointermove=e=>{
   if(!touches.has(e.pointerId)||!down)return;
   touches.set(e.pointerId,[e.clientX,e.clientY]);
   if(touches.size>1){goal.mag=pinch[1];zoom(gap()/Math.max(1,pinch[0]));didDrag=true;return}
   let dx=e.clientX-down[0],dy=e.clientY-down[1];
   if(Math.hypot(dx,dy)>4)didDrag=true;
   if(!didDrag)return;
   goal.yaw=down[2]-dx*5.87/W;goal.el=T.MathUtils.clamp(down[3]+dy*4/H,-1.567,1.567);activate()
 };
 let tap=0;
 canvas.onpointerup=e=>{
   if(!didDrag&&down){point(e,performance.now()-tap<300);tap=performance.now()}
   down=null;touches.delete(e.pointerId);activate()
 };
 canvas.onpointercancel=e=>{down=null;touches.delete(e.pointerId)};
 
 canvas.addEventListener('wheel',e=>{if(e.ctrlKey){e.preventDefault();zoom(Math.exp(-e.deltaY*.005))}},{passive:false});
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();stopped=true;stage.classList.remove('ready');notes.hidden=true});
 canvas.addEventListener('webglcontextrestored',()=>{
   stopped=false;start=true;f.root.traverse(o=>{if(o.isMesh){o.material.needsUpdate=true;if(o.material.map)o.material.map.needsUpdate=true}});resize();apply()
 });
 let kick=0;
 function swap(next){
   if(next===keyId){resize();return}
   const incoming=build(next);
   reset();scene.remove(f.root);
   f.root.traverse(o=>{o.geometry?.dispose();if(o.material)used.add(o.material)});
   for(let m of [...used,...accents.values()]){m.map?.dispose();m.dispose()}
   used.clear();accents.clear();
   f=incoming;keyId=next;scene.add(f.root);
   setBase();state={};kick=0;spin=0;mode=0;filter='';start=true;
   for(let k in targets)targets[k]=false;
   now=neutral();goal=neutral();labels=true;
   redrawParts();resize()
 }
 init();resize();redrawParts();
 const ro=new ResizeObserver(resize);ro.observe(el);
 const io=new IntersectionObserver(([e])=>{visible=e.isIntersecting;if(visible)activate()});io.observe(el);
 window.addEventListener('pagehide',e=>{
    if(e.persisted)return;stopped=true;ro.disconnect();io.disconnect();cancelAnimationFrame(req);
    scene.traverse(o=>{o.geometry?.dispose();if(o.material)used.add(o.material)});
    for(let m of [...used,...accents.values()]){m.map?.dispose();m.dispose()}Web?.dispose()
 });
 return {zoom,exhibit,reset,changeMode,toggle,range,targets,swap,separate,isSeparate:()=>solo,
   fire(){kick=1;activate()},
   parts(){return [...new Set(f.parts.map(p=>p.name))]},
   systems(){return [...new Set(f.parts.map(p=>p.userData.system))]},
   system(s){filter=s;apply()},labels(){labels=!labels;activate();return labels},
   focus(id){select(f.parts.find(p=>p.name===id))},
   stores(a){if(keyId==='su'){loadStores(f,a);redrawParts()}},
   under(){reset();goal.el=-.62},
   engine(){changeMode(3);filter='engine';apply();select(f.parts.find(p=>p.name==='engine'))},
   slot(i){let p=f.mounts[i];select(p.children.find(o=>o.isGroup)||p)}
 }
}
