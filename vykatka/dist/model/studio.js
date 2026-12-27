const colors={airframe:0x96a6b0,engine:0xff7845,fuel:0xfcc85b,weapons:0xfa637b,avionics:0x9f99ff,pilot:0x64ded1,control:0x63acff,gear:0xa7e66c};
const systems={engine:'Двигатели',fuel:'Топливо',weapons:'Оружие',avionics:'Электроника',pilot:'Кабина',control:'Управление',gear:'Шасси'};
function plinth(){
 let g=new T.Group;
 function disk(r,h,y,mat){let o=new T.Mesh(new T.CylinderGeometry(r,r,h,144),mat);o.position.y=y;g.add(o);return o}
 const m=col=>new T.MeshPhongMaterial({color:col,specular:0x6a6b69,shininess:67});
 disk(7.85,.218,-2.092,m(0xa6a7a5));disk(7.92,.133,-2.046,m(0xe4e6e5));
 let c=makeCanvas(2048,2048),b=c.getContext('2d');b.translate(1024,1024);b.fillStyle='#eeeeec';b.fillRect(-1024,-1024,2048,2048);
 b.strokeStyle='#c8c8c5';b.lineWidth=1.6;b.beginPath();b.arc(0,0,939,0,pi*2);b.stroke();
 for(let i=0;i<240;i++){b.fillStyle=i%60===0?'#ff6022':i%5?'#9b9e9c':'#5b6262';b.fillRect(0,961,i%60?2:11,i%5?12:26);b.rotate(pi/120)}
 function shadow(x,z,rx,rz,a){b.save();b.translate(129*x,129*z);b.scale(129*rx,129*rz);let h=b.createRadialGradient(0,0,0,0,0,1);h.addColorStop(0,'rgba(22,25,25,'+a+')');h.addColorStop(1,'rgba(25,27,29,0)');b.fillStyle=h;b.fillRect(-1,-1,2,2);b.restore()}
 shadow(.5,-.35,7.36,3.8,.52);shadow(.76,.11,3.79,6.6,.19);
 let map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;
 let top=new T.Mesh(new T.CircleGeometry(7.918,160),new T.MeshPhongMaterial({map,specular:0x101010}));
 top.rotation.x=-pi/2;top.position.y=-1.964;top.receiveShadow=true;g.add(top);
 let tex=makeCanvas(128,128),gc=tex.getContext('2d'),grad=gc.createRadialGradient(64,64,0,64,64,64);grad.addColorStop(0,'#000000ef');grad.addColorStop(.4,'#0000005a');grad.addColorStop(1,'#00000000');gc.fillStyle=grad;gc.fillRect(0,0,128,128);
 let sm=new T.MeshBasicMaterial({map:new T.CanvasTexture(tex),transparent:true,depthWrite:false});
 for(let [x,z,r] of [[-4.15,0,.32],[.2,1.21,.41],[.2,-1.21,.41]]){
   let o=new T.Mesh(new T.PlaneGeometry(r*3.4,r*2),sm);o.rotation.x=-pi/2;o.position.set(x,-1.958,z);g.add(o)
 }
 return g
}
function lights(scene){
 let key=new T.DirectionalLight(0xfffaf0,1.87);key.position.set(-7,13,5);
 key.castShadow=true;key.shadow.mapSize.set(1024,1024);Object.assign(key.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:.5,far:40});key.shadow.normalBias=.023;key.shadow.bias=-.00034;key.shadow.radius=4;
 let edge=new T.DirectionalLight(0xf8fcff,2.1);edge.position.set(1,4,-8);
 scene.add(key,edge,new T.HemisphereLight(0xfafbff,0xd1d6e1,1.45));
 return key
}
