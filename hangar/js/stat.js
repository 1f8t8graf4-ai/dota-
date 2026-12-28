/* Статистика: все машины одной таблицей. Нажал на столбик — разложил, отметил две или три — сравнил.
   Цифры из файлов игры, процента побед здесь нет: честного источника пока нет */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc, nf = K.nf, pl = K.pl;
function load(p) { return K.arms(p).reduce(function (m, w) { return /^(bm|np|cl|gb.)$/.test(w.k) ? Math.max(m, w.q * (w.a.m || 0)) : m; }, 0); }
function reach(p, re) { return K.arms(p).reduce(function (m, w) { return re.test(w.k) ? Math.max(m, (w.a.d || 0) / 1000) : m; }, 0); }
/* [ключ, название, единица, значение, меньше ли лучше, подпись к победителю] */
var C = [
  ['br', 'Рейтинг', '', function (p) { return p.g || p.h; }, 0, ''],
  ['spd', 'Скорость', 'км/ч', function (p) { return p.spd ? Math.round(p.spd / 10) * 10 : 0; }, 0, 'догонит и убежит'],
  ['climb', 'Набор высоты', 'м/с', function (p) { return p.climb || 0; }, 0, 'первым окажется сверху'],
  ['turn', 'Вираж', 'с', function (p) { return p.turn || 0; }, 1, 'выиграет карусель'],
  ['cm', 'Ловушки', 'шт', function (p) { return p.x && p.x.cm || 0; }, 0, 'дольше проживёт под ракетами'],
  ['rad', 'Радар', 'км', function (p) { return p.x && p.x.rad && p.x.rad.r || 0; }, 0, 'раньше увидит'],
  ['kg', 'Бомбы', 'кг', function (p) { return Math.round(load(p) / 10) * 10; }, 0, 'увезёт больше']
];
var H = [C[0], C[1], C[2], C[4], C[5], ['agm', 'Ракета', 'км', function (p) { return Math.round(reach(p, /^(agi|agt|beam|agl)$/) * 10) / 10; }, 0, 'ударит издалека']];
var T = [['f', 'Истребители', function (p) { return p.cls === 'exp_fighter'; }], ['a', 'Штурмовики', function (p) { return p.cls === 'exp_assault'; }], ['b', 'Бомбардировщики', function (p) { return p.cls === 'exp_bomber'; }], ['h', 'Вертолёты', function (p) { return !!K.heli(p); }]];
var S = { t: 'f', k: 'br', up: 0, c: '', q: '', b: '' };

