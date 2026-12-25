// duh9chk — проверка duh9: шаг каждого сустава между кадрами; печатает скачки (больше 2,2× соседей и 0,06 головы). Запуск: node duh9chk.js
const fs=require('fs');global.window=global;global.Q=new URLSearchParams('');global.CLIP={};global.W=1080;global.H=1920;global.TAU=Math.PI*2;
for(const n of['txt','reset','vig','grain','mk'])global[n]=()=>{};
eval(fs.readFileSync(process.argv[2]||__dirname+"/duh9.js","utf8"));
const R=window.D9.rig;const pts=r=>{const o=[r.H,r.LN.K,r.LN.A,r.LF.K,r.LF.A,r.AN.El,r.AN.Wr,r.AF.El,r.AF.Wr,r.JA,r.Jw[2],r.Jw[3]];
  const h=r.AN.hand;o.push([h.fingers[1].J[3][0],h.fingers[1].J[3][1]],[h.thumb.J[3][0],h.thumb.J[3][1]]);const g=r.AF.hand;o.push([g.fingers[1].J[3][0],g.fingers[1].J[3][1]]);return o;};
const names=['hip','kneeN','ankN','kneeF','ankF','elbN','wrN','elbF','wrF','head','chest','neck','tipN','thumbN','tipF'];
let prev=null,prevd=null;const out=[];
for(let i=0;i<=318;i++){const t=i/30,p=pts(R(t));if(prev){const d=p.map((q,k)=>Math.hypot(q[0]-prev[k][0],q[1]-prev[k][1]));out.push([t,d]);}prev=p;}
// скачок: шаг больше 2.2× среднего по соседям ±3 и больше 0.06 головы
for(let i=0;i<out.length;i++){const[t,d]=out[i];d.forEach((v,k)=>{let s=0,n=0;for(let j=i-3;j<=i+3;j++)if(j!==i&&out[j]){s+=out[j][1][k];n++;}const m=s/n;if(v>.06&&v>2.2*m)console.log(t.toFixed(3),names[k],v.toFixed(3),'avg',m.toFixed(3));});}
