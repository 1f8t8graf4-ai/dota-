"use strict";
/* dl30duh — Макс другого Claude (people12/anime-cel/src/duh8.js) внутри stage: тот же код, функции наружу.
   Голова анфас переписана (Андрей: «лица Макса сделай норм»): по фото Козловского — растрёпанная тёмная чёлка прядями на лоб,
   челюсть шире, щетина, густые прямые брови, глаза крупнее и живые (моргают, смотрят, закрываются), рот говорит.
   Та же модель — Шеф (седой зачёс), Миша (лысый, белая рубашка), Вадим (светлый пробор), коллеги: меняются цвета и причёска.
   DUH.ready — промис; STYA — интерфейс вида A для dl30.js. Стиль рисовки — Б (roto2) другого Claude: ротоскоп без контура. */
const DUH={f:null,P:null,E:null};
const DUH_HEAD=`function headFront() {
    const E = DUH.E || {}, P = DUH.P || { hs: 'messy', stub: .5 }, op = E.open ?? 1, talk = E.talk || 0, md = E.mood || 'neutral', lk = E.look || [0, 0];
    const face = [[0, 0], [.12, .012], [.21, .05, true], [.285, .145], [.33, .27, true], [.35, .39], [.362, .52], [.366, .62], [.356, .74], [.32, .86], [.18, .945], [0, .965]];
    const F = [...face, ...mir(face).reverse().slice(1, -1)];
    for (const sg of [1, -1]) { const ear = [[.35, .40], [.42, .43], [.435, .52], [.42, .60], [.365, .61]].map(([x, y]) => [x * sg, y]); fill(ear, sg * LSG() > 0 ? C.skin[1] : C.ear); fill([[.37, .45], [.40, .47], [.40, .55], [.375, .56]].map(([x, y]) => [x * sg, y]), C.skinD); }
    RIMOK = { x0: .2, y1: .5 }; cel(F, C.skin, .035, .012); RIMOK = false;
    if (P.hs === 'bald') { RIMOK = { x0: .2, y1: 1.2 }; cel([[.36, .72], [.41, .8], [.42, .88], [.38, 1.0], [.22, 1.09], [0, 1.11], [-.22, 1.09], [-.38, 1.0], [-.42, .88], [-.41, .8], [-.36, .72], [0, .8]], C.skin, .04, .02); RIMOK = false; }
    fill(SX([[.33, .86], [.355, .72], [.36, .55], [.345, .39], [.33, .27], [.285, .145], [.21, .05], [.12, .012], [.08, .035], [.17, .08], [.24, .18], [.275, .3], [.28, .45], [.285, .6], [.275, .74]]), C.skin[1]);
    // щетина: челюсть, подбородок и над губой — полупрозрачно, по форме
    if (P.stub) fill([[.345, .5], [.335, .32], [.28, .16], [.2, .07], [.1, .025], [0, .015], [-.1, .025], [-.2, .07], [-.28, .16], [-.335, .32], [-.345, .5], [-.3, .42], [-.2, .3], [-.12, .25], [-.11, .215], [-.06, .225], [0, .232], [.06, .225], [.11, .215], [.12, .25], [.2, .3], [.3, .42]], 'rgba(52,36,32,' + (.26 * P.stub).toFixed(3) + ')');
    if (P.old) { line([[-.2, .64], [.2, .64]], .008, 'rgba(120,80,64,.5)'); line([[-.16, .68], [.16, .68]], .007, 'rgba(120,80,64,.4)'); for (const sg of [1, -1]) line([[sg * .09, .43], [sg * .15, .41], [sg * .22, .43]], .007, 'rgba(120,80,64,.5)'); for (const sg of [1, -1]) line([[sg * .1, .25], [sg * .14, .17]], .008, 'rgba(120,80,64,.5)'); }
    // брови: густые, по настроению (тревога — внутренние концы вверх, злость — вниз)
    const bi = md === 'worry' ? .03 : md === 'angry' ? -.03 : 0;
    for (const sg of [1, -1]) { const bs = md === 'smirk' && sg > 0 ? .02 : 0; fill([[.035, .558 + bi], [.15, .6 + bs], [.265, .594 + bs], [.3, .565], [.17, .56 + bs * .5], [.04, .528 + bi]].map(([x, y]) => [x * sg, y]), C.brow); }
    // глаза: крупнее, радужка тёмная, веко закрывает сверху, взгляд
    for (const cx of [.15, -.15]) {
      const cy = .495, al = [[-.082, 0, true], [-.042, .032], [.036, .03], [.082, .002, true], [.036, -.023], [-.036, -.025]].map(([x, y, s]) => [cx + x, cy + y, s]);
      const Pe = fill(al, C.eyeW);
      G.save(); G.clip(Pe); ell(cx + .006 + lk[0] * .025, cy + .002 + lk[1] * .012, .039, .042, C.iris); ell(cx + .006 + lk[0] * .025, cy + .002 + lk[1] * .012, .017, .019, '#120b08'); ell(cx - .006 + lk[0] * .025, cy + .016, .008, .008, 'rgba(255,255,255,.75)');
      if (op < 1) { const ly = cy + .034 - .062 * (1 - op); fill([[cx - .1, cy + .06], [cx + .1, cy + .06], [cx + .1, ly], [cx - .1, ly]], C.skin[0]); } G.restore();
      if (op > .05) line([[cx - .086, cy - .003], [cx - .044, cy + .036 - .06 * (1 - op)], [cx + .036, cy + .034 - .06 * (1 - op)], [cx + .086, cy + .005]], .024, C.feat);
      else line([[cx - .08, cy - .004], [cx, cy - .016], [cx + .08, cy - .002]], .016, C.feat);
      line([[cx - .06, cy - .024], [cx + .05, cy - .023]], .007, 'rgba(90,55,40,.4)');
    }
    if (FS()) {
      const sh = ST(C.skin[1]), soft = MODE === 'roto2' ? 'rgba(120,80,64,.42)' : 'rgba(150,100,80,.38)';
      for (const sg of [1, -1]) fill([[.035, .552], [.12, .575], [.24, .572], [.29, .548], [.24, .54], [.15, .54], [.06, .54]].map(([x, y]) => [x * sg, y]), sg * LSG() > 0 ? sh : soft);
      fill(SX([[.35, .47], [.26, .41], [.21, .3], [.2, .2], [.15, .07], [.26, .13], [.31, .25], [.335, .37]]), sh);
      fill(SX([[.02, .49], [.045, .38], [.065, .3], [.025, .29], [.0, .36]]), sh);
    }
    fill(SX([[.012, .50], [.045, .37], [.066, .30], [.035, .272], [.02, .32]]), C.skin[1]);
    fill([[-.058, .29], [.064, .29], [.0, .26]], C.skinD);
    ell(.036, .283, .016, .008, '#8f5f4c'); ell(-.034, .283, .013, .007, '#a06a55');
    // рот: говорит — открыт; ухмылка — уголок вверх
    if (talk > .05) { fill([[-.075, .17], [-.03, .178 + talk * .012], [.03, .178 + talk * .012], [.075, .17], [.04, .17 - talk * .05], [-.04, .17 - talk * .05]], '#4a1c1a'); fill([[-.04, .172 - talk * .03], [.04, .172 - talk * .03], [.03, .17 - talk * .046], [-.03, .17 - talk * .046]], '#b45a52'); }
    else if (md === 'smirk') line([[-.08, .162], [-.02, .158], [.04, .166], [.09, .186]], .017, C.lip);
    else if (md === 'worry') line([[-.08, .158], [-.03, .168], [.03, .168], [.08, .158]], .016, C.lip);
    else line([[-.08, .168], [-.03, .16], [.03, .161], [.08, .17]], .016, C.lip);
    ell(.005, .126, .034, .009, C.skin[1], .7);
    // причёски
    if (P.hs === 'messy') {   // Макс: растрёпанная тёмная, пряди падают на лоб неровно, виски объёмом
      const H = [[.355, .53, true], [.415, .66], [.44, .84], [.41, 1.0], [.3, 1.1], [.16, 1.16], [.06, 1.13], [-.04, 1.18], [-.16, 1.14], [-.3, 1.1], [-.41, .99], [-.445, .83], [-.42, .66], [-.355, .53, true],
        [-.33, .64], [-.29, .79, true], [-.25, .72, true], [-.17, .84, true], [-.1, .65, true], [-.05, .77, true], [.04, .71, true], [.09, .85, true], [.16, .69, true], [.22, .81, true], [.27, .74, true], [.31, .8, true], [.335, .66], [.338, .56, true]];
      RIMOK = { x0: .3, y1: 1.2 }; cel(H, C.hair, .04, .02); RIMOK = false;
      line([[-.14, .84], [-.06, .96], [.02, 1.08]], .016, C.hairH); line([[.1, .84], [.18, .96], [.28, 1.04]], .014, C.hairH); line([[-.3, .84], [-.36, .95], [-.3, 1.04]], .012, C.hairH);
      line([[.04, 1.12], [.1, 1.2], [.07, 1.25]], .02, C.hair[0]); line([[-.08, 1.15], [-.04, 1.22]], .018, C.hair[0]);
    } else if (P.hs === 'grey') {   // Шеф: седой зачёс назад, залысины
      const H = [[.355, .55, true], [.405, .68], [.425, .85], [.39, 1.0], [.23, 1.09], [0, 1.11], [-.23, 1.09], [-.39, 1.0], [-.425, .85], [-.405, .68], [-.355, .55, true], [-.33, .66], [-.3, .8], [-.18, .88], [0, .9], [.18, .88], [.3, .8], [.33, .66]];
      RIMOK = { x0: .3, y1: 1.2 }; cel(H, C.hair, .04, .02); RIMOK = false;
      for (let i = 0; i < 6; i++) line([[-.25 + i * .1, .9], [-.22 + i * .1, 1.0], [-.15 + i * .08, 1.08]], .009, C.hair[1]);
    } else if (P.hs === 'side') {   // Вадим: аккуратный светлый пробор слева, чёлка вбок
      const H = [[.355, .53, true], [.40, .66], [.425, .83], [.39, 1.0], [.23, 1.1], [0, 1.13], [-.23, 1.1], [-.39, .995], [-.425, .83], [-.405, .66], [-.355, .53, true], [-.33, .64], [-.3, .77], [-.2, .88, true], [-.1, .82], [.05, .8], [.2, .77], [.3, .74], [.335, .66], [.338, .56, true]];
      RIMOK = { x0: .3, y1: 1.2 }; cel(H, C.hair, .04, .02); RIMOK = false;
      line([[-.2, .88], [-.24, 1.0], [-.2, 1.08]], .014, C.hair[1]); line([[-.1, .86], [.08, .96], [.26, .98]], .016, C.hairH);
    } else if (P.hs === 'bald') { fill([[-.2, 1.0], [-.05, 1.07], [.05, 1.06], [-.12, .98]], 'rgba(255,255,255,.22)'); }
  }
  `;
