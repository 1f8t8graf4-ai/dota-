// duh5.js — «Макс двигается» v2 (02.12): взрослый Макс (DESIGNS.maxa из duh4.js) на том же скелете.
// По разбору Gemini: ноги по точкам — стопы стоят на полу при приседе и посадке; рука по точкам — правда берёт
// купюру с пола, купюра дальше в пальцах; стул меньше, спинкой к правому краю, Макс садится лицом к окну
// (колени и руки в кадре), к стулу подходит спереди; без обводки, свет из окна слева.
(() => {
  const U = 250, FLOOR = 1790, D = DESIGNS.maxa;
  const ez = k => k * k * (3 - 2 * k);
  const L01 = (t, a, b) => ez(clamp((t - a) / (b - a)));
  // ключи: [t, {поля}] — каждый ключ берёт прошлые значения и меняет только своё
  function K(t, keys) {
    if (!keys.filled) { for (let j = 1; j < keys.length; j++) keys[j][1] = { ...keys[j - 1][1], ...keys[j][1] }; keys.filled = true; }
    let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
    const [t0, a] = keys[i], b = keys[Math.min(i + 1, keys.length - 1)][1], t1 = keys[Math.min(i + 1, keys.length - 1)][0];
    const k = t1 > t0 ? ez(clamp((t - t0) / (t1 - t0))) : 0, out = {};
    const mix = (x, y) => typeof x === 'number' && typeof y === 'number' ? lerp(x, y, k) : Array.isArray(x) && Array.isArray(y) ? x.map((v, j) => mix(v, y[j] ?? v)) : (k < .5 ? x : y ?? x);
    for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) out[key] = mix(a[key] ?? b[key], b[key] ?? a[key]);
    return out;
  }
  // ---------- ноги по точкам: стопа стоит на полу, таз там, где задан (боковой вид)
  const STAND = D.thigh + D.shin + D.ankleH - .004;
  function legIK(f, abt, s, xPel, hp, footX) {
    const hx = s * D.hipX * lerp(1, .3, abt), Tx = (footX - xPel) / U - hx, Ty = hp - D.ankleH, t1 = D.thigh, t2 = D.shin;
    const d0 = Math.hypot(Tx, Ty), d = clamp(d0, .05, t1 + t2 - .002), k = d / d0, tx = Tx * k, ty = Ty * k;
    const th = Math.atan2(tx, ty), al = Math.acos(clamp((t1 * t1 + d * d - t2 * t2) / (2 * t1 * d), -1, 1)), a1 = th + f * al;
    const Kx = t1 * Math.sin(a1), Ky = t1 * Math.cos(a1), a2 = Math.atan2(tx - Kx, ty - Ky);
    return { L: [a1 * f / DEG, (a1 - a2) * f / DEG], knee: [xPel + (hx + Kx) * U, FLOOR + (-hp + Ky) * U] };
  }
  // ---------- комната: вечер, большое окно слева, свет из окна на полу
  function room() {
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#39425a'); g.addColorStop(1, '#2a3044'); G.fillStyle = g; G.fillRect(0, 0, W, H);
    const x0 = -40, x1 = 520, y0 = 250, y1 = 1330;
    const s = G.createLinearGradient(0, y0, 0, y1); s.addColorStop(0, '#f2b27a'); s.addColorStop(.55, '#d27a62'); s.addColorStop(1, '#6c5578');
    G.fillStyle = s; G.fillRect(x0, y0, x1 - x0, y1 - y0);
    G.fillStyle = '#4a3f5e'; for (let i = 0; i < 6; i++) { const bx = x0 + 20 + i * 94, h = 230 + (i * 151 % 380); G.fillRect(bx, y1 - h, 72, h); }
    G.fillStyle = 'rgba(255,214,150,.55)'; for (let i = 0; i < 40; i++) G.fillRect(x0 + 30 + (i * 83) % 520, y1 - 110 - (i * 47) % 240, 7, 10);
    G.fillStyle = '#242a3b'; G.fillRect(x0, y0 - 22, x1 - x0 + 24, 26); G.fillRect(x0, y1 - 4, x1 - x0 + 24, 30); G.fillRect(x1 - 4, y0 - 22, 28, y1 - y0 + 52); G.fillRect((x0 + x1) / 2 - 10, y0, 20, y1 - y0);
    G.fillStyle = 'rgba(255,170,120,.08)'; G.beginPath(); G.moveTo(x1 + 24, y0); G.lineTo(W, y0 + 150); G.lineTo(W, y1 + 240); G.lineTo(x1 + 24, y1 + 26); G.fill();
    const f = G.createLinearGradient(0, FLOOR - 200, 0, H); f.addColorStop(0, '#3a2e2a'); f.addColorStop(1, '#221a17'); G.fillStyle = f; G.fillRect(0, FLOOR - 230, W, H);
    G.fillStyle = '#1d2130'; G.fillRect(0, FLOOR - 244, W, 16);
    G.fillStyle = 'rgba(255,170,110,.10)'; G.beginPath(); G.moveTo(0, FLOOR - 200); G.lineTo(560, FLOOR - 200); G.lineTo(820, H); G.lineTo(0, H); G.fill();
  }
  // ---------- стул: сиденье ~45 см, спинка справа, вид сбоку
  const CHR = { x: 640, w: 1.3 * U, seat: 1.5 * U };
  function chair() {
    const x0 = CHR.x, x1 = x0 + CHR.w, sy = FLOOR - CHR.seat, th = .3 * U;
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse((x0 + x1) / 2, FLOOR + 4, CHR.w * .6, 18, 0, 0, TAU); G.fill();
    G.fillStyle = '#7d8088'; G.fillRect(x0 + 18, sy + th - 4, 12, FLOOR - sy - th + 4); G.fillRect(x1 - 40, sy + th - 4, 12, FLOOR - sy - th + 4);
    G.fillStyle = '#2b2320'; G.beginPath(); G.roundRect(x1 - .3 * U, sy - 1.7 * U, .3 * U, 1.7 * U + th, 22); G.fill();          // спинка
    G.fillStyle = '#3a2f2a'; G.beginPath(); G.roundRect(x1 - .3 * U, sy - 1.7 * U, .12 * U, 1.7 * U, 14); G.fill();
    G.fillStyle = '#2f2622'; G.beginPath(); G.roundRect(x0, sy, CHR.w, th, 20); G.fill();                                        // сиденье
    G.fillStyle = '#463a33'; G.beginPath(); G.roundRect(x0 + 6, sy, CHR.w - 14, 16, 8); G.fill();
  }
  // ---------- купюра: на полу (плашмя) и в пальцах
  const BILL = [440, FLOOR - 6];
  function billFloor(x, y) {
    G.fillStyle = 'rgba(0,0,0,.25)'; G.beginPath(); G.ellipse(x + 4, y + 4, 44, 7, 0, 0, TAU); G.fill();
    G.fillStyle = '#b9c9a6'; G.beginPath(); G.moveTo(x - 46, y + 3); G.lineTo(x + 30, y + 5); G.lineTo(x + 46, y - 4); G.lineTo(x - 30, y - 6); G.closePath(); G.fill();
    G.fillStyle = '#7d9470'; G.beginPath(); G.ellipse(x, y, 10, 3, 0, 0, TAU); G.fill();
  }
  function billHand(x, y, rot, flat = 1) {
    G.save(); G.translate(x, y); G.rotate(rot); G.scale(1, flat); G.translate(-14, 0);
    G.fillStyle = '#b9c9a6'; G.fillRect(-4, -22, 92, 44); G.strokeStyle = '#6d8462'; G.lineWidth = 3; G.strokeRect(1, -17, 82, 34);
    G.fillStyle = '#7d9470'; G.beginPath(); G.ellipse(42, 0, 12, 14, 0, 0, TAU); G.fill();
    G.restore();
  }

  // ---------- где таз и как стоят ноги (время → поза)
  const X0 = 300, XC = 560;                                   // где останавливается у купюры; где встаёт перед стулом
  const walk1 = t => stroll(t, 0, 3.0, -220, X0, U, 2.1);
  const walk2 = t => stroll(t, 6.6, 8.5, X0, XC, U, 2.1);
  const SEAT_X = XC + 1.32 * U, SEAT_H = (CHR.seat + .26 * U) / U;
  const KEYS = [
    [0, { turn: .9, lean: 0, bend: 0, tilt: 0, look: [.2, 0], eyes: .95 }],
    [3.0, { turn: .9, look: [.3, .2] }],
    [3.4, { turn: .62, look: [.4, .8], tilt: -4 }],                     // увидел купюру
    [4.4, { lean: 36, bend: 8, tilt: -14, look: [.3, .9] }],            // присел, тянется (голова ровнее корпуса)
    [4.9, { lean: 37, bend: 8, tilt: -14 }],                                       // взял
    [5.9, { lean: 2, bend: 0, tilt: 4, look: [.3, .2] }],               // встал, смотрит на купюру
    [6.4, { tilt: 0, look: [.3, .05] }],                                // в карман пиджака
    [6.6, { turn: .9 }],
    [8.5, { turn: .9, lean: 0 }],
    [9.2, { turn: -.6, look: [-.2, 0] }],                               // развернулся спиной к стулу
    [9.85, { lean: 26, bend: 8, look: [-.2, .4] }],                     // садится
    [10.4, { lean: 4, bend: 2, look: [-.25, 0] }],                      // сел
    [11.0, { lean: -7, bend: 0, tilt: -3, look: [-.3, -.05] }],         // откинулся
    [12.3, { lean: -5, tilt: 2 }],
    [13.1, { lean: 20, bend: 7, tilt: -4, look: [-.1, .7], eyes: .62 }], // сгорбился, локти на колени
    [14, { lean: 22, bend: 8, tilt: -5, look: [-.05, .75], eyes: .55 }],
  ];
  // таз: x и высота (в u над полом)
  function pelvis(t) {
    if (t < 3.0) return { x: walk1(t).x, h: STAND };
    if (t < 6.6) {
      const dn = L01(t, 3.45, 4.4) - L01(t, 4.95, 5.85);
      return { x: X0 - .22 * U * dn, h: lerp(STAND, 1.08, dn) };
    }
    if (t < 8.5) return { x: walk2(t).x, h: STAND };
    if (t < 9.3) return { x: XC, h: STAND };
    const k = L01(t, 9.3, 10.4), arc = Math.sin(k * Math.PI) * .12;
    return { x: lerp(XC, SEAT_X, k), h: lerp(STAND, SEAT_H, k) - arc };
  }
  function base(t) {
    const P = K(t, KEYS), pv = pelvis(t), f = P.turn >= 0 ? 1 : -1, abt = Math.abs(P.turn), side = abt > .3;
    const o = { t, turn: P.turn, lean: P.lean * f, bend: P.bend * f, tilt: P.tilt * f, look: P.look, stance: 'straight', flatFeet: true, neckX: f * .22 * clamp(P.lean / 34),
      face: { eye: { open: P.eyes, look: P.look }, brow: { ang: t > 12.8 ? .06 : 0 }, mouth: 'line' }, mouth: 'line' };
    let walk = null, amt = 0, knees = null;
    if (t < 3.0) { walk = walk1(t).phase; amt = clamp((3.0 - t) / .4) * clamp(t / .2); }
    else if (t > 6.6 && t < 8.5) { walk = walk2(t).phase; amt = clamp((8.5 - t) / .4) * clamp((t - 6.6) / .3); }
    if (walk != null && amt > .01) { o.walk = walk; o.walkAmt = amt; }
    else {
      const near = f < 0 ? 'R' : 'L', far = near === 'L' ? 'R' : 'L';
      o['arm' + near] = [2, 10, 'relax']; o['arm' + far] = [-3, 8, 'relax'];
      if (side) {   // стопы стоят там, где таз остановился на этом участке: у купюры — X0, у стула — XC
        const fx = t < 6.6 ? X0 : XC;
        const lg = [-1, 1].map(s => legIK(f, abt, s, pv.x, pv.h, fx + s * D.hipX * lerp(1, .3, abt) * U + (t >= 9.2 ? f * .06 * U : 0)));
        o.legL = lg[0].L; o.legR = lg[1].L; knees = lg.map(q => q.knee);
      } else { o.legL = [0, 0]; o.legR = [0, 0]; }
    }
    return { x: pv.x, o, knees, pv, f };
  }
  const lerpV = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
  function dry(x, o) {
    const keep = G, cv = document.createElement('canvas'); cv.width = 8; cv.height = 8; G = cv.getContext('2d');
    const inf = drawChar(D, x, FLOOR, U, o); G = keep; return inf;
  }
  // ---------- кадр
  function shot(t, lt) {
    setTOD('room'); setLight(-.85, -.45); camBegin(W / 2, H / 2, 1);
    room(); chair();
    const B = base(lt), o = B.o, x = B.x;
    let TL = null, TR = null, billK = 0;
    if (o.armL && (lt >= 3.55 && lt < 6.6)) {
      // ближняя рука: тянется к купюре → берёт → к глазам → в карман → вниз (всё — точками, без телепорта)
      const nat = dry(x, o), reach = L01(lt, 3.55, 4.4), up = L01(lt, 4.95, 5.75), pocket = L01(lt, 5.95, 6.3), down = L01(lt, 6.3, 6.6);
      const look = [B.pv.x + .8 * U, FLOOR - 3.95 * U], chest = [B.pv.x + .24 * U, FLOOR - 3.98 * U];
      let T = lerpV(nat.handL, BILL, reach);
      if (up > 0) T = lerpV(BILL, look, up);
      if (pocket > 0) T = lerpV(look, chest, pocket);
      if (down > 0) T = lerpV(chest, nat.handL, down);
      TL = T; billK = up;
      if (B.knees) {   // дальняя рука — на колено, а не висит к ножке стула
        const dn = L01(lt, 3.5, 4.3) - L01(lt, 5.0, 5.8), kn = B.knees[1], nr = nat.handR;
        if (dn > .001 && nr) { TR = lerpV(nr, [kn[0] - .02 * U, kn[1] - .1 * U], dn); o.armR = [10, 30, 'relax', 0, .95]; }
      }
      o.armL = [10, 40, reach < .97 ? 'open' : pocket > .85 ? 'open' : 'hold', up > 0 ? lerp(10, -40, up) : 10, .95];
    }
    if (B.knees && lt >= 9.9) {
      // сидит: руки на бёдра → жест ближней рукой → локти на колени
      const nat = dry(x, o), sk = L01(lt, 9.9, 10.6), talk = L01(lt, 11.0, 11.35) - L01(lt, 12.2, 12.6), slump = L01(lt, 12.6, 13.4);
      const km = lerpV(B.knees[0], B.knees[1], .5), thR = [lerp(km[0], B.pv.x, .42), km[1] - .12 * U], thL = [thR[0] + .3 * U, thR[1] + .02 * U];
      const gest = [B.pv.x - 1.1 * U + Math.sin(lt * 4.1) * .16 * U, FLOOR - 3.05 * U + Math.cos(lt * 3.3) * .12 * U];
      const elR = [km[0] - .22 * U, km[1] + .55 * U], elL = [elR[0] + .24 * U, elR[1] - .04 * U];
      TR = lerpV(nat.handR, lerpV(lerpV(thR, gest, talk), elR, slump), sk);
      TL = lerpV(nat.handL, lerpV(thL, elL, slump), sk);
      o.armR = [20, 60, talk > .4 ? 'open' : 'relax', talk > .4 ? -25 : 0, .95]; o.armL = [10, 50, 'relax', 0, .95];
      if (lt > 11.0 && lt < 12.3) { const m = ['n', 'a', 'n', 'e', 'a', 'n'][Math.floor(lt * 8) % 6]; o.mouth = m; o.face = { ...o.face, mouth: m }; }
    }
    // одна проверочная прикидка, чтобы щепоть пальцев легла ровно в точку
    const fix = (k, T) => { const g = dry(x, { ...o, ['reach' + k]: T })['hand' + k]; return g ? [2 * T[0] - g[0], 2 * T[1] - g[1]] : T; };
    if (TL) o.reachL = fix('L', TL);
    if (TR) o.reachR = fix('R', TR);
    const onFloor = lt < 4.4;
    if (onFloor) billFloor(...BILL);
    G.fillStyle = 'rgba(0,0,0,.28)'; G.beginPath(); G.ellipse(x + 10, FLOOR + 4, 130, 15, 0, 0, TAU); G.fill();
    const info = drawChar(D, x, FLOOR, U, o);
    if (!onFloor && lt < 6.22 && info.handL) billHand(info.handL[0], info.handL[1], lerp(.05, -.35, billK), lerp(.2, 1, L01(lt, 4.95, 5.4)));
    camEnd();
  }
  if (!window.NO_DUH5) shots([[0, shot]]);
})();
