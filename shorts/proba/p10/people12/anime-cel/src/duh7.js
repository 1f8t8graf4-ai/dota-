// duh7.js — проба (03.12): фиксы тела Макса по разбору Gemini + стиль арт-деко. Только кадры, без анимации.
// t 0.5 — v3 как есть, 1.5 — тело исправлено (старый стиль), 2.5 — арт-деко стоя, 3.5 — арт-деко сидя.
(() => {
  const U = 250, FLOOR = 1790, A = DESIGNS.maxa;
  // ---------- тело v4: плечи квадратные, сустав плеча в верхнем углу пиджака, грудь без горба, талия без корсета,
  // штаны без светлой полосы, глаза чуть шире, кисти расслаблены
  // v5 (разбор Gemini №3): плечи со скосом от шеи (трапеция), а не доска; пиджак сужается к талии, низ без «юбки»;
  // профиль мельче (нет дуги груди), шея тоньше, глаза шире; кромка — одна на весь силуэт, а не вокруг каждой руки
  const BODY = { shV: 1.6, shX: .67, armOut: 7, neckW: .25, headS: .645, neckLen: .19, eyeR: .42, eyeW: .17, jawW: 1.07, chinY: .54,
    torso: [[2.02, .17], [1.99, .31], [1.95, .46], [1.9, .6], [1.82, .7], [1.7, .76], [1.5, .74], [1.28, .64], [1.05, .58], [.75, .57], [.35, .6], [-.08, .605]],
    armW: [.31, .31, .27, .29, .26, .25], legW: [.52, .47, .38, .37, .35, .34], hipX: .25, sideW: .76, rimR: 0, rimLeg: 0, silRim: '#7a6272',
    sleeveD: .025, torsoD: .05, hl: .6, handD: .035, shSide: .07, handFn: handA, hairStyle: 'maxb' };
  const upB = (az, w, lean) => ({ p: [[az, -.27, .43], [az + lean * .45, -.37, .452], [az + lean, -.43, .448], [az + lean * 1.25, -.455, .44]], w, flex: .1 });
  HAIR.maxb = { ...HAIR.maxa, front: [upB(-34, .2, 18), upB(-10, .22, 20), upB(14, .22, 18), upB(38, .2, 14), upB(60, .17, 8), upB(-56, .17, 10), ...HAIR.maxa.front.slice(6)] };
  // взрослая кисть: ладонь и сомкнутые пальцы одним куском, большой палец отдельно, 2 тонкие линии вместо 4 «когтей»
  function handA(shape) {
    const mitt = (c, o) => [[-.02, -.14], [.3, -.19], [.6, -.18], [.82, -.13 + c * .02], [.95, -.04 + c * .08], [.97, .06 + c * .1], [.9, .15 + c * .08], [.74, .19 + c * .02], [.52, .2], [.3, .17], [-.02, .12]];
    const thumb = [[.1, .1], [.26, .22], [.44, .3], [.55, .29], [.52, .22], [.36, .14]];
    if (shape === 'edge') return { back: [[[-.02, -.1], [.35, -.12], [.62, -.11], [.84, -.07], [.95, .0], [.93, .07], [.82, .11], [.6, .12], [.32, .11], [-.02, .09]]],   // кисть ребром: виден бок и большой палец
      front: [[[.1, .05], [.3, .13], [.5, .17], [.6, .15], [.56, .09], [.36, .05]]], lines: [[[.62, .02], [.86, .05]]] };
    if (shape === 'relax') return { back: [mitt(1)], front: [thumb], lines: [[[.66, -.05], [.88, .0]], [[.66, .06], [.86, .11]]] };
    if (shape === 'open') return { back: [mitt(0)], front: [thumb], lines: [[[.66, -.05], [.92, -.03]], [[.66, .06], [.9, .08]]] };
    return null;
  }
  const B = DESIGNS.maxb = { ...A, ...BODY, name: 'maxb' };
  // арт-деко: чёрно-синий костюм, золотая кромка вместо светлой, кожа теплее, волосы темнее
  const DECO = DESIGNS.maxd = { ...B, name: 'maxd', silRim: '#d8b46a', shadeK: 3.2,
    blazer: { b: '#1a2130', s: '#0a0d14', h: '#1a2130' }, pants: { b: '#1a2130', s: '#0a0d14', h: '#1a2130' },
    shirt: { b: '#efe7d6', s: '#b9ab90' }, tie: { b: '#0f3b3c', s: '#082425' }, lapel: '#0a0d14', foldCol: '#0b0f17', pocketCol: '#0a0d14',
    skin: { b: '#e7bd9c', s: '#b98a6e', h: '#ffdcb6' }, hair: { ...A.hair, b: '#2c1f18', s: '#1a120d', h: '#6e4a30' },
    shoe: { b: '#14110f', s: '#070606', h: '#a8864a' } };
  TOD.deco = { ...TOD.day, tint: '#ffd9a0', tintK: .06, light: [-.8, -.5] };

  // ---------- старые комната и стул (как в v3)
  function room() {
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#39425a'); g.addColorStop(1, '#2a3044'); G.fillStyle = g; G.fillRect(-60, -60, W + 120, H + 120);
    const x0 = -40, x1 = 660, y0 = 120, y1 = FLOOR - 244;
    const s = G.createLinearGradient(0, y0, 0, y1); s.addColorStop(0, '#f2b27a'); s.addColorStop(.55, '#d27a62'); s.addColorStop(1, '#6c5578');
    G.fillStyle = s; G.fillRect(x0, y0, x1 - x0, y1 - y0);
    G.fillStyle = '#4a3f5e'; for (let i = 0; i < 8; i++) { const bx = x0 + 20 + i * 90, h = 330 + (i * 197 % 560); G.fillRect(bx, y1 - h, 72, h); }
    G.fillStyle = '#242a3b'; G.fillRect(x0, y0 - 22, x1 - x0 + 24, 26); G.fillRect(x0, y1 - 4, x1 - x0 + 24, 30); G.fillRect(x1 - 4, y0 - 22, 28, y1 - y0 + 52); G.fillRect((x0 + x1) / 2 - 10, y0, 20, y1 - y0);
    const f = G.createLinearGradient(0, FLOOR - 200, 0, H); f.addColorStop(0, '#3a2e2a'); f.addColorStop(1, '#221a17'); G.fillStyle = f; G.fillRect(-60, FLOOR - 230, W + 120, H);
    G.fillStyle = '#1d2130'; G.fillRect(-60, FLOOR - 244, W + 120, 16);
  }
  const CHR = { x: 700, w: 1.25 * U, seat: 1.42 * U };
  function chair() {
    const x0 = CHR.x, x1 = x0 + CHR.w, sy = FLOOR - CHR.seat, th = .24 * U, bw = .15 * U;
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse((x0 + x1) / 2 + 30, FLOOR + 6, CHR.w * .7, 18, 0, 0, TAU); G.fill();
    for (const lx of [x0 + 16, x1 - 34]) { G.fillStyle = '#6f727b'; G.fillRect(lx, sy + th - 4, 16, FLOOR - sy - th + 4); }
    G.save(); G.translate(x1 - bw / 2, sy + th); G.rotate(.06);
    G.fillStyle = '#2b2320'; G.beginPath(); G.roundRect(-bw / 2, -1.5 * U - th, bw, 1.5 * U + th, 18); G.fill(); G.restore();
    G.fillStyle = '#2f2622'; G.beginPath(); G.roundRect(x0, sy, CHR.w, th, 18); G.fill();
  }

  // ---------- арт-деко: чёрный лак, латунь, бирюза; окно-зиккурат, солнечные лучи, ступенчатые башни
  const GOLD = '#c9a35a', GOLD2 = '#8a6b34', TEAL = '#1f5b5a', INK = '#0b0e14';
  function zigTop(x0, x1, y, steps, sh) {   // окно: прямоугольник со ступенчатым верхом
    const p = new Path2D(), cx = (x0 + x1) / 2, hw = (x1 - x0) / 2; p.moveTo(x0, 9999);
    for (let i = 0; i < steps; i++) { const w = hw * (1 - i / steps); p.lineTo(cx - w, y + (steps - i) * sh); p.lineTo(cx - w, y + (steps - i - 1) * sh); }
    for (let i = steps - 1; i >= 0; i--) { const w = hw * (1 - i / steps); p.lineTo(cx + w, y + (steps - i - 1) * sh); p.lineTo(cx + w, y + (steps - i) * sh); }
    p.lineTo(x1, 9999); p.closePath(); return p;
  }
  function tower(x, w, h, steps, col, lit) {
    const top = FLOOR - 560 - h, p = new Path2D(), sh = 34; let cw = w / 2; const cx = x + w / 2;
    p.moveTo(x, FLOOR); p.lineTo(x, top + steps * sh);
    const pts = []; for (let i = steps; i >= 1; i--) { const ww = cw * i / steps; pts.push([cx - ww, top + i * sh], [cx - ww, top + (i - 1) * sh]); }
    for (const q of pts) p.lineTo(...q); p.lineTo(cx, top - 90);
    for (const q of pts.reverse()) p.lineTo(2 * cx - q[0], q[1]); p.lineTo(x + w, FLOOR); p.closePath();
    G.fillStyle = col; G.fill(p);
    G.save(); G.clip(p); G.fillStyle = 'rgba(201,163,90,.18)'; G.fillRect(x, top - 100, w * .18, h + 700);   // грань к свету
    G.fillStyle = lit; for (let r = 0; r < 26; r++) for (let c = 0; c < 4; c++) if ((r * 7 + c * 3 + x) % 5 < 2) G.fillRect(x + 10 + c * (w - 20) / 4, top + 60 + r * 30, (w - 20) / 4 - 10, 12);
    G.restore();
  }
  function decoRoom() {
    // стена: чёрный лак, вертикальные латунные каннелюры
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#141a24'); g.addColorStop(1, '#0a0d13'); G.fillStyle = g; G.fillRect(-60, -60, W + 120, H + 120);
    G.fillStyle = 'rgba(201,163,90,.10)'; for (let x = 560; x < W + 40; x += 46) G.fillRect(x, 120, 3, FLOOR - 360);
    // окно-зиккурат слева: ночной город, луна, лучи
    const x0 = 30, x1 = 520, y0 = 200, y1 = 1360, win = zigTop(x0, x1, y0, 4, 46);
    G.save(); G.clip(win); G.save(); G.beginPath(); G.rect(-100, -100, 2000, y1 + 100); G.clip();
    const s = G.createLinearGradient(0, y0, 0, y1); s.addColorStop(0, '#0e2a33'); s.addColorStop(.6, '#1f4a4a'); s.addColorStop(1, '#c08a4a'); G.fillStyle = s; G.fillRect(x0, y0, x1 - x0, y1 - y0);
    const sx = (x0 + x1) / 2, sy = y1 - 120;   // солнечные лучи из-за горизонта (deco sunburst)
    for (let i = 0; i < 15; i++) { const a = -Math.PI + (i + .5) * Math.PI / 15; G.fillStyle = i % 2 ? 'rgba(232,190,110,.12)' : 'rgba(232,190,110,.04)'; G.beginPath(); G.moveTo(sx, sy); G.arc(sx, sy, 900, a - Math.PI / 30, a + Math.PI / 30); G.fill(); }
    G.fillStyle = '#f1dfb4'; G.beginPath(); G.arc(170, 420, 44, 0, TAU); G.fill();
    tower(60, 110, 250, 4, '#173236', 'rgba(240,200,120,.55)'); tower(330, 120, 380, 5, '#13292d', 'rgba(240,200,120,.5)');
    tower(190, 130, 520, 6, '#0f2125', 'rgba(255,214,140,.65)');
    G.restore(); G.restore();
    // рама окна — латунь с отступами
    G.strokeStyle = GOLD; G.lineWidth = 12; G.stroke(win); G.strokeStyle = GOLD2; G.lineWidth = 3; G.save(); G.translate(0, 0); G.stroke(zigTop(x0 + 22, x1 - 22, y0 + 22, 4, 46)); G.restore();
    G.fillStyle = GOLD; G.fillRect(x0 - 10, y1 - 6, x1 - x0 + 20, 18); G.fillRect((x0 + x1) / 2 - 4, y0 + 40, 8, y1 - y0 - 40);
    for (const yy of [y0 + 380, y0 + 760]) G.fillRect(x0, yy, x1 - x0, 6);
    // свет из окна на пол и стену
    G.fillStyle = 'rgba(232,190,110,.07)'; G.beginPath(); G.moveTo(x1, y0 + 200); G.lineTo(W + 60, y0 + 420); G.lineTo(W + 60, FLOOR); G.lineTo(x1, y1); G.fill();
    // фриз: латунные полосы и шевроны над плинтусом
    G.fillStyle = TEAL; G.fillRect(-60, FLOOR - 250, W + 120, 34); G.fillStyle = GOLD; G.fillRect(-60, FLOOR - 254, W + 120, 5); G.fillRect(-60, FLOOR - 218, W + 120, 4);
    G.fillStyle = GOLD2; for (let x = -40; x < W + 40; x += 44) { G.beginPath(); G.moveTo(x, FLOOR - 244); G.lineTo(x + 22, FLOOR - 226); G.lineTo(x + 44, FLOOR - 244); G.lineTo(x + 36, FLOOR - 244); G.lineTo(x + 22, FLOOR - 232); G.lineTo(x + 8, FLOOR - 244); G.fill(); }
    // пол: чёрный мрамор с латунной инкрустацией в перспективе
    const f = G.createLinearGradient(0, FLOOR - 214, 0, H); f.addColorStop(0, '#1a1c22'); f.addColorStop(1, '#07080b'); G.fillStyle = f; G.fillRect(-60, FLOOR - 214, W + 120, H);
    G.strokeStyle = 'rgba(201,163,90,.35)'; G.lineWidth = 3; const vx = W * .5, vy = FLOOR - 900;
    for (let i = -8; i <= 8; i++) { const bx = vx + i * 260; G.beginPath(); G.moveTo(lerp(vx, bx, (FLOOR - 214 - vy) / (H - vy)), FLOOR - 214); G.lineTo(bx, H); G.stroke(); }
    for (const yy of [FLOOR - 120, FLOOR + 20]) { G.beginPath(); G.moveTo(-60, yy); G.lineTo(W + 60, yy); G.stroke(); }
    G.fillStyle = 'rgba(232,190,110,.08)'; G.beginPath(); G.moveTo(-60, FLOOR - 214); G.lineTo(520, FLOOR - 214); G.lineTo(780, H + 60); G.lineTo(-60, H + 60); G.fill();
  }
  // кресло-«клуб» 30-х: чёрный лак, латунные ножки и кант, бирюзовая кожа; сиденье той же высоты, что у стула
  const DC = { x: 600, w: 1.58 * U, seat: 1.42 * U };
  function decoChair() {
    const x0 = DC.x, x1 = x0 + DC.w, sy = FLOOR - DC.seat, base = FLOOR - .32 * U;
    G.fillStyle = 'rgba(0,0,0,.45)'; G.beginPath(); G.ellipse((x0 + x1) / 2 + 30, FLOOR + 6, DC.w * .7, 18, 0, 0, TAU); G.fill();
    for (const lx of [x0 + 20, x1 - 40]) { G.fillStyle = GOLD2; G.fillRect(lx, base, 20, FLOOR - base); G.fillStyle = GOLD; G.fillRect(lx, base, 7, FLOOR - base); }
    // спинка: ступенчатый верх
    const bx0 = x1 - .42 * U, bx1 = x1 + .02 * U, bt = sy - 2.05 * U, sh = 32;
    const back = new Path2D(); back.moveTo(bx0, base); back.lineTo(bx0, bt + 2 * sh); back.lineTo(bx0 + 18, bt + 2 * sh); back.lineTo(bx0 + 18, bt + sh); back.lineTo(bx0 + 40, bt + sh); back.lineTo(bx0 + 40, bt);
    back.lineTo(bx1 - 10, bt); back.lineTo(bx1 - 10, bt + sh); back.lineTo(bx1, bt + sh); back.lineTo(bx1, base); back.closePath();
    G.fillStyle = INK; G.fill(back); G.save(); G.clip(back); G.fillStyle = TEAL; G.fillRect(bx0 + 14, bt + sh + 14, bx1 - bx0 - 28, base - bt - sh - 40);
    G.fillStyle = 'rgba(255,255,255,.07)'; G.fillRect(bx0 + 14, bt + sh + 14, 16, base - bt); G.restore();
    G.strokeStyle = GOLD; G.lineWidth = 4; G.stroke(back);
    // корпус сиденья: лак, латунный кант, бирюзовая подушка
    G.fillStyle = INK; G.fillRect(x0, sy + .12 * U, DC.w, base - sy - .12 * U);
    G.fillStyle = GOLD; G.fillRect(x0, base - 8, DC.w, 8); G.fillRect(x0, sy + .12 * U, DC.w, 5);
    for (let i = 1; i < 4; i++) G.fillRect(x0 + i * DC.w / 4 - 2, sy + .2 * U, 4, base - sy - .3 * U);
    G.fillStyle = TEAL; G.beginPath(); G.roundRect(x0 - 6, sy, DC.w + 6, .14 * U, 10); G.fill();
    G.fillStyle = 'rgba(255,230,180,.16)'; G.fillRect(x0, sy + 3, DC.w - 10, 7);
    // подлокотник (ближний к зрителю — низкий, ступенькой)
    G.fillStyle = INK; G.fillRect(x0 - 10, sy - .38 * U, .3 * U, .52 * U); G.fillStyle = GOLD; G.fillRect(x0 - 10, sy - .38 * U, .3 * U, 5); G.fillRect(x0 - 10, sy - .38 * U, 5, .52 * U);
  }
  // жёсткий грейд: виньетка и тёплая дымка у окна
  function decoGrade() {
    const v = G.createRadialGradient(W * .55, H * .55, 300, W * .55, H * .55, 1300); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.55)');
    G.fillStyle = v; G.fillRect(-60, -60, W + 120, H + 120);
  }

  // ---------- позы
  const ez = k => k * k * (3 - 2 * k);
  function legIK(D, f, abt, s, xPel, hp, footX) {
    const hx = s * D.hipX * lerp(1, .3, abt), Tx = (footX - xPel) / U - hx, Ty = hp - D.ankleH, t1 = D.thigh, t2 = D.shin;
    const d0 = Math.hypot(Tx, Ty), d = clamp(d0, .05, t1 + t2 - .002), k = d / d0, tx = Tx * k, ty = Ty * k;
    const th = Math.atan2(tx, ty), al = Math.acos(clamp((t1 * t1 + d * d - t2 * t2) / (2 * t1 * d), -1, 1)), a1 = th + f * al;
    const Kx = t1 * Math.sin(a1), Ky = t1 * Math.cos(a1), a2 = Math.atan2(tx - Kx, ty - Ky);
    return { L: [a1 * f / DEG, (a1 - a2) * f / DEG], knee: [xPel + (hx + Kx) * U, FLOOR + (-hp + Ky) * U] };
  }
  // фигура целиком → одна кромка света по силуэту с освещённой стороны (руки не обводятся отдельно)
  function figure(D, draw) {
    const kS = window.SHADE_K; if (D.shadeK) window.SHADE_K = D.shadeK;
    if (!D.silRim) { draw(); window.SHADE_K = kS; return; }
    const keep = G, M = G.getTransform(), mk = () => { const c = document.createElement('canvas'); c.width = keep.canvas.width; c.height = keep.canvas.height; return c; };
    const c = mk(); G = c.getContext('2d'); G.setTransform(M); draw(); G = keep; window.SHADE_K = kS;
    const r = mk(), q = r.getContext('2d'); q.drawImage(c, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = D.silRim; q.fillRect(0, 0, r.width, r.height);
    q.globalCompositeOperation = 'destination-out'; q.drawImage(c, 4 * M.a, 2 * M.a);
    G.save(); G.setTransform(1, 0, 0, 1, 0, 0); G.drawImage(c, 0, 0); G.drawImage(r, 0, 0); G.restore();
  }
  const face = { eye: { open: .95, look: [-.15, 0] }, brow: { ang: -.02 }, mouth: 'line' };
  function dry(D, x, o) { const keep = G, cv = document.createElement('canvas'); cv.width = 8; cv.height = 8; G = cv.getContext('2d'); const inf = drawChar(D, x, FLOOR, U, o); G = keep; return inf; }
  // стоит в 3/4 рядом со стулом: видны оба плеча, обе руки и ноги
  function standing(D, x) {
    const o = { t: 1, turn: -.22, lean: 0, bend: 0, tilt: -2, look: [-.15, 0], stance: 'straight', flatFeet: true, face, mouth: 'line',
      armL: [D.armOut ?? -1, 6, D.handFn ? 'edge' : 'relax', 0], armR: [D.armOut ?? -1, 6, D.handFn ? 'edge' : 'relax', 0], legL: [1, 0], legR: [-2, 0] };
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse(x + 10, FLOOR + 4, 130, 14, 0, 0, TAU); G.fill();
    figure(D, () => drawChar(D, x, FLOOR, U, o));
  }
  // сидит в профиль лицом к окну, кисти на бёдрах, спина прямая
  function seated(D, C = DC, cush = .2) {
    const f = -1, abt = .9, SX = C.x + .6 * C.w, SH = (C.seat + cush * U) / U, FX = C.x - .12 * U;
    const lg = [-1, 1].map(s => legIK(D, f, abt, s, SX, SH, FX + s * D.hipX * .3 * U + s * f * .08 * U));
    const o = { t: 1, turn: -.9, lean: 4 * f, bend: 0, tilt: -3 * f, look: [-.3, 0], stance: 'straight', flatFeet: true, face, mouth: 'line',
      legL: lg[0].L, legR: lg[1].L, hem: .2, armL: [10, 50, 'relax', 0, .95], armR: [10, 50, 'relax', 0, .95], elbowL: 'down', elbowR: 'down' };
    const km = [(lg[0].knee[0] + lg[1].knee[0]) / 2, (lg[0].knee[1] + lg[1].knee[1]) / 2];
    const tR = [lerp(km[0], SX, .68), km[1] - .15 * U], tL = [tR[0] + .16 * U, tR[1] + .02 * U];
    const fix = (k, T) => { const g = dry(D, SX, { ...o, ['reach' + k]: T })['hand' + k]; return g ? [2 * T[0] - g[0], 2 * T[1] - g[1]] : T; };
    o.reachR = fix('R', tR); o.reachL = fix('L', tL);
    G.fillStyle = 'rgba(0,0,0,.35)'; G.beginPath(); G.ellipse(FX + 40, FLOOR + 4, 140, 14, 0, 0, TAU); G.fill();
    figure(D, () => drawChar(D, SX, FLOOR, U, o));
  }
  function label(t) { G.font = '800 46px system-ui, sans-serif'; G.fillStyle = 'rgba(255,255,255,.85)'; G.fillText(t, 40, 90); }

  // 0 — стоя у стула, 1 — сидя (старый стиль); 2, 3 — то же в арт-деко; 4 — фигура на зелёном (замер роста в головах)
  function shot(t) {
    const i = Math.floor(t);
    if (i === 4) { G.fillStyle = '#00ff00'; G.fillRect(0, 0, W, H); camBegin(W / 2, H / 2, 1); drawChar(B, 520, FLOOR, U, { t: 1, turn: -.22, stance: 'straight', flatFeet: true, face, armL: [B.armOut, 6, 'edge'], armR: [B.armOut, 6, 'edge'], legL: [1, 0], legR: [-2, 0] }); camEnd(); return; }
    if (i < 2) {
      setTOD('room'); setLight(-.85, -.45); camBegin(W / 2, H / 2, 1); room(); chair();
      if (i === 0) standing(B, 520); else seated(B, CHR, .26);
      camEnd(); label(i ? 'сидя' : 'стоя у стула');
    } else {
      setTOD('deco'); setLight(-.85, -.45); camBegin(W / 2, H / 2, 1); decoRoom(); decoChair();
      if (i === 2) standing(DECO, 520); else seated(DECO);
      decoGrade(); camEnd(); label(i === 2 ? 'арт-деко · стоя' : 'арт-деко · сидя');
    }
  }
  if (!window.NO_DUH7) shots([[0, shot]]);
})();
