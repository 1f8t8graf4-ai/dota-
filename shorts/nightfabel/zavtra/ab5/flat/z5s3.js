// План 2 (2,15–3,1 с): раскрытая кожаная сумка на заднем сиденье, сверху. Пачки по $10 000, стёжка, молния, ручки.
'use strict';
const S3 = {};
const BAG = { x: 540, y: 900, rot: -.36, k: 1.16, L: 455, B: 262, Lo: 360, Bo: 150 };
function bagOutline(g, grow = 0) {
  const n = 3.4, pts = [];
  for (let i = 0; i < 96; i++) {
    const a = i / 96 * Math.PI * 2, c = Math.cos(a), s = Math.sin(a);
    let u = (BAG.L + grow) * Math.sign(c) * Math.pow(Math.abs(c), 2 / n), v = (BAG.B + grow) * Math.sign(s) * Math.pow(Math.abs(s), 2 / n);
    v *= 1 - .1 * Math.pow(u / BAG.L, 6);
    pts.push([u, v]);
  }
  spath(g, pts, true, .5);
}
function openingPts(grow = 0) {
  const top = [], bot = [], N = 40;
  for (let i = 0; i <= N; i++) {
    const u = -BAG.Lo - grow + (2 * (BAG.Lo + grow)) * i / N, k = Math.pow(Math.max(0, 1 - Math.pow(u / (BAG.Lo + grow), 2)), .55);
    top.push([u, -(BAG.Bo + grow) * k]); bot.push([u, (BAG.Bo + grow) * k]);
  }
  return { top, bot };
}
function openingPath(g, grow = 0) { const { top, bot } = openingPts(grow); poly(g, [...top, ...bot.reverse()]); }
function buildSeat3() {
  const c = mk(W, H), g = c.getContext('2d');
  g.fillStyle = '#1a0f09'; g.fillRect(0, 0, W, H);
  // спинка (сверху кадра, в ракурсе) и подушка
  const qa = (x0, y0, x1, y1, cw, ch, base, dark, light, thread) => {
    g.save(); g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.clip();
    g.fillStyle = dark; g.fillRect(x0, y0, x1 - x0, y1 - y0);
    for (let j = -1; j * ch / 2 < y1 - y0 + ch; j++) for (let i = -1; i * cw < x1 - x0 + cw; i++) {
      const cx = x0 + i * cw + (j % 2 ? cw / 2 : 0), cy = y0 + j * ch / 2;
      g.save(); g.translate(cx, cy); g.scale(1, ch / cw);
      g.fillStyle = rgrad(g, -cw * .12, -cw * .14, 2, cw * .55, [[0, light], [.6, base], [1, dark]]);
      poly(g, [[0, -cw / 2 + 3], [cw / 2 - 3, 0], [0, cw / 2 - 3], [-cw / 2 + 3, 0]]); g.fill(); g.restore();
    }
    g.strokeStyle = 'rgba(30,14,6,.85)'; g.lineWidth = 3.2;
    const k = ch / cw, span = (y1 - y0) / k;
    for (let s = -span - cw; s < x1 - x0 + span + cw; s += cw) for (const sg of [1, -1]) {
      g.beginPath(); g.moveTo(x0 + s, y0 + (sg > 0 ? 0 : 0)); g.lineTo(x0 + s + sg * span, y1); g.stroke();
    }
    g.strokeStyle = thread; g.lineWidth = 1.7; g.setLineDash([7, 6]);
    for (let s = -span - cw; s < x1 - x0 + span + cw; s += cw) for (const sg of [1, -1]) for (const off of [-5, 5]) {
      g.beginPath(); g.moveTo(x0 + s + off, y0); g.lineTo(x0 + s + off + sg * span, y1); g.stroke();
    }
    g.setLineDash([]); g.restore();
  };
  qa(0, 0, W, 300, 96, 46, '#6a3a20', '#2c170b', '#8d5531', 'rgba(230,190,140,.55)');
  qa(0, 318, W, 1790, 112, 112, '#8a4e2c', '#3a1f11', '#b77349', 'rgba(242,206,160,.75)');
  // шов между спинкой и подушкой — глубокая щель
  g.fillStyle = lgrad(g, 0, 286, 0, 336, [[0, 'rgba(0,0,0,0)'], [.45, 'rgba(0,0,0,.95)'], [.6, 'rgba(0,0,0,.95)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(0, 286, W, 50);
  // разделение на три места
  for (const x of [332, 762]) {
    g.fillStyle = lgrad(g, x - 28, 0, x + 28, 0, [[0, 'rgba(0,0,0,0)'], [.42, 'rgba(0,0,0,.85)'], [.58, 'rgba(0,0,0,.85)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - 28, 318, 56, 1480);
    g.fillStyle = 'rgba(255,210,160,.08)'; g.fillRect(x + 14, 318, 10, 1480);
  }
  // передний край подушки и пол
  g.fillStyle = lgrad(g, 0, 1760, 0, 1840, [[0, 'rgba(255,200,150,.12)'], [.4, 'rgba(0,0,0,.2)'], [1, '#050302']]); g.fillRect(0, 1760, W, 160);
  // замки ремней в швах
  for (const [x, y, a] of [[332, 1640, .08], [762, 1600, -.05]]) {
    g.save(); g.translate(x, y); g.rotate(a);
    g.fillStyle = 'rgba(0,0,0,.6)'; g.filter = 'blur(8px)'; g.beginPath(); g.roundRect(-30, -50, 76, 150, 20); g.fill(); g.filter = 'none';
    g.fillStyle = lgrad(g, -34, 0, 34, 0, [[0, '#0b0b0c'], [.5, '#2b2c30'], [1, '#08080a']]); g.beginPath(); g.roundRect(-34, -64, 68, 140, 16); g.fill();
    g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); g.roundRect(-26, -58, 10, 120, 5); g.fill();
    g.fillStyle = '#b3241c'; g.beginPath(); g.roundRect(-22, -50, 44, 30, 6); g.fill();
    g.fillStyle = '#ffd9cf'; g.font = '700 11px Mont'; g.textAlign = 'center'; g.fillText('PRESS', 0, -31);
    g.fillStyle = '#000'; g.fillRect(-20, 52, 40, 8);
    g.restore();
  }
  // свет из окна сверху слева, к краям темнее
  g.fillStyle = rgrad(g, 260, 520, 60, 1300, [[0, 'rgba(255,196,130,.22)'], [.5, 'rgba(255,196,130,0)'], [1, 'rgba(0,0,0,.55)']]); g.fillRect(0, 0, W, H);
  return c;
}
function bill(g, w, h, r) {   // лицевая сторона купюры (своя рисовка, не копия)
  g.fillStyle = lgrad(g, -w / 2, -h / 2, w / 2, h / 2, [[0, '#d6dfcd'], [1, '#b5c2ad']]); g.fillRect(-w / 2, -h / 2, w, h);
  g.strokeStyle = '#7f917a'; g.lineWidth = 2; g.strokeRect(-w / 2 + 5, -h / 2 + 5, w - 10, h - 10);
  g.strokeStyle = 'rgba(120,140,115,.55)'; g.lineWidth = 1; g.strokeRect(-w / 2 + 9, -h / 2 + 9, w - 18, h - 18);
  g.strokeStyle = 'rgba(140,160,135,.45)'; for (let k = 0; k < 5; k++) { g.beginPath(); for (let x = -w / 2 + 10; x <= w / 2 - 10; x += 6) g.lineTo(x, -h / 2 + 18 + k * 13 + Math.sin(x * .09 + k) * 3); g.stroke(); }
  g.fillStyle = '#a4b49c'; ell(g, -w * .1, 0, h * .3, h * .36); g.fill();
  g.fillStyle = '#6f8469'; g.beginPath(); g.arc(-w * .1, -h * .08, h * .11, 0, 7); g.fill(); ell(g, -w * .1, h * .22, h * .2, h * .13); g.fill();
  g.strokeStyle = '#6f8a6a'; g.lineWidth = 2; g.beginPath(); g.arc(-w / 2 + 30, 0, h * .17, 0, 7); g.stroke(); g.beginPath(); g.arc(-w / 2 + 30, 0, h * .09, 0, 7); g.stroke();
  g.fillStyle = '#4f624d'; g.font = '800 15px Mont'; g.textAlign = 'left'; g.fillText('100', -w / 2 + 12, -h / 2 + 24);
  g.textAlign = 'right'; g.fillText('100', w / 2 - 12, h / 2 - 12);
  g.fillStyle = 'rgba(80,100,78,.35)'; g.font = '900 34px Mont'; g.fillText('100', w / 2 - 14, 12);
}
function stack(g, x, y, a, w, h, band = true, depth = 9) {
  g.save(); g.translate(x, y); g.rotate(a);
  g.save(); g.fillStyle = 'rgba(0,0,0,.55)'; g.filter = 'blur(7px)'; g.fillRect(-w / 2 + 6, -h / 2 + 10, w, h + depth); g.filter = 'none'; g.restore();
  // торец пачки: слои бумаги
  g.fillStyle = '#93a08b'; g.fillRect(-w / 2, h / 2 - 2, w, depth + 2);
  g.strokeStyle = 'rgba(220,230,210,.55)'; g.lineWidth = 1; for (let k = 1; k < depth; k += 2) { g.beginPath(); g.moveTo(-w / 2, h / 2 + k); g.lineTo(w / 2, h / 2 + k); g.stroke(); }
  bill(g, w, h);
  if (band) {
    const bx = w * .2, bw = 36;
    g.fillStyle = '#b8742f'; g.fillRect(bx - bw / 2, h / 2 - 2, bw, depth + 2);
    g.fillStyle = lgrad(g, bx - bw / 2, 0, bx + bw / 2, 0, [[0, '#c98340'], [.5, '#e9a65c'], [1, '#c47c39']]); g.fillRect(bx - bw / 2, -h / 2 - 1, bw, h + 2);
    g.strokeStyle = 'rgba(110,60,20,.6)'; g.lineWidth = 1.5; g.strokeRect(bx - bw / 2 + 3, -h / 2 + 2, bw - 6, h - 4);
    g.save(); g.translate(bx, 0); g.rotate(-Math.PI / 2); g.fillStyle = '#5a3013'; g.font = '900 15px Mont'; g.textAlign = 'center'; g.fillText('$10 000', 0, 5); g.restore();
  }
  g.restore();
}
function buildBag3() {
  const c = mk(W, H), g = c.getContext('2d');
  g.translate(BAG.x, BAG.y); g.rotate(BAG.rot); g.scale(BAG.k, BAG.k);
  // тень сумки на сиденье
  g.save(); g.translate(22, 34); g.filter = 'blur(30px)'; g.fillStyle = 'rgba(0,0,0,.75)'; bagOutline(g, 10); g.fill(); g.restore();
  // ручки лежат по бокам (тень)
  const strap = (sg) => {
    const pts = [[-170, sg * (BAG.B - 34)], [-190, sg * (BAG.B + 70)], [0, sg * (BAG.B + 128)], [190, sg * (BAG.B + 70)], [170, sg * (BAG.B - 34)]];
    return pts;
  };
  for (const sg of [-1, 1]) {
    g.save(); g.translate(14, 22); g.filter = 'blur(12px)'; g.strokeStyle = 'rgba(0,0,0,.6)'; g.lineWidth = 44; g.lineCap = 'round'; spath(g, strap(sg), false); g.stroke(); g.restore();
  }
  // корпус: кожа, к краям уходит вниз и темнеет
  bagOutline(g); g.fillStyle = '#1d110a'; g.fill();
  g.save(); bagOutline(g); g.clip();
  const sh = mk(W, H), sg2 = sh.getContext('2d'); sg2.translate(BAG.x, BAG.y); sg2.rotate(BAG.rot); sg2.scale(BAG.k, BAG.k); sg2.filter = 'blur(40px)';
  sg2.fillStyle = '#6a4027'; sg2.scale(.86, .74); bagOutline(sg2); sg2.fill();
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(sh, 0, 0); g.restore();
  // зерно кожи
  const r = R(31);
  for (let i = 0; i < 2600; i++) { const u = (r() - .5) * 2 * BAG.L, v = (r() - .5) * 2 * BAG.B; g.fillStyle = r() < .5 ? 'rgba(0,0,0,.13)' : 'rgba(255,220,180,.05)'; ell(g, u, v, 2 + r() * 3, 1.5 + r() * 2.5, r() * 3); g.fill(); }
  // торцевые панели
  for (const sgn of [-1, 1]) {
    const u0 = sgn * (BAG.L - 96);
    g.fillStyle = 'rgba(0,0,0,.18)'; g.beginPath(); g.moveTo(u0, -BAG.B); g.quadraticCurveTo(u0 + sgn * 40, 0, u0, BAG.B); g.lineTo(sgn * BAG.L * 1.1, BAG.B); g.lineTo(sgn * BAG.L * 1.1, -BAG.B); g.fill();
    g.strokeStyle = '#120a05'; g.lineWidth = 6; g.beginPath(); g.moveTo(u0, -BAG.B * .96); g.quadraticCurveTo(u0 + sgn * 40, 0, u0, BAG.B * .96); g.stroke();
    g.strokeStyle = 'rgba(215,180,135,.8)'; g.lineWidth = 2; g.setLineDash([8, 6]);
    for (const off of [-10, 10]) { g.beginPath(); g.moveTo(u0 + off, -BAG.B * .92); g.quadraticCurveTo(u0 + off + sgn * 40, 0, u0 + off, BAG.B * .92); g.stroke(); }
    g.setLineDash([]);
  }
  g.restore();
  // кант по контуру и строчка
  bagOutline(g); g.strokeStyle = '#0f0805'; g.lineWidth = 9; g.stroke();
  bagOutline(g, -3); g.strokeStyle = 'rgba(150,100,66,.55)'; g.lineWidth = 2.5; g.stroke();
  bagOutline(g, -20); g.strokeStyle = 'rgba(215,180,135,.8)'; g.lineWidth = 2; g.setLineDash([9, 6]); g.stroke(); g.setLineDash([]);
  // ---- раскрытый верх: подклад, деньги, молния
  g.save(); openingPath(g, 18); g.fillStyle = '#0d0507'; g.fill(); g.restore();
  g.save(); openingPath(g, 2); g.clip();
  g.fillStyle = '#2a0a12'; g.fillRect(-500, -300, 1000, 600);
  // дальняя стенка подклада (жаккард)
  g.save(); g.beginPath(); const { top } = openingPts(2); poly(g, [...top, ...top.slice().reverse().map(([u, v]) => [u, v * .55])]); g.clip();
  g.fillStyle = '#5a1a26'; g.fillRect(-500, -300, 1000, 300);
  g.fillStyle = 'rgba(150,60,70,.5)'; for (let u = -480; u < 480; u += 26) for (let v = -200; v < 0; v += 26) { g.beginPath(); for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2; g.moveTo(u, v); g.arc(u + Math.cos(a) * 5, v + Math.sin(a) * 5, 4, 0, 7); } g.fill(); }
  g.fillStyle = lgrad(g, 0, -170, 0, -40, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.6)']]); g.fillRect(-500, -300, 1000, 300);
  g.restore();
  // пачки: 3 ряда по 3–4 и сверху ещё
  const rr = R(17), SW = 214, SH = 92;
  for (const [u, v, a] of [[-262, -66, .03], [-40, -78, -.02], [182, -70, .02], [348, -60, .1],
    [-300, 30, -.03], [-82, 18, .02], [142, 26, -.03], [330, 30, .04],
    [-250, 118, .02], [-28, 110, -.04], [196, 116, .03]]) stack(g, u + (rr() - .5) * 8, v + (rr() - .5) * 6, a, SW, SH);
  for (const [u, v, a] of [[-166, -18, .16], [58, 58, -.12], [236, -30, .2]]) stack(g, u, v, a, SW, SH, true, 12);
  // свободная купюра
  g.save(); g.translate(-210, 88); g.rotate(-.42); g.save(); g.fillStyle = 'rgba(0,0,0,.45)'; g.filter = 'blur(6px)'; g.fillRect(-100, -36, 214, 92); g.restore();
  g.transform(1, 0, -.08, 1, 0, 0); bill(g, 214, 92); g.restore();
  // тени от краёв проёма
  g.strokeStyle = 'rgba(0,0,0,.65)'; g.lineWidth = 50; g.filter = 'blur(16px)'; openingPath(g, 18); g.stroke(); g.filter = 'none';
  g.restore();
  // молния: ленты и звенья по краям проёма
  for (const side of ['top', 'bot']) {
    const P = openingPts(12)[side];
    g.strokeStyle = '#17120f'; g.lineWidth = 18; g.lineJoin = 'round'; poly(g, P, false); g.stroke();
    g.strokeStyle = 'rgba(255,255,255,.07)'; g.lineWidth = 2; poly(g, openingPts(18)[side], false); g.stroke();
    const Pt = openingPts(5)[side];
    let acc = 0;
    for (let i = 1; i < Pt.length; i++) {
      const [x0, y0] = Pt[i - 1], [x1, y1] = Pt[i], seg = Math.hypot(x1 - x0, y1 - y0), ang = Math.atan2(y1 - y0, x1 - x0);
      for (let d = (7 - acc % 7) % 7; d < seg; d += 7) {
        const x = x0 + (x1 - x0) * d / seg, y = y0 + (y1 - y0) * d / seg, k = Math.round((acc + d) / 7) % 2;
        g.save(); g.translate(x, y); g.rotate(ang);
        g.fillStyle = k ? '#d6b25c' : '#a98436'; g.fillRect(-2.6, -5, 5.2, 10);
        g.fillStyle = 'rgba(255,250,220,.7)'; g.fillRect(-2.2, -4.4, 1.6, 8.8);
        g.restore();
      }
      acc += seg;
    }
    // строчка вдоль ленты
    g.strokeStyle = 'rgba(215,180,135,.75)'; g.lineWidth = 2; g.setLineDash([8, 6]); poly(g, openingPts(30)[side], false); g.stroke(); g.setLineDash([]);
  }
  // бегунок и язычок
  g.save(); g.translate(BAG.Lo + 26, 0); g.rotate(.06);
  g.fillStyle = lgrad(g, 0, -18, 0, 18, [[0, '#f2d98f'], [.5, '#b48a39'], [1, '#6e5220']]); g.beginPath(); g.roundRect(-26, -16, 52, 32, 8); g.fill();
  g.strokeStyle = '#5a431a'; g.lineWidth = 3; g.beginPath(); g.arc(30, 0, 10, 0, 7); g.stroke();
  g.rotate(.5); g.translate(70, 18);
  g.fillStyle = 'rgba(0,0,0,.5)'; g.filter = 'blur(5px)'; g.beginPath(); g.roundRect(-44, -10, 92, 32, 12); g.fill(); g.filter = 'none';
  g.fillStyle = lgrad(g, 0, -14, 0, 14, [[0, '#4a2d1a'], [1, '#22140b']]); g.beginPath(); g.roundRect(-48, -14, 92, 28, 12); g.fill();
  g.strokeStyle = 'rgba(215,180,135,.8)'; g.lineWidth = 1.6; g.setLineDash([6, 5]); g.beginPath(); g.roundRect(-42, -9, 80, 18, 8); g.stroke(); g.setLineDash([]);
  g.restore();
  // ручки с отстрочкой, накладки, D-кольца и заклёпки
  for (const sg of [-1, 1]) {
    const P = strap(sg);
    g.strokeStyle = '#140b06'; g.lineWidth = 46; g.lineCap = 'round'; spath(g, P, false); g.stroke();
    g.strokeStyle = '#3d2414'; g.lineWidth = 38; spath(g, P, false); g.stroke();
    g.strokeStyle = 'rgba(255,215,170,.14)'; g.lineWidth = 10; spath(g, P, false); g.stroke();
    g.strokeStyle = 'rgba(215,180,135,.75)'; g.lineWidth = 1.8; g.setLineDash([7, 6]);
    for (const off of [-13, 13]) { g.beginPath(); const Q = P.map(([u, v], i) => [u, v + (i === 0 || i === P.length - 1 ? 0 : off * sg)]); spath(g, Q.map(([u, v]) => [u, v + off * .0]), false); g.save(); g.translate(0, off * .9); g.stroke(); g.restore(); }
    g.setLineDash([]);
    for (const u of [-170, 170]) {
      g.save(); g.translate(u, sg * (BAG.B - 40));
      g.fillStyle = 'rgba(0,0,0,.5)'; g.filter = 'blur(6px)'; g.beginPath(); g.roundRect(-34, -26, 74, 60, 10); g.fill(); g.filter = 'none';
      g.fillStyle = lgrad(g, 0, -28, 0, 28, [[0, '#4a2c19'], [1, '#26160c']]); g.beginPath(); g.roundRect(-36, -28, 72, 56, 10); g.fill();
      g.strokeStyle = 'rgba(215,180,135,.75)'; g.lineWidth = 1.6; g.setLineDash([6, 5]); g.beginPath(); g.roundRect(-29, -21, 58, 42, 7); g.stroke(); g.setLineDash([]);
      for (const rx of [-16, 16]) { g.fillStyle = rgrad(g, rx - 2, -2, 1, 7, [[0, '#fff1c2'], [.5, '#c9a24a'], [1, '#6b5220']]); g.beginPath(); g.arc(rx, 0, 7, 0, 7); g.fill(); }
      g.strokeStyle = '#c9a24a'; g.lineWidth = 6; g.beginPath(); g.ellipse(0, sg * 34, 20, 12, 0, 0, Math.PI * 2); g.stroke();
      g.strokeStyle = 'rgba(255,245,200,.6)'; g.lineWidth = 2; g.beginPath(); g.ellipse(-2, sg * 32, 18, 10, 0, Math.PI * 1.1, Math.PI * 1.7); g.stroke();
      g.restore();
    }
  }
  // латунная табличка
  g.save(); g.translate(-330, 186); g.rotate(.02);
  g.fillStyle = 'rgba(0,0,0,.5)'; g.filter = 'blur(4px)'; g.fillRect(-46, -14, 96, 34); g.filter = 'none';
  g.fillStyle = lgrad(g, -48, -16, 48, 16, [[0, '#f1d690'], [.5, '#b38a3c'], [1, '#e2c27a']]); g.beginPath(); g.roundRect(-48, -16, 96, 32, 5); g.fill();
  g.strokeStyle = 'rgba(90,60,20,.7)'; g.lineWidth = 1.5; g.strokeRect(-40, -9, 80, 18);
  for (const x of [-40, 40]) { g.fillStyle = '#6b5220'; g.beginPath(); g.arc(x, 0, 3, 0, 7); g.fill(); }
  g.restore();
  return c;
}
function S3draw(c, t) {
  if (!S3.seat) { S3.seat = buildSeat3(); S3.bag = buildBag3(); }
  const u = clamp((t - T_WHIP1) / (T_CUT2 - T_WHIP1)), z = 1.0 + .06 * eo(u);
  c.save();
  c.translate(BAG.x, BAG.y + 40); c.scale(z, z); c.rotate(-.012 * u); c.translate(-BAG.x, -BAG.y - 40);
  c.drawImage(S3.seat, 0, 0); c.drawImage(S3.bag, 0, 0);
  // полоса света от фонаря через заднее стекло: проходит по сиденью и пачкам
  const p = ss(2.2, 3.05, t), bx = lerp(-700, 1800, p);
  c.save(); c.translate(bx, 900); c.rotate(-.42);
  for (const [op, a] of [['overlay', .85], ['screen', .3]]) {
    c.globalCompositeOperation = op;
    c.fillStyle = lgrad(c, -230, 0, 230, 0, [[0, 'rgba(255,200,130,0)'], [.5, `rgba(255,214,160,${a})`], [1, 'rgba(255,200,130,0)']]);
    c.fillRect(-230, -1600, 460, 3200);
  }
  c.restore();
  c.restore();
  // холодный свет с другой стороны и пыль в луче
  c.fillStyle = 'rgba(40,60,110,.08)'; c.fillRect(0, 0, W, H);
  const r = R(5);
  for (let i = 0; i < 40; i++) { const x = (r() * W + t * 30 * (r() - .5)) % W, y = (r() * H + t * 20) % H; glow(c, x, y, 3 + r() * 5, '#ffe2bb', .35 * ss(.2, .5, p) * (1 - ss(.7, 1, p))); }
}
