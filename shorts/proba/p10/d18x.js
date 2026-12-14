"use strict";
/* d18x — мост: рисует кадр старого движка d16 для одного кадра v18 (id в адресе: QX='&ab=c&id=file_29').
   Время ролика v18 → время плана d16 по BR18; сам кадр d16 — без переходов, свечения и субтитров (их даёт d18). */
(()=>{if(Q.get('k')){CLIP.draw=(c,t)=>{const j=DV.byK(+Q.get('k'));DV.shot(c,j,DV.shots[j].a+t);};return;}
  const P=window.PLAN18,id=Q.get('id'),S=P.shots.find(s=>s.id===id),m=window.BR18[id];
  const TB=[mk(W,H),mk(W,H),mk(W,H)];
  CLIP.draw=(c,t)=>{c.fillStyle='#000';c.fillRect(0,0,W,H);if(!S||!m)return;
    if(m[0]==='tri'){// три полосы: каждая — свой кадр d16, середина кадра; полосы въезжают по очереди
      m[1].forEach(([k,tp0],i)=>{const x=TB[i].getContext('2d'),j=DV.byK(k);DV.shot(x,j,tp0+(t-S.a)*m[2]);const e=E.outC(clamp((t-S.a-i*.12)/.3)),w=W/3;
        c.save();c.beginPath();c.rect(i*w+2,0,w-4,H);c.clip();c.translate(0,(1-e)*(i%2?-H:H)*.6);c.drawImage(TB[i],W/2-w/2,0,w,H,i*w,0,w,H);c.restore();});return;}
    const tp=m[1]+(t-S.a)*m[2],j=DV.byK(m[0]);DV.shot(c,j,tp);};})();
