// duh6.js — «Макс двигается» v3 (03.12): шаг 2 по разбору Gemini (105 пунктов, 5 кривых моментов) на исправленном
// персонаже (шаг 1 — duh4.js/cast.js: короче ноги и руки, длиннее корпус, суставы без дыр, галстук с узлом,
// карман тёмный, тёплая кромка от окна).
// Что поменялось против v2 (duh5.js):
//   0:00–0:03 — заходит из-за кадра нормальным шагом, останавливается с инерцией (не «столбом»);
//   0:04 — присед глубже: таз ниже и назад, пиджак не торчит доской, дальняя рука на колене;
//   0:05 — купюра в пальцах (между большим и остальными), поворачивается вместе с кистью;
//   0:06 — смотрит на купюру, кладёт её во внутренний карман (не исчезает в воздухе);
//   0:07 — к стулу двумя короткими шагами, нога не взлетает; 0:08 — стул дальше, ботинок не входит в ножку;
//   0:08.5–0:09.2 — разворот с переступанием; 0:09.5 — таз сначала уходит назад, над сиденьем, потом вниз;
//   руки на бёдра уже при посадке; 0:12 — жест локтем вниз, ладонь у груди (не через лицо);
//   0:13 — сгорбился, локти на колени, кисти вместе; камера медленно наезжает; тень на полу от окна.
(() => {
  const U = 250, FLOOR = 1790, D = DESIGNS.maxa;
  const ez = k => k * k * (3 - 2 * k), eIn = k => k * k, eOut = k => 1 - (1 - k) * (1 - k);
  const L01 = (t, a, b) => ez(clamp((t - a) / (b - a)));
  const R01 = (t, a, b) => clamp((t - a) / (b - a));
  function K(t, keys) {
    if (!keys.filled) { for (let j = 1; j < keys.length; j++) keys[j][1] = { ...keys[j - 1][1], ...keys[j][1] }; keys.filled = true; }
    let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
    const [t0, a] = keys[i], b = keys[Math.min(i + 1, keys.length - 1)][1], t1 = keys[Math.min(i + 1, keys.length - 1)][0];
    const k = t1 > t0 ? ez(clamp((t - t0) / (t1 - t0))) : 0, out = {};
    const mix = (x, y) => typeof x === 'number' && typeof y === 'number' ? lerp(x, y, k) : Array.isArray(x) && Array.isArray(y) ? x.map((v, j) => mix(v, y[j] ?? v)) : (k < .5 ? x : y ?? x);
    for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) out[key] = mix(a[key] ?? b[key], b[key] ?? a[key]);
    return out;
  }
  // ---------- ноги по точкам: стопа там, где задано (lift — стопа над полом, для шага на месте)
  const STAND = D.thigh + D.shin + D.ankleH - .004;
  function legIK(f, abt, s, xPel, hp, footX, lift = 0) {
    const hx = s * D.hipX * lerp(1, .3, abt), Tx = (footX - xPel) / U - hx, Ty = hp - D.ankleH - lift, t1 = D.thigh, t2 = D.shin;
    const d0 = Math.hypot(Tx, Ty), d = clamp(d0, .05, t1 + t2 - .002), k = d / d0, tx = Tx * k, ty = Ty * k;
    const th = Math.atan2(tx, ty), al = Math.acos(clamp((t1 * t1 + d * d - t2 * t2) / (2 * t1 * d), -1, 1)), a1 = th + f * al;
    const Kx = t1 * Math.sin(a1), Ky = t1 * Math.cos(a1), a2 = Math.atan2(tx - Kx, ty - Ky);
    return { L: [a1 * f / DEG, (a1 - a2) * f / DEG], knee: [xPel + (hx + Kx) * U, FLOOR + (-hp + Ky) * U] };
  }
  // ---------- комната: вечер, большое окно слева; город в два слоя с дымкой, блики на стекле
  function room() {
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#39425a'); g.addColorStop(1, '#2a3044'); G.fillStyle = g; G.fillRect(-60, -60, W + 120, H + 120);
    const x0 = -40, x1 = 520, y0 = 250, y1 = 1330;
    const s = G.createLinearGradient(0, y0, 0, y1); s.addColorStop(0, '#f2b27a'); s.addColorStop(.55, '#d27a62'); s.addColorStop(1, '#6c5578');
    G.fillStyle = s; G.fillRect(x0, y0, x1 - x0, y1 - y0);
    G.fillStyle = 'rgba(170,110,140,.55)'; for (let i = 0; i < 9; i++) { const bx = x0 + 6 + i * 64, h = 160 + (i * 97 % 230); G.fillRect(bx, y1 - h, 50, h); }   // дальний город в дымке
    const hz = G.createLinearGradient(0, y1 - 420, 0, y1); hz.addColorStop(0, 'rgba(240,160,120,0)'); hz.addColorStop(1, 'rgba(240,150,120,.35)'); G.fillStyle = hz; G.fillRect(x0, y1 - 420, x1 - x0, 420);
    G.fillStyle = '#4a3f5e'; for (let i = 0; i < 6; i++) { const bx = x0 + 20 + i * 94, h = 230 + (i * 151 % 380); G.fillRect(bx, y1 - h, 72, h); }
    G.fillStyle = 'rgba(255,214,150,.55)'; for (let i = 0; i < 40; i++) G.fillRect(x0 + 30 + (i * 83) % 520, y1 - 110 - (i * 47) % 240, 7, 10);
    G.fillStyle = 'rgba(255,255,255,.06)';                                     // блики на стекле
    for (const [a, w] of [[60, 70], [190, 26], [330, 90]]) { G.beginPath(); G.moveTo(x0 + a, y0); G.lineTo(x0 + a + w, y0); G.lineTo(x0 + a + w - 260, y1); G.lineTo(x0 + a - 260, y1); G.fill(); }
    G.fillStyle = '#242a3b'; G.fillRect(x0, y0 - 22, x1 - x0 + 24, 26); G.fillRect(x0, y1 - 4, x1 - x0 + 24, 30); G.fillRect(x1 - 4, y0 - 22, 28, y1 - y0 + 52); G.fillRect((x0 + x1) / 2 - 10, y0, 20, y1 - y0);
    G.fillStyle = '#2e3446'; G.fillRect(x1 + 20, y0 - 22, 8, y1 - y0 + 52);   // торец рамы — глубина
    G.fillStyle = 'rgba(255,170,120,.08)'; G.beginPath(); G.moveTo(x1 + 24, y0); G.lineTo(W + 60, y0 + 150); G.lineTo(W + 60, y1 + 240); G.lineTo(x1 + 24, y1 + 26); G.fill();
    const f = G.createLinearGradient(0, FLOOR - 200, 0, H); f.addColorStop(0, '#3a2e2a'); f.addColorStop(1, '#221a17'); G.fillStyle = f; G.fillRect(-60, FLOOR - 230, W + 120, H);
    G.fillStyle = '#1d2130'; G.fillRect(-60, FLOOR - 244, W + 120, 16);
    G.fillStyle = 'rgba(255,170,110,.10)'; G.beginPath(); G.moveTo(-60, FLOOR - 200); G.lineTo(560, FLOOR - 200); G.lineTo(820, H + 60); G.lineTo(-60, H + 60); G.fill();
  }
  // ---------- стул: сиденье ~45 см, спинка тоньше и чуть назад, ножки с объёмом
  const CHR = { x: 700, w: 1.25 * U, seat: 1.42 * U };
  function chair() {
    const x0 = CHR.x, x1 = x0 + CHR.w, sy = FLOOR - CHR.seat, th = .24 * U, bw = .15 * U;
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse((x0 + x1) / 2 + 30, FLOOR + 6, CHR.w * .7, 18, 0, 0, TAU); G.fill();
    for (const lx of [x0 + 16, x1 - 34]) { G.fillStyle = '#6f727b'; G.fillRect(lx, sy + th - 4, 16, FLOOR - sy - th + 4); G.fillStyle = '#9a9ea8'; G.fillRect(lx, sy + th - 4, 5, FLOOR - sy - th + 4); }
    G.save(); G.translate(x1 - bw / 2, sy + th); G.rotate(.06);                                                                 // спинка
    G.fillStyle = '#2b2320'; G.beginPath(); G.roundRect(-bw / 2, -1.5 * U - th, bw, 1.5 * U + th, 18); G.fill();
    G.fillStyle = '#3c302a'; G.beginPath(); G.roundRect(-bw / 2, -1.5 * U - th, bw * .4, 1.5 * U, 12); G.fill();
    G.restore();
    G.fillStyle = '#2f2622'; G.beginPath(); G.roundRect(x0, sy, CHR.w, th, 18); G.fill();                                   // сиденье
    G.fillStyle = '#463a33'; G.beginPath(); G.roundRect(x0 + 6, sy, CHR.w - 14, 14, 7); G.fill();
  }
  // ---------- купюра: на полу (плашмя, с тенью) и в пальцах (рисуется в кисти — едет и вертится вместе с ней)
  const BILL = [440, FLOOR - 6];
  function billFloor(x, y) {
    G.fillStyle = 'rgba(0,0,0,.38)'; G.beginPath(); G.ellipse(x + 6, y + 6, 48, 8, 0, 0, TAU); G.fill();
    G.fillStyle = '#93a382'; G.beginPath(); G.moveTo(x - 46, y + 3); G.lineTo(x + 30, y + 5); G.lineTo(x + 46, y - 4); G.lineTo(x - 30, y - 6); G.closePath(); G.fill();
    G.fillStyle = '#6c8060'; G.beginPath(); G.ellipse(x, y, 10, 3, 0, 0, TAU); G.fill();
  }
  const billProp = (flat, sc) => ({ hand: 'L', rot: 0, at: [0, 0], s: 1, draw: () => {
    if (sc < .03) return;
    G.save(); G.scale(sc, sc * flat);
    G.fillStyle = '#93a382'; G.fillRect(-.06, -.1, .46, .2); G.strokeStyle = '#61745a'; G.lineWidth = .012; G.strokeRect(-.03, -.075, .4, .15);
    G.fillStyle = '#6c8060'; G.beginPath(); G.ellipse(.17, 0, .045, .055, 0, 0, TAU); G.fill();
    G.restore();
  } });

  // ---------- где таз и как стоят ноги (время → поза)
  const X0 = 300, XC = 520, XS = 600;                  // у купюры; конец шага к стулу; где встаёт перед посадкой
  const walk1 = t => stroll(t, 0, 2.6, -620, X0, U, 2.6);
  const walk2 = t => stroll(t, 6.6, 8.35, X0, XC, U, 1.0);
  const SEAT_X = CHR.x + .56 * CHR.w, SEAT_H = (CHR.seat + .26 * U) / U;
  const TALK = [11.0, 12.25];
  const KEYS = [
    [0, { turn: .9, lean: 0, bend: 0, tilt: 0, look: [.2, 0], eyes: .95, brow: -.02 }],
    [2.6, { turn: .9, lean: 3, look: [.3, .2] }],                        // остановился — по инерции чуть вперёд
    [2.95, { lean: 0 }],
    [3.3, { turn: .62, look: [.4, .8], tilt: -6 }],                      // увидел купюру
    [4.35, { lean: 30, bend: 12, tilt: -12, look: [.3, .9] }],           // присел, тянется
    [4.95, { lean: 30, bend: 12, tilt: -12 }],                           // взял
    [5.75, { lean: 4, bend: 2, tilt: 8, look: [.45, .6] }],              // встал, смотрит на купюру в руке
    [6.0, { tilt: 6, look: [.2, .5] }],
    [6.35, { tilt: 0, look: [.3, .05] }],                                // убрал во внутренний карман
    [6.6, { turn: .9, lean: 0, bend: 0 }],
    [8.35, { turn: .9, lean: 0 }],
    [8.55, { turn: .8 }],
    [9.2, { turn: -.6, look: [-.2, 0] }],                                // развернулся спиной к стулу, переступая
    [9.75, { lean: 24, bend: 8, tilt: -6, look: [-.2, .35] }],           // садится: корпус вперёд, таз назад
    [10.35, { lean: 6, bend: 3, tilt: 0, look: [-.25, 0] }],             // сел
    [10.9, { lean: -5, bend: 0, tilt: -2, look: [-.3, -.05] }],          // откинулся
    [12.3, { lean: -3, tilt: 2 }],
    [13.2, { lean: 26, bend: 11, tilt: -4, look: [-.1, .7], eyes: .62, brow: .05 }], // сгорбился, локти на колени
    [14, { lean: 28, bend: 12, tilt: -5, look: [-.05, .75], eyes: .55, brow: .05 }],
  ];
  // таз: x и высота (в u над полом)
  function pelvis(t) {
    if (t < 3.0) return { x: walk1(t).x, h: STAND };
    if (t < 6.6) {
      const dn = L01(t, 3.45, 4.35) - L01(t, 4.95, 5.8);
      return { x: X0 - .32 * U * dn, h: lerp(STAND, .92, dn), dn };
    }
    if (t < 8.5) return { x: walk2(t).x, h: STAND };
    if (t < 9.3) return { x: lerp(XC, XS, L01(t, 9.0, 9.3)), h: STAND };   // разворот на месте, потом шаг назад к стулу
    const k = R01(t, 9.3, 10.35);
    return { x: lerp(XS, SEAT_X, eOut(ez(k))), h: lerp(STAND, SEAT_H, eIn(ez(k))) - Math.sin(k * Math.PI) * .05, sit: ez(k) };
  }
  // стопы во время разворота: шаг одной, потом другой, с отрывом от пола
  function turnFeet(t) {
    const a = R01(t, 9.0, 9.2), b = R01(t, 9.1, 9.3);   // до 9.0 стопы под тазом (ноги одинаковые сбоку и в анфас)
    return { L: [lerp(XC, XS, ez(a)), Math.sin(a * Math.PI) * .1], R: [lerp(XC, XS, ez(b)), Math.sin(b * Math.PI) * .1] };
  }
  function base(t, force) {
    const P = { ...K(t, KEYS) }; if (force != null) P.turn = force;
    const pv = pelvis(t), f = P.turn >= 0 ? 1 : -1, abt = Math.abs(P.turn), side = abt > .3;
    const talkK = L01(t, TALK[0], TALK[0] + .3) - L01(t, TALK[1] - .2, TALK[1] + .15);
    const o = { t, turn: P.turn, lean: (P.lean + talkK * Math.sin(t * 2.7) * 2.5) * f, bend: P.bend * f, tilt: (P.tilt + talkK * Math.sin(t * 5.3) * 3) * f,
      look: P.look, stance: 'straight', flatFeet: true, neckX: f * .12 * clamp(P.lean / 30),
      face: { eye: { open: P.eyes, look: P.look }, brow: { ang: P.brow }, mouth: 'line' }, mouth: 'line' };
    const sitK = pv.sit ?? (t >= 10.35 ? 1 : 0);
    o.hem = Math.max(pv.dn || 0, sitK) > .05 ? lerp(-.08, .22, Math.max(pv.dn || 0, sitK)) : undefined;
    let walk = null, amt = 0, knees = null;
    if (t < 2.6) { walk = walk1(t).phase; amt = clamp((2.6 - t) / .45) * clamp(t / .2); }
    else if (t > 6.6 && t < 8.35) { walk = walk2(t).phase; amt = .62 * clamp((8.35 - t) / .35) * clamp((t - 6.6) / .3); }
    if (walk != null && amt > .01) {
      o.walk = walk; o.walkAmt = amt;
      const w = walkPose(walk, amt), near = f < 0 ? 'R' : 'L', far = near === 'L' ? 'R' : 'L', st = { [near]: [2, 10], [far]: [-3, 8] };
      for (const k of ['L', 'R']) o['arm' + k] = [w['arm' + k][0] + (1 - amt) * st[k][0], w['arm' + k][1] + (1 - amt) * st[k][1], 'relax'];
    }
    else {
      const near = f < 0 ? 'R' : 'L', far = near === 'L' ? 'R' : 'L';
      o['arm' + near] = [2, 10, 'relax']; o['arm' + far] = [-3, 8, 'relax'];
      if (side) {
        const tf = t >= 8.5 && t < 9.3 ? turnFeet(t) : null;
        const fx = t < 6.6 ? X0 : t < 9.3 ? XC : XS;
        const spread = t >= 9.3 ? .1 * sitK : 0;   // сидя: одна стопа чуть впереди
        const lg = [-1, 1].map(s => {
          const c = tf ? tf[s < 0 ? 'L' : 'R'] : [fx, 0];
          return legIK(f, abt, s, pv.x, pv.h, c[0] + s * D.hipX * lerp(1, .3, abt) * U + (t >= 9.0 ? s * .05 * U * R01(t, 9.0, 9.12) : 0) + f * .06 * U * L01(t, 9.1, 9.4) + s * f * spread * U, c[1]);
        });
        o.legL = lg[0].L; o.legR = lg[1].L; knees = lg.map(q => q.knee);
      } else { o.legL = [0, 0]; o.legR = [0, 0]; }
    }
    return { x: pv.x, o, knees, pv, f, talkK };
  }
  const lerpV = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
  function dry(x, o) {
    const keep = G, cv = document.createElement('canvas'); cv.width = 8; cv.height = 8; G = cv.getContext('2d');
    const inf = drawChar(D, x, FLOOR, U, o); G = keep; return inf;
  }
  // ---------- кадр
  function shot(t, lt) {
    setTOD('room'); setLight(-.85, -.45);
    camBegin(W / 2 + Math.sin(lt * .4) * 6, H / 2 + lt * 1.4, 1 + .022 * lt / 14);   // камера «дышит» и медленно наезжает
    room(); chair();
    const B = base(lt), o = B.o, x = B.x;
    let TL = null, TR = null, billK = 0, billS = 0, flat = 1;
    if (o.armL && (lt >= 3.4 && lt < 6.6)) {
      // ближняя рука: к купюре → взял → к глазам → во внутренний карман → вниз (всё точками)
      const nat = dry(x, o), reach = L01(lt, 3.45, 4.35), up = L01(lt, 4.95, 5.7), pocket = L01(lt, 5.95, 6.3), down = L01(lt, 6.3, 6.6);
      const look = [B.pv.x + .78 * U, FLOOR - 4.1 * U], chest = [B.pv.x + .3 * U, FLOOR - 4.05 * U];
      let T = lerpV(nat.handL, [BILL[0] - 8, BILL[1] - 4], reach);
      if (up > 0) T = lerpV([BILL[0] - 8, BILL[1] - 4], look, up);
      if (pocket > 0) T = lerpV(look, chest, pocket);
      if (down > 0) T = lerpV(chest, nat.handL, down);
      TL = T;
      if (lt >= 4.35 && lt < 6.3) { billS = 1 - L01(lt, 6.1, 6.28); flat = lerp(.25, 1, L01(lt, 4.95, 5.4)); billK = 1; }
      if (B.knees) {   // дальняя рука — на колено (опора при приседе и вставании)
        const dn = L01(lt, 3.5, 4.3) - L01(lt, 5.05, 5.8), kn = B.knees[1], nr = nat.handR;
        if (dn > .001 && nr) { TR = lerpV(nr, [kn[0] - .02 * U, kn[1] - .08 * U], dn); o.armR = [10, 30, 'relax', 0, .95]; }
      }
      o.armL = [10, 40, billK ? 'hold' : reach < .97 ? 'open' : 'hold', up > 0 ? lerp(10, -40, up) : 10, .95];
      if (lt >= 4.95) o.elbowL = 'down';   // поднёс к глазам, в карман и вниз — локоть у бока, не назад
      if (billK) o.prop = billProp(flat, billS);
    }
    if (B.knees && lt >= 9.45) {
      // садится: руки сразу к бёдрам → жест ближней рукой (локоть вниз, ладонь у груди) → локти на колени
      const nat = dry(x, o), sk = L01(lt, 9.45, 10.3), talk = B.talkK, slump = L01(lt, 12.55, 13.3);
      const km = lerpV(B.knees[0], B.knees[1], .5), thR = [lerp(km[0], B.pv.x, .45), km[1] - .14 * U], thL = [thR[0] + .28 * U, thR[1] + .02 * U];
      const gest = [B.pv.x - .9 * U + Math.sin(lt * 3.6) * .09 * U, FLOOR - (SEAT_H + .95) * U + Math.cos(lt * 2.9) * .07 * U];
      const hR = [km[0] - .3 * U, km[1] + .04 * U], hL = [hR[0] + .14 * U, hR[1] + .03 * U];
      TR = lerpV(nat.handR, lerpV(lerpV(thR, gest, talk), hR, slump), sk);
      TL = lerpV(nat.handL, lerpV(thL, hL, slump), sk);
      o.armR = [20, 60, talk > .4 ? 'open' : 'relax', talk > .4 ? -50 : 0, .95]; o.armL = [10, 50, 'relax', 0, .95];
      o.elbowR = 'down'; o.elbowL = 'down';
      if (lt > TALK[0] && lt < TALK[1]) { const m = ['n', 'e', 'n', 'a', 'n', 'e', 'n', 'o'][Math.floor(lt * 8) % 8]; o.mouth = m; o.face = { ...o.face, mouth: m }; }
    }
    const fix = (k, T) => { const g = dry(x, { ...o, ['reach' + k]: T })['hand' + k]; return g ? [2 * T[0] - g[0], 2 * T[1] - g[1]] : T; };
    if (TL) o.reachL = fix('L', TL);
    if (TR) o.reachR = fix('R', TR);
    if (lt < 4.35) billFloor(...BILL);
    // тень на полу: от окна слева — вытянута вправо; и плотная у стоп
    G.fillStyle = 'rgba(10,6,8,.2)'; G.beginPath(); G.ellipse(x + 150, FLOOR + 8, 250, 17, 0, 0, TAU); G.fill();
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse(x + 10, FLOOR + 4, 120, 13, 0, 0, TAU); G.fill();
    const P0 = K(lt, KEYS), at = Math.abs(P0.turn), sg = P0.turn >= 0 ? 1 : -1, WB = .08;
    if (lt > 8.5 && lt < 9.3 && Math.abs(at - .3) < WB) {
      const k = ez(clamp((.3 + WB - at) / (2 * WB))), M = G.getTransform(), keep = G;
      const lay = oo => { const c = document.createElement('canvas'); c.width = keep.canvas.width; c.height = keep.canvas.height;
        G = c.getContext('2d'); G.setTransform(M); drawChar(D, x, FLOOR, U, oo); G = keep; return c; };
      const A = lay(base(lt, sg * Math.max(at, .301)).o), Bf = lay(base(lt, sg * Math.min(at, .299)).o);
      const mix = document.createElement('canvas'); mix.width = keep.canvas.width; mix.height = keep.canvas.height;
      const m = mix.getContext('2d'); m.globalAlpha = 1 - k; m.drawImage(A, 0, 0); m.globalCompositeOperation = 'lighter'; m.globalAlpha = k; m.drawImage(Bf, 0, 0);
      G.save(); G.setTransform(1, 0, 0, 1, 0, 0); G.drawImage(mix, 0, 0); G.restore();
    } else drawChar(D, x, FLOOR, U, o);
    camEnd();
  }
  if (!window.NO_DUH6) shots([[0, shot]]);
})();