X.route('stat', function (a, m) {
  var P = a ? a.split('+').filter(function (i) { return K.by[i]; }).slice(0, 3) : [], n = 40;
  if (P.length) { var h0 = !!K.heli(K.by[P[0]]); P = P.filter(function (i) { return !!K.heli(K.by[i]) === h0; }); T.forEach(function (z) { if (z[2](K.by[P[0]])) S.t = z[0]; }); }
  m.innerHTML = '<div class="ss"><h1>Статистика</h1><p class="lead">Кто быстрее, кто крутится лучше, кто раньше увидит. Отметь две или три машины и сравни.</p><div class="ssf"><div class="sst"></div><label class="inp">' + X.I.find + '<input type="search" placeholder="Название или прозвище" aria-label="Найти в таблице" autocomplete="off"></label><span class="sel"><select data-k="c" aria-label="Страна"><option value="">Все страны</option>' + Object.keys(K.C).map(function (k) { return '<option value="' + k + '">' + K.C[k] + '</option>'; }).join('') + '</select></span><span class="sel"><select data-k="b" aria-label="Рейтинг"><option value="">Любой рейтинг</option>' + [[1, 4], [4, 7], [7, 9], [9, 10.5], [10.5, 12], [12, 13.5], [13.5, 16]].map(function (r) { return '<option value="' + r.join('-') + '">' + (r[1] === 16 ? 'от 13,5' : nf(r[0], 1) + '–' + nf(r[1], 1)) + '</option>'; }).join('') + '</select></span><span class="sel so"><select data-s aria-label="Что показать"></select></span></div><div class="ssc"></div><div class="ssw"></div><p class="cap">Цифры из файлов игры, у всех одинаковые условия. Процента побед тут нет: честного источника, откуда его можно брать, пока не нашёл.</p></div>';
  var tb = $('.ssw', m), cmp = $('.ssc', m), nm = function (s) { return String(s).toLowerCase().replace(/ё/g, 'е').replace(/[^a-zа-я0-9|]/g, ''); };
  $('.sst', m).appendChild(X.seg(T.map(function (z) { return [z[0], z[1]]; }), S.t, function (v) { if ((v === 'h') !== (S.t === 'h')) { P = []; url(); duel(); } S.t = v; n = 40; if (!cols().some(function (c) { return c[0] === S.k; })) S.k = 'br'; draw(); }, 'Какие машины'));
  function cols() { return S.t === 'h' ? H : C; }
  function url() { X.set('stat' + (P.length ? '/' + P.join('+') : '')); }
  function list() {
    var f = T.filter(function (z) { return z[0] === S.t; })[0][2], c = cols().filter(function (z) { return z[0] === S.k; })[0] || C[0], q = nm(S.q), r = S.b ? S.b.split('-').map(Number) : null;
    var L = K.P.filter(function (p) { var b = p.g || p.h; if (!f(p) || S.c && p.c !== S.c || r && (b < r[0] || b >= r[1])) return false; return !q || nm([K.name(p), p.n, (K.nick(p) || {}).n].join('|')).indexOf(q) >= 0; });
    var low = c[4] ? !S.up : S.up; return L.sort(function (x, y) { var u = c[3](x), v = c[3](y); if (!u !== !v) return u ? -1 : 1; return (low ? u - v : v - u) || (y.g || y.h) - (x.g || x.h); });
  }
  var so = $('[data-s]', m); so.onchange = function () { S.k = so.value; S.up = 0; n = 40; draw(); };
  function draw() {
    so.innerHTML = cols().map(function (c) { return '<option value="' + c[0] + '"' + (c[0] === S.k ? ' selected' : '') + '>' + c[1] + '</option>'; }).join('');
    var L = list(), V = cols(), mx = V.map(function (c) { return Math.max.apply(0, L.map(c[3]).concat([1])); }), mn = V.map(function (c) { var z = L.map(c[3]).filter(Boolean); return z.length ? Math.min.apply(0, z) : 0; });
    tb.innerHTML = '<table class="sstb"><thead><tr><th class="ck"><span class="vh">Сравнить</span></th><th class="n">' + L.length + ' ' + pl(L.length, 'машина', 'машины', 'машин') + '</th>' + V.map(function (c) { var on = c[0] === S.k; return '<th' + (on ? ' aria-sort="' + ((c[4] ? !S.up : S.up) ? 'ascending' : 'descending') + '"' : '') + '><button type="button" data-k="' + c[0] + '">' + c[1] + '</button></th>'; }).join('') + '</tr></thead><tbody>' + L.slice(0, n).map(function (p) {
      var on = P.indexOf(p.id) >= 0; return '<tr' + (on ? ' class="on"' : '') + '><td class="ck"><label><input type="checkbox" data-p="' + p.id + '"' + (on ? ' checked' : '') + ' aria-label="Сравнить ' + esc(K.name(p)) + '"><i></i></label></td><th scope="row" class="n"><a href="#p/' + p.id + '">' + X.pimg(p) + '<span><b>' + esc(K.name(p)) + '</b><small>' + K.C[p.c] + ((K.nick(p) || {}).n ? ', ' + esc(K.nick(p).n) : '') + '</small></span></a></th>' + V.map(function (c, j) { var v = c[3](p), w = c[0] === 'br' ? 0 : c[4] ? (mx[j] === mn[j] ? 1 : 1 - (v - mn[j]) / (mx[j] - mn[j]) * .92) : v / mx[j]; return '<td class="' + (c[0] === S.k ? 'k' : '') + '">' + (v ? (c[0] === 'br' ? K.br(v) : nf(v, v < 10 && v % 1 ? 1 : 0)) + (c[2] ? '<small>' + c[2] + '</small>' : '') + (w ? '<i style="--w:' + Math.max(.02, w).toFixed(3) + '"></i>' : '') : '<s>нет</s>') + '</td>'; }).join('') + '</tr>';
    }).join('') + '</tbody></table>' + (L.length ? '' : '<p class="lead">Таких нет. Сбрось фильтр или напиши короче.</p>') + (L.length > n ? '<p class="ssm"><button type="button" class="btn o" data-more>Показать ещё</button></p>' : '');
  }
  /* сравнение: по строке на умение, у лучшего подсвечено */
  function duel() {
    if (P.length < 2) { cmp.innerHTML = P.length ? '<p class="ssh">Выбран ' + esc(K.name(K.by[P[0]])) + '. Отметь ещё одну машину.</p>' : ''; return; }
    var Q = P.map(function (i) { return K.by[i]; }), V = (K.heli(Q[0]) ? H : C).slice(1), win = Q.map(function () { return 0; });
    var R = V.map(function (c) { var v = Q.map(c[3]), z = v.filter(Boolean), best = z.length ? (c[4] ? Math.min : Math.max).apply(0, z) : null, mx = Math.max.apply(0, v.concat([1])), one = v.filter(function (x) { return x === best; }).length === 1; v.forEach(function (x, i) { if (one && x === best) win[i]++; }); return '<tr><th scope="row">' + c[1] + '</th>' + v.map(function (x) { var w = one && x === best; return '<td class="' + (w ? 'w' : '') + '"><b>' + (x ? nf(x, x < 10 && x % 1 ? 1 : 0) + ' ' + c[2] : 'нет') + '</b>' + (w && c[5] ? '<small>' + c[5] + '</small>' : '') + '<i style="--w:' + (x ? c[4] ? (best / x).toFixed(3) : (x / mx).toFixed(3) : 0) + '"></i></td>'; }).join('') + '</tr>'; }).join('');
    cmp.innerHTML = '<table class="ssd" style="--n:' + Q.length + '"><thead><tr><td></td>' + Q.map(function (p) { return '<th><a href="#p/' + p.id + '">' + X.pimg(p) + '<b>' + esc(K.name(p)) + '</b></a><small>рейтинг ' + K.br(p.g || p.h) + '</small><button type="button" class="ic" data-x="' + p.id + '" aria-label="Убрать ' + esc(K.name(p)) + '">' + X.I.x + '</button></th>'; }).join('') + '</tr></thead><tbody>' + R + '<tr class="g"><th scope="row">Порадует</th>' + Q.map(function (p) { return '<td>' + X.k(K.traits(p).good[0] || '') + '</td>'; }).join('') + '</tr><tr class="g"><th scope="row">Взбесит</th>' + Q.map(function (p) { return '<td>' + X.k(K.traits(p).bad[0] || '') + '</td>'; }).join('') + '</tr></tbody></table>';
  }
  function pick(i, v) { P = P.filter(function (z) { return z !== i; }); if (v) { P.push(i); if (P.length > 3) P.shift(); } url(); duel(); $$('[data-p]', tb).forEach(function (c) { var on = P.indexOf(c.dataset.p) >= 0; c.checked = on; c.closest('tr').classList.toggle('on', on); }); }
  tb.onclick = function (e) { var b = e.target.closest('button'); if (!b) return; if (b.dataset.more != null) { n += 80; draw(); return; } var k = b.dataset.k; if (!k) return; if (S.k === k) S.up = S.up ? 0 : 1; else { S.k = k; S.up = 0; } n = 40; draw(); var f = $('[data-k=' + k + ']', tb); if (f) f.focus({ preventScroll: true }); };
  tb.onchange = function (e) { if (e.target.dataset.p) { pick(e.target.dataset.p, e.target.checked); if (P.length > 1 && e.target.checked && cmp.getBoundingClientRect().top < 60) scrollTo({ top: scrollY + cmp.getBoundingClientRect().top - 90, behavior: 'smooth' }); } };
  cmp.onclick = function (e) { var b = e.target.closest('[data-x]'); if (b) pick(b.dataset.x, false); };
  $('input[type=search]', m).value = S.q; $('input[type=search]', m).oninput = function () { S.q = this.value; n = 40; draw(); };
  $$('select[data-k]', m).forEach(function (s) { s.value = S[s.dataset.k]; s.onchange = function () { S[s.dataset.k] = s.value; n = 40; draw(); }; });
  draw(); duel();
  return { t: 'Статистика' };
});
})();
