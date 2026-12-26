/* Копия для просмотра: картинки лежат листами p/*.webp, модели — пачками p/g*.bin.
   Здесь — где что лежит и как достать. Собирает tools/dist.py */
(function () {
'use strict';
var N = /*N*/[], I = /*I*/{}, B = {}, U = {}, Q = {}, F = window.fetch.bind(window);
function find(u) {
  u = String(u).replace(/[?#].*$/, ''); var b = document.baseURI.replace(/[?#].*$/, '').replace(/[^/]*$/, ''); if (u.indexOf(b) === 0) u = u.slice(b.length);
  try { u = decodeURIComponent(u); } catch (e) { return null; }
  var i = u.lastIndexOf('/'), d = I[u.slice(0, i)], q = d && d[u.slice(i + 1)]; return q ? { k: u, q: q } : null;
}
function file(n) { return B[n] = B[n] || F('p/' + N[n] + (N[n][0] === 'g' ? '.bin' : '.webp')).then(function (r) { if (!r.ok) throw new Error(r.status); return r.blob(); }).catch(function (e) { delete B[n]; throw e; }); }

/* с одного листа режем сразу всё, что попросили */
function cut(n) {
  var L = Q[n]; delete Q[n];
  file(n).then(createImageBitmap).then(function (m) {
    return L.reduce(function (p, j) { return p.then(function () { return new Promise(function (ok) { var q = j.q, c = document.createElement('canvas'); c.width = q[3]; c.height = q[4]; c.getContext('2d').drawImage(m, -q[1], -q[2]); c.toBlob(function (b) { j.ok(b); ok(); }, 'image/webp', .93); }); }); }, Promise.resolve()).then(function () { m.close(); });
  }).catch(function (e) { L.forEach(function (j) { j.no(e); }); });
}
function bytes(f) {
  var q = f.q; if (N[q[0]][0] === 'g') return file(q[0]).then(function (b) { return b.slice(q[1], q[1] + q[2]); });
  return new Promise(function (ok, no) { if (!Q[q[0]]) { Q[q[0]] = []; setTimeout(cut, 20, q[0]); } Q[q[0]].push({ q: q, ok: ok, no: no }); });
}
function url(f) { return U[f.k] = U[f.k] || bytes(f).then(function (b) { return URL.createObjectURL(b); }); }

window.fetch = function (u, o) { var f = typeof u === 'string' && find(u); return f ? bytes(f).then(function (b) { return new Response(b); }) : F(u, o); };

/* картинки, которые создаёт код */
var d = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
function put(e, f) { e._f = f.k; url(f).then(function (u) { if (e._f === f.k) d.set.call(e, u); }, function () { if (e._f === f.k) e.dispatchEvent(new Event('error')); }); }
Object.defineProperty(HTMLImageElement.prototype, 'src', { configurable: true, enumerable: true, get: d.get, set: function (v) { var f = find(v); if (f) put(this, f); else { this._f = null; d.set.call(this, v); } } });

/* картинки из разметки: подменяем до того, как браузер пойдёт за файлом, и грузим только те, что рядом с экраном */
var io = new IntersectionObserver(function (L) { L.forEach(function (x) { if (!x.isIntersecting) return; var e = x.target; io.unobserve(e); var w = (e.clientWidth || 200) * Math.min(2, window.devicePixelRatio || 1), f = w > 470 && e._b || e._s; if (f) put(e, f); }); }, { rootMargin: '700px 300px' });
function img(e) {
  var s = e.getAttribute('src'), f = s && find(s); if (!f) return;
  var b = (e.getAttribute('srcset') || '').split(',').pop().trim().split(' ')[0]; e.removeAttribute('srcset'); e.removeAttribute('src'); e._s = f; e._b = b ? find(b) : null; io.observe(e);
}
function bg(e) { var m = /url\(["']?(img\/[^"')]+)/.exec(e.getAttribute('style') || ''), f = m && find(m[1]); if (!f) return; e.style.backgroundImage = 'none'; url(f).then(function (u) { e.style.backgroundImage = 'url(' + u + ')'; }); }
function walk(n) { if (n.nodeType !== 1) return; if (n.tagName === 'IMG') img(n); else if (n.style && n.style.backgroundImage) bg(n); var L = n.querySelectorAll('img[src^="img/"],[style*="url("]'), i; for (i = 0; i < L.length; i++) { if (L[i].tagName === 'IMG') img(L[i]); else bg(L[i]); } }
new MutationObserver(function (L) { L.forEach(function (m) { for (var i = 0; i < m.addedNodes.length; i++) walk(m.addedNodes[i]); }); }).observe(document.documentElement, { childList: true, subtree: true });
})();
