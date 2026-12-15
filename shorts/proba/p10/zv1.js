"use strict";
/* «Завтра» — первая минута (Claude, 15.12; Андрей: «сделай сам первую минуту»).
   Сюжет — «Завтра» v4 с main (shorts/nightfabel/Zavtra-RU-v4.txt), время — монтажный лист GPT (zavtra/edit.txt ×8/9), план — zv1/plan.py → zv1/plan.js.
   Движок — d18.js (переходы, субтитры). Кадры — zv1/a.js (0–23 с) и zv1/b.js (23–59 с), общее — zv1/kit.js.
   Готовые плашки GPT (только удачные, Андрей их хвалил): окно и улица (Vadim-A2, Sumka-Crossroads), посёлок «Подпись D».
   Кадры плашек — P10A/zvp/<имя>/fNNNN.jpg (ffmpeg -q:v 2 из shorts/nightfabel/zavtra/plates/*.mp4).
   Кадры: P10A=<папка> node render.mjs zv1 - <папка> shots t1,…   Ролик: P10A=<папка> N=1795 NW=4 node render.mjs zv1 - out.mp4 */
(()=>{const D=window.D8;D.TAIL=.9;D.T=window.PLAN18.dur+D.TAIL;
  const NF={'Sumka-Crossroads-clean':240,'Vadim-A2':195,'Podpis-D-Clean':330};
  // id → [плашка, кадр плашки от времени кадра]
  const PL={
    window:['Sumka-Crossroads-clean',lt=>4+lt*19],
    run:['Vadim-A2',lt=>98+lt*34.5],
    recall:['Sumka-Crossroads-clean',lt=>2+lt*24],
    pen:['Podpis-D-Clean',lt=>lt*19],
    estate:['Podpis-D-Clean',lt=>lt<3.35?37+lt*30.5:258+(lt-3.35)*46],
    land:['Podpis-D-Clean',lt=>140-lt*33],
  };
  D.PL=PL;D.pl={};const cache=new Map();
  const get=async src=>{if(cache.has(src))return cache.get(src);const im=await loadImg(src);cache.set(src,im);if(cache.size>24)cache.delete(cache.keys().next().value);return im;};
  D.plF=(id,lt)=>{const [nm,f]=PL[id];return clamp(f(lt),0,NF[nm]-1);};
  window.PRE=async i=>{const t=i/30;for(const id in PL){const s=D.byId(id);if(!s||t<s.a-.6||t>s.b+.6){D.pl[id]=null;continue;}
      const f=D.plF(id,t-s.a),f0=Math.floor(f),f1=Math.min(NF[PL[id][0]]-1,f0+1),u=`/a/zvp/${PL[id][0]}/f`;
      D.pl[id]={a:await get(u+String(f0).padStart(4,'0')+'.jpg'),b:f1>f0?await get(u+String(f1).padStart(4,'0')+'.jpg'):null,k:f-f0};}};
  /* плашка во весь кадр: z — наезд, (fx,fy) — точка наезда в долях кадра */
  D.plate=(c,id,z,fx,fy)=>{const p=D.pl[id];if(!p||!p.a){c.fillStyle='#000';c.fillRect(0,0,W,H);return false;}
    c.save();if(z&&z!==1){const x=(fx??.5)*W,y=(fy??.5)*H;c.translate(x,y);c.scale(z,z);c.translate(-x,-y);}
    c.imageSmoothingQuality='high';c.drawImage(p.a,0,0,W,H);if(p.b&&p.k>.02){c.globalAlpha=p.k;c.drawImage(p.b,0,0,W,H);}c.restore();return true;};
  /* субтитры выше подписи TikTok */
  for(const s of D.S)D.sy[s.id]=1340;
})();