DUH.ready=(async()=>{const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  let b=src.slice(src.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));
  b=b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'');
  const i0=b.indexOf('function headFront() {'),i1=b.indexOf('function sideNeck(');if(i0<0||i1<0)console.error('dl30duh: не нашёл headFront');
  b=b.slice(0,i0)+DUH_HEAD+b.slice(i1);
  b='let G;'+b+';return {standFront,walker,sitSide,headFront,headSide,office,C,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m},HS};';
  DUH.f=new Function('W','H',b)(W,H);DUH.C0=JSON.parse(JSON.stringify(DUH.f.C));})();
// цвета и причёски героев (C — объект duh8: пара [свет, тень])
const DUHP={
  max:{hs:'messy',stub:.55,tie:['#f1efe9','#c9c6bc']},boss:{hs:'grey',stub:0,old:1,hair:['#b9bcc2','#8a8d94'],hairH:'#d8dadf',brow:'#8a8d94',skin:['#e2ae90','#c38e74'],tie:['#7a1c26','#4e1018'],suit:['#2b2f38','#1c1f26']},
  misha:{hs:'bald',stub:.7,skin:['#e0a585','#bd8266'],suit:['#f2f0ea','#c9c6bc'],lapel:['#f2f0ea','#c9c6bc'],tie:['#f2f0ea','#d8d5cc'],shirt:['#f2f0ea','#c9c6bc'],seam:'#b8b4aa'},
  vadim:{hs:'side',stub:0,hair:['#d9b56a','#b08a48'],hairH:'#f2d898',brow:'#b08a48',skin:['#f0c2a2','#d29e80'],suit:['#26324a','#18203a'],lapel:['#2c3a56','#1a2440'],shirt:['#a9c6e6','#7f9cc0'],tie:['#1e2436','#10141f']},
  col1:{hs:'side',stub:0,hair:['#4a3020','#2e1d12'],suit:['#3a3f4a','#25282f'],lapel:['#3f4552','#272b33'],tie:['#26324c','#161e30']},
  col2:{hs:'grey',stub:0,hair:['#5a5654','#3a3634'],suit:['#23272f','#15181d'],tie:['#6a1f28','#401218']},
  col3:{hs:'messy',stub:.2,hair:['#5a4030','#3a2a20'],suit:['#2b3446','#191f2b'],lapel:['#303a4e','#1c2330'],shirt:['#d4e0ee','#a4b2c4'],tie:['#d4e0ee','#a4b2c4']}};
