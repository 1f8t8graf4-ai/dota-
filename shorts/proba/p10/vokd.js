// «Духless» — вокзал, вариант 5 (09.12; по Gemini: «откатиться к duh8»): Макс — принятая модель duh8.js без правок
// (голова, шея, костюм, посадка в профиль), через dl31duh. Юли в этом стиле в коде нет — её надо рисовать заново.
//   кадры: node render.mjs vokd - <папка> shots 1,3.5
CLIP.init=async()=>{await DUH31.ready;};
function spot(c,x,y,r,colr){c.fillStyle=rg(c,x,y,0,x,y,r,[[0,colr],[1,'rgba(0,0,0,0)']]);c.fillRect(x-r,y-r,2*r,2*r);}
function nightL(c,draw,glow){const f=G3.fg,fc=f.getContext('2d');reset(fc);fc.clearRect(0,0,1080,1920);draw(fc);
  fc.globalCompositeOperation='source-atop';fc.fillStyle='rgba(40,52,88,.32)';fc.fillRect(0,0,1080,1920);
  fc.fillStyle=lg(fc,0,0,1080,0,[[0,'rgba(255,165,85,.26)'],[.45,'rgba(255,165,85,0)'],[1,'rgba(150,180,255,.1)']]);fc.fillRect(0,0,1080,1920);
  fc.globalCompositeOperation='source-over';c.save();c.shadowColor=glow;c.shadowBlur=22;c.drawImage(f,0,0);c.restore();}
CLIP.draw=(c,t,i)=>{reset(c);g3init();g3station(t);
  if(t<2.6){c.save();c.filter='blur(3px)';c.drawImage(G3.bg,0,0);c.restore();
    nightL(c,k=>per31(k,'max',660,1780,1150,t,{side:true}),'rgba(255,150,70,.2)');}
  else{c.save();c.filter='blur(18px)';c.drawImage(G3.bg,-160,-700,1400,2700);c.restore();
    const z=1+.04*Math.min(1,(t-2.6)/2.4);nightL(c,k=>{k.save();k.translate(540,960);k.scale(z,z);k.translate(-540,-960);per31(k,'max',540,3650,7.5*420,t,{});k.restore();},'rgba(255,150,70,.3)');}
  g3postRow(c,i);
  txt(c,'ВАРИАНТ 5 · Макс из duh8.js как есть',540,96,{font:'800 34px Rub',fill:'#e9e4dc'});
  txt(c,'принятая модель без правок · Юлю в этом стиле надо рисовать заново',540,140,{font:'600 23px Rub',fill:'#b4b0a8'});};
