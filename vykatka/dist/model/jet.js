// Axis X runs aft, Y up. Camera coordinates are common to all exhibits.
function turbine(f,solo=false){
 const {part,rod,box,tube,group,metal,rotors}=f,blue=metal(0x46525b,75),titanium=metal(0xbab9ad,94),hot=metal(0x79624f,55);
 const core=part('motor','engine',[0,1.56,0]),case1=part('cover','engine',[0,1.2,-1.7],true),burn=part('comb','fuel',[.7,-.6,1.8]);
 const fan=part('rotor','engine',[-1.85,0,0]),spool=group(fan);rotors.push(spool);
 const shell=(p,m,x,d,r,s=r)=>rod(p,m,[x,0,0],[x+d,0,0],r,s,42,true);
 let n=solo?9:5;
 rod(spool,blue,[-2.65,0,0],[2.14,0,0],.07,.119);
 rod(spool,titanium,[-2.77,0,0],[-2.29,0,0],.01,.26,36);
 for(let i=0;i<n;i++){
   let x=-2.31+i*(1.9/n),r=.535-i*.016;
   rod(spool,i%2?hot:blue,[x,0,0],[x+.117,0,0],.254,.26,28);
   for(let j=0;j<(solo?32:17);j++){
     let blade=group(spool,[x+.038,0,0]);blade.rotation.x=2*pi*j/(solo?32:17)+i*.23;
     box(blade,j%3?titanium:blue,[.118,r-.224,.019],[0,(.224+r)/2,0],[.12,.64,.04])
   }
 }
 for(let [x,d,r,s] of [[-2.47,.38,.56,.58],[-2.09,1.72,.58,.506],[-.37,.33,.51,.6],[-.04,1.1,.604,.545],[1.06,1.22,.55,.524],[2.28,.28,.524,.43]]){
   shell(case1,x>1?hot:blue,x,d,r,s);
   shell(case1,titanium,x,.04,r+.02);
   if(solo)for(let i=0;i<36;i++){let bolt=group(case1,[x,0,0]);bolt.rotation.x=i*pi/18;rod(bolt,titanium,[0,r,0],[0,r+.04,0],.02,.02,6)}
 }
 for(let i=0;i<14;i++){
   let o=group(burn);o.rotation.x=i*pi/7;
   rod(o,hot,[-.28,.329,0],[.94,.34,0],.075,.061,12);
   box(o,titanium,[.135,.09,.08],[-.11,.344,0]);
   if(solo){
     let p=group(case1);p.rotation.x=i*pi/7;
     tube(p,i%3?titanium:0xa27b48,[[-1.78,.57,0],[-1.5,.638,0],[-.55,.624,-.07],[.1,.666,0],[.7,.63,.1],[1.1,.55,.12]],.017);
     box(p,blue,[.37,.119,.16],[-1.34,.59,0]);box(p,hot,[.05,.094,.19],[.71,.59,.063])
   }
 }
 for(let i=0;i<28;i++){
   let o=group(core);o.rotation.x=pi*i/14;
   box(o,i%2?blue:hot,[.57,.03,.107],[2.29,.477,0],[0,0,-.16])
 }
 if(solo){
   const turbine=part('hot','engine',[1.1,0,-.7]);
   const fan2=group(turbine);rotors.push(fan2);
   for(let k=0;k<4;k++){
     let x=1.05+k*.225;
     rod(fan2,blue,[x,0,0],[x+.126,0,0],.28,.316,38);
     for(let j=0;j<36;j++){
       let blade=group(fan2,[x+.06,0,0]);blade.rotation.x=j*pi/18+.334*k;
       box(blade,k%2?hot:titanium,[.135,.24,.021],[0,.387,0],[.12,.54,-.068])
     }
   }
   for(let x of [-2.48,-1.34,-.32,.19,.66,1.04,1.51,1.98]){
     let r=x>1.3?.54:x<-.9?.589:.62;
     for(let i=0;i<32;i++){
       let h=group(turbine,[x,0,0]);h.rotation.x=i*pi/16;
       box(h,i%3?titanium:blue,[.069,.05,.13],[0,r,0]);
       rod(h,blue,[0,r,0],[0,r+.04,0],.019,.02,6)
     }
   }
   for(let j=0;j<13;j++){
     let h=group(turbine);h.rotation.x=1.128+j*.31;
     tube(h,[0xa97b43,titanium,blue][j%3],[[-2.15,.571,0],[-1.88,.647,.04],[-.65,.65,.11],[.1,.715,.13],[.72,.69,0],[1.61,.62,0],[2.14,.47,0]],j%3?.016:.024);
     box(h,blue,[.41,.128,.145],[-.43,.616,.093]);
     for(let u=0;u<4;u++)box(h,titanium,[.034,.06,.139],[-.59+u*.098,.669,.091])
   }
   shell(turbine,hot,1.93,.36,.427,.444);
   for(let p of f.parts){p.scale.setScalar(2.28);p.userData.delta.multiplyScalar(2.1)}
 }else for(let p of [core,case1,fan,burn]){p.position.x=2.74;p.userData.base.x=2.74}
 return f
}
function interceptor(){
 const f=factory(),{part,rod,ball,box,tube,metal,loft,star,foil,group,hinge}=f;
 let hull=part('body','airframe',[0,1.66,0],true),tail=part('fin','airframe',[.55,2.4,0],true);
 const gray=metal(0x909a9f,55),coal=0x23282d,rubber=0x151920,chrome=metal(0xd0d5d6,84),jade=0x155f51,
 body=coat('body',23,true),wing=coat('wing',42,true),fin=coat('fin',96,true);
 loft(hull,body,[[-6.36,.51,.53],[-5.63,.536,.563],[-4.8,.58,.625],[-3.57,.656,.719],[-2.3,.704,.77],[-1.03,.723,.78],[.82,.73,.789],[2,.695,.74],[3.93,.638,.675],[5.11,.592,.58],[5.8,.559,.533]],.94,56);
 loft(hull,gray,[[-3.63,.32,.34,.57],[-2.04,.45,.362,.683],[.8,.437,.34,.703],[2.86,.312,.27,.68],[5,.061,.14,.56]]);
 let cone=part('radar','avionics',[-1.42,0,0]);
 rod(cone,coal,[-6.36,0,0],[-5.91,0,0],.504,.477,44,true);
 rod(cone,0x0d1113,[-5.87,0,0],[-5.91,0,0],.51,.515,40);
 rod(cone,chrome,[-6.39,0,0],[-6.309,0,0],.535,.538,54,true);
 rod(cone,jade,[-7.117,0,0],[-5.88,0,0],.009,.448,42);
 for(let i=0;i<3;i++)rod(cone,i===1?chrome:0x464d51,[-7.9+i*.73,.67-i*.035,.1],[-7.17+i*.73,.635-i*.035,.10],.017+i*.01,.019+i*.01);
 let seat=part('seat','pilot',[-.7,1.65,0]),cap=part('canopy','pilot',[-1,2.32,0],true),glass=metal(0x2a4b5c,102);
 box(seat,coal,[.37,.68,.55],[-3.24,.759,0],[0,0,-.15]);
 box(seat,0x515649,[.31,.274,.368],[-3.22,1.075,0]);
 let hood=hinge(cap,'canopy',[-2.77,.85,0],'z',-1.08);
 loft(hood,glass,[[-2.17,.01,.01,-.262],[-1.64,.282,.265,-.11],[-1.13,.37,.325,.073],[-.67,.392,.358,.094],[-.17,.319,.208,.063],[0,.21,.128,.03]]);
 for(let [x,y,z,h] of [[-1.22,.015,.375,.36],[-.24,.03,.364,.266],[-1.01,.10,.399,.325]]){
   let pts=Array.from({length:15},(_,i)=>[x-.13*Math.sin(i*pi/14),y+h*Math.sin(i*pi/14),z*Math.cos(i*pi/14)]);
   tube(hood,chrome,pts,.025)
 }
 for(let s of [-1,1]){
   tube(hood,gray,[[-2.07,-.24,s*.16],[-1.25,-.11,s*.38],[-.73,-.039,s*.398],[0,.024,s*.33]],.04);
   let w=part('wing','airframe',[0,0,s*2.48],true);
   foil(w,wing,s,[[.28,-2.16,2.39,-.07,.25],[.93,-1.31,2.344,-.08,.165],[2.4,.74,2.29,-.15,.109],[3.47,2.024,2.379,-.215,.046],[3.586,2.113,2.376,-.22,.024]]);
   let flap=part('flaps','control',[.53,-.29,s*1.77]),a=hinge(flap,'flaps',[2.255,-.142,1.77*s],'z',-.58);
   box(a,gray,[.368,.075,1.92],[.184,0,0]);
   star(w,[1.394,-.05,2.06*s],.39,[-pi/2,0,0]);
   seatDecal(w,[0,-1,0]);
   box(w,s>0?0xc22111:0x15845c,[.17,.061,.05],[2.214,-.186,3.54*s]);
   let h=part('tail','control',[1,0,s*1.6]),t=hinge(h,'control',[4.53,0,.16*s],'z',.48);
   foil(t,wing,s,[[0,-.916,1.468,0,.103],[1.2,.19,1.54,0,.075],[2.08,1.13,1.716,0,.022]]);
   for(let i=0;i<2;i++){
     let z=s*(1.32+i*.814),x=-.526+i*1.06;
     let hard=part('pylon','weapons',[0,-1.14,z*.4]);
     box(hard,gray,[1.089,.284,.092],[x+.427,-.31,z]);
     rod(hard,chrome,[x-1.05,-.545,z],[x+1.078,-.545,z],.069,.069);
     rod(hard,coal,[x-1.26,-.545,z],[x-1.05,-.545,z],.017,.069);
     for(let j of [-.88,.831])for(let k=0;k<4;k++){
       let r=group(hard,[x+j,-.545,z]);r.rotation.x=k*pi*.5+.785;
       box(r,gray,[j<0?.149:.32,.163,.022],[0,.135,0],[0,0,-.26])
     }
   }
   for(let i=0;i<6;i++)box(hull,coal,[.081,.11,.015],[2.19+i*.109,.062,.689*s],[0,0,.33])
 }
 foil(tail,fin,1,[[.54,1.52,6.45,0,.108],[1.09,2.717,6.31,0,.087],[2.76,5.016,6.545,0,.053],[2.986,5.41,6.566,0,.036]],true);
 for(let s of [-1,1]){
   star(tail,[5.174,1.682,.098*s],.691,[0,s>0?0:pi,0]);
   seatDecal(tail,[0,0,-s]);
   box(tail,jade,[.683,.187,.117],[6.083,2.887,0],[0,0,-.025]);
 }
 foil(tail,gray,1,[[-1.43,5.21,5.95,0,.03],[-.423,2.97,5.806,0,.06]],true);
 let jet=part('exhaust','engine',[2,0,0]);
 for(let j=0;j<20;j++){let t=group(jet);t.rotation.x=j*pi/10;box(t,j%2?coal:gray,[.75,.026,.148],[6.089,.48,0],[0,0,-.116])}
 rod(jet,rubber,[5.69,0,0],[5.86,0,0],.513,.442,40);
 const fuel=part('fuel','fuel',[0,-1.44,.76]);
 rod(fuel,0xcc934e,[-2.69,0,0],[.009,0,0],.56,.618,24);
 let gun=part('gun','weapons',[-.6,-1.35,0]);
 box(gun,gray,[1.79,.23,.356],[-1.63,-.76,0]);
 for(let s of [-1,1])rod(gun,coal,[-3.04,-.83,s*.073],[-2.44,-.83,s*.073],.048);
 addLanding(f,[[-4.23,0,.285],[.41,1.34,.371],[.41,-1.34,.371]]);
 turbine(f);
 return f
}
function addLanding(f,points){
 const {part,hinge,rod,box,metal,tube}=f;
 for(let [x,z,r] of points){
   let p=part('landing','gear',[0,-1.25,z*.78]),g=hinge(p,'gear',[x,-.416,z],'z',1.51);
   let b=-1.548+r;
   for(let sign of [-1,1]){
     let k=z?sign*.14:sign*.092;
     rod(g,0x121619,[0,b,0],[0,b,k],r,r*.928,28);
     rod(g,0x56655a,[0,b,k],[0,b,k*1.12],r*.66,r*.611,28);
     rod(g,0x323d38,[0,b,k],[0,b,k*1.23],r*.31,r*.29,18)
   }
   rod(g,metal(0xaab3b4,56),[0,0,0],[0,b,.155],.065,.044);
   rod(g,0x667074,[.42,0,0],[0,b*.77,.11],.036);
   tube(g,0x21252a,[[0,0,.091],[.09,b*.5,.11],[0,b,.157]],.02)
 }
}

function seatDecal(g,dir){
 const d=V(...dir),ray=new T.Raycaster();
 const skin=g.children[0];skin.updateMatrixWorld();
 g.children.slice(-3).forEach((o,j)=>{
   o.updateMatrixWorld();let a=o.geometry.attributes.position;
   for(let i=0;i<a.count;i++){
     let p=o.localToWorld(V().fromBufferAttribute(a,i));
     ray.set(p.addScaledVector(d,-.45),d);
     let hit=ray.intersectObject(skin,false)[0];
     if(hit){let q=o.worldToLocal(hit.point.addScaledVector(d,-.003*(1+j)));a.setXYZ(i,q.x,q.y,q.z)}
   }
   o.geometry.computeVertexNormals()
 })
}
