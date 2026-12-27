/* Что мы знаем о самолёте и оружии: цифры из файлов игры, слова наши */
(function(){
'use strict';
var K=window.K={},P=[],A=[],S={},by={};
var nf=function(v,d){return Number(v).toLocaleString('ru-RU',{maximumFractionDigits:d==null?1:d});};
var pl=function(n,a,b,c){var x=Math.abs(n)%100,y=x%10;return x>10&&x<20?c:y===1?a:y>1&&y<5?b:c;};
K.nf=nf;K.pl=pl;
K.init=function(p,a,s){P=K.P=p;A=K.A=a;S=K.S=s;p.forEach(function(q){q.n=cyr(q.n);by[q.id]=q;});K.by=by;};
/* наши машины у других стран игра пишет латиницей. На сайте одно написание, поиск понимает оба */
var CY={K:'К',M:'М',F:'Ф',B:'Б',T:'Т',S:'С',P:'П',D:'Д',N:'Н',A:'А'},CP={Su:'Су',MiG:'МиГ',Yak:'Як',La:'Ла'};
function cyr(n){return n.replace(/^(Su|MiG|Yak|La)-(\d+)([A-Z]*)(?=[\dТ\s]|$)/,function(_,a,d,s){return CP[a]+'-'+d+s.replace(/[A-Z]/g,function(c){return CY[c]||c;});});}
K.C={ussr:'СССР',usa:'США',germany:'Германия',britain:'Британия',japan:'Япония',china:'Китай',italy:'Италия',france:'Франция',sweden:'Швеция',israel:'Израиль'};
K.CLS={exp_fighter:'истребитель',exp_assault:'штурмовик',exp_bomber:'бомбардировщик',exp_helicopter:'вертолёт'};
K.rotor=function(p){return /^ka_/.test(p.id)?'ka':'mi';};
K.heli=function(p){return !!p&&p.cls==='exp_helicopter';};
K.rank=function(p){return p.prem?'Премиум':(p.p&&p.p.clan?'Полковая, ':'')+p.r+' ранг';};
var nb=function(s){return String(s).replace(/-/g,'‑').replace(/ (?=\S{1,3}$)/,'\u00a0');};
K.nb=nb; K.name=function(p){return nb(p.n);};
K.br=function(v){return v==null?'':Number(v).toFixed(1).replace('.',',');};

/* тип, фирма, история */
K.type=function(p){var T=K.live&&K.live[p.id],b=T||'',k=(window.TYK&&TYK[p.id])||(TY[b]?b:TYF[b]),t=TY[k];if(!t)return null;return {k:k,firm:t[0],year:t[1],idx:t[2],nato:t[3],hist:t[4]};};
K.firm=function(k){var m=MK[k];return m?{k:k,n:m[0],at:m[1],t:m[2]}:null;};
K.planesOf=function(f){return P.filter(function(p){var t=K.type(p);return t&&t.firm===f;});};
K.kin=function(p){var t=K.type(p);return P.filter(function(q){var u=q!==p&&K.type(q);return u&&t&&u.k===t.k;});};
K.eng=function(p){var e=K.engs&&K.engs[p.id];if(!e)return null;var f=ENOF(e[0]);return f?{e:f,k:f[0],n:e[1],m:e[0].split('|')[1]}:null;};
K.withEng=function(k){return P.filter(function(p){var e=K.eng(p);return e&&e.k===k;});};
K.tx=function(p){return TX[p.id]||['','','',''];};
/* прозвище: [как зовут, откуда]. Не повторяем то, что уже есть в названии */
K.nick=function(p){var t=K.type(p),q=window.NKP&&(p.id in NKP)?NKP[p.id]:window.NK&&t?NK[t.k]:null;return q&&{n:q[0],w:q[1]||''};};
K.nk=function(p){var q=K.nick(p);return q?' <em>'+q.n+'</em>':'';};

/* сравнение с соседями по рейтингу */
function peers(p){return P.filter(function(q){return q!==p&&Math.abs(q.h-p.h)<=1;});}
function pct(p,k,low){var L=peers(p).filter(function(q){return q[k];});if(!p[k]||L.length<6)return null;return Math.round(100*L.filter(function(q){return low?q[k]>p[k]:q[k]<p[k];}).length/L.length);}
K.pct=pct;
K.arms=function(p){return p.w.map(function(w){return {i:w[0],q:w[1],a:A[w[0]],k:A[w[0]].k};});};
K.guns=function(p){return p.guns.map(function(g){var i=GUN.info(g[0]);return {n:g[0],q:g[1],i:i,mg:i.t==='mg'};});};
var GUIDED=/^(agt|agi|agl|gbt|gbl|beam)$/;
/* вес залпа вперёд (примерно, только чтобы сравнить с соседями), бомбы одним видом, место среди соседей */
var TUR=/^(УБТ|ДА|MG 15|MG 81|Vickers K|M24A1|Te-1|Type 92|Type 98|Type 1)$/;
function fwd(p){return (p.guns||[]).filter(function(g){return !TUR.test(g[0]);});}
function fire(p){return fwd(p).reduce(function(s,g){var i=GUN.info(g[0]),r=(window.GF&&GF[g[0]]||[0,800])[1];return s+g[1]*r/60*Math.pow(i.c/20,3)*(i.c<15?.17:.115);},0);}
function load(p){return K.arms(p).reduce(function(m,w){return /^(bm|np|cl|gb.)$/.test(w.k)?Math.max(m,w.q*(w.a.m||0)):m;},0);}
function rank(p,f){var v=f(p),L=peers(p).map(f).filter(function(x){return x>0;});return v>0&&L.length>=6?Math.round(100*L.filter(function(x){return x<v;}).length/L.length):null;}
function barrels(p){var L=fwd(p).map(function(g){return [g[1],GUN.info(g[0]).c];}).sort(function(a,b){return b[1]-a[1];}),g=L[0],m=g[1]<15;return g[0]+' '+(m?pl(g[0],'пулемёт','пулемёта','пулемётов'):pl(g[0],'пушка','пушки','пушек'))+' '+nf(g[1])+' мм';}
function htraits(p){ var g=[],b=[],x=p.x||{},W=K.arms(p),gd=W.filter(function(w){return /^(agi|agt|beam|agl)$/.test(w.k);}).sort(function(a,c){return (c.a.d||0)*Math.min(8,c.q)-(a.a.d||0)*Math.min(8,a.q);}),m=gd[0],lm=W.filter(function(w){return /^ЛМУР/.test(w.a.n);})[0],ir=W.filter(function(w){return w.k==='ir';})[0],far=gd.reduce(function(s,w){return Math.max(s,(w.a.d||0)/1000);},0);
  if(lm)g.push('ЛМУР: пускаешь из‑за холма с '+nf(Math.min(lm.a.see,(lm.a.d||2e4)/1000),0)+' км и сам её доводишь. Тебя не видно вообще.');
  var bm=gd.filter(function(w){return w.k==='beam';}).sort(function(a,c){return c.a.d-a.a.d;})[0]; if(bm)g.push(bm.q+' '+pl(bm.q,'ракета','ракеты','ракет')+' по танкам: '+bm.a.n+', до '+nf(bm.a.d/1000,0)+' км.');
  if(x.rad)g.push('Радар находит технику и вертолёты сам, даже ночью.'); if(/^(ka_5|mi_28)/.test(p.id))g.push('Кабина в броне: пулемёт с земли её не берёт.');
  if(K.rotor(p)==='ka')g.push('Хвостового винта нет. Попали в хвост, а ты летишь дальше.'); if(ir)g.push(ir.a.n+': '+ir.q+' '+pl(ir.q,'штука','штуки','штук')+' на случай чужого вертолёта.'); if(p.spd>=330)g.push(nf(p.spd,0)+' км/ч: для вертолёта это очень быстро.'); if(x.th)g.push('Тепловизор: танк в кустах светится белым.'); if(W.some(function(w){return w.k==='rk';}))g.push('Много НАР. С километра накрывает целую улицу.');
  if(far&&far<=5)b.push('Ракеты достают только на '+nf(far)+' км. Зенитки обычно достают дальше.'); if(!gd.length)b.push('Управляемых ракет нет. Придётся подлетать вплотную.'); if(m&&!lm&&gd.every(function(w){return w.k==='beam';}))b.push('Ракету ведёшь до самого попадания. Всё это время торчишь на виду.');
  if(!x.cm)b.push('Ни одной ловушки. Любая тепловая ракета почти наверняка твоя.'); if(!x.rwr)b.push('СПО нет: кто тебя светит, не узнаешь.'); else if(!x.maw)b.push('О пуске тепловой ракеты никто не предупредит. Смотри на дым сам.');
  if(K.rotor(p)!=='ka')b.push('Отстрелят хвост, и закрутит волчком.'); if(/^mi_(24|35|8)/.test(p.id))b.push('Большой и тяжёлый. На месте висит неохотно, прятаться трудно.'); b.push('Самолёт догонит всегда. Держись ниже холмов.');
  return {good:g.slice(0,3),bad:b.slice(0,3)}; }
K.traits=function(p){ if(K.heli(p))return htraits(p); var g=[],b=[],x=p.x||{},W=K.arms(p),jet=p.r>=5,t=pct(p,'turn',1),s=pct(p,'spd'),c=pct(p,'climb'),bomb=p.cls==='exp_bomber',v=nf(Math.round(p.spd/10)*10,0),gd=W.filter(function(w){return GUIDED.test(w.k)&&(w.k!=='agl'&&w.k!=='gbl'||x.laser||x.tgp);}),ir=W.filter(function(w){return w.k==='ir';}),aa=W.filter(function(w){return w.k==='arh';}),sa=W.filter(function(w){return w.k==='sarh';});
  if(gd.length){var m=gd.slice().sort(function(a,b){return (b.q*(b.k==='beam'?1:1))-(a.q);})[0];g.push(m.q>=6?m.q+' '+(/^gb/.test(m.k)?pl(m.q,'управляемая бомба','управляемые бомбы','управляемых бомб'):pl(m.q,'управляемая ракета','управляемые ракеты','управляемых ракет'))+' по танкам за вылет: '+m.a.n+'.':'Есть управляемое оружие по земле: '+gd.slice(0,2).map(function(w){return w.a.n;}).join(' и ')+'.');}
  if(aa.length)g.push('Ракеты '+aa[0].a.n+' со своим радаром: пустил издалека и отвернул.'); else if(ir.some(function(w){return w.a.front>1500;})){var f=ir.slice().sort(function(a,b){return (b.a.front||0)-(a.a.front||0);})[0];g.push(f.a.n+' видит самолёт прямо в лоб, с '+nf(f.a.front/1000)+' км.');}
  if(x.tgp)g.push('Камера под крылом держит танк, пока ты отворачиваешь.'); 
  if(t!=null&&t>=70)g.push('Полный круг за '+nf(p.turn,0)+' '+pl(Math.round(p.turn),'секунду','секунды','секунд')+(t>=99?'. Крутится лучше всех соседей.':'. Крутится лучше, чем '+t+'% соседей.'));
  if(s!=null&&s>=72)g.push(v+' км/ч. Быстрее '+(s>=99?'всех соседей':s+'% соседей')+' по рейтингу.');
  if(c!=null&&c>=76)g.push('Набирает '+nf(p.climb,0)+' '+pl(Math.round(p.climb),'метр','метра','метров')+' в секунду. Высота почти всегда твоя.');
  if(jet&&x.cm>=180)g.push(x.cm+' ловушек. Хватит на весь бой.'); 
  if(s!=null&&s<=30)b.push(v+' км/ч. '+(bomb?'Догонит любой истребитель.':'Почти все быстрее тебя: убежать не выйдет.'));
  if(t!=null&&t<=30)b.push('Круг занимает '+nf(p.turn,0)+' '+pl(Math.round(p.turn),'секунду','секунды','секунд')+'. В карусель не лезь.');
  if(jet&&!x.cm)b.push('Ни одной ловушки. Тепловая ракета сзади почти всегда попадает.'); else if(jet&&x.cm<60)b.push('Ловушек всего '+x.cm+'. По две, не пачкой.');
  if(p.h>=9&&!x.rwr)b.push('Нет СПО: о чужом захвате узнаешь, когда ракета уже рядом.');
  if(p.h>=10&&!aa.length&&!sa.length&&!bomb)b.push('Радарных ракет нет. Держись низко, пока не подлетишь на три километра.');
  if(jet&&ir.length&&!ir.some(function(w){return w.a.front>1500;}))b.push(sa.length||aa.length?'Тепловые ракеты видят только сопло. В лоб бери радарные.':'Его ракеты видят только сопло. Навстречу бесполезны.');
  if(jet&&gd.length&&!x.ccipr&&W.some(function(w){return w.k==='rk';}))b.push('Для НАР нет вычислителя: целишься на глаз.');
  if(c!=null&&c<=18&&!bomb)b.push('Набирает высоту медленно. Не начинай бой снизу.');
  if(p.h>=9&&!gd.length&&W.length)b.push('По земле только НАР, бомбы и пушка. Подходить придётся близко.');
  var F=!bomb&&fwd(p).length?rank(p,fire):null,Q=rank(p,load),S=p.prem?rank(p,function(q){return q.prem?q.sl:0;}):null,en=K.eng(p),et=en?en.e[5]:'',km=(p.spa||0)/1000;
  if(/^(il[_-](2|8|10)|hs[_-]129|su[_-]25|a[_-]10a)/.test(p.id))g.splice(1,0,'Кабина в броне: пули с земли её не берут.');
  if(F!=null&&F>=82)g.push('Залп один из самых тяжёлых на его рейтинге: '+barrels(p)+'.');
  if(Q!=null&&Q>=80)g.push('Поднимает '+nf(Math.round(load(p)/100)*100,0)+' кг бомб. Больше, чем '+Q+'% соседей.');
  if(!jet&&km>=7.4)g.push('Любит высоту: быстрее всего на '+nf(km)+' км.');
  if(!jet&&(p.guns||[]).some(function(q){return TUR.test(q[0]);}))g.push('Сзади стрелок: просто так в хвост не зайдёшь.');
  if(!jet&&en&&en.n===2)g.push('Два мотора: на одном дотянет домой.'); else if(!jet&&en&&en.n>2)g.push('Моторов '+en.n+': потерять один не страшно.');
  if(S!=null&&S>=80)g.push('Хорошо платит: серебра на '+Math.round(p.sl*100)+'%, больше, чем у '+S+'% соседей.');
  if(/^r\d/.test(et)&&en.n===1&&g.length<2)g.push('Мотор охлаждает воздух: радиатора нет, одной пулей не остановишь.');
  if(F!=null&&F<=15)b.push('Залп слабее, чем у соседей: '+barrels(p)+'. Подходи ближе и держи дольше.');
  if(!jet&&km>0&&km<=2.6)b.push('Быстрее всего у земли, на '+nf(km)+' км. Выше мотору не хватает воздуха.');
  if(S!=null&&S<=15)b.push('Платит мало: серебра на '+Math.round(p.sl*100)+'%, меньше, чем у '+(100-S)+'% соседей.');
  if(/^[ivh]\d/.test(et)&&b.length<2)b.push('Мотор охлаждает вода: одна пуля в радиатор, и скоро он встанет.');
  if(bomb&&b.length<2)b.push('Большой и заметный. Без высоты и своих рядом долго не живёт.');
  if(!g.length)g.push('Ровный во всём, ошибок прощает много.'); if(!b.length)b.push('Явных дыр нет. Главное не терять скорость.');
  return {good:g.slice(0,3),bad:b.slice(0,3)}; };

/* чем фильтр видит оружие */
K.short=function(a){ var k=a.k; if(k==='ir')return 'сзади с '+nf((a.rear||0)/1000)+' км, '+(a.front>1500?'в лоб с '+nf(a.front/1000)+' км':'в лоб не видит');
  if(k==='arh')return 'свой радар с '+nf(a.see||16)+' км, поворот '+nf(a.G,0)+'g'; if(k==='sarh')return 'нужен твой радар, поворот '+nf(a.G||15,0)+'g'; if(k==='cmd_aa')return 'ведёшь сам';
  if(k==='agt'||k==='agi'||k==='gbt')return a.see?'танк с '+nf(a.see)+' км'+(a.sur>a.see?', точка с '+nf(a.sur)+' км':''):'камера в носу';
  if(k==='agl'||k==='gbl')return 'по лазеру'+(a.see?' с '+nf(a.see)+' км':''); if(k==='beam')return (a.rc?'держишь крест, до ':'внутри луча, до ')+nf(a.d/1000,0)+' км'; if(k==='cmd')return 'ведёшь сам, как модельку'; if(k==='gbs')return 'по точке на земле';
  if(k==='arm'){var L=K.hears(a);return L.length?'слышит '+L.slice(0,2).join(', ')+(L.length>2?' и ещё '+(L.length-2):''):'слышит старые радары';}
  if(k==='rk')return (a.C?nf(a.C,0)+' мм, ':'')+(a.heat&&a.pen>=150?'прожигает '+nf(a.pen,0)+' мм':a.e?nf(a.e)+' кг тротила':'осколки'); if(k==='bm')return a.e<2?'кассета: россыпь мелких бомб':nf(a.e,0)+' кг тротила'+(a.hd?', с парашютом':''); if(k==='cl')return 'сотня мелких, '+nf(a.m,0)+' кг'; if(k==='np')return nf(a.e||a.m,0)+' кг огня'; if(k==='ash')return 'по кораблям, до '+nf(a.d/1000,0)+' км'; if(k==='tp')return nf(a.e,0)+' кг взрывчатки'; return ''; };
/* база: на вики игры — 6 бомб Mk 83 в симуляторе на высоких рангах; урон одной Mk 83 по файлам игры 0,59 т */
K.BASE=3.54;K.need=function(a){return a.bd?Math.max(1,Math.ceil(K.BASE/a.bd-.001)):0;};
K.hears=function(a){return SAMS.filter(function(s){return SAMband(a).indexOf(s.b)>=0;}).map(function(s){return s.n;});};
K.fly=function(a,km){var v=Math.max(200,(a.V||(a.k==='beam'?1.8:1.4))*330*.72);return Math.round(km*1000/v);};
var sec=function(n){return n+' '+pl(n,'секунду','секунды','секунд');};
/* с какого расстояния удобно бить, км */
K.from=function(a){var k=a.k;if(k==='rk')return a.C>=200?1.6:1.4;if(k==='beam')return Math.min(8,a.d/1000*.8);if(k==='agt'||k==='agi')return Math.max(2.5,Math.min(a.see||6,a.d/1000*.75));if(k==='agl')return Math.max(3,Math.min(a.see||8,a.d/1000*.7));if(k==='cmd')return Math.min(4,a.d/1000*.4);if(k==='arm')return Math.max(8,Math.min(25,a.d/1000*.35));return 0;};

/* как пользоваться: шаги с цифрами. [X] — кнопка */
K.steps=function(a,p){ var x=p&&p.x||null,k=a.k,km=K.from(a),f=K.fly(a,km||4),pod=!x||x.tgp,T=sec;
  if(a.n==='ЛМУР')return ['Виси за холмом. Поднимись, пока не увидишь танк. Зажми [X]: камера, крест на танк, [Мышь 5].','[Пробел], и сразу вниз за холм. Лететь ей примерно '+T(f)+', цель она запомнила сама.','Сменить цель в полёте нельзя. Для этого есть другая: ЛМУР (УПР).'];
  if(/^ЛМУР/.test(a.n))return ['Виси за холмом. [X]: камера, крест на место, где танк, [Мышь 5].','[Пробел], и сразу вниз. Лететь ей примерно '+T(f)+', тебя уже никто не видит.','[U]: пересел в ракету и смотришь её глазом. Нашёл танк получше, [ЛКМ], она довернёт.'];
  switch(k){
  case 'agt':case 'agi': return ['Зажми [X]: теперь смотришь глазом ракеты. '+(k==='agi'?'Танк с заведённым мотором светится белым.':'Картинка как с обычной камеры, поэтому днём.'),'Крест на танк, [Мышь 5]. Танк она цепляет с '+nf(a.see||4)+' км'+(a.sur>a.see?', место на земле с '+nf(a.sur)+' км. Едет — бери танк, стоит — хватит и точки.':'. Не взяла — подлети ближе и нажми ещё раз.'),'[Пробел] и сразу отворот. С '+nf(km)+' км лететь '+T(f)+', дальше она сама.'];
  case 'gbt': return ['Набери 4–5 км высоты: мотора нет, чем выше бросил, тем дальше улетит.','Зажми [X], крест на танк, [Мышь 5]. Танк берёт с '+nf(a.see||4)+' км'+(a.sur>a.see?', точку на земле с '+nf(a.sur)+' км.':'.'),'[Пробел] и в сторону. Бомба помнит картинку и доводит сама.'];
  case 'agl': return ['[X] камера, крест на танк, [Y] держит его. Потом лазер: [2].','С '+nf(km)+' км жми [Пробел]. Лететь примерно '+T(f)+'.',pod?'Камера висит под крылом и крутится назад: отворачивай, а пятно оставь на танке до взрыва.':'Лазер стоит в носу и светит вперёд. Лети на танк, пока не попадёшь, потом резко вниз и вбок.'];
  case 'beam': if(a.rc)return ['[ПКМ]: прицел. Крест на танк, [Y] держит его сам.','С '+nf(km)+' км [Пробел]. Ракета сама выходит на крест и долетает примерно за '+T(f)+'.','Держи крест до взрыва. Попал, и сразу вниз за холм.']; return ['[X], крест на танк, [Y]: камера вцепилась и держит сама.','Лазер [2]. С '+nf(km)+' км [Пробел]. Ракета едет внутри луча, долетит примерно за '+T(f)+'.','Попал — крест на следующего. Отворачивать нельзя, пока она летит.'];
  case 'cmd': return ['Пикируй полого на танк с '+nf(km)+' км, [Пробел].','Держи огонёк в хвосте ракеты точно на танке. Рули чуть‑чуть, с опережением.','Лететь примерно '+T(f)+'. Всё это время ты летишь прямо, поэтому зениток рядом быть не должно.'];
  case 'gbl': return ['Набери 4–5 км, поймай танк в камеру [X], закрепи [Y].','[Пробел]: бомба упадёт секунд через 25–30.','Лазер [2] включи на последних десяти секундах и держи пятно на танке.'+(pod?' Камера под крылом сделает это на отвороте.':' Лазер в носу, поэтому разворачиваться рано.')];
  case 'gbs': return ['Наведи камеру на место и поставь точку: [Alt]+[Колесо].','Набери 4–6 км высоты и лети на точку.','[Пробел]. Она летит по координатам, поэтому бей по тем, кто стоит.'];
  case 'arm': var h=K.hears(a);return ['Круг СПО запищал, значит, радар светит. Выбери ракету на [R].','На экране появятся буквы того, кого она слышит. Наведи, [Мышь 5].'+(h.length?' Эта слышит: '+h.join(', ')+'.':' Эта ловит только старые радары.'),'[Пробел] с '+nf(km,0)+' км и к земле.'+(a.ins?' Выключит радар — долетит по памяти.':' Выключит радар — ракета ослепнет.')];
  case 'rk': var big=a.C>=112,ci=!x||x.ccipr;return ci?['[R] выбери ракеты, [4] включи вычислитель. На стекле появится кружок: туда сейчас упадёт ракета.','Полого вниз, градусов двадцать. С '+(big?'двух':'полутора')+' километров клади кружок на танк.',(big?'По одной: [Ctrl]. Крупной хватит и попадания рядом.':'Залп на полсекунды: [Ctrl]. ')+' На семистах метрах уже отворачивай.']:['Вычислителя у этого самолёта нет. Прицел показывает нос, а ракета за километр проседает метров на пять‑десять.','Подойди на 800 метров, прицел чуть выше крыши.','Короткий залп [Ctrl], посмотри на пыль, поправь и повтори. Отворот на пятистах.'];
  case 'bm':case 'cl':case 'np': var cc=!x||x.ccrp;if(cc)return ['Поставь точку на танке: [Alt]+[Колесо].','Лети на неё ровно и держи [Пробел]. Самолёт сам посчитает и бросит.',k==='cl'?'Высота не меньше 300 метров, чтобы успела раскрыться.':a.hd?'С парашютом можно идти на ста метрах: бомба отстанет, осколки тебя не догонят.':'Высота не меньше '+(a.m>=400?500:300)+' метров, иначе достанет своими осколками.'];
    if(x&&x.ccipb)return ['Пикируй под 30–40 градусов. На стекле ползёт кружок: туда упадёт бомба.','Кружок дошёл до танка — [Пробел].',a.hd?'Парашют отстаёт быстро: бросать можно с пятидесяти метров.':'Выходи не ниже '+(a.m>=400?500:300)+' метров.'];
    return ['Расчёта нет. Зайди на километр высоты, танк впереди внизу.','Пикируй градусов на сорок прямо в него.','Когда танк уходит под нос, скажи «раз» и жми [Пробел]. Потом сразу на себя.'];
  case 'ir': return ['Выбери ракету [R]: в наушниках тихое шипение, она ищет тепло.','Поймай самолёт в кружок, [Мышь 5]. Звук стал высоким — держит. '+(a.front>1500?'В лоб хватает с '+nf(a.front/1000)+' км, в хвост с '+nf((a.rear||0)/1000)+'.':'Видит только сзади, с '+nf((a.rear||0)/1000)+' км.'),'[Пробел] с '+(a.G>=30?'полутора‑двух':'километра‑полутора')+' километров. '+(a.gw?'Глаз после пуска сужается: вспышки её почти не путают.':'Если он сыплет ловушки, подожди и пусти вторую.')];
  case 'sarh': return ['Радар: [Колесо] на отметку, рамка стала сплошной.','Жди, пока он войдёт в зону пуска на экране радара. Высоко и быстро зона больше.','[Пробел] и держи его в захвате до взрыва. Можно лететь боком к нему, лишь бы не выпал из радара.'];
  case 'arh': return ['Радар: [Колесо] на отметку или [T], следующая.','[Пробел] с 15–20 км на высоте, у земли с 8–10.','До '+nf(a.see||16,0)+' км веди сам, потом она включит свой радар. Ты уже уходишь вниз.'];
  case 'cmd_aa': return ['Подойди сзади, где он не крутится. [Пробел] с полутора километров.','Смотри на огонёк в хвосте ракеты и веди его на самолёт.','Работает только по тем, кто летит прямо: бомбардировщики, зазевавшиеся.'];
  case 'ash': return ['Захвати корабль радаром [Колесо] или точкой.','[Пробел] с двадцати‑сорока километров.','Разворот. Она пойдёт над водой сама.'];
  case 'tp': return ['Снизься до 50–100 метров, скорость до 300.','Целься перед носом корабля: он уйдёт, пока она плывёт.','[Пробел] с километра‑полутора.'];
  case 'gun': return ['По самолёту: 300–500 метров, метка упреждения перед носом врага, [ЛКМ].',a.mg?'По танку бесполезно: это пулемёт. По грузовикам и открытым зениткам можно.':'По танку: пикируй под 30–40 градусов в крышу и корму.'+(!x||x.ccipg?' [3] включает вычислитель, он рисует, куда лягут снаряды.':''),'Полсекунды огня, посмотрел, поправил. Длинной очередью ты просто выбросишь патроны.'];
  } return []; };

/* число словом, с большой буквы: m — мужской род */
K.num=function(n,m){var w=['','Одна','Две','Три','Четыре','Пять','Шесть','Семь','Восемь','Девять','Десять'];return n===1&&m?'Один':n===2&&m?'Два':w[n]||String(n);};
/* готовые наборы */
K.GO={tank:['Выбить танки','tank'],aaa:['Снять зенитку','aaa'],air:['Подраться','air'],base:['Сжечь базу','base']};
K.sets=function(p){var s=S[p.id]||{};return ['tank','aaa','air','base'].filter(function(g){return s[g];}).map(function(g){return {g:g,n:K.GO[g][0],L:s[g][0].map(function(q){return {t:q[0],a:A[q[1]],i:q[1],q:q[2]};}),pod:s[g][1],all:s.n};});};
var AAK=/^(ir|sarh|arh)$/;
K.sum=function(st){var m={},o=[];st.L.forEach(function(l){if(!m[l.i]){m[l.i]={i:l.i,a:l.a,q:0};o.push(m[l.i]);}m[l.i].q+=l.q;});var w={agi:9,agt:9,beam:9.5,agl:8,gbt:8,gbl:7,arm:st.g==='aaa'?12:1,gbs:4,rk:3,bm:4,cl:3,np:4,cmd:3};return o.sort(function(a,b){var s=function(q){return st.g==='air'?(q.a.k==='arh'?3:q.a.k==='sarh'?2:1):AAK.test(q.a.k)?-1:(w[q.a.k]||0)+(st.g==='base'?(q.a.bd||0)*q.q*4:0)+(q.a.C>=112&&q.a.k==='rk'?1:0);};return s(b)-s(a);});};
K.role=function(q,st,first){var a=q.a,k=a.k;if(AAK.test(k)&&st.g!=='air')return 'на случай, если кто‑то сядет на хвост'; if(st.g==='base'){var nd=K.need(a);return nd?'на базу нужно примерно '+nd+' '+pl(nd,'штука','штуки','штук'):K.short(a);} if(k==='rk')return (a.C>=112?'по одной на танк, ':'залпами, ')+K.short(a); if(k==='bm')return (first?'':'на добивание, ')+K.short(a); return K.short(a);};
K.idea=function(p,st){ var L=K.sum(st),m=L[0],a=m.a,g=L.filter(function(q){return !AAK.test(q.a.k);}),t; if(st.g==='tank'){ if(GUIDED.test(a.k)){t=g.filter(function(q){return GUIDED.test(q.a.k);}).reduce(function(s,q){return s+q.q;},0);return K.num(t,1)+' '+pl(t,'точный выстрел','точных выстрела','точных выстрелов')+' за вылет. Сначала '+a.n+', остальное потом.';} if(a.k==='bm')return K.num(m.q)+' '+pl(m.q,'бомба','бомбы','бомб')+'. По одной на танк, не вываливай сразу.'; return a.C>=200?K.num(m.q)+' '+pl(m.q,'тяжёлая ракета','тяжёлые ракеты','тяжёлых ракет')+'. По одной на танк, залпом жалко.':a.C>=112?'Крупные ракеты: по две на танк, заход за заходом.':'Ракеты кладёшь короткими залпами, заход за заходом.'; }
  if(st.g==='aaa')return a.k==='arm'?'Пусть зенитка сама выдаст себя: светит радаром — получает '+a.n+'.':'Бей оттуда, куда она не достаёт, и сразу за холм.'; if(st.g==='air')return a.k==='ir'?'Подкрался, пустил, ушёл.'+(K.arms(p).some(function(w){return /^(sarh|arh)$/.test(w.k);})?'':' Дальних ракет у него нет.'):L.some(function(q){return q.a.k==='ir';})?'Дальней ракетой встречай, тепловой добивай.':'Бей издалека и сразу уходи: для ближнего боя ничего нет.'; t=g.reduce(function(s,q){return s+(q.a.bd||0)*q.q;},0)/K.BASE;var fire=g.some(function(q){return q.a.k==='np';});return (t>=1.9?'Хватит примерно на '+Math.floor(t+.1)+' '+pl(Math.floor(t+.1),'базу','базы','баз')+' за вылет.':t>=.95?'Хватит на одну базу.':'Одну базу сжигаешь за '+Math.ceil(1/Math.max(.05,t))+' захода или вместе с кем‑то.')+(fire?' Огонь бьёт по базам в разы сильнее обычных бомб.':''); };

/* глаза и уши */
/* радар самолёта: кто сделал, что умеет. Цифры из файлов датчиков */
K.rdr=function(p){var k=window.RADP&&RADP[p.id],a=k&&RAD[k],n=k&&RADN[k];if(!a)return null;var M=n.m.map(function(q){return q[0];}),has=function(c){return M.indexOf(c)>=0;},kd=/2052|j_apg_2|su_n_010a/.test(k)?'a':/su_n_011r|su_n_035|su_v_004/.test(k)?'e':M[0]==='r'?'r':has('m')||has('h')||has('v')?'d':has('t')?'t':has('p')?'p':M[0],air=n.m.filter(function(q){return 'pthmv'.indexOf(q[0])>=0;}),best=(air.length?air:n.m).reduce(function(b,q){return q[1]>b[1]?q:b;});return {k:k,n:nb(a[0]),by:a[1],t:a[2],nm:a[3],kd:kd,how:RHOW[kd],m:n.m,M:M,az:n.az,bw:n.bw,w:n.w,tws:n.tws,acm:n.acm,r:best[1],rm:best[2],who:'<p>Сделали: '+a[1]+'.'+(a[3]?' '+a[3]:'')+'</p>'};};
K.withRad=function(k){return P.filter(function(p){return window.RADP&&RADP[p.id]===k;});};
K.radar=function(p){var r=p.x&&p.x.rad,d=K.rdr(p);if(!r&&!d)return null;var L=[],o=d||{kd:r.pd?'d':'p',r:r.r,az:r.az,M:[],tws:r.tws,acm:r.acm},sm=o.kd==='r',hs=function(c){return o.M.indexOf(c)>=0;};
if(sm)L.push('Это дальномер: меряет, сколько метров до того, кто прямо перед носом. Искать им нельзя.');
else if(o.kd==='s')L.push('Ищет корабли километров с '+nf(o.r,0)+'. Самолётов не показывает.');
else if(o.kd==='g')L.push('Рисует карту земли и ведёт самолёт низко в темноте. Самолётов в воздухе не ищет.');
else{L.push('Истребитель видит километров с '+nf(o.r,0)+', по '+o.az+'° в каждую сторону.');L.push(/[dae]/.test(o.kd)?'Доплер: находит и тех, кто крадётся у самой земли.':o.kd==='t'?'У земли ищет в отдельном режиме, километров с '+nf((o.m.filter(function(q){return q[0]==='t';})[0]||[0,19])[1],0)+'.':'Того, кто прижался к земле, не увидит. Ищи врагов на фоне неба.');if(o.tws)L.push('СНП: помнит нескольких сразу, и они об этом не знают.');if(o.acm&&!sm)L.push('БВБ на [B]: сам хватает первого, кто попал перед нос.');if(hs('g')||r&&r.gmti)L.push('Показывает танки, которые едут.');if(hs('i')||r&&r.ir)L.push('ОЛС: тепловой глаз'+(r&&r.ir?' до '+nf(r.ir,0)+' км':'')+'. Враг о нём не узнаёт.');}
return {n:d?d.n:r.n,sm:sm,r:o.r,az:o.az,L:L};};
K.rwr=function(p){var r=p.x&&p.x.rwr;if(!r)return null;var ty=r.sec===1?'one':r.id>=5&&r.sec!==12?'let':r.sec===12?'lamp':'four',L=[({one:'Самый простой: пищит, если сзади кто‑то светит. Больше ничего не знает.',four:'Четыре лампочки: спереди, сзади, слева, справа. Кто светит, не говорит.',lamp:'Лампочки вокруг силуэта и столбик силы: чем больше горит, тем ближе.','let':'Пишет буквами, кто именно светит, и показывает, откуда.'})[ty]];L.push(r.trk?'Отличает захват от простого поиска.':'Захват от поиска не отличает: любой писк считай опасным.');L.push(r.lau?'Кричит, когда пустили радарную ракету.':'О пуске не скажет, следи за дымом.');return {n:r.n,ty:ty,L:L};};
K.price=function(p){var q=p.p||{},u=q.usd,now=Date.now();if(!p.prem)return q.clan?['Открывается с полком','очки капают за бои в полку']:['Открывается за очки',p.r+' ранг '+({ussr:'СССР'}[p.c]||'')];if(q.gold)return [nf(q.gold,0)+' орлов','прямо в ангаре'];if(u){var s=u.old&&u.until*1000>now;return ['$'+u.usd,s?'вместо $'+u.old:'в магазине Gaijin',s];}return ['Сейчас не купить','бывает на рынке и по праздникам'];};
K.sale=function(p){var u=p.p&&p.p.usd;return !!(u&&u.old&&u.until*1000>Date.now());};
K.wing=function(p){if(K.heli(p))return 'Короткое: держит подвески и на скорости немного помогает винту.';var t=K.type(p),k=t?t.k:'';if(/^(mig23|mig27|su17|su24|f14|f111|tornado)/.test(k))return 'Крыло складывается. Раскрыто — держит на малой скорости, сложено — разгоняет.';if(/(mirage|kfir|f102|f106|draken|viggen|javelin|su15|su11|mig21|j7|f2a_)/.test(k))return 'Треугольное. Тонкое, прочное, не боится сверхзвука. На долгом вираже съедает скорость.';if(p.r>=7)return 'Держит до девяти перегрузок. На больших углах спереди работает наплыв: он закручивает воздух, и крыло не срывает поток.';if(p.r>=5)return 'Стреловидное: воздух встречает его наискосок, и звуковой барьер начинается позже.';return 'Прямое. Лучше всего держит на малой скорости, поэтому поршневые так крутятся.';};
})();
