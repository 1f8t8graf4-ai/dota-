// The UVs wrap around each loft. The seam is on its belly.
function coat(kind, seed=4,silver=false){
  const narrow=['fin','wing','tail','flap'].includes(kind), main=kind==='body';
  const w=main?2048:1024,h=main?1024:512, c=makeCanvas(w,h),g=c.getContext('2d');
  let i=seed, rnd=()=>((i=(Math.imul(i,1664525)+1013904223)>>>0)/4294967296);
  g.scale(w/1024,h/512);
  g.fillStyle='#89875a';g.fillRect(0,0,1024,512);
  function patch(x,y,r,co){
    g.beginPath();g.fillStyle=co;
    let a=6*rnd(),b=7*rnd();
    for(let k=0;k<=90;k++){
      let t=k*Math.PI/45,R=r*(1+.16*Math.cos(3*t+a)+.05*Math.cos(7*t+b)+.08*Math.sin(5*t-a));
      g.lineTo(x+Math.cos(t)*R,y+Math.sin(t)*R*(narrow?.78:1.55));
    }g.fill()
  }
  for(const col of ['#bfaa7a','#505e43','#49503b','#756345','#445640']){
    for(let k=0;k<4;k++)patch((k+rnd())*277-35,65+rnd()*383,(main?60:92)+rnd()*(main?78:95),col)
  }
  if(narrow&&kind!=='fin'){g.fillStyle='#849ca4';g.fillRect(0,259,1024,254)}else if(kind!='fin'){
    g.fillStyle='#91a8ad';
    for(let s of [0,1]){
      g.beginPath();g.moveTo(0,512*s);
      for(let x=0;x<=1024;x+=4){
        let t=narrow?70:93+10*Math.sin(x/61)+5*Math.cos(x/35)+4*Math.cos(x/16);
        g.lineTo(x,s?512-t:t)
      }
      g.lineTo(1024,512*s);g.fill()
    }
  }
  if(silver){
    g.fillStyle='#b9c0c3';g.fillRect(0,0,1024,512);
    for(let i=0;i<80;i++){
      let x=Math.floor(rnd()*17)*61,y=Math.floor(rnd()*7)*75;
      g.fillStyle=i%2?'#3839300d':'#fffcef17';g.fillRect(x,y,61,75)
    }
    for(let i=0;i<1400;i++){g.fillStyle='#2e292306';g.fillRect(rnd()*1024,rnd()*512,3+rnd()*92,1)}
  }
  // recessed panel joins, catching light on one edge and grime on the other
  const seg=(x,y,X,Y)=>{
    for(let [dz,col,l] of [[0,'#10180d39',2.2],[1,'#fffae675',.7],[0,'#171613b0',.72]]){
      g.strokeStyle=col;g.lineWidth=l;g.beginPath();g.moveTo(x+dz,y+dz);g.lineTo(X+dz,Y+dz);g.stroke()
    }
    g.fillStyle='#100c0970';
    for(let j=0;j<Math.hypot(X-x,Y-y);j+=4.2){
      let t=j/Math.hypot(X-x,Y-y);g.fillRect(x+(X-x)*t+3,y+(Y-y)*t+2,1.05,1.1)
    }
  }
  for(let x of main?[34,79,148,192,246,305,361,436,490,580,668,730,816,901,970]:[55,175,280,392,538,647,787,869,950])seg(x,0,x,512);
  for(let y of narrow?[78,148,243,282,360,454]:[74,118,166,224,288,346,393,438])seg(0,y,1024,y);
  for(let k=0;k<(main?60:32);k++){
    let x=rnd()*990,y=60+rnd()*390,u=6+26*rnd(),v=10+25*rnd();
    g.beginPath();g.strokeStyle='#1c241da1';g.lineWidth=.9;
    if(k%3)g.roundRect(x,y,u,v,3);else g.arc(x,y,u*.54,0,Math.PI*2);
    g.stroke();g.fillStyle='#30312620';g.fill();
    g.fillStyle='#fff9db99';
    for(let n=0;n<3;n++)g.fillRect(x+u+4,y+n*2,4+rnd()*6,1);
  }
  if(kind==='engine'){
    for(let y of [150,340])for(let x of [133,720,823]){
      g.fillStyle='#242721';for(let j=0;j<11;j++)g.fillRect(x+4*j,y,2,18);
      g.fillStyle='#edcb67';g.fillRect(x,y+21,27,3)
    }
    g.fillStyle='#1b1b19';g.fillRect(1,0,14,512);
  }
  if(main){
    for(let side of [-1,1]){
      g.save();g.translate(silver?159:197,256+side*111);if(side===-1)g.scale(-1,-1);
      g.scale(.835,1.04);g.font='900 62px sans-serif';g.textAlign='center';g.textBaseline='middle';
      g.lineWidth=5;g.strokeStyle='#fbecd2';g.strokeText(silver?'21':'25',0,0);g.fillStyle='#c5291f';g.fillText(silver?'21':'25',0,0);
      g.restore();
      g.fillStyle='#95291e';g.beginPath();g.moveTo(272,256+side*69);g.lineTo(291,256+side*69);g.lineTo(281,256+side*93);g.fill();g.lineWidth=1.6;g.strokeStyle='#ffeaca';g.stroke()
    }
  }
  g.resetTransform();const im=g.getImageData(0,0,w,h),d=im.data;
  for(let j=0;j<d.length;j+=4){
    let x=j/4%w,y=Math.floor(j/4/w);
    let z=(rnd()-.5)*23+Math.sin(x*.31)*1.5+Math.sin((x+y)*.039)*2+Math.cos(x*.033)*3+(rnd()<.002?60:0);
    for(let k=0;k<3;k++)d[j+k]+=z
  }g.putImageData(im,0,0);
  let map=new THREE.CanvasTexture(c);map.colorSpace=THREE.SRGBColorSpace;map.anisotropy=4;
  return new THREE.MeshPhongMaterial({map,shininess:silver?55:25,specular:silver?0x858688:0x36352e,side:THREE.DoubleSide});
}
function makeCanvas(w,h){let c=document.createElement('canvas');c.width=w;c.height=h;return c}
