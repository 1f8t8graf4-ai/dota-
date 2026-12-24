// «Завтра» · плоская версия, сборка планов и переходов.
'use strict';
function drawScene(c, t) {
  if (t < T_WHIP0) return S1draw(c, t);
  if (t < T_WHIP1) {                       // голова резко поворачивается к заднему сиденью — смаз вбок
    const p = eio(ss(T_WHIP0, T_WHIP1, t)), off = p * W * 1.15, v = Math.sin(p * Math.PI);
    return smear(c, (g, dx) => {
      g.save(); g.beginPath(); g.rect(-off + dx, 0, W, H); g.clip(); g.translate(-off + dx, 0); S1draw(g, Math.min(t, T_WHIP0 + .05), false); g.restore();
      g.save(); g.beginPath(); g.rect(W * 1.15 - off + dx, 0, W, H); g.clip(); g.translate(W * 1.15 - off + dx, 0); (typeof S3draw === 'function' ? S3draw : stub)(g, T_WHIP1); g.restore();
    }, 12, 320 * v + 20, 0);
  }
  if (t < T_CUT2) return (typeof S3draw === 'function' ? S3draw : stub)(c, t);
  if (t < T_CUT3) return (typeof S4draw === 'function' ? S4draw : stub)(c, t);
  if (t < T_CUT3 + .13) {                  // кран вверх — смаз по вертикали
    const p = eio(ss(T_CUT3, T_CUT3 + .13, t)), off = p * H, v = Math.sin(p * Math.PI);
    return smear(c, (g, dx, dy) => {
      g.save(); g.beginPath(); g.rect(0, off + dy, W, H); g.clip(); g.translate(0, off + dy); (typeof S4draw === 'function' ? S4draw : stub)(g, T_CUT3 - .01); g.restore();
      g.save(); g.beginPath(); g.rect(0, off - H + dy, W, H); g.clip(); g.translate(0, off - H + dy); (typeof S5draw === 'function' ? S5draw : stub)(g, T_CUT3 + .13); g.restore();
    }, 12, 0, 420 * v + 20);
  }
  return (typeof S5draw === 'function' ? S5draw : stub)(c, t);
}
function stub(c, t) { c.fillStyle = '#111'; c.fillRect(0, 0, W, H); c.fillStyle = '#fff'; c.font = '60px Mont'; c.fillText('t=' + t.toFixed(2), 100, 200); }
window.F = function (i) {
  const t = i / FPS;
  X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.globalCompositeOperation = 'source-over'; X.filter = 'none';
  X.fillStyle = '#000'; X.fillRect(0, 0, W, H);
  drawScene(X, t);
  X.setTransform(1, 0, 0, 1, 0, 0);
  post(X, t);
};
document.fonts.load('900 40px Mont').then(() => document.fonts.load('700 20px Mont')).then(() => { window.READY = true; })
  .catch(e => { console.error(e); window.READY = false; });
