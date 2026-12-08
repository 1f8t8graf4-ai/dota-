"use strict";
/* «Духless» — шаг и стойка v2 (08.12; Андрей: «Макс получился ахуенно, анимации — я хз, сам думай»).
   Старые PP16.walk / PP16.stand не трогаем — новое рядом: PP16.walk2(кто, фаза, o) и PP16.stand2(кто, t, o).
   Что поменялось против walk/stand (по разбору шага «Династии» и обычным правилам анимации шага):
   — опора 60 % цикла, перенос 40 % (было 50/50): обе стопы на полу в начале каждого шага, шаг не «циркулем»;
   — таз пружинит: ниже всего сразу после удара пяткой (колено опоры чуть сгибается), выше всего над опорой; колени никогда не прямые до упора;
   — пятка отрывается с поворотом стопы вокруг носка, носок не уходит в пол; при ударе пяткой — носок вверх;
   — корпус наклонён вперёд, на толчке чуть больше; голова гасит качку;
   — руки — с отставанием от ног, вперёд дальше, чем назад, локоть сгибается на махе вперёд;
   — у каждого свой шаг (G2): Макс уверенно, клоун — плетётся, Юля быстро и впереди, Лёша — маленькими шагами, ссутулившись.
   PP16.stand2 — стойка не столбом: вес на одной ноге, другое колено согнуто, таз и корпус чуть качаются, руки не по швам.
   Пол под героем едет со скоростью PP16.floorV(кто) (единицы рига в секунду) — тогда стопа опоры не скользит. */
{
const G2={
  // v3 (08.12, разбор Gemini: «оба колена согнуты — крадутся»): опорная нога почти прямая (k0 1–2°, на загрузке 8–10°), локоть на махе вперёд сильнее,
  // Лёша сутулится спиной (hinge 0, tl больше), а не коленями
  max:  {T:1.05,s:1.00,tl:6, hinge:.55,A:24,Ab:15,e:16,ef:34,k0:1.5,kl:9, lift:.42,look:-1,lag:.05,dip:0.012},
  clown:{T:1.18,s:.90, tl:5, hinge:.3, A:14,Ab:10,e:18,ef:28,k0:2.5,kl:10,lift:.34,look:6, lag:.07,dip:0.01},
  boss: {T:1.15,s:.82, tl:1, hinge:.6, A:13,Ab:9, e:18,ef:26,k0:2,kl:8,   lift:.32,look:0, lag:.06,dip:0.008},
  misha:{T:1.0, s:1.0, tl:5, hinge:.55,A:22,Ab:14,e:16,ef:32,k0:1.5,kl:9, lift:.42,look:-2,lag:.05,dip:0.012},
  vadim:{T:1.0, s:.98, tl:4, hinge:.55,A:20,Ab:13,e:16,ef:30,k0:1.5,kl:9, lift:.4, look:0, lag:.05,dip:0.011},
  yulia:{T:.94, s:.94, tl:7, hinge:.6, A:20,Ab:13,e:20,ef:38,k0:1.5,kl:9, lift:.42,look:-2,lag:.05,dip:0.012},
  lesha:{T:1.25,s:.62, tl:14,hinge:0,  A:7, Ab:5, e:24,ef:32,k0:3,kl:10,  lift:.26,look:12,lag:.08,dip:0.006}};
PP16.G2=G2;
const gp=(k,o)=>Object.assign({},G2[typeof k==='string'?k:'max']||G2.max,o||{});
const STANCE=.6;
// длина шага (весь размах стопы за опору), единицы рига
PP16.stride2=(k,o)=>1.75*PP16.ch(k).lk*gp(k,o).s;
PP16.floorV=(k,o)=>{const g=gp(k,o);return PP16.stride2(k,o)/(STANCE*g.T);};
PP16.period=(k,o)=>gp(k,o).T;
const sm=x=>x*x*(3-2*x),cl1=x=>x<0?0:x>1?1:x;
// подъём щиколотки, чтобы при повороте стопы ни носок, ни пятка не ушли в пол (геометрия ботинка из duh10: носок −.63, пятка +.25, подошва −.25)
function ankleUp(fr,lk){const a=fr*Math.PI/180,c=Math.cos(a),s=Math.sin(a);
  const toe=-(-.63*s-.25*c)-.25,heel=-(.25*s-.25*c)-.25;return Math.max(0,toe,heel)*lk;}
PP16.walk2=(k,ph,o={})=>{const ch=PP16.ch(k),g=gp(k,o.g),s=PP16.stride2(k,o.g),lk=ch.lk,gy=window.D10P.FAR.gy;
  const foot=q=>{q=((q%1)+1)%1;
    if(q<STANCE){const u=q/STANCE;// опора: стопа едет назад равномерно (пол под ней)
      let fr=0;if(u<.14)fr=-16*(1-sm(u/.14));else if(u>.58)fr=38*Math.pow((u-.58)/.42,1.6);
      return{x:-s/2+u*s,y:ch.AH+ankleUp(fr,lk),fr,st:1,u};}
    const u=(q-STANCE)/(1-STANCE),e=sm(u);// перенос: вперёд по дуге, носок отрывается и к концу задирается
    const fr=38*Math.pow(1-cl1(u/.35),1.5)-16*sm(cl1((u-.72)/.28));
    const y=ch.AH+ankleUp(Math.max(fr,0),lk)*(1-cl1(u/.4))+g.lift*lk*Math.sin(Math.PI*Math.pow(u,.85))*(1-.25*u);
    return{x:s/2-e*s,y,fr,st:0};};
  const n=foot(ph),f=foot(ph+.5);
  // таз — от угла колена ноги опоры: колено сгибается заметно только на загрузке (сразу после удара пяткой), над опорой нога почти прямая;
  // «пружинка» получается сама: в двойной опоре ноги расставлены — таз ниже, над опорой — выше
  const q2=((ph*2)%1+1)%1,bob=.5+.5*Math.cos(2*Math.PI*(q2-.36)),dx=window.D10P.FAR.dx;
  const Lf=phi=>{const a=phi*Math.PI/180;return Math.sqrt(ch.LT*ch.LT+ch.LS*ch.LS+2*ch.LT*ch.LS*Math.cos(a))*.9995;};
  const knee=u=>g.k0+(g.kl-g.k0)*Math.exp(-Math.pow((u-.13)/.09,2));// φ опоры по доле опоры u, °
  const hipBy=(F,far)=>{if(!F.st)return 1e9;const u=F.u,X=F.x-(far?dx:0),L=u>.72?(ch.LT+ch.LS)*.9995:Lf(knee(u));
    return F.y+Math.sqrt(Math.max(0,L*L-X*X));};
  // мгновенный предел таза прыгает, когда вступает новая нога; сглаживаем: сначала минимум по окну, потом среднее по окну —
  // так кривая всегда не выше предела (ноги дотягиваются) и без рывков
  const raw=p=>{const a=foot(p),b=foot(p+.5);return Math.min(hipBy(a,0),hipBy(b,1));},w=.07,N=6;
  const ero=p=>{let m=1e9;for(let i=-N;i<=N;i++)m=Math.min(m,raw(p+w*i/N));return m;};
  let acc=0;for(let i=-N;i<=N;i++)acc+=ero(ph+w*i/N);let hy=acc/(2*N+1)-.002-(g.dip||0)*(ch.LT+ch.LS)*(1-bob);
  // корпус: наклон вперёд, на толчке (конец опоры) чуть больше, голова гасит качку
  const push=Math.max(Math.sin(2*Math.PI*(q2-.2)),0);const tl=g.tl+1.2*push+(o.tl||0);
  // руки: ближняя — в противофазе ближней ноге, с отставанием lag; вперёд A, назад Ab; локоть сгибается на махе вперёд
  const arm=(p)=>{const w=Math.cos(2*Math.PI*(p-g.lag));// w=1 — рука сзади (нога той же стороны впереди)
    const a1=w>0?-g.Ab*w:-g.A*w,fw=Math.max(0,-w);return{a1,e:g.e+(g.ef-g.e)*fw+3*Math.sin(2*Math.PI*(p-g.lag-.12))};};
  return Object.assign({hx:0,hy,tl,hinge:g.hinge,look:(g.look||0)+(o.look||0)-1.5*(bob-.5),br:ph*TAU,
    fn:[n.x,n.y],frn:n.fr,ff:[f.x,f.y+gy],frf:f.fr,an:arm(ph),af:arm(ph+.5)},o.P||{});};
// стойка: вес на дальней ноге, ближнее колено чуть согнуто и стопа чуть вперёд; таз и корпус медленно качаются
const S2={max:{tl:1,hinge:.5,look:0,a:[4,-3],e:[14,12],k:3},clown:{tl:4,hinge:.2,look:7,a:[6,2],e:[16,14],k:5},boss:{tl:-2,hinge:.6,look:-1,a:[2,-2],e:[16,16],k:3},
  misha:{tl:1,hinge:.5,look:0,a:[4,-2],e:[14,12],k:3},vadim:{tl:1,hinge:.5,look:1,a:[3,-3],e:[14,12],k:3},yulia:{tl:2,hinge:.55,look:-1,a:[3,-3],e:[16,13],k:3},
  lesha:{tl:13,hinge:0,look:12,a:[7,4],e:[24,22],k:3}};
PP16.stand2=(k,t,o={})=>{const ch=PP16.ch(k),c=Object.assign({},S2[typeof k==='string'?k:'max']||S2.max,o.s||{}),lk=ch.lk,ph=o.ph||0;
  const br=t*TAU/3.8+ph,sw=Math.sin(t*TAU/5.3+ph*1.7),x=(o.hx||0)+.012*lk*sw;
  const kn=(c.k||3)+1.2*(.5+.5*sw),a=kn*Math.PI/180,hy=ch.AH+Math.sqrt(ch.LT*ch.LT+ch.LS*ch.LS+2*ch.LT*ch.LS*Math.cos(a))*.9995;
  return Object.assign({hx:x,hy,tl:c.tl+.6*Math.sin(br*.5),hinge:c.hinge,look:(o.look!=null?o.look:c.look)+1.2*Math.sin(t*TAU/6.1+ph),br,
    fn:[(o.hx||0)-.16*lk,ch.AH],frn:-3,ff:[(o.hx||0)+.08*lk,ch.AH+window.D10P.FAR.gy],dn:.03*lk,
    an:Object.assign({a1:c.a[0]+1.2*Math.sin(br),e:c.e[0]+2*Math.sin(br+.4)},o.an||{}),af:Object.assign({a1:c.a[1]+1.2*Math.sin(br+.6),e:c.e[1]},o.af||{})},o.P||{});};
}