function duhSet(w,o){const D=DUH.f,C=D.C,p=DUHP[w]||DUHP.max;Object.assign(C,JSON.parse(JSON.stringify(DUH.C0)));for(const k of ['hair','hairH','brow','skin','tie','suit','lapel','shirt','seam'])if(p[k])C[k]=p[k];
  DUH.P=p;DUH.E={open:o.open??1,talk:o.talk||0,mood:o.mood||'neutral',look:o.look||[0,0]};}
const STYA={
  face:(c,w,x,y,s,t,o={})=>{const D=DUH.f;D.setG(c);D.mode('roto2');duhSet(w,o);const S=s/1.15;c.save();if(o.tilt){c.translate(x,y);c.rotate(o.tilt);c.translate(-x,-y);}D.pos(x,y+.56*S,S);D.headFront();c.restore();},
  bust:(c,w,x,y,s,t,o={})=>{const D=DUH.f;D.setG(c);D.mode('roto2');duhSet(w,o);const S=s/1.12,br=Math.sin(t*2+x*.01)*S*.01;c.save();if(o.tilt){c.translate(x,y);c.rotate(o.tilt*.5);c.translate(-x,-y);}D.pos(x,y+6.93*S+br,S);D.standFront();c.restore();},
  full:(c,w,x,y,h,t,o={})=>{const D=DUH.f;D.setG(c);D.mode('roto2');duhSet(w,o);const S=h/7.5,br=Math.sin(t*2+x*.01)*S*.012;D.pos(x,y,S);c.save();c.translate(x,y);c.scale(1,1+br/h);c.translate(-x,-y);D.standFront();c.restore();}};
