// Герои nightB для объёмных сцен «Подписи»: лица и торсы — функции gv11 / ch01 / ch01v2 без правок, здесь только кто есть кто.
// Единица рисунка — 0,92 см: подбородок в (0,0), макушка около −26, плечи ±25. S.s — сколько точек кадра в единице.
const LYUDI={};
// торс без висящих рук (P.noarm): руки приходят отдельно, из ruka.py, и начинаются от плеча
const gTorso0=gTorsoN;
gTorsoN=function(c,S,P,cloth){
  if(!P.noarm)return gTorso0(c,S,P,cloth);
  const ty=P.ty,F=P.F,lean=P.cx||0,W=P.waist||17.2;
  const b=P.puzo||0,T1=['L',W-.2,ty+3,'C',W,ty-6,W,40,W,34,'C',17.6,27,18.8,22,20,17,'C',20.8,13.4,20.6,10.4,18.6,8.9,'C',15.6,6.9,11.4,6,6.4+lean,4.6,'Z'];
  const T0=['M',-6.4+lean,4.6,'C',-11.4,6,-15.6,6.9,-18.6,8.9,'C',-20.6,10.4,-20.8,13.4,-20,17,'C',-18.8,22,-17.6,27,-W,34,'C',-W,40,-W,ty-6,-W+.2,ty+3];
  // грузный: грудь → живот наружу → к бёдрам внутрь
  const P0=['M',-6.4+lean,4.6,'C',-11.4,6,-15.4,6.8,-18.2,8.7,'C',-19.6,9.8,-19.6,12.4,-18.6,16,'C',-17.6,20,-16.8,23,-16.9,26,'C',-17.1,32,-W-b,38,-W-b,46,'C',-W-b,54,-W+.6,60,-W+1.6,ty+3],P1=['L',W-1.6,ty+3,'C',W-.6,60,W+b,54,W+b,46,'C',W+b,38,17.1,32,16.9,26,'C',16.8,23,17.6,20,18.6,16,'C',19.6,12.4,19.6,9.8,18.2,8.7,'C',15.4,6.8,11.4,6,6.4+lean,4.6,'Z'];
  const body=b?[...P0,...P1]:[...T0,...T1];
  gP(c,body);c.fillStyle=cloth.c;c.fill();
  gIn(c,body,()=>{c.fillStyle=cloth.s;gP(c,['M',4+lean,4,'L',30,8,'L',30,ty+6,'L',14.5,ty+6,'C',14,ty-8,14.6,26,12.6,18,'C',10.6,11.4,7.6,7.6,4+lean,4,'Z']);c.fill();
    // полы пиджака: складка от пуговицы, тень под рукой с тёмной стороны
    c.fillStyle=rgba(cloth.d,.6);gP(c,['M',15.2,22,'C',14.4,30,14.6,ty-4,15,ty+6,'L',22,ty+6,'L',22,18,'Z']);c.fill();
    if(P.fall!==0){c.fillStyle=LG(c,0,ty-9,0,ty+3,[[0,rgba(cloth.d,0)],[1,rgba(cloth.d,.6)]]);c.fillRect(-30,ty-9,60,12);}});
  gRim(c,S,body,F.rim,(P.rimDx??-1)*.45,.45,0,.16);if(P.rim2)gRim(c,S,body,P.rim2,(P.rim2dx??1)*.35,.35,0,.3); // руки висят отдельно: край корпуса — это пройма, а не силуэт
  gP(c,body);gInk(c,S,null,1);return body;};
const D9S=(S)=>({ol:'#0c0f17',lw:2.3,flat:true,...S});
// ---------- шеф: лысина, седые виски
LYUDI.shef=(c,S0,P)=>{const S=D9S(S0);
  c2person(c,S,{F:{sk:'#d9a993',ss:'#8a5f58',sd:'#5a3c3a',rim:'#ffd2a6'},jk:{c:'#2b3149',s:'#171b2c',d:'#0c0e19'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#6a1a22',
    hair:c1hair('#c9c9cc','#8d8f95','grey'),bald:1,age:1,lines:1,furrow:1,wide:1.12,mouth:'flat',open:.4,...P});};
// ---------- босс из Парижа: зачёсанные серебряные волосы, круглые очки, бордовый костюм
LYUDI.parizh=(c,S0,P)=>{const S=D9S(S0);
  c2person(c,S,{F:{sk:'#d8b09c',ss:'#876462',sd:'#573f42',rim:'#ffd2a6'},jk:{c:'#6a2436',s:'#3a1222',d:'#210912'},shirt:'#ece8df',shirtS:'#9c958a',tie:'#1d2235',
    hair:c1hair('#b9bcc6','#7c808e','part'),brow:'#74757f',age:1,lines:1,wide:.98,mouth:'flat',glasses:1,open:.44,...P});};
// ---------- Миша Вуду и Вадим — как в випе главы 01
LYUDI.misha=(c,S0,P)=>{c2misha(c,D9S(S0),{F:C2FM,...P});};
LYUDI.vadim=(c,S0,P)=>{c2vadim(c,D9S(S0),{F:C2FV,...P});};
