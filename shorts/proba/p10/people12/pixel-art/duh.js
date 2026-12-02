// duh.js — Духless: Макс в гриме клоуна пиксель-артом (по фото со съёмок). Скелет Juno, другой костюм.
(() => {
  const NAV = regRamp(['#0e1220', '#1b2238', '#2b3656', '#3f4d76']);
  const WH = regRamp(['#8f8a86', '#c9c4bf', '#ece8e2', '#ffffff']);
  const RD = regRamp(['#4e0f16', '#9e1c22', '#d8322c', '#ff6a4a']);
  const SK = regRamp(['#6a3a30', '#b8765c', '#eab091', '#fbd3b8']);
  const SB = regRamp(['#6e6250', '#b3a688', '#e4dbc4', '#f6f0e0']);
  const BLK = '#151217';
  regRamp([BLK, '#2a2430']);
  function maxpx(x, y, o = {}) {
    const t = o.t ?? T, R = _rig(x, y, o), q = true;
    beginSpr();
    // дальняя рука
    _arm(R, [-5, -37], -1.25, 8, 7, .2, 3, NAV[1], SK[1], null, 1); part();
    // ноги — брюки и туфли
    for (const [hx, fx, far] of [[-3, -3, true], [3, 3, false]]) {
      const pc = far ? NAV[0] : NAV[1];
      line(...R.L(hx, -20), ...R.L(fx, -4), pc, 3);
      poly(R.Lp([[fx - 2, -5], [fx + 2, -5], [fx + 4, -2], [fx + 4, 0], [fx - 2, 0]]), BLK); part();
    }
    // пиджак
    poly(R.Lp([[-6, -39], [6, -39], [8, -33], [9, -22], [9, -17], [-9, -17], [-9, -22], [-8, -33]]), NAV[2]);
    poly(R.Lp([[3, -39], [6, -39], [8, -33], [9, -22], [9, -17], [4, -17]]), NAV[1]);
    poly(R.Lp([[-2, -39], [3, -39], [1, -30]]), WH[2]);                       // рубашка
    line(...R.L(-2, -39), ...R.L(0, -31), NAV[0]); line(...R.L(3, -39), ...R.L(1, -31), NAV[0]);
    px(...R.L(1, -27), NAV[0]); px(...R.L(1, -23), NAV[0]);
    // бабочка
    poly(R.Lp([[-3, -40], [0, -39], [-3, -37]]), RD[2]); poly(R.Lp([[5, -40], [2, -39], [5, -37]]), RD[2]); rect(...R.L(0, -40), 2, 2, RD[1]);
    part();
    // шея
    rect(...R.L(-1, -43), 3, 3, SK[2]);
    // кудри по бокам (за головой)
    const cur = (cx, cy) => { for (const [dx, dy, r] of [[0, 0, 3], [-2, 3, 3], [2, 3, 2], [0, -3, 2], [-3, -1, 2], [2, -1, 2]]) disc(...R.L(cx + dx, cy + dy), r, RD[2]); for (const [dx, dy] of [[-1, -1], [1, 2], [-2, 3], [1, -3]]) px(...R.L(cx + dx, cy + dy), RD[3]); for (const [dx, dy] of [[0, 2], [-2, 1], [2, 0]]) px(...R.L(cx + dx, cy + dy), RD[1]); };
    cur(-10, -50); cur(11, -50); part();
    // лицо в гриме и лысая шапочка
    oval(...R.L(1, -49), 9, 9, WH[2]);
    poly(R.Lp([[-8, -52], [-6, -57], [1, -59], [7, -57], [10, -52], [10, -51], [-8, -51]]), WH[3]);
    line(...R.L(-7, -52), ...R.L(9, -52), WH[1]);
    px(...R.L(10, -47), WH[2]); px(...R.L(11, -47), WH[2]);                    // нос
    part();
    // глаза, полосы грима, губы
    for (const ex of [-3, 5]) { rect(...R.L(ex, -50), 2, 3, BLK); line(...R.L(ex, -56), ...R.L(ex, -52), BLK); line(...R.L(ex, -46), ...R.L(ex - 1, -43), BLK); px(...R.L(ex + 1, -50), '#ffffff'); }
    rect(...R.L(-2, -43), 9, 2, RD[2]); line(...R.L(-3, -42), ...R.L(8, -42), RD[1]); px(...R.L(-3, -44), RD[2]); px(...R.L(8, -44), RD[2]);
    part();
    // ближняя рука с мешком «РУБ»
    const hold = (hx, hy) => {
      oval(hx + 2, hy - 1, 8, 7, SB[2]); oval(hx + 3, hy + 1, 7, 6, SB[2]);
      for (let i = -6; i < 9; i++) px(hx + 2 + i, hy + 6, SB[1]);
      rect(hx, hy - 10, 4, 3, SB[1]); line(hx - 1, hy - 8, hx + 5, hy - 8, '#6b5a3c');
      rect(hx - 3, hy - 1, 2, 3, '#4a6c92'); rect(hx + 1, hy - 1, 2, 3, '#4a6c92'); rect(hx + 5, hy - 1, 2, 3, '#4a6c92');
    };
    _arm(R, [5, -37], -.2, 7, 6, 1.2, 3, NAV[2], SK[3], hold, 1);
    endSpr({ z: o.z, ax: R.X0, ay: R.Y0 });
  }
  function shot(t, lt) {
    // зал: занавес, дверь, паркет
    for (let x = 0; x < 480; x += 8) rect(x, 0, 8, 230, (x / 8) % 2 ? '#c9b484' : '#d9c79c');
    for (let x = 0; x < 480; x += 8) rect(x + 6, 0, 2, 230, '#b49f72');
    rect(262, 40, 70, 190, '#7b5129'); rect(268, 48, 58, 80, '#6a4422'); rect(268, 136, 58, 86, '#6a4422'); px(272, 130, '#d8b46a');
    rect(0, 230, 480, 40, '#5e3e24'); for (let x = 0; x < 480; x += 16) rect(x, 230, 1, 40, '#4a2f1a');
    shadowAt(236, 258, 26, 4);
    maxpx(226, 258, { z: 3 });
  }
  shots([[0, shot]]);
})();
