// duh4.js — люди «взрослые» (проба 2, 02.12): тот же скелет anime-cel, но взрослые пропорции и матовая стилизация.
// Правила: плоская заливка + одна аккуратная тень по форме; нос — одна мягкая тень, без ноздрей; рот — спокойная
// линия; глаза без бликов, читаемые (не щёлки); волосы выше бровей; руки плоские; без обводки силуэта.
// Кадры: 0.5 — Макс по пояс с сигаретой, 1.5 — клоун с мешком, 2.5 — Макс и Юля.
(() => {
  window.OUTLINE_K = window.OUTLINE_K ?? 0; window.SHADE_K = window.SHADE_K ?? 2.1; window.RIM_K = window.RIM_K ?? 1.6;
  TOD.room = { ...TOD.day, tint: '#ffe0c0', tintK: .05, light: [-.8, -.5] };
  const R = DESIGNS.ren, HN = DESIGNS.hina;

  // ---------- глаза: миндаль, ровный белок, радужка с зрачком, линия верхнего века; без бликов
  function eyeA(D, cx, cy, j, persp, ex, look, t, lw) {
    const ew = D.eyeW * lerp(.5, 1, persp), eh = D.eyeH, lid = tone(D.lidCol || D.line);
    const P = ([x, y]) => [cx + j * x * ew, cy + y * eh];
    const open = clamp((ex.open ?? 1) * (ex.type === 'half' ? .6 : 1), 0, 1.15), sq = ex.squint || 0, tl = ex.tilt || 0;
    if (open < .25 || ['happy', 'tight', 'closed', 'line'].includes(ex.type)) {
      ink([[-.5, .1], [-.15, .26], [.2, .26], [.52, .08]].map(P), lw * 1.3, lid, TAPER.both); return;
    }
    const top = y => lerp(.18, y, open);
    const U = [[-.55, .06], [-.3, top(-.38) + tl * .3], [.02, top(-.46) + tl * .1], [.32, top(-.38)], [.56, .02 - tl * .1]];
    const L = [[.56, .02], [.3, .36 - sq * .3], [-.04, .42 - sq * .35], [-.34, .32 - sq * .25]];
    const shape = polyPath(crPts([...U, ...L], true, 6).map(P));
    G.fillStyle = tone(D.whiteCol || '#e8e0d7'); G.fill(shape);
    G.save(); G.clip(shape);
    const ix = cx + (look[0] * .2 + j * .02) * ew, iy = cy + (.04 + look[1] * .1) * eh, r = .31 * ew * (ex.iris ?? 1);
    G.fillStyle = tone(D.iris.mid); G.beginPath(); G.arc(ix, iy, r, 0, TAU); G.fill();
    G.fillStyle = tone(D.iris.pupil); G.beginPath(); G.arc(ix, iy, r * .5, 0, TAU); G.fill();
    G.fillStyle = 'rgba(70,46,40,.2)'; G.fill(polyPath(crPts([...U, ...U.slice().reverse().map(([x, y]) => [x, y + .34])], true, 5).map(P)));   // тень века
    G.restore();
    ink(crPts(U, false, 6).map(P), lw * 1.5, lid, TAPER.both, { raw: true });                                     // верхнее веко
    ink(crPts([[-.58, -.86], [-.2, -1.0], [.3, -.94], [.6, -.66]], false, 6).map(P), lw * .45, tone(D.lineSoft), TAPER.both, { raw: true });   // складка
  }
  // ---------- нос: одна мягкая тень на стороне от света и под кончиком — без линий и ноздрей
  function noseA(D, nx, ny, sn, turn, lw, sk) {
    const away = _L[0] > 0 ? -1 : 1, k = Math.abs(sn);
    G.fillStyle = tone(mixCol(sk.b, sk.s, .8));
    G.beginPath();
    G.moveTo(nx + away * .004, ny - .19);
    G.quadraticCurveTo(nx + away * (.03 + .02 * k), ny - .07, nx + away * (.05 + .015 * k), ny + .02);
    G.quadraticCurveTo(nx + away * .03, ny + .05, nx - away * .03, ny + .042);
    G.quadraticCurveTo(nx + away * .01, ny + .02, nx + away * .012, ny - .05);
    G.closePath(); G.fill();
  }
  // ---------- рот: спокойная линия (рисует drawMouth) + лёгкая тень под нижней губой
  function underLip(D, mx, my, fw) {
    G.save(); G.translate(mx, my); G.scale(fw, 1);
    G.fillStyle = tone(D.skin.s); G.globalAlpha = .45; G.beginPath(); G.ellipse(0, .045, .045, .012, 0, 0, TAU); G.fill(); G.globalAlpha = 1;
    G.restore();
  }

  // ---------- взрослые пропорции: голова меньше, плечи пиджака широкие, талия не осиная, ноги и руки толще
  // лицо взрослого мужчины: у ближней стороны есть угол челюсти (а не клин от уха к подбородку), подбородок шире
  const FACE_M = [
    [[0, -.5], [.3, -.44], [.41, -.26], [.43, -.08], [.43, .05], [.42, .15], [.41, .25], [.37, .33], [.28, .4], [.15, .45], [0, .47], [-.15, .45], [-.28, .4], [-.37, .33], [-.41, .25], [-.43, .05], [-.43, -.26], [-.3, -.44]],
    [[-.03, -.51], [.27, -.45], [.38, -.28], [.41, -.1], [.4, 0], [.42, .1], [.4, .2], [.37, .28], [.32, .36], [.25, .43], [.15, .47], [.03, .46], [-.13, .43], [-.27, .37], [-.36, .28], [-.41, .12], [-.45, -.15], [-.31, -.46]],
    [[-.03, -.52], [.25, -.45], [.37, -.28], [.41, -.1], [.39, 0], [.47, .14], [.41, .2], [.42, .27], [.4, .33], [.4, .41], [.32, .47], [.15, .47], [-.1, .4], [-.2, .25], [-.32, .06], [-.44, -.12], [-.44, -.32], [-.28, -.47]],
  ];
  const ADULT = {
    faceKeys: FACE_M, mouthW: 1.75, mouthLine: '#6e4a44', noStrands: true, flatHair: true,
    realEye: eyeA, noseFn: noseA, headS: .72, eyeW: .16, eyeH: .078, eyeY: .04, eyeR: .35, browW: .05, browDrop: -.05,
    chinY: .57, jawW: 1.0, faceW: .9, mouthY: .355, earShow: 1, neckLen: .15, neckW: .3, collarH: 1.98,
    // v3 (03.12, разбор Gemini): корпус длиннее, ноги и руки короче, кисти меньше, плечи квадратнее, грудь шире в профиль
    shV: 1.6, shX: .56, neckV: 1.88, ua: 1.04, fa: .92, hl: .42, vNeck: 1.16, thigh: 1.3, shin: 1.26, hipX: .24, ankleH: .1,
    torso: [[2.0, .14], [1.97, .28], [1.92, .45], [1.85, .58], [1.76, .66], [1.64, .69], [1.47, .67], [1.24, .62], [1.0, .57], [.7, .55], [.3, .58], [-.08, .59]],
    armW: [.34, .3, .25, .28, .26, .26], legW: [.54, .48, .38, .36, .33, .32], whiteCol: '#e6ddd3',
    sideW: .72, neckPin: true, jointPatch: true, tieKnot: true, pocketCol: '#161b28', rimR: .03,
  };
  DESIGNS.maxa = { ...R, ...ADULT, name: 'maxa', line: '#3e2c2a', lineSoft: '#7a625c', lidCol: '#2a1d1a',
    skin: { b: '#e9c3a7', s: '#cc9d83', h: '#f9d6b6' }, mouthIn: '#6a3036', blush: '#d98a80',
    iris: { top: '#3a2a20', mid: '#4b3426', bot: '#6a4a36', pupil: '#1c120e' }, browCol: '#33241d',
    hair: { b: '#4a3326', s: '#34231a', h: '#7c5238', spec: '#4a3326', line: '#2a1b13' }, hairStyle: 'maxa',
    blazer: { b: '#283044', s: '#1c2232', h: '#6a5462' }, shirt: { b: '#eef0f3', s: '#c6cad4' }, tie: { b: '#1d1e25', s: '#111218' },
    pants: { b: '#283044', s: '#1c2232', h: '#5e4c5a' }, shoe: { b: '#1c1918', s: '#0e0c0c', h: '#4a3a34' }, shoeAcc: '#1c1918',
    foldCol: '#181d2b', lapel: '#161b28', mouthFX: underLip };

  // короткая аккуратная стрижка: чуть длиннее сверху, зачёсана вверх и вбок, но не «шлем»
  const upA = (az, w, h, lean) => ({ p: [[az, -.27, .43], [az + lean * .45, -.4, .452], [az + lean, -.47 - h, .44], [az + lean * 1.25, -.5 - h, .41]], w, flex: .1 });
  HAIR.maxa = { Rh: .47, hairline: [-.27, -.3, -.05, .1, .2], specY: -.4, capBack: 'b',
    front: [upA(-34, .2, 0, 18), upA(-10, .22, 0, 20), upA(14, .22, 0, 18), upA(38, .2, -.01, 14), upA(60, .17, -.02, 8), upA(-56, .17, -.02, 10),
            { p: [[70, -.22, .45], [76, -.12, .47], [79, -.06, .46]], w: .1, flex: .1 }, { p: [[-70, -.22, .45], [-76, -.12, .47], [-79, -.06, .46]], w: .1, flex: .1 }],
    back: [100, 130, 160, 190, 220, 250].map(a => ({ p: [[a, -.28, .44], [a + 4, -.05, .48], [a + 6, .1, .46], [a + 8, .16, .42]], w: .15 })) };

  // клоун: то же лицо и тело, белый грим, лысая шапочка с рыжими кудрями, красная бабочка; рот — плоская краска
  function clownMouth(D, mx, my, fw) {
    G.save(); G.translate(mx, my); G.scale(fw, 1);
    const up = [[-.17, .015], [-.1, -.028], [-.035, -.042], [0, -.03], [.035, -.042], [.1, -.028], [.17, .02]];
    const lo = [[.17, .02], [.1, .05], [.02, .066], [-.04, .064], [-.11, .048]];
    G.fillStyle = tone('#b81c22'); G.fill(polyPath(crPts([...up, ...lo], true, 6)));
    G.restore();
  }
  DESIGNS.maxac = { ...DESIGNS.maxa, name: 'maxac', hairStyle: 'clowncap', headFX: DESIGNS.maxc.headFX, mouthFX: clownMouth,
    faceSkin: { b: '#f1eee9', s: '#d3cec9', h: '#ffffff' }, hair: DESIGNS.maxc.hair,
    tie: { b: '#c8262c', s: '#8e161c' }, bow: true, lidCol: '#1e1820', vNeck: 1.22 };

  // Юля, 19: скелет Хины, но не школьница — голова меньше, плечи и талия взрослые; тёмные длинные волосы; пальто
  DESIGNS.yula = { ...HN, realEye: eyeA, noseFn: noseA, name: 'yula', noBow: true, headS: .8,
    eyeW: .17, eyeH: .085, eyeY: .03, eyeR: .35, browW: .032, browDrop: -.04, mouthW: 1.45, mouthLine: '#8a5650', faceKeys: FACE_M, browCol: '#2a1c18', whiteCol: '#ebe3da',
    chinY: .53, jawW: .88, faceW: .86, mouthY: .355, earShow: .6, neckLen: .12, neckW: .21,
    shV: 1.4, shX: .43, torso: [[1.66, .08], [1.6, .28], [1.53, .45], [1.43, .5], [1.3, .48], [1.1, .44], [.9, .41], [.62, .4], [.34, .45], [.2, .47]],
    armW: [.27, .24, .2, .22, .21, .21], legW: [.42, .36, .25, .28, .23, .16], ua: 1.06, fa: .94, hl: .44, vNeck: .95, noTie: true,
    line: '#3e2c2a', lineSoft: '#7a625c', lidCol: '#241816', skin: { b: '#efcdb6', s: '#d2a68e', h: '#fbe2d0' }, blush: '#e08c8c',
    iris: { top: '#3a2a20', mid: '#3e2c22', bot: '#5a4030', pupil: '#160e0b' },
    hair: { b: '#241b1a', s: '#161011', h: '#382a27', spec: '#241b1a', line: '#0e0a0a' }, hairStyle: 'yulr',
    clothes: 'ren', collarH: 1.74, blazer: { b: '#4e4656', s: '#382f3e', h: '#66596e' }, shirt: { b: '#9da0aa', s: '#7a7d88' }, tie: { b: '#9da0aa', s: '#7a7d88' },
    pants: { b: '#2e3648', s: '#20263a', h: '#3e4860' }, shoe: { b: '#2a2422', s: '#151212', h: '#4a403c' }, shoeAcc: '#2a2422', foldCol: '#2e2634', lapel: '#2a2230',
    mouthFX: underLip };

  // поставить персонажа так, чтобы макушка была на topY (прикидка на скрытом холсте)
  function dry(D, x, u, o) {
    const keep = G, cv = document.createElement('canvas'); cv.width = 8; cv.height = 8; G = cv.getContext('2d');
    const inf = drawChar(D, x, 0, u, o); G = keep; return inf;
  }
  const place = (D, x, u, o, topY) => topY - dry(D, x, u, o).top;
  // сигарета в щипке пальцев: длина ≈ .29 головы тела, фильтр — у пальцев
  const cig = { hand: 'R', rot: -8, at: [-.04, 0], s: 1, draw: () => {
    G.fillStyle = '#c99a5e'; G.fillRect(-.02, -.015, .08, .03);
    G.fillStyle = '#efece6'; G.fillRect(.06, -.015, .2, .03);
    G.fillStyle = '#8a8580'; G.fillRect(.255, -.015, .02, .03);
    G.fillStyle = '#ff7a2e'; G.fillRect(.272, -.013, .012, .026);
  } };

  // ---------- фоны: вечер, ровные плоскости, без обводок
  function room(k = 0) {
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3a4258'); g.addColorStop(1, '#262c3e'); G.fillStyle = g; G.fillRect(0, 0, W, H);
    // большое окно слева: закат над городом
    const x0 = -60 + k, x1 = 560 + k, y0 = 180, y1 = 1500;
    const s = G.createLinearGradient(0, y0, 0, y1); s.addColorStop(0, '#f2b27a'); s.addColorStop(.5, '#d37a62'); s.addColorStop(1, '#6a5476');
    G.fillStyle = s; G.fillRect(x0, y0, x1 - x0, y1 - y0);
    G.fillStyle = '#4a3f5e'; for (let i = 0; i < 7; i++) { const bx = x0 + 20 + i * 92, h = 260 + (i * 151 % 420); G.fillRect(bx, y1 - h, 70, h); }
    G.fillStyle = 'rgba(255,214,150,.55)'; for (let i = 0; i < 46; i++) G.fillRect(x0 + 30 + (i * 83) % 560, y1 - 120 - (i * 47) % 260, 7, 10);
    G.fillStyle = '#252b3c'; G.fillRect(x0, y0 - 22, x1 - x0 + 24, 26); G.fillRect(x0, y1 - 4, x1 - x0 + 24, 30); G.fillRect(x1 - 4, y0 - 22, 28, y1 - y0 + 52); G.fillRect((x0 + x1) / 2 - 10, y0, 20, y1 - y0);
    // свет окна на стене справа — тёплая плоскость
    G.fillStyle = 'rgba(255,170,120,.09)'; G.beginPath(); G.moveTo(x1 + 24, y0); G.lineTo(W, y0 + 160); G.lineTo(W, y1 + 260); G.lineTo(x1 + 24, y1 + 26); G.fill();
    G.fillStyle = '#1f2433'; G.fillRect(0, 1640, W, H - 1640);
  }

  function shotMax(t, lt) {
    setTOD('room'); setLight(-.85, -.45); camBegin(W / 2, H / 2, 1);
    room();
    const D = DESIGNS.maxa, u = 520;
    const o = { t: onTwos(lt), turn: -.36, face: { eye: { open: .92, look: [-.25, 0] }, brow: { ang: -.015 }, mouth: 'line' }, mouth: 'line',
      armR: [8, 92, 'hold', 6, .95], armL: [-2, 8, 'relax'], prop: cig, blink: 1 };
    drawChar(D, 600, place(D, 600, u, o, 250), u, o);
    camEnd();
  }
  function shotClown(t, lt) {
    setTOD('room'); setLight(-.75, -.6); camBegin(W / 2, H / 2, 1);
    HALL();
    G.fillStyle = 'rgba(20,12,6,.32)'; G.beginPath(); G.ellipse(540, 1990, 300, 36, 0, 0, TAU); G.fill();
    const D = DESIGNS.maxac, u = 330;
    const o = { t: onTwos(lt), turn: .24, face: { eye: { open: .86, look: [.12, .05] }, brow: { ang: .045 }, mouth: 'line' }, mouth: 'line',
      armR: [10, 6, 'grip', 0, 1], armL: [-3, 10, 'relax'], weight: 'L', blink: 1 };
    const inf = dry(D, 540, u, o), y = 170 - inf.top, s = 300;
    SACK(inf.handR[0] + 26, inf.handR[1] + y + .78 * s, s, -.06);
    drawChar(D, 540, y, u, o);
    camEnd();
  }
  function shotPair(t, lt) {
    setTOD('room'); camBegin(W / 2, H / 2, 1);
    room(380);
    // тёплая лампа сверху между ними
    G.fillStyle = 'rgba(255,220,170,.10)'; G.beginPath(); G.moveTo(470, 0); G.lineTo(610, 0); G.lineTo(900, 1700); G.lineTo(180, 1700); G.fill();
    const Y = DESIGNS.yula, M = DESIGNS.maxa;
    const oy = { t: onTwos(lt), turn: .4, face: { eye: { open: .95, look: [.3, -.05] }, brow: { ang: .03 }, mouth: 'smile' }, mouth: 'smile', armL: [-4, 12, 'relax'], armR: [2, 10, 'relax'], blink: 1 };
    setLight(.8, -.5); drawChar(Y, 330, place(Y, 330, 410, oy, 420), 410, oy);
    const om = { t: onTwos(lt), turn: -.4, face: { eye: { open: .93, look: [-.3, -.05] }, brow: { ang: -.01 }, mouth: 'line' }, mouth: 'line', armL: [-4, 10, 'relax'], armR: [2, 10, 'relax'], blink: 1 };
    setLight(-.8, -.5); drawChar(M, 760, place(M, 760, 440, om, 300), 440, om);
    camEnd();
  }
  if (!window.NO_DUH4) shots([[0, shotMax], [1, shotClown], [2, shotPair]]);
})();
