// duh3.js — «Макс двигается»: нормальный Макс (дизайн maxr из duh2.js) идёт, поворачивается, приседает за купюрой,
// встаёт, прячет её, идёт к креслу, садится, откидывается, говорит, сгибается. 14 с, 1080×1920, плавно (без «двоек»).
(() => {
  const U = 232, FLOOR = 1770, D = DESIGNS.maxr;
  const ez = k => k * k * (3 - 2 * k);
  // ключи позы: [t, {поля}] → поле в момент t (числа и массивы — плавно, строки — от ближайшего ключа слева)
  function K(t, keys) {
    if (!keys.filled) { for (let j = 1; j < keys.length; j++) keys[j][1] = { ...keys[j - 1][1], ...keys[j][1] }; keys.filled = true; }
    let i = 0; while (i + 1 < keys.length && t >= keys[i + 1][0]) i++;
    const [t0, a] = keys[i], b = keys[Math.min(i + 1, keys.length - 1)][1], t1 = keys[Math.min(i + 1, keys.length - 1)][0];
    const k = t1 > t0 ? ez(clamp((t - t0) / (t1 - t0))) : 0, out = {};
    const mix = (x, y) => typeof x === 'number' && typeof y === 'number' ? lerp(x, y, k) : Array.isArray(x) && Array.isArray(y) ? x.map((v, j) => mix(v, y[j] ?? v)) : (k < .5 ? x : y ?? x);
    for (const key of new Set([...Object.keys(a), ...Object.keys(b)])) out[key] = mix(a[key] ?? b[key], b[key] ?? a[key]);
    return out;
  }
  // ---------- комната: стена, окно с вечерним городом, пол, кресло
  function room() {
    G.fillStyle = '#23283a'; G.fillRect(0, 0, W, H);
    const w = G.createLinearGradient(0, 260, 0, 1320); w.addColorStop(0, '#f0a46a'); w.addColorStop(.6, '#b8605a'); w.addColorStop(1, '#4e4466');
    G.fillStyle = w; G.fillRect(-20, 260, 560, 1060);
    G.fillStyle = 'rgba(34,30,52,.9)'; for (let i = 0; i < 6; i++) { const x = -10 + i * 95, h = 260 + (i * 151 % 400); G.fillRect(x, 1320 - h, 70, h); }
    G.fillStyle = 'rgba(255,214,150,.6)'; for (let i = 0; i < 40; i++) G.fillRect((i * 83) % 520, 1050 + (i * 47) % 250, 7, 10);
    G.fillStyle = '#191d2b'; G.fillRect(-20, 250, 580, 22); G.fillRect(-20, 1316, 580, 26); G.fillRect(258, 250, 20, 1080); G.fillRect(530, 250, 26, 1090);
    // свет из окна на стене и полу
    G.fillStyle = 'rgba(255,170,110,.07)'; G.beginPath(); G.moveTo(560, 270); G.lineTo(1080, 420); G.lineTo(1080, 1500); G.lineTo(560, 1330); G.fill();
    const f = G.createLinearGradient(0, 1540, 0, H); f.addColorStop(0, '#3a2c26'); f.addColorStop(1, '#1e1714'); G.fillStyle = f; G.fillRect(0, 1540, W, H - 1540);
    G.fillStyle = '#151824'; G.fillRect(0, 1528, W, 16);
    G.fillStyle = 'rgba(255,160,100,.10)'; G.beginPath(); G.moveTo(0, 1560); G.lineTo(560, 1560); G.lineTo(900, H); G.lineTo(0, H); G.fill();
  }
  const CH = { x: 760, seat: 1.55 };            // кресло: центр сиденья по x, высота сиденья в u над полом
  function chairBack() {
    const sx = CH.x, sy = FLOOR - CH.seat * U;
    G.fillStyle = 'rgba(0,0,0,.35)'; G.beginPath(); G.ellipse(sx + 40, FLOOR + 6, 230, 26, 0, 0, TAU); G.fill();
    // спинка — тёмная кожа
    G.fillStyle = '#1b1715'; G.beginPath(); G.roundRect(sx - 190, sy - 520, 210, 560, 46); G.fill();
    G.fillStyle = '#2b2420'; G.beginPath(); G.roundRect(sx - 172, sy - 500, 70, 520, 30); G.fill();
    // сиденье
    G.fillStyle = '#231e1b'; G.beginPath(); G.roundRect(sx - 190, sy - 30, 420, 90, 30); G.fill();
    G.fillStyle = '#3a312b'; G.beginPath(); G.roundRect(sx - 170, sy - 30, 380, 26, 13); G.fill();
    // ножки
    G.fillStyle = '#8c8f96'; G.fillRect(sx - 160, sy + 58, 14, FLOOR - sy - 58); G.fillRect(sx + 190, sy + 58, 14, FLOOR - sy - 58);
  }
  function chairFront() {   // подлокотник со стороны зрителя — поверх ног
    const sx = CH.x, sy = FLOOR - CH.seat * U;
    G.fillStyle = '#2a2320'; G.beginPath(); G.roundRect(sx - 150, sy - 150, 360, 70, 30); G.fill();
    G.fillStyle = '#3e342e'; G.beginPath(); G.roundRect(sx - 140, sy - 150, 340, 20, 10); G.fill();
    G.fillStyle = '#1b1715'; G.beginPath(); G.roundRect(sx + 160, sy - 120, 56, 190, 20); G.fill();
  }
  function bill(x, y, rot, s) {   // сто долларов
    G.save(); G.translate(x, y); G.rotate(rot); G.scale(s, s);
    G.fillStyle = '#b9c9a6'; G.fillRect(-60, -26, 120, 52); G.strokeStyle = '#5d7454'; G.lineWidth = 3; G.strokeRect(-55, -21, 110, 42);
    G.fillStyle = '#7d9470'; G.beginPath(); G.ellipse(0, 0, 16, 18, 0, 0, TAU); G.fill();
    G.fillStyle = '#4b6142'; G.font = '700 15px Arial'; G.textAlign = 'center'; G.fillText('100', -38, 6); G.fillText('100', 38, 6);
    G.restore();
  }

  // ---------- движение по времени
  const walk1 = t => stroll(t, 0, 3.0, -260, 330, U, 2.3);
  const walk2 = t => stroll(t, 6.7, 8.6, 330, CH.x - 70, U, 2.3);
  function poseAt(t) {
    // где стоит и как идёт
    let x, phase = null, amt = 0;
    if (t < 3.0) { const w = walk1(t); x = w.x; phase = w.phase; amt = clamp((3.0 - t) / .45) * clamp(t / .2); }
    else if (t < 6.7) x = 330;
    else if (t < 8.6) { const w = walk2(t); x = w.x; phase = w.phase; amt = clamp((8.6 - t) / .45) * clamp((t - 6.7) / .35); }
    else x = CH.x - 70;
    const P = K(t, KEYS);
    return finish(t, P, x, phase, amt);
  }
  const KEYS = [
      [0, { turn: .95, legL: [0, 0], legR: [0, 0], lean: 0, bend: 0, dy: 0, armL: [2, 12, 'relax'], armR: [-4, 10, 'relax'], look: [.2, 0], tilt: 0 }],
      [3.0, { turn: .95, look: [.3, .2] }],
      [3.5, { turn: .55, look: [.4, .8], tilt: 3, legL: [6, 10], legR: [-4, 6] }],                                  // увидел купюру
      [4.4, { turn: .55, legL: [96, 150], legR: [70, 128], lean: 22, bend: 8, armL: [12, 6, 'open', 0, 1], armR: [22, 16, 'relax'], look: [.3, .8], tilt: -10 }],   // присел, тянется
      [4.9, { turn: .55, legL: [100, 156], legR: [74, 132], lean: 24, bend: 9, armL: [8, 4, 'grip', 0, 1], armR: [24, 18, 'relax'], tilt: -10 }],   // взял
      [5.9, { turn: .55, legL: [4, 8], legR: [-4, 4], lean: 0, bend: 0, armL: [20, 118, 'hold', -10, .9], armR: [-4, 10, 'relax'], look: [.2, .3], tilt: 4 }],   // встал, смотрит
      [6.4, { armL: [8, 140, 'open', 0, .8], look: [.3, .1], tilt: 0 }],                                              // в карман пиджака
      [6.7, { turn: .9, armL: [2, 12, 'relax'] }],
      [8.6, { turn: .9, legL: [0, 0], legR: [0, 0], dy: 0 }],
      [9.1, { turn: .55 }],
      [9.6, { turn: .55, legL: [34, 46], legR: [28, 40], dy: 0, lean: 16 }],                                        // начинает садиться
      [10.3, { turn: .55, legL: [90, 90], legR: [86, 92], dy: 0, lean: 6, armR: [16, 40, 'relax'], armL: [26, 70, 'relax'] }],   // сел
      [10.9, { lean: -8, armL: [30, 80, 'open', 0, .9], look: [-.2, 0], tilt: -4 }],                                   // откинулся
      [11.5, { armL: [36, 110, 'open', -20, .85] }],                                                                    // жест
      [12.1, { armL: [30, 90, 'spread', 0, .9] }],
      [12.9, { lean: 20, bend: 8, armL: [44, 62, 'relax', 0, .9], armR: [40, 66, 'relax'], look: [.2, .6], tilt: 4 }],   // сгорбился, локти на колени
      [14, { lean: 22, bend: 9, look: [.1, .7], tilt: 6 }],
  ];
  function finish(t, P, x, phase, amt) {
    const sitting = t >= 8.9;
    const o = { t, turn: P.turn, face: { eye: { open: .95, look: P.look }, brow: { ang: t > 12 ? .06 : 0 }, mouth: 'neutral' }, look: P.look, tilt: P.tilt, lean: P.lean, bend: P.bend, armL: P.armL, armR: P.armR, dy: P.dy };
    if (phase != null && amt > .01) { o.walk = phase; o.walkAmt = amt; delete o.armL; delete o.armR; } else { o.legL = P.legL; o.legR = P.legR; }
    if (t > 11.1 && t < 12.4) { o.mouth = ['a', 'o', 'n', 'e', 'a', 'n'][Math.floor(t * 9) % 6]; o.face = { ...o.face, mouth: o.mouth }; }
    if (t > 12.7) o.face = { eye: { open: .6, look: P.look }, brow: { ang: .07 }, mouth: 'line' };
    return { x, o };
  }
  let BILL = null;
  function billSpot() {
    if (BILL) return BILL;
    const keep = G, cv = document.createElement('canvas'); cv.width = W; cv.height = H; G = cv.getContext('2d');
    const { x, o } = poseAt(4.8); const inf = drawChar(D, x, FLOOR, U, o); G = keep;
    return BILL = [inf.handL[0] + 14, FLOOR - 8];
  }
  function shot(t, lt) {
    setTOD('evening'); setLight(-.85, .45); camBegin(W / 2, H / 2, 1);
    room(); chairBack();
    const { x, o } = poseAt(lt);
    const billOnFloor = lt < 4.75;
    if (billOnFloor) { const b = billSpot(); bill(b[0], b[1], .2, 1.1); }
    G.fillStyle = 'rgba(0,0,0,.3)'; G.beginPath(); G.ellipse(x + 20, FLOOR + 4, 120, 16, 0, 0, TAU); G.fill();
    const info = drawChar(D, x, FLOOR, U, o);
    if (!billOnFloor && lt < 6.45 && info.handL) bill(info.handL[0] + 18, info.handL[1] - 10, -.5 + (lt > 5.9 ? .3 : 0), 1.0);
    camEnd();
  }
  if (!window.NO_DUH3) shots([[0, shot]]);
})();
