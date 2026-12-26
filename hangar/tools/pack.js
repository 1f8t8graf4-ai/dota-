/* Копия для просмотра: картинки и модели лежат пачками в p/*.bin. Здесь — где что лежит и как достать. Собирает tools/dist.py */
(function () {
'use strict';
var N = /*N*/[], I = /*I*/{}, P = {}, U = {}, F = window.fetch.bind(window);
function find(u) {
  u = String(u).replace(/[?#].*$/, ''); var b = document.baseURI.replace(/[?#].*$/, '').replace(/[^/]*$/, ''); if (u.indexOf(b) === 0) u = u.slice(b.length);
  try { u = decodeURIComponent(u); } catch (e) { return null; }
  var i = u.lastIndexOf('/'), d = I[u.slice(0, i)], q = d && d[u.slice(i + 1)]; return q ? { k: u, q: q } : null;
}
function bytes(f) {
  var n = f.q[0]; P[n] = P[n] || F('p/' + N[n] + '.bin').then(function (r) { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).catch(function (e) { delete P[n]; throw e; });
  return P[n].then(function (b) { return b.slice(f.q[1], f.q[1] + f.q[2]); });
}
function url(f) { return U[f.k] = U[f.k] || bytes(f).then(function (b) { return URL.createObjectURL(new Blob([b], { type: 'image/webp' })); }); }

window.fetch = function (u, o) { var f = typeof u === 'string' && find(u); return f ? bytes(f).then(function (b) { return new Response(b); }) : F(u, o); };

/* картинки, которые создаёт код */
var d = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
function put(e, f) { e._f = f.k; url(f).then(function (u) { if (e._f === f.k) d.set.call(e, u); }, function () { if (e._f === f.k) e.dispatchEvent(new Event('error')); }); }
Object.defineProperty(HTMLImageElement.prototype, 'src', { configurable: true, enumerable: true, get: d.get, set: function (v) { var f = find(v); if (f) put(this, f); else { this._f = null; d.set.call(this, v); } } });

/* картинки из разметки: подменяем до того, как браузер пойдёт за файлом, и грузим только те, что рядом с экраном */
var io = new IntersectionObserver(function (L) { L.forEach(function (x) { if (!x.isIntersecting) return; var e = x.target; io.unobserve(e); var w = (e.clientWidth || 200) * Math.min(2, window.devicePixelRatio || 1), f = w > 470 && e._b || e._s; if (f) put(e, f); }); }, { rootMargin: '700px 300px' });
function img(e) {
  var s = e.getAttribute('src'), f = s && s.indexOf('blob:') && find(s); if (!f) return;
  var b = (e.getAttribute('srcset') || '').split(',').pop().trim().split(' ')[0]; e.removeAttribute('srcset'); e.removeAttribute('src'); e._s = f; e._b = b ? find(b) : null; io.observe(e);
}
function bg(e) { var m = /url\(["']?(img\/[^"')]+)/.exec(e.getAttribute('style') || ''), f = m && find(m[1]); if (!f) return; e.style.backgroundImage = 'none'; url(f).then(function (u) { e.style.backgroundImage = 'url(' + u + ')'; }); }
function walk(n) { if (n.nodeType !== 1) return; if (n.tagName === 'IMG') img(n); else if (n.style && n.style.backgroundImage) bg(n); var L = n.querySelectorAll('img[src^="img/"],[style*="url("]'), i; for (i = 0; i < L.length; i++) { if (L[i].tagName === 'IMG') img(L[i]); else bg(L[i]); } }
new MutationObserver(function (L) { L.forEach(function (m) { for (var i = 0; i < m.addedNodes.length; i++) walk(m.addedNodes[i]); }); }).observe(document.documentElement, { childList: true, subtree: true });
})();
