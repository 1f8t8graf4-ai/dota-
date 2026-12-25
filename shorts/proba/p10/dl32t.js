"use strict";
/* dl32t — лист людей A/B в одной комнате (проверка). node render.mjs dl32t A|B <папка> shots 0.5 */
CLIP.fonts=['800 40px Man'];
let SET;
CLIP.init=async()=>{await DUH32.ready;d32gl();SET=newSet('test',{bg:'#141418',fog:'#141418',fd:.04});const S=SET.S;
  const fl=add3(S,new T3.PlaneGeometry(40,40),M3('#3a3836',{roughness:.5}),0,0,0,{rx:-Math.PI/2,cs:false});
  bx(S,40,10,.3,M3('#2c2a2e'),0,5,-4,{cs:false});
  const L=new T3.SpotLight(0xffd2a0,260,30,.7,.5,2);L.position.set(2.5,6,5);L.target.position.set(0,1,0);L.castShadow=true;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0004;S.add(L,L.target);
  const rim=new T3.DirectionalLight(0x6a8cff,1.2);rim.position.set(-3,4,-6);S.add(rim);S.add(new T3.HemisphereLight(0x8a8ab0,0x302020,.6));
  const P=[['max','stand'],['boss','pockets'],['misha','call'],['vadim','glass'],['col1','crossed']];
  P.forEach(([n,p],i)=>SET.people.push(person(S,n,{x:-1.6+i*.8,z:0,pose:p,face:true})));};
CLIP.draw=(c,t)=>{SET.t=t;const g=d32render(SET,{p:[Q.get('cx')?+Q.get('cx'):0,Q.get('cy')?+Q.get('cy'):1.35,Q.get('cz')?+Q.get('cz'):4.6],l:[Q.get('cx')?+Q.get('cx'):0,Q.get('ly')?+Q.get('ly'):1.0,0],fov:44,ap:.0,bl:.3});c.drawImage(g,0,0);};
