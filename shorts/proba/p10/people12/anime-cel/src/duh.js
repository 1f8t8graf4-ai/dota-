// duh.js — Духless: Макс в гриме клоуна (по фото со съёмок) в наборе anime-cel. Портрет 1080×1920.
(() => {
  // ---------- дизайн: Макс-клоун на скелете Рена
  const R = DESIGNS.ren;
  DESIGNS.maxc = {
    ...R, name: 'maxc', line: '#1d1a24', lineSoft: '#55505e',
    skin: { b: '#f2d2bd', s: '#d8a993', h: '#fbe6d8' },                 // руки и шея — живая кожа
    faceSkin: { b: '#f4f1ec', s: '#d9d4cf', h: '#ffffff' },              // лицо — белый грим
    hair: { b: '#f3efe9', s: '#d6d0ca', h: '#ffffff', spec: '#ffffff', line: '#1d1a24' },   // лысая шапочка
    iris: { top: '#2a2420', mid: '#5a4636', bot: '#9a8068', pupil: '#120e0c' },
    eyeW: .19, eyeH: .13, irisS: .78, browCol: '#2a2420', browW: .03,
    chinY: .53, jawW: 1.0, faceW: .96, earShow: .8,
    shX: .54, chest: 1.36, ua: 1.14, fa: 1.0, hl: .6,
    blazer: { b: '#1f2740', s: '#141a2c', h: '#323d5e' }, shirt: { b: '#f4f4f6', s: '#cfd2dc' },
    tie: { b: '#d8262c', s: '#9c141c' }, bow: true,
    pants: { b: '#1f2740', s: '#141a2c', h: '#323d5e' }, shoe: { b: '#1a1716', s: '#0c0a0a', h: '#3a3432' }, shoeAcc: '#1a1716',
    hairStyle: 'clowncap',
  };
  HAIR.clowncap = { Rh: .53, hairline: [-.37, -.33, -.22, -.06, .22], specY: -.34, capBack: 'b', front: [], back: [] };

  // красные кудри по бокам лысой шапочки + чёрные полосы грима через глаза
  const curlBlob = (cx, cy, s, seed) => {
    const q = rnd('curl' + seed), P = new Path2D();
    for (let i = 0; i < 15; i++) {
      const a = q() * TAU, r = s * (.28 + q() * .55), x = cx + Math.cos(a) * r * .9, y = cy + Math.sin(a) * r * 1.15, rr = s * (.2 + q() * .12);
      P.moveTo(x + rr, y); P.arc(x, y, rr, 0, TAU);
    }
    return P;
  };
  DESIGNS.maxc.headFX = (D, hg, psi, turn, lw, t, line, eyes) => {
    // полосы грима: вверх от брови и вниз от глаза
    G.save(); G.clip(hg.facePath);
    for (const e of eyes) {
      const x = e.cx, k = lerp(.55, 1, e.persp);
      ink([[x - .004, e.cy - .27], [x, e.cy - .19], [x + .003, e.cy - .12]], .022 * k, '#141118', TAPER.both, { raw: true });
      ink([[x + .002, e.cy + .1], [x - .004, e.cy + .17], [x - .01, e.cy + .26]], .024 * k, '#141118', TAPER.both, { raw: true });
    }
    G.restore();
    // кудри: дальняя — за головой (только край), ближняя — поверх
    const sn = Math.sin(psi), sides = [-1, 1].map(j => { const az = j * 100 * DEG + psi; return { j, x: .5 * Math.sin(az) * 1.08, z: Math.cos(az) }; }).sort((a, b) => a.z - b.z);
    for (const sd of sides) {
      const blobs = [curlBlob(sd.x + sd.j * .06, -.12, .32, sd.j + 'a'), curlBlob(sd.x + sd.j * .1, .12, .27, sd.j + 'b'), curlBlob(sd.x, -.36, .24, sd.j + 'c'), curlBlob(sd.x + sd.j * .16, -.02, .22, sd.j + 'd')];
      const all = new Path2D(); blobs.forEach(b => all.addPath(b));
      G.save();
      { const m = new Path2D(); m.rect(-3, -3, 6, 6); m.addPath(hg.facePath); if (sd.z < -.05) m.addPath(hg.cap); G.clip(m, 'evenodd'); }
      // контур только снаружи: сначала толстая тёмная обводка всех завитков, потом заливка поверх
      G.strokeStyle = tone('#3a0a10'); G.lineWidth = lw * 2.2; G.lineJoin = 'round'; G.stroke(all);
      G.fillStyle = tone('#b3161d'); G.fill(all);
      G.save(); G.clip(all); G.fillStyle = tone('#df3330'); G.fill(shifted(all, _L[0] * -.035, _L[1] * -.035 - .02));
      // завитки внутри — короткие дуги, не кружки
      const q = rnd('arc' + sd.j);
      for (let i = 0; i < 26; i++) { const a = q() * TAU, r = q() * .26, x = sd.x + Math.cos(a) * r * .9, y = -.12 + Math.sin(a) * r * 1.5, rr = .035 + q() * .03, a0 = q() * TAU;
        G.strokeStyle = i % 3 ? 'rgba(110,8,16,.75)' : 'rgba(255,150,130,.7)'; G.lineWidth = .011; G.beginPath(); G.arc(x, y, rr, a0, a0 + 3.6); G.stroke(); }
      G.restore();
      G.restore();
    }
  };
  DESIGNS.maxc.mouthFX = (D, mx, my, fw, lw) => {
    // широко нарисованные красные губы, уголки чуть вниз — зловеще
    G.save(); G.translate(mx, my); G.scale(fw, 1);
    const up = [[-.19, .02], [-.12, -.032], [-.04, -.05], [0, -.036], [.04, -.05], [.12, -.032], [.2, .03]];
    const lo = [[.2, .03], [.12, .06], [.03, .08], [-.04, .078], [-.12, .058]];
    const p = polyPath(crPts([...up, ...lo], true, 6));
    G.fillStyle = '#b8121a'; G.fill(p); G.save(); G.clip(p); G.fillStyle = '#d82a2d'; G.fillRect(-.25, -.06, .5, .035); G.restore();
    // мазки за край губ — грим «поплыл»
    ink([[.18, .03], [.22, .045]], .026, 'rgba(184,18,26,.85)', TAPER.tail, { raw: true });
    G.strokeStyle = '#6a0b10'; G.lineWidth = lw * .4; G.stroke(p);
    G.restore();
  };

  // ---------- мешок «РУБ»
  function sack(x, y, s, rot) {
    G.save(); G.translate(x, y); G.rotate(rot); G.scale(s, s);
    const body = polyPath(crPts([[-.1, -.62], [.12, -.64], [.2, -.5], [.48, -.3], [.6, .1], [.52, .5], [.2, .7], [-.25, .7], [-.58, .45], [-.62, .05], [-.45, -.32], [-.2, -.5]], true, 6));
    G.fillStyle = '#e9e2d0'; G.fill(body);
    G.save(); G.clip(body); G.fillStyle = '#cbc1a8'; G.fill(shifted(body, .12, .1)); G.fillStyle = '#e9e2d0'; G.fill(shifted(body, -.05, -.06));
    G.strokeStyle = 'rgba(120,108,84,.35)'; G.lineWidth = .012; for (const k of [-.3, -.05, .2]) { G.beginPath(); G.moveTo(k - .15, -.4); G.quadraticCurveTo(k, .1, k + .1, .6); G.stroke(); }
    G.restore();
    G.strokeStyle = '#3a3226'; G.lineWidth = .028; G.lineJoin = 'round'; G.stroke(body);
    // горловина и шнур
    const neck = polyPath(crPts([[-.14, -.6], [.14, -.6], [.17, -.74], [.05, -.84], [-.08, -.84], [-.18, -.74]], true, 5));
    G.fillStyle = '#ddd5bf'; G.fill(neck); G.stroke(neck);
    G.strokeStyle = '#6b5a3c'; G.lineWidth = .035; G.beginPath(); G.moveTo(-.16, -.61); G.quadraticCurveTo(0, -.56, .16, -.61); G.stroke();
    // надпись
    G.fillStyle = '#4b6a8c'; G.font = '900 .26px "Arial Black", Arial, sans-serif'; G.textAlign = 'center'; G.textBaseline = 'middle';
    G.save(); G.rotate(-.12); G.fillText('РУБ', -.02, .12); G.restore();
    G.restore();
  }

  // ---------- фон: занавес в зале и деревянная дверь (как на съёмочном фото)
  function hall() {
    const top = G.createLinearGradient(0, 0, 0, H); top.addColorStop(0, '#cdbd96'); top.addColorStop(1, '#b8a57c');
    G.fillStyle = top; G.fillRect(0, 0, W, H);
    // складки занавеса
    for (let x = -40; x < W + 60; x += 92) {
      const g = G.createLinearGradient(x, 0, x + 92, 0);
      g.addColorStop(0, 'rgba(90,70,40,.30)'); g.addColorStop(.35, 'rgba(255,248,225,.18)'); g.addColorStop(.6, 'rgba(255,248,225,.05)'); g.addColorStop(1, 'rgba(90,70,40,.30)');
      G.fillStyle = g; G.fillRect(x, 0, 92, 1520);
    }
    // узор дамаск — мягкие завитки
    G.strokeStyle = 'rgba(120,96,56,.10)'; G.lineWidth = 2;
    for (let y = 60; y < 1500; y += 150) for (let x = 20 + ((y / 150) % 2) * 60; x < W; x += 120) { G.beginPath(); G.ellipse(x, y, 16, 26, .4, 0, TAU); G.stroke(); G.beginPath(); G.arc(x + 14, y - 30, 10, Math.PI * .2, Math.PI * 1.4); G.stroke(); }
    // дверь между занавесами
    G.fillStyle = '#9a6a3a'; G.fillRect(640, 260, 300, 1260); G.fillStyle = '#7b5129'; G.fillRect(660, 290, 260, 560); G.fillRect(660, 890, 260, 590);
    G.fillStyle = 'rgba(255,220,170,.18)'; G.fillRect(640, 260, 18, 1260);
    G.fillStyle = 'rgba(40,24,10,.35)'; G.fillRect(922, 260, 18, 1260);
    G.fillStyle = '#d8b46a'; G.beginPath(); G.arc(690, 900, 12, 0, TAU); G.fill();
    // пол: паркет
    const fl = G.createLinearGradient(0, 1520, 0, H); fl.addColorStop(0, '#6e4a2c'); fl.addColorStop(1, '#3e2716'); G.fillStyle = fl; G.fillRect(0, 1520, W, H - 1520);
    G.strokeStyle = 'rgba(0,0,0,.18)'; G.lineWidth = 3; for (let i = -6; i < 14; i++) { G.beginPath(); G.moveTo(540 + i * 120, H); G.lineTo(540 + i * 34, 1520); G.stroke(); }
    G.fillStyle = 'rgba(0,0,0,.25)'; G.fillRect(0, 1508, W, 14);
  }

  function shot(t, lt) {
    setTOD('day'); setLight(-.6, .8);
    camBegin(W / 2, H / 2, 1);
    hall();
    // тень на полу
    G.fillStyle = 'rgba(20,12,6,.35)'; G.beginPath(); G.ellipse(560, 1808, 250, 34, 0, 0, TAU); G.fill();
    const ta = onTwos(lt);
    const face = { eye: { open: .82, tilt: .12, iris: .9, look: [.15, .05] }, brow: { ang: .05, raise: -.01 }, mouth: 'line' };
    const info = drawChar(DESIGNS.maxc, 560, 1810, 248, { t: ta, turn: .22, face, armL: [10, -92, 'grip', 0, .85], armR: [-4, 12, 'relax'], weight: 'R', blink: autoBlink(ta, 3) });
    if (info.handL) sack(info.handL[0] - 30, info.handL[1] - 20, 230, .25);
    camEnd();
  }
  window.HALL = hall; window.SACK = sack;
  if (!window.NO_DUH1) shots([[0, shot]]);
})();
