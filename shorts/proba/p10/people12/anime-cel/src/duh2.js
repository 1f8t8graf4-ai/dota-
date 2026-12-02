// duh2.js — «аниме-скелет, нормальное лицо»: тот же скелет и позы, но взрослые пропорции (голова меньше),
// маленькие миндалевидные глаза, нос с тенью, нормальные губы и обычная стрижка. Портрет 1080×1920.
(() => {
  // ---------- глаза: миндаль, маленькая радужка, верхнее веко толще
  function realEye(D, cx, cy, j, persp, ex, look, t, lw) {
    const ew = D.eyeW * lerp(.45, 1, persp), eh = D.eyeH, line = tone(D.line);
    const P = ([x, y]) => [cx + j * x * ew, cy + y * eh];
    const open = clamp((ex.open ?? 1) * (ex.type === 'half' ? .55 : 1), 0, 1.2), sq = ex.squint || 0, tl = ex.tilt || 0;
    if (open < .2 || ['happy', 'tight', 'closed', 'line'].includes(ex.type)) {
      ink([[-.52, .12], [-.2, .3], [.2, .32], [.55, .1]].map(P), lw * 1.05, line, TAPER.both); return;
    }
    const top = y => lerp(.2, y, open);
    const U = [[-.55, .14], [-.32, top(-.42) + tl * .3], [-.02, top(-.58) + tl * .1], [.3, top(-.5)], [.55, .02 - tl * .1]];
    const L = [[.55, .02], [.3, .42 - sq * .3], [-.05, .5 - sq * .35], [-.35, .4 - sq * .25]];
    const shape = polyPath(crPts([...U, ...L], true, 6).map(P));
    G.fillStyle = tone('#efe8e1'); G.fill(shape);
    G.save(); G.clip(shape);
    const ix = cx + (look[0] * .22 + j * .02) * ew, iy = cy + (.08 + look[1] * .12) * eh, r = .26 * ew * (ex.iris ?? 1);
    G.fillStyle = tone(D.iris.mid); G.beginPath(); G.arc(ix, iy, r, 0, TAU); G.fill();
    G.fillStyle = tone(D.iris.pupil); G.beginPath(); G.arc(ix, iy, r * .45, 0, TAU); G.fill();
    G.fillStyle = 'rgba(40,24,20,.28)'; G.fill(polyPath(crPts([...U, ...U.slice().reverse().map(([x, y]) => [x, y + .38])], true, 5).map(P)));   // тень века
    G.fillStyle = 'rgba(255,255,255,.85)'; G.beginPath(); G.arc(ix + (_L[0] > 0 ? 1 : -1) * r * .35, iy - r * .35, r * .2, 0, TAU); G.fill();
    G.restore();
    ink(crPts(U, false, 6).map(P), lw * 1.15, line, TAPER.both, { raw: true });                                    // верхнее веко
    ink(crPts(L.slice(0, 3), false, 6).map(P), lw * .45, tone(D.lineSoft), TAPER.both, { raw: true });           // нижнее
    ink([[-.38, -.72], [-.02, -.92], [.32, -.84], [.56, -.5]].map(([x, y]) => P([x, y])), lw * .45, tone(D.lineSoft), TAPER.both);   // складка века
  }
  // ---------- нос: спинка тенью, кончик, ноздря
  function realNose(D, nx, ny, sn, turn, lw, sk) {
    const sg = Math.sign(sn) || (_L[0] > 0 ? -1 : 1), k = Math.abs(sn);
    G.fillStyle = tone(sk.s); G.globalAlpha = .9;
    G.beginPath(); G.moveTo(nx - sg * .01, ny - .2); G.quadraticCurveTo(nx + sg * (.03 + .05 * k), ny - .05, nx + sg * (.04 + .04 * k), ny + .01); G.lineTo(nx, ny + .03); G.closePath(); G.fill();
    G.globalAlpha = 1;
    ink([[nx + sg * (.03 + .05 * k), ny - .02], [nx + sg * (.045 + .04 * k), ny + .02], [nx + sg * .01, ny + .035]], lw * .7, tone(D.lineSoft), TAPER.both);
    ink([[nx - sg * .04, ny + .03], [nx - sg * .015, ny + .04]], lw * .55, tone(D.lineSoft), TAPER.both);
  }
  // ---------- губы: тень нижней губы и уголки
  function realLips(D, mx, my, fw, lw) {
    G.save(); G.translate(mx, my); G.scale(fw, 1);
    G.fillStyle = tone(D.lipCol || '#c98a7a'); G.globalAlpha = .55; G.beginPath(); G.ellipse(0, .035, .06, .02, 0, 0, TAU); G.fill(); G.globalAlpha = 1;
    G.restore();
  }

  const R = DESIGNS.ren, REAL = {
    headS: .84, realEye, noseFn: realNose, eyeW: .2, eyeH: .085, eyeY: -.02, eyeR: .38, browCol: '#3a2a22', browW: .04, browDrop: -.03,
    chinY: .55, jawW: 1.1, faceW: .95, mouthY: .36, earShow: 1, neckLen: .13, neckW: .3, collarH: 1.7,
    iris: { top: '#3a2a20', mid: '#5b4030', bot: '#8a6a50', pupil: '#140e0c' },
  };
  // Макс без грима: каштановая стрижка, тёмный костюм, белая рубашка, тонкий чёрный галстук
  // короткая стрижка: бока коротко, сверху объём, чёлка зачёсана вверх и вбок (как у Макса на фото)
  const up = (az, w, h, lean) => ({ p: [[az, -.3, .48], [az + lean * .4, -.46, .565], [az + lean, -.58 - h, .56], [az + lean * 1.3, -.62 - h, .5]], w, flex: .6 });
  HAIR.maxr = { Rh: .56, hairline: [-.3, -.26, -.06, .1, .26], specY: -.36, capBack: 'b',
    front: [up(-30, .2, .04, 22), up(-8, .22, .08, 26), up(14, .22, .07, 24), up(36, .2, .03, 18), up(58, .18, 0, 10), up(-52, .18, 0, 14),
            { p: [[70, -.26, .5], [80, -.08, .55], [84, .06, .52]], w: .12, flex: .3 }, { p: [[-70, -.26, .5], [-80, -.08, .55], [-84, .06, .52]], w: .12, flex: .3 },
            { p: [[-14, -.33, .46], [-4, -.38, .56], [14, -.34, .56], [28, -.24, .54]], w: .13, flex: .8 }],
    back: [100, 130, 160, 190, 220, 250].map(a => ({ p: [[a, -.3, .47], [a + 4, -.05, .53], [a + 6, .14, .5], [a + 8, .22, .44]], w: .17 })) };
  DESIGNS.maxr = { ...R, ...REAL, name: 'maxr', line: '#2a2026', lineSoft: '#6e5a58',
    skin: { b: '#eac2a6', s: '#cf9c80', h: '#f6d8c2' }, mouthIn: '#7a3036', lipCol: '#b8786a',
    hair: { b: '#4a3326', s: '#2f2019', h: '#6a4a36', spec: '#4a3326', line: '#21160f' },
    blazer: { b: '#262d42', s: '#191e2e', h: '#3a4460' }, shirt: { b: '#f1f2f4', s: '#c9ccd6' }, tie: { b: '#1a1a20', s: '#0c0c10' },
    pants: { b: '#262d42', s: '#191e2e', h: '#3a4460' }, shoe: { b: '#1a1716', s: '#0c0a0a', h: '#3a3432' }, shoeAcc: '#1a1716', hairStyle: 'maxr',
    mouthFX: (D, mx, my, fw, lw) => realLips(D, mx, my, fw, lw) };
  // Макс-клоун: то же лицо, белый грим, лысая шапочка, рыжие кудри, красная бабочка
  DESIGNS.maxrc = { ...DESIGNS.maxc, ...REAL, name: 'maxrc', hairStyle: 'clowncap',
    faceSkin: { b: '#f2efea', s: '#d4cfca', h: '#ffffff' }, skin: { b: '#eac2a6', s: '#cf9c80', h: '#f6d8c2' }, line: '#2a2026', lineSoft: '#6e5a58' };

  // Юля: скелет Хины, нормальное лицо, длинные тёмные волосы с прямым пробором (по фото), серый кардиган
  const HN = DESIGNS.hina;
  HAIR.yulr = { Rh: .54, hairline: [-.3, -.24, -.04, .12, .3], specY: -.34, capBack: 'b',
    front: [ { p: [[-4, -.5, .4], [-30, -.4, .55], [-62, -.12, .56], [-74, .2, .54], [-78, .5, .5]], w: .2, flex: .8 },
             { p: [[4, -.5, .4], [30, -.4, .55], [62, -.12, .56], [74, .2, .54], [78, .52, .5]], w: .2, flex: .8 },
             { p: [[-40, -.44, .46], [-66, -.2, .57], [-80, .15, .56], [-86, .6, .5]], w: .16, flex: 1 },
             { p: [[40, -.44, .46], [66, -.2, .57], [80, .15, .56], [86, .62, .5]], w: .16, flex: 1 } ],
    back: [...[100, 125, 150, 175].map((a, i) => ({ p: [[a, -.25, .5], [a + 4, .3, .6], [a + 2, .95, .6 - i * .02], [a - 2, 1.25 - i * .04, .5]], w: .34 })),
           ...[-100, -125, -150, -175].map((a, i) => ({ p: [[a, -.25, .5], [a - 4, .3, .6], [a - 2, .95, .6 - i * .02], [a + 2, 1.22 - i * .04, .5]], w: .34 }))] };
  DESIGNS.yulr = { ...HN, ...REAL, name: 'yulr', noBow: true, headS: .86, eyeW: .21, eyeH: .095, browW: .03, browCol: '#2a1c18', chinY: .5, jawW: .95, faceW: .9, mouthY: .34, neckLen: .12, neckW: .2,
    line: '#2a2026', lineSoft: '#6e5a58', skin: { b: '#f0cdb6', s: '#d6a48a', h: '#fbe2d0' }, lipCol: '#c07070',
    hair: { b: '#2a1e1c', s: '#171012', h: '#40302c', spec: '#2a1e1c', line: '#0e0a0a' }, hairStyle: 'yulr',
    cardigan: { b: '#8f949c', s: '#6c7078', h: '#b4b8c0' }, collar: { b: '#f2f2f4', s: '#cfd0d8' }, ribbon: { b: '#8f949c', s: '#6c7078' },
    skirt: { b: '#2c3448', s: '#1e2434', h: '#3c4660' }, sock: { b: '#2a2a32', s: '#1a1a22' }, shoe: { b: '#2a2422', s: '#151212', h: '#4a403c' },
    mouthFX: (D, mx, my, fw, lw) => realLips(D, mx, my, fw, lw) };
  function office() {   // кабинет вечером: окно с городом, стол
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2b3350'); g.addColorStop(1, '#1a1f30'); G.fillStyle = g; G.fillRect(0, 0, W, H);
    const w = G.createLinearGradient(0, 200, 0, 1300); w.addColorStop(0, '#f3a56a'); w.addColorStop(.55, '#c46a5a'); w.addColorStop(1, '#5a4a70');
    G.fillStyle = w; G.fillRect(80, 180, 920, 1150);
    G.fillStyle = 'rgba(40,36,60,.85)'; for (let i = 0; i < 9; i++) { const x = 90 + i * 105, h = 300 + (i * 137 % 380); G.fillRect(x, 1330 - h, 80, h); }
    G.fillStyle = 'rgba(255,214,150,.55)'; for (let i = 0; i < 60; i++) { const x = 100 + (i * 97 % 880), y = 1000 + (i * 53 % 300); G.fillRect(x, y, 8, 12); }
    G.fillStyle = '#1b2133'; for (const x of [80, 380, 690, 990]) G.fillRect(x - 12, 180, 24, 1150); G.fillRect(68, 170, 944, 24); G.fillRect(68, 1320, 944, 24);
    G.fillStyle = '#121624'; G.fillRect(0, 1500, W, H - 1500);
  }

  function shotClown(t, lt) {
    setTOD('day'); setLight(-.6, .8); camBegin(W / 2, H / 2, 1);
    HALL();
    G.fillStyle = 'rgba(20,12,6,.35)'; G.beginPath(); G.ellipse(560, 1808, 230, 30, 0, 0, TAU); G.fill();
    const face = { eye: { open: .85, tilt: .08, look: [.1, .05] }, brow: { ang: .05, raise: -.01 }, mouth: 'line' };
    const info = drawChar(DESIGNS.maxrc, 560, 1810, 262, { t: onTwos(lt), turn: .22, face, armL: [10, -92, 'grip', 0, .85], armR: [-4, 12, 'relax'], weight: 'R' });
    if (info.handL) SACK(info.handL[0] - 30, info.handL[1] - 20, 240, .25);
    camEnd();
  }
  function shotMax(t, lt) {
    setTOD('evening'); setLight(-.8, .5); camBegin(W / 2, H / 2, 1);
    office();
    const face = { eye: { open: .95, look: [.25, 0] }, brow: { ang: -.02, raise: .01 }, mouth: 'a' };
    drawChar(DESIGNS.maxr, 520, 2300, 300, { t: onTwos(lt), turn: .3, face, mouth: 'a', armR: [-2, 10, 'relax'], armL: [30, -100, 'open', -20, .9], weight: 'L' });
    camEnd();
  }
  function shotPair(t, lt) {
    setTOD('evening'); setLight(-.8, .5); camBegin(W / 2, H / 2, 1);
    office();
    drawChar(DESIGNS.yulr, 700, 1850, 232, { t: onTwos(lt), turn: -.35, face: { eye: { open: .95, look: [-.3, -.05] }, brow: { ang: .03 }, mouth: 'smile' }, mouth: 'smile', armL: [-4, 14, 'relax'], armR: [4, -10, 'relax'] });
    drawChar(DESIGNS.maxr, 330, 1880, 236, { t: onTwos(lt), turn: .35, face: { eye: { open: .95, look: [.3, -.05] }, brow: { ang: -.02 }, mouth: 'a' }, mouth: 'a', armL: [30, -100, 'open', -20, .9], armR: [-2, 10, 'relax'], weight: 'L' });
    camEnd();
  }
  // силуэт в контровом свете: тот же персонаж, но лицо не видно — только форма и обводка светом
  function shotSil(t, lt) {
    const g = G.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1a2a2c'); g.addColorStop(.45, '#7fb8b0'); g.addColorStop(.6, '#e8f4ec'); g.addColorStop(1, '#2a3434');
    G.setTransform(1, 0, 0, 1, 0, 0); G.fillStyle = g; G.fillRect(0, 0, W, H);
    // коридор: светлый проём в конце, линии пола и потолка в перспективу
    G.fillStyle = '#ffffff'; G.globalAlpha = .9; G.fillRect(420, 760, 240, 420); G.globalAlpha = 1;
    G.strokeStyle = 'rgba(20,40,40,.35)'; G.lineWidth = 3; for (let i = -8; i <= 8; i++) { G.beginPath(); G.moveTo(540 + i * 22, 1180); G.lineTo(540 + i * 160, H); G.stroke(); G.beginPath(); G.moveTo(540 + i * 22, 760); G.lineTo(540 + i * 160, 0); G.stroke(); }
    for (const [x0, x1] of [[60, 260], [820, 1020]]) { G.fillStyle = 'rgba(255,255,255,.55)'; G.fillRect(x0, 300, x1 - x0, 14); }
    // персонаж — в отдельный холст
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g2 = cv.getContext('2d'), keep = G; G = g2;
    setTOD('day'); setLight(.2, -1); camBegin(W / 2, H / 2, 1);
    const info = drawChar(DESIGNS.maxrc, 500, 1840, 250, { t: onTwos(lt), turn: .6, face: { eye: { open: .8 }, mouth: 'line' }, armL: [10, -92, 'grip', 0, .85], armR: [-6, 10, 'relax'] });
    if (info.handL) SACK(info.handL[0] - 10, info.handL[1] - 20, 230, .25);
    camEnd(); G = keep;
    const mk = (col, dx, dy) => { const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.drawImage(cv, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, W, H); if (dx || dy) { x.globalCompositeOperation = 'destination-out'; x.drawImage(cv, dx, dy); } return c; };
    G.setTransform(1, 0, 0, 1, 0, 0);
    G.drawImage(mk('#0c1014'), 0, 0);
    G.drawImage(mk('#fff4dc', 7, 9), 0, 0); G.globalAlpha = .6; G.drawImage(mk('#ff4a3a', 4, 6), 0, 0); G.globalAlpha = 1;
    // тень на полу к зрителю
    G.fillStyle = 'rgba(0,0,0,.35)'; G.beginPath(); G.moveTo(430, 1840); G.lineTo(620, 1840); G.lineTo(760, H); G.lineTo(330, H); G.closePath(); G.fill();
  }
  if (!window.NO_DUH2) shots([[0, shotClown], [1, shotMax], [2, shotPair], [3, shotSil]]);
})();
