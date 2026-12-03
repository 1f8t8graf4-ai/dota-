// duh8.js — Макс v7 (03.12): тело и голова заново своим кодом, без рига cast.js.
// Разбор Андрея + Gemini №5: волосы на всю голову, шея без шва, руки без вывиха, профиль сидя — настоящий профиль, туфли, кисти.
// Лист: t 0.5 — стоит анфас + сидит в профиль на тёмно-сером фоне; t 1.5 — головы крупно (анфас и профиль).
// Единицы — «высота головы» (с волосами ≈ 1.03), y вверх от пола. Свет слева-спереди: тень формы — справа/снизу.
(() => {
  const C = {
    suit: ['#323a4b', '#212735'], lapel: ['#394255', '#262c3a'], seam: '#1a1f2a',
    pants: ['#2f3646', '#1f2431'],
    shirt: ['#eef0f3', '#c3c9d3'], tie: ['#3a2430', '#24151d'],
    skin: ['#e8c3a5', '#c99c81'], skinD: '#b8896f', ear: '#d9ab8e',
    hair: ['#3b2a20', '#24180f'], hairH: '#5a4130',
    feat: '#3a2620', brow: '#33241b', lip: '#9a6553', eyeW: '#f1ebe4', iris: '#4a3022',
    shoe: ['#251d18', '#120e0b'], sole: '#0b0908', shoeH: '#5a4a3e',
    chair: ['#4e525b', '#363940'], chairF: '#2c2e34',
    bg0: '#3c3f47', bg1: '#33363d', floor0: '#2d2f35', floor1: '#26282d'
  };
  let OX = 0, OY = 0, S = 1;
  const at = (x, y) => [OX + x * S, OY - y * S];
  // сглаженный контур: точки [x, y, острый угол?]
  function path(pts, open) {
    const q = pts.map(a => ({ x: OX + a[0] * S, y: OY - a[1] * S, s: a[2] }));
    const n = q.length, P = new Path2D(), mid = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
    if (open) {
      P.moveTo(q[0].x, q[0].y);
      for (let i = 1; i < n - 1; i++) { const a = q[i]; if (a.s) P.lineTo(a.x, a.y); else { const m = mid(a, q[i + 1]); P.quadraticCurveTo(a.x, a.y, m.x, m.y); } }
      P.lineTo(q[n - 1].x, q[n - 1].y); return P;
    }
    const st = q[0].s ? q[0] : mid(q[n - 1], q[0]); P.moveTo(st.x, st.y);
    for (let i = 0; i < n; i++) { const a = q[i], b = q[(i + 1) % n]; if (a.s) P.lineTo(a.x, a.y); else { const m = mid(a, b); P.quadraticCurveTo(a.x, a.y, m.x, m.y); } }
    P.closePath(); return P;
  }
  const mir = pts => pts.map(([x, y, s]) => [-x, y, s]);
  const mv = (pts, dx, dy) => pts.map(([x, y, s]) => [x + dx, y + dy, s]);
  // плоская заливка + одна тень по форме (сдвинутая копия — тень остаётся справа и снизу)
  // стиль: cel — плоско + одна тень; ink — тушь по бумаге; sil — силуэт в контровом свете; soft — мягкий вектор с градиентом
  let MODE = 'cel';
  const INK = '#1e1a16', PAPER = '#f2ebdf', SIL = '#121318';
  function hx(c) { const m = /^#([0-9a-f]{6})$/i.exec(c); if (!m) return null; const n = parseInt(m[1], 16); return [n >> 16, n >> 8 & 255, n & 255]; }
  function mixP(c, k) { const a = hx(c), b = hx(PAPER); if (!a) return c; return 'rgb(' + a.map((v, i) => Math.round(v + (b[i] - v) * k)).join(',') + ')'; }
  function lift(c, k) { const a = hx(c); if (!a) return c; return 'rgb(' + a.map(v => Math.round(v + (255 - v) * k)).join(',') + ')'; }
  function cel(pts, col, dx = .06, dy = .025) {
    const P = Array.isArray(pts) ? path(pts) : pts;
    if (MODE === 'sil') { G.fillStyle = SIL; G.fill(P); return P; }
    if (MODE === 'ink') {
      G.fillStyle = mixP(col[0], .62); G.fill(P);
      G.save(); G.clip(P); G.translate(-dx * S * 1.6, dy * S); G.fillStyle = mixP(col[0], .78); G.fill(P); G.restore();
      G.save(); G.strokeStyle = INK; G.lineWidth = .016 * S; G.lineJoin = 'round'; G.stroke(P); G.restore(); return P;
    }
    if (MODE === 'soft') {
      const b = P._bb || bbox(pts); const gr = G.createLinearGradient(b[0], b[1], b[2], b[3]);
      gr.addColorStop(0, lift(col[0], .12)); gr.addColorStop(.55, col[0]); gr.addColorStop(1, col[1]);
      G.fillStyle = gr; G.fill(P); return P;
    }
    if (MODE === 'archer') {   // А — взрослый цел-шейдинг (Archer): контур толще на теневой стороне, жёсткая тень ступенью
      G.save(); G.translate(.011 * S, .008 * S); G.fillStyle = LINE; G.fill(P); G.restore();
      G.fillStyle = col[1]; G.fill(P);
      G.save(); G.clip(P); G.translate(-dx * S * 1.25, dy * S); G.fillStyle = col[0]; G.fill(P); G.restore();
      G.save(); G.strokeStyle = LINE; G.lineWidth = .008 * S; G.lineJoin = 'round'; G.stroke(P); G.restore(); return P;
    }
    if (MODE === 'roto2') {    // Б — ротоскоп без контура: глубокая тень, полутон, свет + холодная кромка от окна
      G.fillStyle = dark(col[1], .3); G.fill(P);
      G.save(); G.clip(P);
      G.save(); G.translate(dx * S * .55, dy * S * .5); G.fillStyle = col[1]; G.fill(P); G.restore();
      G.translate(dx * S * 1.9, dy * S * 1.5); G.fillStyle = col[0]; G.fill(P); G.restore();
      if (RIMOK) { const R = new Path2D(); R.rect(-W, -H, 3 * W, 3 * H); R.addPath(P, new DOMMatrix([1, 0, 0, 1, -.024 * S, 0]));
        const [cx, cy] = at(RIMOK.x0, RIMOK.y1);                                      // кромка только по внешнему краю со стороны окна
        G.save(); G.clip(P); G.beginPath(); G.rect(cx, cy, W, H); G.clip(); G.globalAlpha = .75; G.fillStyle = COLD; G.fill(R, 'evenodd'); G.restore(); }
      return P;
    }
    if (MODE === 'roto') {   // ротоскоп («Помутнение», «Undone»): три тона без переходов и тонкая цветная линия
      G.fillStyle = dark(col[1], .28); G.fill(P);
      G.save(); G.clip(P);
      G.save(); G.translate(-dx * S * .5, dy * S * .5); G.fillStyle = col[1]; G.fill(P); G.restore();
      G.translate(-dx * S * 1.7, dy * S * 1.4); G.fillStyle = col[0]; G.fill(P); G.restore();
      G.save(); G.strokeStyle = dark(col[1], .5); G.lineWidth = .011 * S; G.lineJoin = 'round'; G.stroke(P); G.restore(); return P;
    }
    if (MODE === 'paint') {  // живопись («Аркейн»): мягкий объём, свет из окна справа-сзади кромкой
      const b = bbox(pts), gr = G.createLinearGradient(b[0], b[1], b[2], b[3]);
      gr.addColorStop(0, lift(col[0], .1)); gr.addColorStop(.5, col[0]); gr.addColorStop(1, dark(col[1], .2));
      G.save(); G.clip(P); G.fillStyle = RIM; G.fill(P);
      G.translate(-.028 * S, .006 * S); G.fillStyle = gr; G.fill(P);
      G.translate(-dx * S * .8, dy * S * .8); G.globalAlpha = .35; G.fillStyle = lift(col[0], .12); G.fill(P); G.restore(); return P;
    }
    G.fillStyle = col[1]; G.fill(P);
    G.save(); G.clip(P); G.translate(-dx * S, dy * S); G.fillStyle = col[0]; G.fill(P); G.restore();
    return P;
  }
  let RIM = '#e0b48a';
  const LINE = '#15141b', COLD = '#8fb7e6';
  let RIMOK = false;
  const FS = () => MODE === 'archer' || MODE === 'roto2';
  const LSG = () => MODE === 'roto2' ? -1 : 1;                                       // сторона тени: +1 справа (свет слева), −1 слева (окно справа)
  const SX = pts => LSG() > 0 ? pts : mir(pts);
  const ST = c => MODE === 'roto2' ? dark(c, .22) : c;
  function dark(c, k) { const a = hx(c); if (!a) return c; return 'rgb(' + a.map(v => Math.round(v * (1 - k))).join(',') + ')'; }
  function bbox(pts) { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const [x, y] of pts) { const [a, b] = at(x, y); x0 = Math.min(x0, a); x1 = Math.max(x1, a); y0 = Math.min(y0, b); y1 = Math.max(y1, b); } return [x0, y0, x1, y1]; }
  const fill = (pts, c) => { const P = path(pts); G.fillStyle = MODE === 'sil' ? SIL : MODE === 'ink' ? mixP(c, .45) : MODE === 'soft' ? lift(c, .03) : c; G.fill(P); return P; };
  function line(pts, w, c, cap = 'round') { if (MODE === 'sil') return; G.save(); G.strokeStyle = MODE === 'ink' ? INK : c; G.lineWidth = w * S; G.lineCap = cap; G.lineJoin = 'round'; G.stroke(path(pts, true)); G.restore(); }
  function ell(x, y, rx, ry, c, a = 1) { if (MODE === 'sil' && !/^rgba/.test(c)) c = SIL; else if (MODE === 'ink') c = /^rgba/.test(c) ? 'rgba(60,45,30,.18)' : mixP(c, .3); G.save(); G.globalAlpha = a; G.fillStyle = c; G.beginPath(); G.ellipse(OX + x * S, OY - y * S, rx * S, ry * S, 0, 0, Math.PI * 2); G.fill(); G.restore(); }
  function inLocal(ox, oy, s, fn) { const k = [OX, OY, S]; OX = OX + ox * S; OY = OY - oy * S; S = S * s; fn(); [OX, OY, S] = k; }

  // ================= ГОЛОВА (одна на анфас и профиль; подбородок в 0, волосы до 1.12) =================
  const HS = .975;
  function eye(cx, cy) {
    const al = [[-.068, 0, true], [-.035, .026], [.03, .024], [.068, .002, true], [.03, -.019], [-.03, -.021]].map(([x, y, s]) => [cx + x, cy + y, s]);
    const P = fill(al, C.eyeW);
    G.save(); G.clip(P); ell(cx + .004, cy + .002, .033, .036, C.iris); ell(cx + .004, cy + .002, .014, .016, '#1d130d'); G.restore();
    line([[cx - .072, cy - .003], [cx - .036, cy + .03], [cx + .03, cy + .028], [cx + .072, cy + .004]], .022, C.feat);   // верхнее веко
    line([[cx - .05, cy - .02], [cx + .04, cy - .019]], .007, 'rgba(90,55,40,.45)');
  }
  function headFront() {
    const face = [[0, 0], [.11, .012], [.19, .045, true], [.26, .13], [.31, .25, true], [.335, .36], [.36, .52], [.365, .62], [.355, .74], [.32, .86], [.18, .945], [0, .965]];
    const F = [...face, ...mir(face).reverse().slice(1, -1)];
    // уши
    for (const sg of [1, -1]) { const ear = [[.35, .40], [.415, .43], [.43, .52], [.415, .60], [.365, .61]].map(([x, y]) => [x * sg, y]); fill(ear, sg * LSG() > 0 ? C.skin[1] : C.ear); fill([[.37, .45], [.40, .47], [.40, .55], [.375, .56]].map(([x, y]) => [x * sg, y]), C.skinD); }
    RIMOK = { x0: .2, y1: .5 }; cel(F, C.skin, .035, .012); RIMOK = false;
    // тень по скуле и челюсти на теневой стороне
    fill(SX([[.33, .86], [.355, .72], [.36, .55], [.335, .37], [.31, .25], [.26, .13], [.19, .045], [.11, .012], [.08, .035], [.17, .08], [.23, .17], [.265, .3], [.275, .45], [.28, .6], [.27, .74]]), C.skin[1]);
    // брови
    for (const sg of [1, -1]) fill([[.05, .565], [.15, .59], [.255, .588], [.28, .57], [.17, .563], [.06, .54]].map(([x, y]) => [x * sg, y]), C.brow);
    eye(.15, .5); eye(-.15, .5);
    // нос — одна тень справа и ноздри
    if (FS()) {   // тень по форме: под чёлкой, глазницы, скула и щека в тени, под губой
      const sh = ST(C.skin[1]), soft = MODE === 'roto2' ? 'rgba(120,80,64,.42)' : 'rgba(150,100,80,.38)';
      fill([[-.33, .63], [-.305, .75], [-.22, .785], [-.12, .82], [-.04, .80], [.06, .785], [.17, .77], [.27, .76], [.325, .69], [.338, .56], [.30, .58], [.28, .67], [.2, .71], [.08, .72], [-.04, .735], [-.15, .745], [-.24, .72], [-.29, .66]], soft);
      for (const sg of [1, -1]) fill([[.04, .558], [.12, .58], [.24, .577], [.29, .552], [.24, .545], [.15, .546], [.06, .545]].map(([x, y]) => [x * sg, y]), sg * LSG() > 0 ? sh : soft);   // под бровями
      fill(SX([[.35, .47], [.26, .41], [.21, .3], [.2, .2], [.15, .07], [.26, .13], [.31, .25], [.335, .37]]), sh);                       // плоскость под скулой
      fill(SX([[.02, .49], [.045, .38], [.065, .3], [.025, .29], [.0, .36]]), sh);                                                     // боковая тень носа
    }
    fill(SX([[.012, .50], [.045, .37], [.062, .30], [.035, .275], [.02, .32]]), C.skin[1]);
    fill([[-.055, .29], [.06, .29], [.0, .262]], C.skinD);
    ell(.034, .283, .015, .008, '#8f5f4c'); ell(-.032, .283, .012, .007, '#a06a55');
    // рот спокойной линией, тень под нижней губой
    line([[-.08, .168], [-.03, .16], [.03, .161], [.08, .17]], .016, C.lip);
    ell(.005, .128, .032, .009, C.skin[1], .7);
    // волосы — шапка на всём черепе: макушка, виски до ушей, косой пробор слева
    const H = [[.355, .53, true], [.40, .66], [.425, .83], [.39, 1.0], [.23, 1.10], [0, 1.12], [-.23, 1.095], [-.39, .995], [-.425, .83], [-.405, .66], [-.355, .53, true],
      [-.33, .63], [-.305, .75], [-.22, .785], [-.12, .82], [-.04, .80], [.06, .785], [.17, .77], [.27, .76], [.325, .69], [.338, .56, true]];
    RIMOK = { x0: .3, y1: 1.2 }; cel(H, C.hair, .04, .02); RIMOK = false;
    line([[-.12, .82], [-.2, .95], [-.18, 1.05]], .014, C.hair[1]);        // пробор
    line([[-.06, .84], [.06, .95], [.2, 1.02]], .014, C.hairH);             // прядь на свету
    line([[-.32, .78], [-.36, .9], [-.3, 1.0]], .012, C.hairH);
  }
  function sideNeck(len = .4, sl = 0) {   // шея в профиле: спереди от-под челюсти, сзади от затылка; sl — низ шеи уходит назад (наклон вперёд)
    cel([[.07, .15], [.14, .24], [.36, .36], [.40, .2], [.40 + sl * .4, .0], [.42 + sl, -len, true], [.08 + sl, -len - .02, true], [.06 + sl * .5, -.15], [.055, .03]], C.skin, .04, 0);   // передняя линия — от угла челюсти, не от подбородка
    fill([[.068, .15], [.12, .2], [.19, .262], [.24, .27], [.2, .215], [.13, .14], [.064, .1]], C.skin[1]);   // тень под челюстью — узко, у самой шеи
  }
  function nape() {   // кожа шеи поверх контура черепа под затылком — тем же светом, без линии
    const P = path([[.24, .30], [.30, .37], [.38, .385], [.405, .2], [.41, .06], [.3, .03], [.22, .2]]);
    G.fillStyle = MODE === 'roto2' ? C.skin[1] : C.skin[1]; G.fill(P);
    G.save(); G.clip(P); G.translate(-.04 * S, 0); G.fillStyle = C.skin[0]; G.fill(P); G.restore();
  }
  function headSide(neck = true) {   // смотрит влево; тот же череп, что анфас: ширина лица .73, глубина .85
    if (neck) sideNeck();
    const S0 = [[-.185, .052], [-.218, .074], [-.234, .11], [-.252, .15], [-.238, .185], [-.266, .222], [-.258, .262, true], [-.33, .266], [-.368, .284], [-.378, .314], [-.358, .35], [-.31, .45], [-.285, .52, true],
      [-.31, .60], [-.30, .74], [-.24, .88], [-.04, .965], [.22, .95], [.42, .84], [.49, .64], [.47, .44], [.40, .32], [.22, .27], [.12, .17, true], [.1, .125], [.07, .098], [.0, .078], [-.08, .062], [-.15, .05]];   // низ челюсти с наклоном ~15° к горлу   // низ челюсти почти горизонтально, скруглённо в горло
    cel(S0, C.skin, .03, .012);
    if (!neck && FS()) nape();   // в стилях с контуром — затылок плавно в шею, без шва
    if (!neck && !FS()) line([[.2, .262], [.3, .292], [.405, .322]], .016, C.skin[0]);   // шов затылка с шеей не виден
    // тень по челюсти и под скулой — одной формой
    if (!neck) { G.save(); G.clip(path(S0)); fill([[-.02, .06], [.06, .08], [.1, .12], [.13, .2], [.22, .3], [.3, .3], [.2, .1], [.1, .04]], C.skin[0]); G.restore(); }   // край головы над шеей — тем же светом, только внутри головы   // кожа поверх края головы на шее — без «крючка»
    { const c = hx(C.skin[1]).join(','); fill([[.06, .094], [.1, .13], [.13, .17], [.17, .205], [.15, .12], [.1, .085]], 'rgba(' + c + ',.4)'); }   // одна клиновидная тень под челюстью;   // угол челюсти — одной мягкой тенью   // угол челюсти — мягкой тенью внутри, силуэт не срезан
    // бровь, глаз, рот, ноздря
    fill([[-.30, .595], [-.21, .617], [-.14, .612], [-.135, .594], [-.22, .588], [-.295, .575]], C.brow);
    const al = [[-.27, .505, true], [-.245, .524], [-.19, .522], [-.175, .506, true], [-.21, .489], [-.25, .492]];
    const P = fill(al, C.eyeW); G.save(); G.clip(P); ell(-.243, .505, .02, .03, C.iris); G.restore();
    line([[-.275, .502], [-.245, .53], [-.185, .526], [-.17, .51]], .02, C.feat);
    line([[-.24, .19], [-.195, .183]], .015, C.lip); ell(-.232, .168, .016, .007, 'rgba(150,95,80,.35)');   // намёк на нижнюю губу
    ell(-.31, .278, .026, .012, C.skinD);
    // волосы: шапка до затылка, бакенбард перед ухом, вырез вокруг уха
    const H = [[-.26, .79], [-.31, .90], [-.24, 1.03], [-.04, 1.105], [.21, 1.09], [.42, .97], [.52, .78], [.52, .56], [.49, .44], [.455, .33], [.43, .25], [.405, .19, true], [.385, .23], [.35, .3], [.29, .37], [.24, .45], [.215, .53],
      [.19, .62], [.12, .655], [.05, .61], [.035, .45, true], [-.005, .47], [-.03, .62], [-.13, .74]];
    cel(H, C.hair, .04, .02);
    line([[-.22, .9], [-.05, 1.02], [.18, 1.04]], .014, C.hairH);
    line([[.12, .86], [.32, .9], [.46, .78]], .012, C.hair[1]);
    // ухо поверх волос
    fill([[.07, .40], [.08, .555], [.15, .59], [.19, .50], [.17, .40], [.105, .345]], C.skin[0]);
    fill([[.095, .42], [.105, .53], [.15, .55], [.16, .47], [.135, .41]], C.skinD);
  }

  // ================= СТОИТ АНФАС =================
  function standFront() {
    // тень на полу
    ell(0, -.02, .95, .1, 'rgba(0,0,0,.35)');
    // брюки: две штанины с лёгким сужением, стопы чуть врозь
    const legR = [[.02, 3.6, true], [.60, 3.6, true], [.585, 2.9], [.53, 2.05], [.495, 1.2], [.475, .32], [.48, .22, true], [.13, .2, true], [.125, .32], [.13, 1.2], [.12, 2.05], [.075, 2.85], [.03, 3.3]];
    cel(mir(mv(legR, .03, 0)), C.pants, .05, .0);
    cel(legR, C.pants, .05, .0);
    for (const sg of [1, -1]) { const k = sg > 0 ? 0 : .03; line([[sg * (.31 + k), 3.3], [sg * (.305 + k), 1.2], [sg * (.30 + k), .42]], .012, 'rgba(74,84,104,.7)'); line([[sg * (.18 + k), .42], [sg * (.30 + k), .36], [sg * (.43 + k), .4]], .012, C.pants[1]); }
    // туфли: нос, подъём, подошва, каблук спереди не виден; носки чуть наружу
    for (const sg of [1, -1]) {
      const sh = [[.13, .24], [.11, .13], [.12, .045], [.17, .0, true], [.47, .0, true], [.52, .05], [.52, .15], [.48, .24]].map(([x, y, s]) => [sg * (x + (sg < 0 ? .03 : 0) + .02), y, s]);
      cel(sh, C.shoe, .04, .02);
      fill([[.15, .0], [.5, .0], [.52, .035], [.13, .035]].map(([x, y]) => [sg * (x + (sg < 0 ? .03 : 0) + .02), y]), C.sole);
      ell(sg * (.30 + (sg < 0 ? .03 : 0)) - .04, .15, .07, .025, C.shoeH, .8);
    }
    // пиджак одним силуэтом с рукавами; под мышкой просвет, к талии сужается
    const R = [[.20, 6.25, true], [.50, 6.21], [.76, 6.15], [.91, 6.04], [.97, 5.82], [.975, 5.30], [.97, 4.85], [.955, 4.40], [.93, 3.95], [.905, 3.70, true], [.695, 3.70, true],
      [.70, 3.98], [.695, 4.3], [.685, 4.62, true], [.625, 4.42], [.6, 4.05], [.615, 3.8], [.65, 3.48, true], [.10, 3.40, true]];
    const J = [...R, ...mir(R).reverse()];
    RIMOK = { x0: .82, y1: 7 }; cel(J, C.suit, .06, .02); RIMOK = false;
    // разрез полочек ниже пуговицы — видны брюки
    fill([[.0, 3.98], [.13, 3.41], [-.09, 3.41]], C.pants[1]);
    line([[.02, 4.47], [.0, 3.98], [.13, 3.42]], .012, C.seam);
    // рукав: складки у подмышки и локтя
    for (const sg of [1, -1]) {
      line([[sg * .66, 5.42], [sg * .7, 4.85], [sg * .685, 4.22]], .01, 'rgba(26,31,42,.45)');   // рукав от корпуса
      
      line([[sg * .27, 3.94], [sg * .55, 3.9]], .014, C.seam);                     // клапан кармана
    }
    line([[-.30, 5.2], [-.52, 5.24]], .012, C.seam);                                // нагрудный карман
    // манжеты рубашки и кисти
    for (const sg of [1, -1]) {
      fill([[.70, 3.71], [.90, 3.71], [.893, 3.64], [.707, 3.64]].map(([x, y]) => [sg * x, y]), C.shirt[sg > 0 ? 1 : 0]);
      const hand = [[.715, 3.65], [.885, 3.65], [.905, 3.47], [.90, 3.27], [.875, 3.09], [.84, 2.98], [.795, 2.96], [.765, 3.04], [.745, 3.24], [.725, 3.44]].map(([x, y]) => [sg * x, y]);
      cel(hand, C.skin, .04, .01);
      fill([[.725, 3.56], [.695, 3.41], [.69, 3.29], [.715, 3.25], [.74, 3.36], [.755, 3.5]].map(([x, y]) => [sg * x, y]), sg > 0 ? C.skin[0] : C.skin[1]);
      line([[sg * .81, 3.22], [sg * .805, 3.03]], .008, 'rgba(150,105,85,.6)');
    }
    // шея без шва: уходит в воротник, тень от челюсти сверху
    cel([[-.18, 6.62], [.18, 6.62], [.2, 6.15], [-.2, 6.15]], C.skin, .03, 0);
    fill([[-.18, 6.62], [.18, 6.62], [.19, 6.47], [.1, 6.42], [0, 6.41], [-.1, 6.42], [-.19, 6.47]], C.skin[1]);       // тень от подбородка
    // рубашка в вырезе, галстук, воротник
    const V = [[-.19, 6.17], [.19, 6.17], [.09, 4.78, true], [.0, 4.6, true], [-.09, 4.78, true]];
    cel(V, C.shirt, .04, 0);
    const vP = path(V);
    G.save(); G.clip(vP);
    fill([[-.055, 6.08, true], [.055, 6.08, true], [.042, 5.96, true], [-.042, 5.96, true]], C.tie[0]);
    cel([[-.042, 5.96, true], [.042, 5.96, true], [.088, 5.2], [.082, 4.62, true], [0, 4.52, true], [-.082, 4.62, true], [-.088, 5.2]], C.tie, .03, 0);
    G.restore();
    for (const sg of [1, -1]) cel([[.03, 6.15, true], [.2, 6.3, true], [.225, 6.15], [.13, 5.96, true]].map(([x, y, s]) => [sg * x, y, s]), C.shirt, .02, .01);
    // лацканы с вырезом-«нотчем»
    for (const sg of [1, -1]) {
      const L = [[.20, 6.17, true], [.27, 6.02], [.37, 5.79, true], [.33, 5.72, true], [.43, 5.62, true], [.31, 5.2], [.13, 4.72], [.025, 4.47, true], [.07, 4.95], [.12, 5.5], [.175, 5.95]].map(([x, y, s]) => [sg * x, y, s]);
      const P = cel(L, sg * LSG() > 0 ? [C.lapel[1], C.seam] : C.lapel, .03, .01);
      G.save(); G.strokeStyle = C.seam; G.lineWidth = .012 * S; G.stroke(P); G.restore();
    }
    for (const y of [4.40, 3.98]) { ell(0, y, .028, .028, C.seam); ell(-.007, y + .007, .012, .012, '#4b5468'); }
    if (FS()) {
      const d = ST(C.suit[1]);
      for (const sg of [1, -1]) {
        const k = sg * LSG() > 0;
        fill([[.43, 5.62], [.49, 5.57], [.37, 5.17], [.18, 4.69], [.07, 4.44], [.025, 4.47], [.13, 4.72], [.31, 5.2]].map(([x, y]) => [sg * x, y]), k ? d : 'rgba(18,22,32,.55)');
      }
      fill(SX([[.0, 5.96], [.042, 5.96], [.088, 5.2], [.082, 4.62], [.03, 4.6]]), ST(C.tie[1]));
      for (const sg of [1, -1]) fill([[.585, 5.5], [.665, 5.47], [.705, 4.9], [.695, 4.4], [.66, 4.55], [.64, 4.95]].map(([x, y]) => [sg * x, y]), sg * LSG() > 0 ? 'rgba(10,13,20,.55)' : 'rgba(10,13,20,.35)');   // тень по шву рукава — рукав отделён от корпуса
    }
    inLocal(0, 6.38, HS, headFront);
  }

  // ================= СИДИТ В ПРОФИЛЬ (смотрит влево) =================
  function chair(far) {
    const c = far ? C.chairF : null, k = far ? .14 : 0;
    const f = pts => far ? fill(mv(pts, k, .04), c) : cel(pts, C.chair, .025, .01);
    f([[-.58, 1.80, true], [-.50, 1.80, true], [-.50, 0, true], [-.58, 0, true]]);
    f([[.48, 1.80, true], [.56, 1.80, true], [.56, 0, true], [.48, 0, true]]);
    f([[.48, 1.92, true], [.56, 1.92, true], [.66, 4.10, true], [.58, 4.10, true]]);
    if (!far) { cel([[.50, 3.05, true], [.60, 3.05, true], [.65, 4.0, true], [.55, 4.0, true]], C.chair, .02, .01); cel([[-.64, 1.94, true], [.58, 1.94, true], [.58, 1.79, true], [-.64, 1.79, true]], C.chair, .0, .03); }
  }
  function sitSide() {
    ell(-.9, -.02, 1.95, .1, 'rgba(0,0,0,.35)');
    chair(true);
    // дальняя нога — темнее, чуть сзади
    const thigh = [[.40, 1.95], [.10, 1.93], [-.60, 1.95], [-1.40, 1.97], [-1.78, 2.0], [-1.93, 2.12], [-1.985, 2.28], [-1.92, 2.42], [-1.75, 2.465], [-1.2, 2.445], [-.5, 2.425], [.10, 2.45], [.45, 2.40]];
    const shin = [[-1.985, 2.20], [-2.02, 1.80], [-1.995, 1.10], [-1.975, .32], [-1.965, .22, true], [-1.62, .22, true], [-1.63, .32], [-1.585, .9], [-1.55, 1.40], [-1.58, 1.85], [-1.66, 2.15]];
    const shoe = [[-1.56, 0, true], [-1.56, .24], [-1.62, .34], [-1.72, .365], [-1.96, .325], [-2.22, .255], [-2.46, .195], [-2.62, .145], [-2.69, .08], [-2.665, .01, true]];
    const D = (pts, dx, dy) => fill(mv(pts, dx, dy), '#1b1f29');
    D(shin, .2, .05); fill(mv(shoe, .24, 0), '#0e0b09'); D(thigh, .16, .07);
    chair(false);
    // ближняя нога
    cel(shin, C.pants, .045, 0);
    line([[-1.97, .42], [-1.82, .36], [-1.66, .4]], .012, C.pants[1]);
    cel(shoe, C.shoe, .03, .02);
    fill([[-2.665, 0, true], [-1.56, 0, true], [-1.56, .045, true], [-2.68, .045, true]], C.sole);
    fill([[-1.80, 0, true], [-1.56, 0, true], [-1.56, .085, true], [-1.79, .085, true]], C.sole);
    for (const t of [0, 1, 2]) line([[-1.84 - t * .07, .345 - t * .012], [-1.88 - t * .07, .32 - t * .012]], .01, '#3b2f27');
    line([[-2.6, .15], [-2.42, .2]], .014, C.shoeH);
    cel(thigh, C.pants, .03, .04);
    line([[-1.86, 2.35], [-1.72, 2.30]], .01, C.pants[1]);                       // складка на колене
    // корпус — честный профиль: грудь, ровная спина на спинке стула
    const T = [[-.22, 4.47, true], [-.40, 4.22], [-.50, 3.85], [-.52, 3.45], [-.485, 3.0], [-.46, 2.62], [-.52, 2.40], [-.30, 2.30], [.10, 2.25], [.38, 2.20], [.50, 2.30],
      [.49, 2.80], [.47, 3.40], [.465, 3.90], [.40, 4.25], [.22, 4.47], [.0, 4.51]];
    inLocal(-.16, 4.74, HS, () => sideNeck(.42));
    cel(T, C.suit, .05, .02);
    // воротник рубашки и узел галстука — узкой полоской спереди
    cel([[-.255, 4.60], [-.10, 4.57], [-.11, 4.44], [-.30, 4.40, true]], C.shirt, .02, .01);
    fill([[-.30, 4.41, true], [-.245, 4.44], [-.27, 4.30], [-.33, 4.24, true]], C.tie[0]);
    // лацкан
    cel([[-.22, 4.47, true], [-.08, 4.48], [-.17, 4.20], [-.33, 3.86], [-.445, 3.62, true], [-.48, 3.82], [-.43, 4.12], [-.33, 4.36]], C.lapel, .02, .01);
    ell(-.50, 3.30, .025, .025, C.seam);
    line([[-.42, 2.78], [-.08, 2.75]], .014, C.seam);
    // рука: плечо в центре корпуса, локоть внизу у рёбер, предплечье на бедре
    const A = [[-.20, 4.30], [.0, 4.40], [.20, 4.33], [.24, 4.05], [.205, 3.50], [.15, 3.05], [.08, 2.82], [-.10, 2.715], [-.50, 2.585], [-.90, 2.465], [-1.0, 2.44, true], [-1.0, 2.68, true],
      [-.62, 2.785], [-.26, 2.93], [-.205, 3.30], [-.24, 3.80], [-.25, 4.10]];
    G.save(); G.clip(path(T)); fill(mv(A, .06, -.03), 'rgba(20,24,33,.55)'); G.restore();
    cel(A, C.suit, .045, .025);
    line([[-.17, 3.02], [-.02, 2.94]], .011, C.seam);                             // складка на сгибе локтя
    fill([[-1.0, 2.45], [-1.07, 2.46], [-1.07, 2.665], [-1.0, 2.68]], C.shirt[0]);
    const hand = [[-1.06, 2.47], [-1.06, 2.665], [-1.2, 2.70], [-1.45, 2.665], [-1.70, 2.585], [-1.86, 2.50], [-1.925, 2.42], [-1.87, 2.38], [-1.62, 2.425], [-1.35, 2.445], [-1.15, 2.445]];
    cel(hand, C.skin, .03, .02);
    for (const t of [0, 1, 2]) line([[-1.55 - t * .02, 2.62 - t * .025], [-1.78 - t * .02, 2.49 - t * .025]], .007, 'rgba(150,105,85,.55)');
    inLocal(-.16, 4.74, HS, () => headSide(false));
  }

  // ================= ИДЁТ В ПРОФИЛЬ (влево) =================
  const KF = (keys, p) => { p = ((p % 1) + 1) % 1; for (let i = 0; i < keys.length - 1; i++) { const [a, va] = keys[i], [b, vb] = keys[i + 1]; if (p <= b) { const u = (p - a) / (b - a), e = u * u * (3 - 2 * u); return va + (vb - va) * e; } } return keys[keys.length - 1][1]; };
  const TH = [[0, 24], [.5, -20], [.6, -17], [.76, 10], [.9, 26], [1, 24]];          // бедро вперёд (+)
  const KN = [[0, 3], [.13, 15], [.4, 3], [.5, 8], [.62, 30], [.74, 60], [.88, 20], [1, 3]];     // сгиб колена
  const FT = [[0, -20], [.08, 0], [.42, 0], [.5, 6], [.62, 30], [.7, 42], [.8, 26], [.9, 4], [.96, -14], [1, -20]]; // пятка вверх / носок вниз (+)
  const LT = 1.78, LS = 1.72, AU = 1.42, AF = 1.22, rad = d => d * Math.PI / 180;
  // туфля короче на треть (длина ≈ голова); носок гнётся в подушечке при отрыве
  const SHOE = [[.24, -.25, true], [.25, -.02], [.14, .1], [-.04, .12], [-.22, .06], [-.38, -.02], [-.52, -.08], [-.6, -.15], [-.57, -.25, true]];
  const BALL = -.38;
  function legPose(p, gOv, tbOv) {
    const a = rad(KF(TH, p)), k = rad(KF(KN, p)), pp = ((p % 1) + 1) % 1;
    const g = gOv != null ? gOv : rad(KF(FT, p)), f = -g;                          // g > 0 — пятка вверх, носок вниз; вращение вокруг щиколотки
    const tb = tbOv != null ? tbOv : 0;                                              // носок гнётся в подушечке (перекат)
    const kn = [-Math.sin(a) * LT, -Math.cos(a) * LT], an = [kn[0] - Math.sin(a - k) * LS, kn[1] - Math.cos(a - k) * LS];
    const loc = SHOE.map(([x, y]) => { if (x >= BALL) return [x, y]; const bx = BALL, by = -.25, dx = x - bx, dy = y - by; return [bx + dx * Math.cos(tb) - dy * Math.sin(tb), by + dx * Math.sin(tb) + dy * Math.cos(tb)]; });
    const sole = loc.map(([x, y]) => [an[0] + x * Math.cos(f) + y * Math.sin(f), an[1] + y * Math.cos(f) - x * Math.sin(f)]);
    const tf = (x, y, s) => { if (x < BALL) { const dx = x - BALL, dy = y + .25; x = BALL + dx * Math.cos(tb) - dy * Math.sin(tb); y = -.25 + dx * Math.sin(tb) + dy * Math.cos(tb); }
      return [an[0] + x * Math.cos(f) + y * Math.sin(f), an[1] + y * Math.cos(f) - x * Math.sin(f), s]; };
    return { kn, an, f, g, pp, sole, tf, low: sole.reduce((m, q) => q[1] < m[1] ? q : m) };
  }
  // обе ноги сразу: опорная (фаза 0–.5) стоит на полу, задняя в толчке держит подушечку на полу и отрывается после
  const PHI = Math.atan2(.25, -BALL), RB = Math.hypot(.25, BALL);
  function gait(p) {
    let A = legPose(p), B = legPose(p + .5);
    const st = A.pp < .5 ? A : B, ot = st === A ? B : A, ps = st === A ? p + .5 : p;
    const hy = -Math.min(...st.sole.map(q => q[1]));
    const ay = hy + ot.an[1], pp = ot.pp;
    if (pp < .66) {
      const gs = Math.asin(Math.min(1, Math.max(-1, ay / RB))) - PHI;              // угол, при котором подушечка на полу
      const w = pp < .555 ? 1 : Math.max(0, 1 - (pp - .555) / .07), gk = ot.g;
      const g = Math.max(0, gs) * w + gk * (1 - w), tb = -Math.max(0, gs) * w * .95;
      const n = legPose(ps, Math.max(g, w > .99 ? 0 : -1), tb);
      if (st === A) B = n; else A = n;
    }
    const h2 = -Math.min(...A.sole.map(q => q[1]), ...B.sole.map(q => q[1]));      // никто не проваливается в пол
    return { A, B, hy: Math.max(hy, h2), st: st === A ? 'A' : 'B' };
  }
  const CYC = 1.1;
  let WALK = null;
  function walkState(t) {
    if (!WALK || WALK.t > t) WALK = { t: 0, x: 0 };
    const dt = 1 / 240;
    while (WALK.t + dt <= t) {
      const g0 = gait(WALK.t / CYC), g1 = gait((WALK.t + dt) / CYC), k = g0.st;
      const l0 = g0[k].low, l1 = g1[k].low;
      WALK.x -= (l1[0] - l0[0]); WALK.t += dt;
    }
    return WALK.x;
  }
  function tube(chain, wid, flat) {
    const n = chain.length, L = [], R = [];
    for (let i = 0; i < n; i++) {
      const a = chain[Math.max(0, i - 1)], b = chain[Math.min(n - 1, i + 1)];
      let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l;
      L.push([chain[i][0] - ty * wid[i], chain[i][1] + tx * wid[i]]); R.push([chain[i][0] + ty * wid[i], chain[i][1] - tx * wid[i]]);
    }
    const e = chain[n - 1], d = [e[0] - chain[n - 2][0], e[1] - chain[n - 2][1]], dl = Math.hypot(...d);
    const cap = [e[0] + d[0] / dl * wid[n - 1] * .7, e[1] + d[1] / dl * wid[n - 1] * .7];
    if (flat) { L[n - 1].push(true); R[n - 1].push(true); return [...L, ...R.reverse()]; }
    return [...L, cap, ...R.reverse()];
  }
  const DK = c => [dark(c[0], .36), dark(c[1], .36)];
  // кисть в профиль: ладонь, чуть согнутые пальцы, большой палец спереди (u — вдоль предплечья, v<0 — вперёд)
  const HAND = [[0, .08], [.15, .09], [.28, .088], [.39, .07], [.47, .044], [.525, .01], [.55, -.02, true], [.535, -.034, true], [.565, -.05], [.57, -.074], [.545, -.092], [.49, -.096], [.41, -.088], [.3, -.078], [.17, -.08], [.06, -.076], [0, -.072]];
  const THUMB = [[.08, -.074], [.16, -.11], [.24, -.128], [.285, -.12], [.275, -.098], [.19, -.082]];
  const HSK = ['#d2a98d', '#ad8169'], HSF = ['#ad9387', '#8d766d'];   // дальняя кисть — темнее и холоднее, не «перчатка»
  // кисть по суставам: ладонь, 4 пальца по 3 фаланги (каждый своим контуром — пальцы видно), большой палец спереди.
  // u — вдоль предплечья (вниз), v<0 — вперёд. Сгиб пальца поворачивает его вперёд (к −v).
  const FING = [   // основание [u,v], фаланги, полуширины, начальный угол и сгибы (градусы; минус — подгиб к ладони, назад). Пальцы вплотную и параллельно
    { b: [.198, .046], L: [.056, .036, .028], W: [.021, .02, .018, .014], a: -3, k: [-10, -20, -15] },   // мизинец
    { b: [.222, .017], L: [.07, .044, .032], W: [.023, .022, .02, .015], a: -3, k: [-10, -20, -15] },   // безымянный
    { b: [.232, -.012], L: [.076, .048, .034], W: [.024, .023, .021, .016], a: -3, k: [-10, -20, -15] },// средний
    { b: [.224, -.041], L: [.07, .044, .032], W: [.023, .022, .02, .015], a: -3, k: [-9, -18, -14] },   // указательный
  ];
  function finger(Q, f, col, edge) {
    let p = f.b, a = rad(f.a); const ch = [p];
    for (let i = 0; i < f.L.length; i++) { a += rad(f.k[i]); p = [p[0] + Math.cos(a) * f.L[i], p[1] - Math.sin(a) * f.L[i]]; ch.push(p); }
    const P = tube(ch.map(q => Q(...q)), f.W.map(w => w * 1.25));
    cel(P, col, .01, .004);
    G.save(); G.strokeStyle = edge; G.lineWidth = .0045 * S; G.lineJoin = 'round'; G.stroke(path(P)); G.restore();
  }
  function handF(Q, sk, far) {
    const edge = far ? 'rgba(58,44,44,.42)' : 'rgba(118,76,60,.45)';
    finger(Q, { b: [.075, -.06], L: [.08, .058], W: [.025, .022, .016], a: 13, k: [4, 6] }, sk, edge);   // большой палец — спереди, под ладонью
    const PALM = [[-.03, .086, true], [.09, .088], [.17, .08], [.212, .058], [.236, .025], [.244, -.012], [.236, -.05], [.2, -.07], [.12, -.08], [.05, -.084], [-.03, -.084, true]];
    cel(PALM.map(([u, v, k]) => [...Q(u, v), k]), sk, .016, .006);
    for (const f of FING) finger(Q, f, sk, edge);
    // костяшки — лёгкие блики на тыльной стороне
  }
  // кисть ОДНИМ силуэтом по шаблону (Gemini, v8.7): локальные x — вперёд(−)/назад(+), y — вниз от манжеты; 28 единиц = ширина манжеты
  function svgPts(d, n = 10) {
    const t = d.match(/[MLCQZ]|-?\d*\.?\d+/g), out = []; let i = 0, c = 'M', x = 0, y = 0;
    const num = () => +t[i++];
    while (i < t.length) {
      if (/[MLCQZ]/.test(t[i])) c = t[i++];
      if (c === 'Z') break;
      if (c === 'M' || c === 'L') { x = num(); y = num(); out.push([x, y]); }
      else if (c === 'C') { const a = [x, y], b = [num(), num()], e = [num(), num()], f = [num(), num()];
        for (let k = 1; k <= n; k++) { const u = k / n, m = 1 - u; out.push([m*m*m*a[0] + 3*m*m*u*b[0] + 3*m*u*u*e[0] + u*u*u*f[0], m*m*m*a[1] + 3*m*m*u*b[1] + 3*m*u*u*e[1] + u*u*u*f[1]]); } [x, y] = f; }
      else if (c === 'Q') { const a = [x, y], b = [num(), num()], f = [num(), num()];
        for (let k = 1; k <= n; k++) { const u = k / n, m = 1 - u; out.push([m*m*a[0] + 2*m*u*b[0] + u*u*f[0], m*m*a[1] + 2*m*u*b[1] + u*u*f[1]]); } [x, y] = f; }
    }
    return out;
  }
  const HAND_D = 'M -8,-4 L -9,8 C -14,14 -16,23 -13,30 C -11,32 -9,30 -8,26 C -8,35 -7,43 -5,48 C -3,51 0,52 3,51 C 6,50 8,46 10,40 C 11,30 11,17 9,6 L 8,-4 Z';
  const HAND_SH = 'M 2,18 C 5,28 5,40 1,52 L 12,52 L 12,12 Z', HAND_PALM = 'M -7,16 Q 0,27 8,22 L 10,48 L -7,48 Z';
  const HAND_LN = [['M -8,26 Q -5,21 -4,15', 1.4, .55], ['M -3,35 Q -2,43 -1,49', 1.3, .62], ['M 2,35 Q 3,42 4,48', 1.3, .62], ['M 6,34 Q 7,39 8,43', 1.3, .62]];
  function handS(Q, sk, far) {
    const k = .0088, M = pts => path(pts.map(([x, y]) => [...Q(y * k, x * k), true]));
    const P = M(svgPts(HAND_D, 12));
    G.fillStyle = MODE === 'sil' ? SIL : sk[0]; G.fill(P);
    if (MODE === 'sil') return;
    G.save(); G.clip(P);
    const c1 = hx(sk[1]).join(',');
    if (far) { G.fillStyle = 'rgba(' + c1 + ',.35)'; G.fill(M(svgPts(HAND_PALM))); }
    else { G.fillStyle = sk[1]; G.fill(M(svgPts(HAND_SH))); }
    G.lineCap = 'round';
    for (const [d, w, a] of HAND_LN) { G.strokeStyle = 'rgba(' + c1 + ',' + a + ')'; G.lineWidth = w * k * S; G.stroke(M(svgPts(d))); }
    G.restore();
  }
  // v8.8: кисть ОДНОЙ заливкой без линий — ладонь + большой палец + 4 пальца слиты (union), пальцы видны по ПРОСВЕТАМ между ними.
  // Шаблон в единицах манжеты (28 = ширина): x — вперёд(−)/назад(+), y — вниз от манжеты. Пальцы подгибаются только вперёд.
  const HPALM = [[-8, -4], [-9, 8], [-9.4, 15], [-8.6, 20.5], [-5, 23], [2, 23.5], [7.6, 21.5], [9.6, 14], [9.2, 6], [8, -4]];
  const HFING = [   // основание, длины фаланг, полуширины, угол (° от вертикали, минус — вперёд), подгиб второй фаланги вперёд; ладонь ≈ пальцы по длине
    { b: [-6.2, 20], L: [13, 10.5], W: [2.35, 2.2, 1.85], a: -5, k: -14 },    // указательный
    { b: [-1.9, 21], L: [14.5, 11.5], W: [2.45, 2.3, 1.95], a: -2.5, k: -13 }, // средний
    { b: [2.4, 21], L: [13.5, 10.5], W: [2.35, 2.2, 1.85], a: .5, k: -12 },   // безымянный
    { b: [6.4, 19.5], L: [11, 8.5], W: [2.1, 1.95, 1.65], a: 3.5, k: -10 },   // мизинец
  ];
  const HTHUMB = { b: [-6.6, 8], L: [10, 8], W: [3.2, 2.8, 2.2], a: -14, k: 9 };
  function handG(Q, sk, far) {
    const k = .0125, ky = .0146, T = (x, y) => Q(y * ky, x * k);   // длина кисти ≈ 80 % лица, ширина ≈ 77 % рукава
    const U = new Path2D(), add = pts => { let A = 0; for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; A += a[0] * b[1] - b[0] * a[1]; } const P = path(A < 0 ? pts.slice().reverse() : pts); U.addPath(P); return P; };   // один обход — слияние без дыр
    const lim = f => { let p = f.b, a = f.a * Math.PI / 180; const ch = [p]; f.L.forEach((l, i) => { if (i) a += f.k * Math.PI / 180; p = [p[0] + Math.sin(a) * l, p[1] + Math.cos(a) * l]; ch.push(p); }); return tube(ch.map(([x, y]) => T(x, y)), f.W.map(w => w * k)); };
    add(HPALM.map(([x, y]) => T(x, y))); add(lim(HTHUMB));
    const FP = HFING.map(f => add(lim(f)));
    G.fillStyle = MODE === 'sil' ? SIL : sk[0]; G.fill(U);
    if (MODE === 'sil') return;
    const c1 = hx(sk[1]).join(',');
    G.save(); G.clip(U);
    G.fillStyle = 'rgba(' + c1 + ',.85)'; G.fill(path([[4, 4], [6.5, 21], [20, 21], [20, 4]].map(([x, y]) => T(x, y))));   // тень по заднему краю ладони
    if (far) { G.fillStyle = 'rgba(' + c1 + ',.45)'; G.fill(path([[-9, 12], [0, 20], [10, 18], [10, 4], [-9, 4]].map(([x, y]) => T(x, y)))); }
    G.restore();
    // дальние пальцы чуть темнее — глубина без линий
    G.fillStyle = 'rgba(' + c1 + ',.55)'; G.fill(FP[3]); G.fillStyle = 'rgba(' + c1 + ',.3)'; G.fill(FP[2]);
  }
  function walker(t) {
    const p = t / CYC, GA = gait(p), A = GA.A, B = GA.B, hy = GA.hy;
    const H = [0, hy], lean = rad(4);
    // тень: под каждой стопой и общая под телом
    const fx = P => (P.sole[0][0] + P.sole[8][0]) / 2, fh = P => Math.min(...P.sole.map(q => q[1])) + hy;
    { const xs = [...A.sole, ...B.sole].map(q => q[0]), x0 = Math.min(...xs), x1 = Math.max(...xs); ell((x0 + x1) / 2, -.02, (x1 - x0) / 2 + .15, .075, 'rgba(0,0,0,.22)'); }
    for (const P of [A, B]) { const h = fh(P); ell(fx(P), -.02, .4 - h * .3, .06, 'rgba(0,0,0,' + Math.max(.08, .34 - h * .6).toFixed(2) + ')'); }
    const leg = (P, far) => {
      const K = [H[0] + P.kn[0], H[1] + P.kn[1]], N = [H[0] + P.an[0], H[1] + P.an[1]];
      cel(tube([[H[0] + .04, H[1] + .25], H, K, N], [.38, .355, .245, .172]), far ? DK(C.pants) : C.pants, .045, 0);
      if (!far) line([[K[0] - .14, K[1] + .05], [K[0] - .02, K[1] - .06]], .012, C.pants[1]);   // складка на колене
      // классическая туфля: верх, тонкая подошва с подъёмом свода, отдельный каблук, вытянутый носок, блик
      const T2 = (pts) => pts.map(([x, y, k]) => { const q = P.tf(x, y, k); return [H[0] + q[0], H[1] + q[1], k]; });
      const up = T2([[.235, -.2, true], [.245, -.03], [.2, .06], [.13, .1], [-.02, .115], [-.17, .07], [-.3, .01], [-.42, -.04], [-.53, -.09], [-.6, -.135], [-.63, -.175], [-.625, -.195, true], [-.4, -.212], [.0, -.205]]);
      cel(up, far ? DK(C.shoe) : C.shoe, .03, .02);
      const so = far ? '#070605' : C.sole;
      fill(T2([[-.625, -.19, true], [-.615, -.232], [-.5, -.25, true], [-.36, -.25], [-.24, -.232], [-.1, -.215], [-.02, -.215, true], [-.02, -.19, true], [-.3, -.198], [-.5, -.205]]), so);   // подошва и свод
      fill(T2([[.0, -.2, true], [.245, -.2, true], [.24, -.25, true], [.03, -.25, true]]), so);                                                  // каблук
      if (!far) {
        line(T2([[-.61, -.192], [-.4, -.205], [-.02, -.197]]), .008, 'rgba(120,100,85,.55)');   // рант
        line(T2([[.0, -.2], [.0, -.25]]), .006, 'rgba(60,50,42,.9)');                           // край каблука
        line(T2([[-.06, .1], [-.2, .03], [-.27, -.06], [-.3, -.15]]), .008, '#120e0b');         // шов союзки
        line(T2([[-.34, -.03], [-.45, -.075], [-.55, -.118]]), .014, 'rgba(110,92,78,.85)');                    // блик по носку
      }
    };
    const thA = KF(TH, p), dth = (KF(TH, p + .01) - KF(TH, p - .01)) * .68;   // ближняя нога; ближняя рука — в противофазе; dth — скорость маха
    const arm = (sw, far, dsw = 0) => {   // sw: + вперёд, градусы
      const sa = rad(sw), e = rad(sw > 0 ? 14 + sw * .8 : 12), wf = rad(Math.max(-7, Math.min(7, -dsw * 2.6)));   // вперёд — локоть 12–31° (на виде читается как 18–25°), назад — 6–7°; кисть отстаёт от маха ±7°
      const Sh = [-.02 + Math.sin(lean) * 2.4, hy + 2.38];
      const El = [Sh[0] - Math.sin(sa) * AU, Sh[1] - Math.cos(sa) * AU], Wr = [El[0] - Math.sin(sa + e) * AF, El[1] - Math.cos(sa + e) * AF];
      const AP = tube([[Sh[0], Sh[1] + (far ? -.02 : .1)], Sh, El, Wr], [.255, .265, .195, .152], true);
      const ux = -Math.sin(sa + e), uy = -Math.cos(sa + e), px = -uy, py = ux;
      const Q = (u, v) => [Wr[0] + ux * u + px * v, Wr[1] + uy * u + py * v];
      // 1) КИСТЬ — первой, под рукавом и манжетой. Узкий клин: запястье ±.085 (≈63 % рукава .27),
      //    у костяшек .19 (≈70 %), к кончикам сужается, нос скруглён и чуть вперёд; большой палец — только бугорок спереди
      const sk = far ? HSF : HSK;
      { const ha = sa + e + wf, hux = -Math.sin(ha), huy = -Math.cos(ha); handG((u, v) => [Wr[0] + hux * u - huy * v, Wr[1] + huy * u + hux * v], sk, far); }   // кисть одним силуэтом, запястье отстаёт от маха
      // 2) РУКАВ поверх кисти
      if (!far) { G.save(); G.translate(.018 * S, .006 * S); G.fillStyle = 'rgba(10,12,18,.55)'; G.fill(path(AP)); G.restore(); }
      cel(AP, far ? DK(C.suit) : C.suit, .04, .02);
      if (!far) { const n = AP.length / 2; G.save(); G.strokeStyle = 'rgba(14,17,25,.8)'; G.lineWidth = .014 * S; G.stroke(path(AP.slice(1, n), true)); G.stroke(path(AP.slice(n, -1), true)); G.restore(); }   // контур только по бокам рукава — плечо сливается с пиджаком
      if (!far) line([[El[0] - .1, El[1] + .02], [El[0] + .02, El[1] - .08]], .011, C.seam);
      // 3) МАНЖЕТА — последней, целиком видна поверх запястья
      fill([[...Q(-.01, .128), true], [...Q(.045, .124), true], [...Q(.045, -.124), true], [...Q(-.01, -.128), true]], far ? dark(C.shirt[1], .3) : C.shirt[0]);
      if (!far) fill([[...Q(-.01, .128), true], [...Q(.045, .124), true], [...Q(.045, .06), true], [...Q(-.01, .06), true]], C.shirt[1]);
    };
    arm(thA * .68, true, dth); leg(B, true); leg(A, false);
    const sway = .035 * Math.sin(2 * Math.PI * 2 * p);
    const XS = 1.25;   // глубина корпуса в профиль ≈ 1.3 головы (было ≈ 1.07 — «доска»)
    const T = [[-.22, 2.59, true], [-.42, 2.38], [-.52, 2.05], [-.5, 1.6], [-.43, 1.05], [-.44, .45], [-.47 + sway, -.18, true], [.40 + sway, -.22, true], [.43, .25], [.38, .85], [.44, 1.4], [.48, 1.95], [.42, 2.3], [.22, 2.57], [0, 2.63]]
      .map(([x, y, k]) => [x * XS + Math.sin(lean) * (y + .2), hy + y + .02, k]);   // грудь вперёд, лопатки назад, талия у́же
    const nx = -.19 + Math.sin(lean) * 2.9, ny = hy + 2.74;   // шея над серединой плеч, не позади корпуса
    inLocal(nx, ny, HS, () => sideNeck(.44, .06));
    const tx = (x, y) => [x * XS + Math.sin(lean) * (y + .2), hy + y], tc = (x, y) => [x + Math.sin(lean) * (y + .2), hy + y];
    cel([tc(-.15, 2.57, true), tc(-.12, 2.635, true), tc(.02, 2.665), tc(.14, 2.69), tc(.25, 2.715, true), tc(.27, 2.66, true), tc(.12, 2.625), tc(-.02, 2.595)], C.shirt, .012, .008);   // низкий воротник по шее
    cel(T, C.suit, .05, .02);
    fill([tx(-.02, 2.615), tx(.16, 2.635), tx(.28, 2.65, true), tx(.33, 2.43), tx(.18, 2.5), tx(.0, 2.57)], C.lapel[1]);                                      // воротник пиджака сзади
    cel([tx(-.25, 2.63), tx(-.12, 2.61), tx(-.14, 2.47), tx(-.31, 2.44)], C.shirt, .015, .01);
    fill([tx(-.31, 2.45), tx(-.25, 2.47), tx(-.27, 2.33), tx(-.33, 2.3)], C.tie[0]);
    cel([tx(-.22, 2.59), tx(-.08, 2.6), tx(-.17, 2.31), tx(-.33, 2.0), tx(-.445, 1.76), tx(-.48, 1.96), tx(-.43, 2.26), tx(-.33, 2.47)], C.lapel, .02, .01);
    line([tx(-.40, .95), tx(-.08, .92)], .014, C.seam);                                       // клапан кармана
    line([tx(.30, 1.9), tx(.28, 1.2), tx(.30, .2)], .01, 'rgba(26,31,42,.6)');               // боковой шов
    inLocal(nx, ny, HS, () => headSide(false));
    arm(-thA * .68, false, -dth);
  }
  // мир, по которому идёт: пол с плиткой, стена с панелями (камера следит за ним)
  function room(x) {
    const o = -x * 182 * .6, w = 260, base = 1800;
    for (let i = -2; i < 8; i++) {
      const px = ((i * w + o) % (w * 6) + w * 6) % (w * 6) - w;
      G.fillStyle = 'rgba(255,255,255,.035)'; G.fillRect(px, 260, 6, base - 260);
      G.fillStyle = 'rgba(0,0,0,.08)'; G.fillRect(px + 6, 260, 3, base - 260);
    }
    G.fillStyle = 'rgba(0,0,0,.12)'; G.fillRect(0, base - 26, W, 26);
    for (let i = -2; i < 12; i++) { const px = ((i * 140 + o / .6) % (140 * 10) + 140 * 10) % (140 * 10) - 140; G.fillStyle = 'rgba(255,255,255,.05)'; G.fillRect(px, base + 4, 3, H - base); }
  }

  function office() {   // ночной офис: тёмная стена, окно справа на ночной город, тёплая лампа слева
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#141a24'); g.addColorStop(1, '#0b0e14'); G.fillStyle = g; G.fillRect(0, 0, W, H);
    const wx = 610, wy = 140, ww = 520, wh = 1500;
    const sky = G.createLinearGradient(0, wy, 0, wy + wh); sky.addColorStop(0, '#0c1830'); sky.addColorStop(1, '#22304e'); G.fillStyle = sky; G.fillRect(wx, wy, ww, wh);
    let r = 11; const rnd = () => (r = (r * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 9; i++) { const bx = wx + i * 64 - 20, bw = 50 + rnd() * 40, bh = 500 + rnd() * 800; G.fillStyle = i % 2 ? '#101a2c' : '#0d1526'; G.fillRect(bx, wy + wh - bh, bw, bh);
      for (let yy = wy + wh - bh + 20; yy < wy + wh - 10; yy += 22) for (let xx = bx + 6; xx < bx + bw - 8; xx += 12) if (rnd() < .35) { G.fillStyle = rnd() < .7 ? 'rgba(255,214,150,.75)' : 'rgba(170,210,255,.7)'; G.fillRect(xx, yy, 5, 8); } }
    G.fillStyle = '#06080c'; for (const x of [wx, wx + 170, wx + 340]) G.fillRect(x - 8, wy, 16, wh); G.fillRect(wx, wy + 620, ww, 14);
    const cold = G.createRadialGradient(900, 700, 50, 900, 700, 900); cold.addColorStop(0, 'rgba(120,160,230,.16)'); cold.addColorStop(1, 'rgba(120,160,230,0)'); G.fillStyle = cold; G.fillRect(0, 0, W, H);
    const warm = G.createRadialGradient(40, 1300, 30, 40, 1300, 700); warm.addColorStop(0, 'rgba(255,180,110,.1)'); warm.addColorStop(1, 'rgba(255,180,110,0)'); G.fillStyle = warm; G.fillRect(0, 0, W, H);
  }
  function halfBody(m, title, sub) {
    MODE = m; office();
    OX = 520; OY = 3560; S = 420; standFront();
    const v = G.createLinearGradient(0, 1500, 0, H); v.addColorStop(0, 'rgba(8,10,14,0)'); v.addColorStop(1, 'rgba(8,10,14,.85)'); G.fillStyle = v; G.fillRect(0, 1500, W, H - 1500);
    grain(m === 'roto2' ? .06 : .035);
    label(540, 1790, title, sub);
  }
  function bg() {
    const pal = { cel: [C.bg0, C.bg1], soft: ['#2f3a52', '#1d2435'], roto: ['#57524b', '#403c37'], paint: ['#1c2a30', '#111a1e'] }[MODE] || [C.bg0, C.bg1];
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, pal[0]); g.addColorStop(.8, pal[1]); G.fillStyle = g; G.fillRect(0, 0, W, H);
    if (MODE === 'soft' || MODE === 'paint') { const r = G.createRadialGradient(MODE === 'paint' ? 900 : 560, 800, 60, 560, 900, 820); r.addColorStop(0, MODE === 'paint' ? 'rgba(255,190,130,.32)' : 'rgba(255,200,140,.3)'); r.addColorStop(1, 'rgba(255,200,140,0)'); G.fillStyle = r; G.fillRect(0, 0, W, H); }
    const f = G.createLinearGradient(0, 1800, 0, H); f.addColorStop(0, 'rgba(0,0,0,.25)'); f.addColorStop(1, 'rgba(0,0,0,.45)'); G.fillStyle = f; G.fillRect(0, 1800, W, H - 1800);
  }
  let GRAIN = null;
  function grain(a) {
    if (!GRAIN) { GRAIN = document.createElement('canvas'); GRAIN.width = GRAIN.height = 256; const c = GRAIN.getContext('2d'), d = c.createImageData(256, 256); let s = 7; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s % 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } c.putImageData(d, 0, 0); }
    G.save(); G.globalAlpha = a; G.globalCompositeOperation = 'overlay'; G.fillStyle = G.createPattern(GRAIN, 'repeat'); G.fillRect(0, 0, W, H); G.restore();
  }
  function label(x, y, t, sub) { G.font = '600 34px system-ui, sans-serif'; G.fillStyle = 'rgba(240,240,245,.9)'; G.textAlign = 'center'; G.fillText(t, x, y); if (sub) { G.font = '400 26px system-ui, sans-serif'; G.fillStyle = 'rgba(240,240,245,.6)'; G.fillText(sub, x, y + 40); } G.textAlign = 'left'; }
  const STY = [['cel', 'плоский', 'как сейчас: заливка и одна тень'], ['roto', 'ротоскоп', 'как «Помутнение», «Undone»: 3 тона и тонкая линия'],
    ['paint', 'живопись', 'как «Аркейн»: объём, свет из окна, зерно'], ['soft', 'мягкий вектор', 'как «Династия»: градиенты, тёплый свет']];
  // 0–12 с — идёт (по 3 с на стиль); 12.5 + k — лист в стиле k; 16.5 — головы
  function shot(t) {
    if (t < 12) {
      MODE = 'cel'; bg(); const x = walkState(t); room(x);
      OX = 600; OY = 1800; S = 182; walker(t);
      return;
    }
    if (t >= 17 && t < 18) return halfBody('archer', 'А · взрослый цел-шейдинг', 'как Archer, Invincible: контур толще в тени, жёсткие тени ступенью');
    if (t >= 18) return halfBody('roto2', 'Б · ротоскоп без контура', 'как Undone, «Помутнение»: 3 тона, холодная кромка от окна');
    if (t >= 16) { MODE = 'cel'; bg(); OX = 290; OY = 1250; S = 560; headFront(); OX = 800; OY = 1250; S = 560; headSide(); label(290, 340, 'анфас'); label(800, 340, 'профиль'); return; }
    const k = Math.min(3, Math.floor(t - 12)); MODE = STY[k][0];
    bg();
    OX = 255; OY = 1800; S = 182; standFront();
    OX = 905; OY = 1800; S = 182; sitSide();
    if (MODE === 'paint') grain(.07); if (MODE === 'roto') grain(.04);
    label(540, 120, STY[k][1], STY[k][2]);
  }
  if (!window.NO_DUH8) shots([[0, shot]]);
})();
