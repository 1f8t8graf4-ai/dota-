// duh.js — Духless: Макс в гриме клоуна бумажной куклой (по фото со съёмок).
(() => {
  const NAVY = '#26304f', NAVYD = '#1b2238', WHITE = '#F4F1EA', RED = '#D23A2E', REDD = '#A8231E', SKIN = PC.skin;
  const MAXP = { ...LULU, seed: 4100, sleeve: NAVY, cuff: WHITE, hand: SKIN, leg: NAVY, shoe: '#2a2524', restArm: [[-8, 4], [8, -4]],
    face: { ...LULU.face, lid: WHITE, cheekR: 0, browCol: '#2a2420' },
    back() {},
    body(u, view, o, S) {
      const q3 = view === '3q', cx = q3 ? .08 : 0, k = q3 ? .92 : 1;
      const jacket = SH.smooth([[-1.0 * u, -4.6 * u], [1.0 * u, -4.6 * u], [1.45 * u, -3.8 * u], [1.5 * u, -1.2 * u], [1.55 * u, .55 * u, 1], [0, .7 * u], [-1.55 * u, .55 * u, 1], [-1.5 * u, -1.2 * u], [-1.45 * u, -3.8 * u]]);
      piece(jacket, { x: cx * u, sx: k, col: NAVY, depth: 1.2, seed: S + 11 });
      const fx = (q3 ? .45 : 0) * u;
      piece(SH.poly([[-.55 * u, -4.55 * u], [.55 * u, -4.55 * u], [0, -2.2 * u]]), { x: fx, col: WHITE, depth: .5, seed: S + 12 });            // рубашка
      [-1, 1].forEach((sd, i) => piece(SH.poly([[0, -4.55 * u], [sd * .62 * u, -4.4 * u], [sd * .2 * u, -2.3 * u]]), { x: fx + sd * .12 * u, col: NAVYD, depth: .4, seed: S + 13 + i }));   // лацканы
      [-1.9, -1.1].forEach(by => brad(fx + .35 * u, by * u, .13 * u));
      // бабочка
      [-1, 1].forEach((sd, i) => piece(SH.poly([[0, 0], [sd * .7 * u, -.32 * u], [sd * .75 * u, .3 * u]]), { x: fx, y: -4.35 * u, col: RED, depth: .7, seed: S + 15 + i }));
      piece(SH.circle(.2 * u), { x: fx, y: -4.35 * u, col: REDD, depth: .5, seed: S + 17 });
      piece(SH.capsule(.8 * u, .3 * u), { x: (q3 ? .1 : 0) * u, y: -5.15 * u, col: mixCol(SKIN, PC.peach, .3), depth: .4, seed: S + 18 });
    },
    head(u, view, o, S, e, st) {
      const q3 = view === '3q', F = MAXP.face, hx = q3 ? .05 : 0;
      // рыжие кудри по бокам (за головой)
      for (const sd of [-1, 1]) for (let i = 0; i < 9; i++) {
        const a = hash(S + i * 3 + sd) * TAU, r = (.25 + hash(S + i * 5 + sd) * .55) * u;
        piece(SH.circle((.42 + hash(S + i + sd * 9) * .25) * u), { x: (hx + sd * 1.55) * u + Math.cos(a) * r, y: -.25 * u + Math.sin(a) * r * 1.3, col: i % 3 ? RED : '#E85A3C', depth: 1, seed: S + 40 + i + (sd > 0 ? 20 : 0) });
      }
      if (q3) piece(SH.poly([[0, -.3 * u], [.42 * u, .12 * u], [0, .22 * u]]), { x: 1.43 * u, y: .3 * u, col: WHITE, depth: .8, seed: S + 20 });
      piece(SH.ellipse(1.42 * u * (q3 ? .96 : 1), 1.85 * u), { x: hx * u, col: WHITE, depth: 1.2, seed: S + 21 });             // лицо в гриме
      piece(SH.ellipse(1.38 * u, .95 * u), { x: hx * u, y: -1.05 * u, col: '#FBF9F4', depth: .5, seed: S + 22 });       // лысая шапочка
      // полосы грима
      F.eyes.forEach(([ex, ey], i) => { const X = (ex + (q3 ? F.turn : 0)) * u; piece(SH.rect(.09 * u, .55 * u), { x: X, y: (ey - .58) * u, col: '#221d24', depth: .2, seed: S + 30 + i }); piece(SH.rect(.09 * u, .6 * u), { x: X - .03 * u, y: (ey + .62) * u, col: '#221d24', depth: .2, seed: S + 32 + i }); });
      drawFace(F, u, e, { view, blink: st.blink, look: st.look }, S);
      // широкие красные губы поверх рта
      piece(SH.smooth([[-.72 * u, -.02 * u], [-.3 * u, -.2 * u], [0, -.12 * u], [.3 * u, -.2 * u], [.74 * u, 0], [.3 * u, .24 * u], [-.3 * u, .24 * u]]), { x: (q3 ? F.turn : 0) * u, y: .98 * u, col: RED, depth: .3, seed: S + 35 });
      piece(SH.rect(.9 * u, .05 * u), { x: (q3 ? F.turn : 0) * u, y: .99 * u, col: '#5a1616', depth: .1, seed: S + 36 });
    },
  };
  const sack = (x, y, ang, u) => {
    G.save(); G.translate(x, y); G.rotate(.15);
    piece(SH.smooth([[-1.5 * u, -.4 * u], [-.4 * u, -1.6 * u], [.5 * u, -1.6 * u], [1.6 * u, -.3 * u], [1.5 * u, 1.3 * u, 1], [-1.4 * u, 1.3 * u, 1]]), { y: .9 * u, col: '#EDE4CC', depth: 1, seed: 77 });
    piece(SH.round(.9 * u, .5 * u, .2 * u), { y: -.75 * u, col: '#D9CDAA', depth: .5, seed: 78 });
    G.fillStyle = '#4a6c92'; G.font = `900 ${.85 * u}px "Arial Black", Arial, sans-serif`; G.textAlign = 'center'; G.fillText('РУБ', 0, 1.35 * u);
    G.restore();
  };
  function shot(t, lt) {
    backdrop(PC.sand, { to: 'rgba(255,236,200,.35)' });
    layer(.4, () => { for (let i = 0; i < 9; i++) piece(SH.round(120, 1300, 50), { x: 560 + i * 110, y: 420, col: i % 2 ? '#D9C79C' : '#CDB98C', depth: .7, seed: 300 + i }); });
    layer(.7, () => { piece(SH.rect(300, 900), { x: 1180, y: 520, col: PC.brown, depth: 1, seed: 320 }); piece(SH.rect(240, 380), { x: 1180, y: 330, col: PC.bark, depth: .4, seed: 321 }); piece(SH.rect(240, 380), { x: 1180, y: 760, col: PC.bark, depth: .4, seed: 322 }); });
    piece(SH.rect(2400, 160), { x: 960, y: 1040, col: PC.cork, depth: 1, seed: 330 });
    puppet(MAXP, 950, 1000, 58, { view: '3q', face: 'neutral', armR: [25, 75], holdR: sack, armL: [-5, 8], jit: 0, blink: false });
  }
  shots([[0, shot]]);
})();
