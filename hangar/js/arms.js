/* Оружие: список по группам, страница ракеты / бомбы / пушки, цели «куда бить» */
(function () {
'use strict';
var $ = X.$, $$ = X.$$, esc = X.esc, nf = K.nf, pl = K.pl;
var TG = [['tank', 'Танк', ['cam', 'las', 'gb', 'rk', 'bomb', 'gun', 'cl']], ['aaa', 'Зенитку', ['arm', 'cam', 'gb', 'fire']], ['air', 'Самолёт', ['ir', 'rad', 'gun']], ['base', 'Базу', ['fire', 'bomb']], ['ship', 'Корабль', ['ash', 'tp', 'bomb']]];
var WV = { tank: [['t72', 'Т‑72'], ['leo', 'Леопард 2'], ['abrams', 'Абрамс']], aaa: [['pantsir', 'Панцирь‑С1'], ['tung', 'Тунгуска']] };
var TL = { tank: 'Лучше всего камера: показал танк, пустил, ушёл. Дальше по списку удобство падает, а веселье растёт.', aaa: 'Она первая тебя увидит и первая услышит. Бей издалека или заставь её выключиться.', air: 'Вблизи тепловая, издалека радарная, в упор пушка.', base: 'База не прячется и не стреляет. Привёз побольше огня, сбросил, уехал.', ship: 'Корабли любят торпеды и ракеты, которые крадутся над водой.' };
var val = function (a) { var k = a.k; return k === 'ir' ? (a.front || 0) / 100 + (a.G || 0) : k === 'arh' ? 500 + (a.G || 0) * 5 + (a.d || 0) / 5000 : k === 'sarh' ? (a.d || 0) / 2000 + (a.G || 0) : k === 'agt' || k === 'agi' ? (a.see || 0) * 10 + (a.sur || 0) + (k === 'agi' ? 60 : 0) : k === 'gbt' ? 80 + (a.see || 0) * 6 : k === 'gbl' ? 60 + (a.see || 0) * 4 : k === 'gbs' ? 50 : k === 'agl' ? 60 + (a.d || 0) / 1000 : k === 'beam' ? 90 + (a.d || 0) / 1000 : k === 'arm' ? K.hears(a).length * 40 + (a.d || 0) / 5000 : k === 'rk' ? (a.C >= 112 ? 200 : 0) + (a.pen || 0) / 3 + (a.C || 0) / 4 : k === 'bm' || k === 'np' ? (a.bd || 0) * 100 : (a.m || 0) / 10 + (a.d || 0) / 1000; };
var GUNS = null;
function guns() { return GUNS = GUNS || Object.keys(GUN.G).map(function (n) { var u = K.P.filter(function (p) { return p.guns.some(function (g) { return g[0] === n; }); }); return { i: 'g:' + n, n: n, q: GUN.info(n), u: u }; }).filter(function (g) { return g.u.length; }).sort(function (a, b) { var s = function (g) { return g.q.t === 'mg' ? g.q.c / 100 : { gat: 60, two: 50, one: 45, rev: 40 }[g.q.t] || 10 + g.q.c / 10; }; return s(b) - s(a); }); }
var GTN = { mg: 'пулемёт', can: 'автоматическая пушка', sp: 'автоматическая пушка', rev: 'револьверная', gat: 'гатлинг', two: 'двухствольная', one: 'автоматическая пушка', big: 'крупная пушка' };
function gc(g) { return '<a class="cw" href="#w/' + encodeURIComponent(g.i) + '">' + X.wimg(g.i) + '<strong>' + esc(K.nb(g.n)) + '</strong><small>' + nf(g.q.c) + ' мм, ' + GTN[g.q.t] + '</small></a>'; }
var cur = 'tank';

X.route('arms', function (a, m) {
  if (TG.some(function (t) { return t[0] === a; })) cur = a;
  m.innerHTML = '<div class="wrap sec" style="padding-bottom:0"><h1>Оружие</h1><p class="lead" style="margin-top:20px">Кого бьём?</p><div class="tg" style="margin-top:14px"></div><p class="lead tl" style="margin-top:28px" data-t></p><p class="wvl"></p></div><div class="gs"></div>';
  $('.tg', m).appendChild(X.seg(TG.map(function (t) { return [t[0], t[1]]; }), cur, draw, 'Кого бьём'));
  function draw(t) {
    cur = t; var T = TG.filter(function (q) { return q[0] === t; })[0]; $('.tl', m).innerHTML = TL[t]; $('.wvl', m).innerHTML = WV[t] ? 'Куда целиться: ' + WV[t].map(function (v) { return '<a class="lnk" href="#v/' + v[0] + '">' + v[1] + '</a>'; }).join(' ') : '';
    var bx = $('.gs', m);
    bx.innerHTML = T[2].map(function (k, n) {
      var g = AG.filter(function (q) { return q[0] === k; })[0], L = k === 'gun' ? guns() : K.A.map(function (q, i) { return { i: i, a: q }; }).filter(function (q) { return g[1].indexOf(q.a.k) >= 0; }).sort(function (x, y) { return val(y.a) - val(x.a); }), cards = L.map(function (q) { return k === 'gun' ? gc(q) : X.cw(q.i, q.a); });
      return '<section class="sec gr" id="g-' + k + '"><div class="wrap"><div class="gh rv" data-t><div><h2>' + g[2] + '</h2><p class="gsb">' + g[3] + '</p><p>' + g[4] + '</p></div><ol class="stp">' + g[5].map(function (s) { return '<li>' + X.k(s) + '</li>'; }).join('') + '</ol></div><p class="df rv" data-t><b>Чем отличаются.</b> ' + g[6] + '</p><div class="gw rv">' + cards.join('') + '</div></div></section>';
    }).join('');
    $$('.gw', bx).forEach(function (g) { X.rows(g, function (c) { return c > 3 ? 1 : 2; }); });
    X.terms(bx); X.reveal(bx); X.set('arms/' + t);
  }
  draw(cur);
  return { t: 'Оружие' };
});

/* шкала дальностей: где берёт танк, где точку, откуда бить */
function scale(a) {
  var k = a.k, L = [], mx, from = K.from(a), r = [];
  if (/^(agt|agi|gbt)$/.test(k)) { if (a.see) L.push([a.see, 'Танк или зенитка', 'цепляется за саму машину, даже если та едет', 'ac']); if (a.sur > a.see) L.push([a.sur, 'Точка на земле', 'запоминает место: база или тот, кто стоит', 'te']); }
  else if (k === 'ash') { if (a.see) L.push([a.see, 'Свой радар', 'включает его на последних километрах', 'ac']); }
  else if (/^(agl|gbl)$/.test(k)) { if (a.see) L.push([a.see, 'Видит лазер', 'с этого расстояния ловит пятно', 'ac']); }
  else if (k === 'arm') { if (a.see) L.push([Math.min(a.see, a.d / 1000), 'Слышит радар', '', 'ac']); }
  if (a.d && k !== 'gbt' && k !== 'gbl' && k !== 'rk' && !/^(ir|sarh|arh|cmd_aa)$/.test(k)) L.push([a.d / 1000, 'Долетает', 'по паспорту, на высоте', 'gr']);
  if (k === 'ir') { L.push([(a.rear || 0) / 1000, 'Сзади', 'видит горячее сопло', 'ac']); if (a.front > 1500) L.push([a.front / 1000, 'Спереди', 'видит нагретую кожу и нос', 'te']); }
  if (k === 'arh' && a.see) L.push([a.see, 'Свой радар', 'дальше ты ей не нужен', 'ac']); if (/^(sarh|arh)$/.test(k) && a.d) L.push([a.d / 1000, 'Паспорт', 'на большой высоте навстречу', 'gr']);
  if (!L.length) return ''; mx = Math.max.apply(0, L.map(function (q) { return q[0]; })); if (from) mx = Math.max(mx, from);
  var lg = mx > 45, P = function (v) { return lg ? Math.log(1 + v) / Math.log(1 + mx) * 100 : v / mx * 100; };
  L.sort(function (x, y) { return y[0] - x[0]; });
  return '<div class="rng">' + L.map(function (q) { return '<div class="r ' + q[3] + '"><div class="b" style="width:' + P(q[0]).toFixed(1) + '%"></div><p><b>' + nf(q[0]) + ' км</b> ' + q[1] + (q[2] ? '<span>' + q[2] + '</span>' : '') + '</p></div>'; }).join('') + (from && !/^(ir|sarh|arh)$/.test(k) ? '<div class="r go"><div class="b" style="width:' + P(from).toFixed(1) + '%"></div><p><b>' + nf(from) + ' км</b> Бей отсюда<span>ближе не надо, дальше труднее</span></p></div>' : '') + '</div>';
}
var RT = { ir: 'С какого расстояния видит', sarh: 'Как далеко', arh: 'Как далеко', arm: 'Как далеко слышит' };

/* числа */
function facts(a, F) {
  var k = a.k, L = [];
  if (F) L.push(['Кто сделал', F[2]], typeof F[3] === 'number' ? ['Первая такая', F[3] + ' год'] : ['Год', F[3]]);
  L.push(['Вес', a.m ? nf(a.m, 0) + ' кг' : ''], ['Размер', a.L ? nf(a.L, 2) + ' м, калибр ' + nf(a.C, 0) + ' мм' : a.C ? 'калибр ' + nf(a.C, 0) + ' мм' : '']);
  if (a.e && k !== 'np' && k !== 'cl') L.push(['Взрывчатка', nf(a.e) + ' кг']); if (k === 'np') L.push(['Огнесмесь', nf(a.e || a.m, 0) + ' кг']);
  if (a.pen >= 60) L.push(['Пробивает', nf(a.pen, 0) + ' мм']); if (a.V) L.push(['Скорость', nf(a.V) + ' Маха']); if (a.G) L.push(['Поворот', nf(a.G, 0) + 'g']);
  if (a.T && a.T < 60) L.push(['Мотор горит', nf(a.T) + ' с']); if (a.ang && /^(ir|agt|agi)$/.test(k)) L.push(['Смотрит вбок', '±' + a.ang + '°']);
  if (a.bd && /^(bm|np|gb.)$/.test(k)) L.push(['На одну базу', 'примерно ' + K.need(a) + ' ' + pl(K.need(a), 'штука', 'штуки', 'штук')]);
  return L.filter(function (q) { return q[1]; });
}
/* насколько рядом надо положить */
function near(a) { if (!/^(bm|gb.|rk|ag.|beam|cmd)$/.test(a.k) || !a.e) return ''; var e = a.e, r = e >= 400 ? 12 : e >= 200 ? 8 : e >= 85 ? 5 : e >= 40 ? 3 : e >= 20 ? 1.5 : 0; return r ? 'Танк ломает, если упала не дальше ' + nf(r) + ' ' + (r % 1 ? 'метра' : pl(r, 'метра', 'метров', 'метров')) + '.' : 'Нужно прямое попадание, лучше в крышу.'; }

X.route('w', function (id, m) {
  if (id.indexOf('g:') === 0) return gunPage(id.slice(2), m);
  var i = +id, a = K.A[i]; if (!a) { location.hash = '#arms'; return; }
  var g = AGOF(a.k), F = AFOF(a), U = K.P.filter(function (p) { return p.w.some(function (w) { return w[0] === i; }); }).sort(function (x, y) { return (y.prem - x.prem) || (y.g || y.h) - (x.g || x.h); }), sib = K.A.map(function (q, j) { return { i: j, a: q }; }).filter(function (q) { return q.i !== i && q.a.k === a.k; }).sort(function (x, y) { return Math.abs(val(x.a) - val(a)) - Math.abs(val(y.a) - val(a)); }), seen = {}, near3 = sib.filter(function (q) { var f = AFOF(q.a), z = f && f[2] + f[3]; if (seen[z]) return false; seen[z] = 1; return true; }).slice(0, 3);
  var st = X.stage(m, { title: esc(K.nb(a.n)), alt: a.n, sub: [g[2], F && F[2], F && typeof F[3] === 'string' ? F[3] : ''].filter(Boolean).join(', '), part: function (k, s) { return [s.t, '<p>' + (s.d || '') + '</p>', '']; }, modes: [['paint', 'Краска'], ['ink', 'Чертёж'], ['cut', 'Вырез'], ['xray', 'Рентген'], ['explode', 'По частям']],
    make: function (el, o) { return X.three().then(function () { if (!el.isConnected) return null; return V3D.mount(el, { make: ORD.make(a), onpick: o.onpick, top: o.top, bot: o.bot, side: X.edge(), az: 1.05, el: .22, pad: 1.4 }); }); }, start: 'cut', wait: 1700 });
  $('.st1', m).appendChild(X.el('<p class="go1"><a class="btn a" href="' + X.lesson(a, i).h + '">Попробовать</a></p>'));
  var sc = scale(a), n = near(a);
  m.appendChild(X.el('<section class="sec"><div class="wrap"><div class="who"><div class="rv" data-t><p class="big">' + (F ? F[4] : g[4]) + '</p>' + (n ? '<p>' + n + '</p>' : '') + (a.bd && /^(np|bm)$/.test(a.k) ? '<p>По базе бьёт на ' + nf(a.bd, 2) + ' т, если считать в тротиле. База на высоких рангах держит примерно три с половиной' + (a.k === 'np' ? ': огонь для баз лучшее, что есть' : '') + '.</p>' : '') + '</div><dl class="fx rv" style="--i:1">' + facts(a, F).map(function (q) { return '<div><dt>' + q[0] + '</dt><dd>' + q[1] + '</dd></div>'; }).join('') + '</dl></div></div></section>'));
  m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><div class="hw">' + (sc ? '<div class="rv" data-t><h2>' + (RT[a.k] || 'С какого расстояния') + '</h2>' + sc + '</div>' : '') + '<div class="rv" data-t style="--i:1"><h2>Как попасть</h2><ol class="stp" style="margin-top:28px">' + K.steps(a, null).map(function (q) { return '<li>' + X.k(q) + '</li>'; }).join('') + '</ol><p style="margin-left:50px"><a class="btn a" href="' + X.lesson(a, i).h + '">Попробовать</a></p></div></div></div></section>'));
  var ey = X.eye && /^(agt|agi|gbt|agl|gbl)$/.test(a.k) ? X.eye(m, a) : null, zf = /^(ir|sarh|arh)$/.test(a.k) ? X.fireBlock(m, i) : null;
  if (near3.length) m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Чем отличается от похожих</h2><div class="cmp rv" role="region" tabindex="0" aria-label="Сравнение">' + cmp([{ i: i, a: a }].concat(near3)) + '</div><p class="lead rv" style="margin-top:26px" data-t>' + g[6] + '</p></div></section>'));
  if (U.length) m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Кто её носит</h2><div class="gp">' + U.slice(0, 12).map(X.cp).join('') + '</div></div></section>'));
  return { t: a.n, off: function () { st.off(); if (ey) ey(); if (zf) zf.off(); } };
});
/* рассмотреть любое оружие, не уходя со страницы */
X.look3 = function (i, o) {
  o = o || {}; var a = K.A[i], g = AGOF(a.k), F = AFOF(a), back = document.activeElement, bx = X.el('<div class="wv" role="dialog" aria-modal="true" aria-label="' + esc(a.n) + '"><button type="button" class="ic wx" aria-label="Закрыть">' + X.I.x + '</button><div class="wi" data-t><p>' + (F ? F[4] : g[4]) + '</p><dl class="kv">' + [['Весит', nf(a.m, 0) + ' кг'], ['Взрывчатка', a.e ? nf(a.e, 1) + ' кг' : ''], ['Длина', a.L ? nf(a.L, 1) + ' м' : ''], ['Как бьёт', K.short(a)]].filter(function (q) { return q[1]; }).map(function (q) { return '<dt>' + q[0] + '</dt><dd>' + q[1] + '</dd>'; }).join('') + '</dl><p class="cta">' + (function () { var z = X.lesson(a, i, o.p, o.q); return '<a class="btn a sml" href="' + z.h + '">' + (z.on ? 'Пример на ' + esc(z.on) : 'Попробовать') + '</a>'; })() + (o.hang ? '<button type="button" class="btn o sml" data-hang>Повесить</button>' : '') + '<a class="lnk" href="#w/' + i + '">Вся история</a></p></div></div>');
  document.body.appendChild(bx); document.documentElement.classList.add('lock');
  var st = X.stage(bx, { title: esc(K.nb(a.n)), alt: a.n, sub: [g[2], F && F[2]].filter(Boolean).join(', '), part: function (k, s) { return [s.t, '<p>' + (s.d || '') + '</p>', '']; }, modes: [['paint', 'Краска'], ['ink', 'Чертёж'], ['cut', 'Вырез'], ['xray', 'Рентген'], ['explode', 'По частям']], make: function (el, q) { return X.three().then(function () { if (!el.isConnected) return null; return V3D.mount(el, { make: ORD.make(a), onpick: q.onpick, top: q.top, bot: q.bot, side: innerWidth < 720 ? X.edge() : X.edge() + 20, az: 1.05, el: .22, pad: innerWidth < 1100 && innerWidth > 719 ? 1.75 : 1.4 }); }); }, start: 'cut', wait: 1700 });
  function shut() { removeEventListener('keydown', key, true); removeEventListener('hashchange', shut); st.off(); bx.remove(); document.documentElement.classList.remove('lock'); if (o.off) o.off(); if (back && back.focus) back.focus({ preventScroll: true }); }
  function key(e) { if (e.key === 'Escape') { e.stopPropagation(); shut(); } } addEventListener('keydown', key, true); addEventListener('hashchange', shut);
  bx.onclick = function (e) { if (e.target.closest('.wx')) shut(); else if (e.target.closest('[data-hang]')) { shut(); o.hang(); } }; $('.wx', bx).focus({ preventScroll: true });
};
/* таблица сравнения с полосками */
function cmp(L) {
  var k = L[0].a.k, R = [];
  var add = function (n, f, u, d, lo) { var v = L.map(function (q) { return +f(q.a) || 0; }), mx = Math.max.apply(0, v); if (!mx || v.every(function (x) { return x === v[0]; }) && R.length > 3) return; R.push('<tr><th scope="row">' + n + '</th>' + v.map(function (x) { return '<td><span class="bb"><i style="width:' + (x / mx * 100).toFixed(0) + '%"></i></span>' + (x ? nf(x, d == null ? 1 : d) + ' ' + u : 'нет') + '</td>'; }).join('') + '</tr>'); };
  if (k === 'ir') { add('Захват сзади', function (a) { return a.rear / 1000; }, 'км'); add('Захват в лоб', function (a) { return a.front > 1500 ? a.front / 1000 : 0; }, 'км'); }
  if (/^(agt|agi|gbt|agl|gbl)$/.test(k)) add('Захват танка', function (a) { return a.see; }, 'км'); if (/^(agt|agi|gbt)$/.test(k)) add('Захват точки', function (a) { return a.sur; }, 'км');
  if (k === 'arm') add('Сколько зениток слышит', function (a) { return K.hears(a).length; }, '', 0); if (/^(sarh|arh|ir)$/.test(k)) add('Поворот', function (a) { return a.G; }, 'g', 0);
  if (/^(sarh|arh|ag.|beam|cmd|arm|ash)$/.test(k)) add('Дальность', function (a) { return a.d / 1000; }, 'км', 0); add('Скорость', function (a) { return a.V; }, 'Маха'); if (k === 'rk' || k === 'cmd') add('Пробивает', function (a) { return a.pen; }, 'мм', 0);
  add('Взрывчатка', function (a) { return a.e; }, 'кг'); if (/^(bm|np|gb.)$/.test(k)) add('Урон по базе', function (a) { return a.bd; }, 'т', 2); add('Вес', function (a) { return a.m; }, 'кг', 0);
  return '<table><thead><tr><td></td>' + L.map(function (q, j) { return '<th scope="col"><a href="#w/' + q.i + '">' + X.wimg(q.i) + '<span>' + esc(K.nb(q.a.n)) + '</span></a></th>'; }).join('') + '</tr></thead><tbody>' + R.join('') + '</tbody></table>';
}

/* пушка */
/* выстрел по шагам: подписи загораются вместе с пушкой в разрезе */
function shotRow(m, st, q) {
  var S = GUN.ST(q.t), s = X.el('<section class="sec gst" style="padding-top:0"><div class="wrap"><h2 class="rv">Как патрон попадает в ствол</h2><ol class="gss rv">' + S.map(function (z, i) { return '<li><i>' + (i + 1) + '</i><strong>' + z[0] + '</strong><p>' + z[1] + '</p></li>'; }).join('') + '</ol><p style="margin-top:26px"><button type="button" class="btn">Показать в разрезе</button></p></div></section>'), L = X.$$('li', s), last = -1, row;
  m.appendChild(s); var stg = X.$('.st1', m); if (stg) { row = X.el('<ol class="gsr" aria-hidden="true">' + S.map(function (z) { return '<li>' + z[0] + '</li>'; }).join('') + '</ol>'); stg.appendChild(row); }
  X.$('.btn', s).onclick = function () { if (st.set) st.set('cut'); scrollTo({ top: 0, behavior: 'smooth' }); };
  var id = setInterval(function () { if (!s.isConnected) { clearInterval(id); return; } var a = st.api && st.api(), c = a && a.made && a.made.cy, on = !!(c && c.slow > .5), ph = on ? c.ph : -1; if (row) row.classList.toggle('on', on); if (ph === last) return; last = ph; [L, row ? X.$$('li', row) : []].forEach(function (Q) { Q.forEach(function (e, i) { e.classList.toggle('on', i === ph); }); }); }, 90);
}
/* сколько патронов и у кого: первые три машины, у которых пушка своя */
function ammoT(n, U) { var L = U.slice().sort(function (a, b) { return K.name(a).length - K.name(b).length; }).map(function (p) { var q = (window.AMMO || {})[p.id]; return q && q[n] ? [K.name(p), q[n][0]] : null; }).filter(Boolean), seen = {}; return L.filter(function (z) { if (seen[z[1]]) return false; seen[z[1]] = 1; return true; }).slice(0, 3).map(function (z) { return nf(z[1], 0) + ' на ' + esc(z[0]); }).join(', '); }
function gunPage(n, m) {
  var q = GUN.G[n] && GUN.info(n); if (!q) { location.hash = '#arms/air'; return; }
  var U = K.P.filter(function (p) { return p.guns.some(function (g) { return g[0] === n; }); }).sort(function (x, y) { return (y.g || y.h) - (x.g || x.h); }), a = { k: 'gun', n: n, mg: q.t === 'mg' }, tx = (window.GF || {})[n];
  var st = X.stage(m, { title: esc(K.nb(n)), alt: n, sub: nf(q.c) + ' мм, ' + GTN[q.t], modes: [['paint', 'Краска'], ['ink', 'Чертёж'], ['cut', 'Вырез'], ['xray', 'Рентген'], ['explode', 'По частям']], part: function (k, s) { return [s.t, '<p>' + (s.d || '') + '</p>', '']; },
    make: function (el, o) { return X.three().then(function () { if (!el.isConnected) return null; return V3D.mount(el, { make: ORD.make(a), onpick: o.onpick, top: o.top, bot: o.bot, side: X.edge(), az: 1.05, el: .24, pad: 1.4 }); }); }, start: 'cut', wait: 1700 });
  m.appendChild(X.el('<section class="sec"><div class="wrap"><div class="who"><div class="rv" data-t><p class="big">' + (tx ? tx[0] : X.gunText({ i: q })) + '</p>' + (tx ? '<p>' + X.gunText({ i: q }) + '</p>' : '') + '</div><dl class="fx rv" style="--i:1">' + [['Калибр', nf(q.c) + ' мм'], ['Длина', nf(q.L, 2) + ' м'], ['Темп', tx && tx[1] ? nf(Math.round(tx[1] / 10) * 10, 0) + ' в минуту' : ''], ['Стволов', q.t === 'gat' ? '' : q.t === 'two' ? '2' : ''], ['Патрон', GUN.MK[n] && GUN.MK[n][1] || ''], ['Патронов в игре', ammoT(n, U)], ['Кто сделал', GUN.MK[n] && GUN.MK[n][0] || ''], ['Снаряды делает', GUN.MK[n] && GUN.MK[n][2] || ''], ['Откуда', tx && (GUN.MK[n] && GUN.MK[n][0] ? tx[2].split(',')[0] : tx[2]) || '']].filter(function (z) { return z[1]; }).map(function (z) { return '<div><dt>' + z[0] + '</dt><dd>' + z[1] + '</dd></div>'; }).join('') + '</dl></div></div></section>'));
  $('.st1', m).appendChild(X.el('<p class="go1"><a class="btn a" href="#l/guns">Попробовать</a></p>'));
  shotRow(m, st, q);
  m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap" data-t><h2 class="rv">Как попасть</h2><ol class="stp" style="margin-top:28px;max-width:44em">' + K.steps(a, null).map(function (z) { return '<li>' + X.k(z) + '</li>'; }).join('') + '</ol><p style="margin-left:50px"><a class="btn a" href="#l/guns">Попробовать</a></p></div></section>'));
  if (U.length) m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Кто с ней летает</h2><div class="gp">' + U.slice(0, 12).map(X.cp).join('') + '</div></div></section>'));
  return { t: n, off: st.off };
}

/* цели: где у танка слабо */
X.route('v', function (k, m) {
  var N = { t72: 'Т‑72', leo: 'Леопард 2', abrams: 'Абрамс', pantsir: 'Панцирь‑С1', tung: 'Тунгуска' }; if (!N[k]) k = 't72';
  var st = X.stage(m, { title: N[k], alt: N[k], sub: 'Куда бить с воздуха', part: function (q, s) { return [s.t, '<p>' + (s.d || '') + '</p>', '']; }, modes: [['paint', 'Краска'], ['ink', 'Чертёж'], ['cut', 'Вырез'], ['xray', 'Рентген']],
    make: function (el, o) { el.classList.add('wait'); return X.three().then(function () { return X.js('js/tank.js'); }).then(function () { if (!el.isConnected) return null; return TANK.mount(el, k, { onpick: o.onpick, top: o.top, bot: o.bot, side: X.edge() }); }); } });
  var Z = {
    t72: ['Самый частый гость на поле. Лоб крепкий, крыша нет.', ['<b>Сверху в середину башни.</b> Под экипажем кругом стоят 22 снаряда. Взрываются разом, и башня улетает.', '<b>Сверху в корму.</b> Над мотором всего 20 миллиметров, их берёт любая авиапушка с пикирования.', '<b>Сбоку под башню.</b> Там те же снаряды, а борт тонкий.'], [283, 450, 126, 56]],
    leo: ['Клинья на башне держат всё, что прилетает спереди. Поэтому заходи сбоку или сверху.', ['<b>Перёд корпуса, слева от механика.</b> 27 снарядов без защиты. Попал туда — танка нет.', '<b>Сверху в корму.</b> Над мотором решётки вентиляторов, под ними почти нет брони.', '<b>Сверху в башню.</b> Крыша тонкая, под ней трое.'], [126, 283, 253, 57]],
    abrams: ['Снаряды у него за стальной дверью в корме башни. Взорвал их — танк поедет дальше. Нужны люди или мотор.', ['<b>Сверху в середину башни.</b> Трое сидят в кучке, одна ракета кладёт всех.', '<b>Сверху в корму.</b> Там газовая турбина. Горячая, как у вертолёта: ракета с тепловым глазом видит её издалека.', '<b>По задней части башни не бей.</b> Взрыв уйдёт вверх, экипаж останется жив.'], [126, 283, 449, 57]],
    pantsir: ['Достаёт на 20 километров. Пока он жив, летать по полю нельзя, поэтому его снимают первым.', ['<b>Издалека по радару.</b> Противорадиолокационная ракета летит прямо на его антенну.', '<b>Из‑за холма.</b> Ракету он ведёт сам и должен тебя видеть. Спрятался — потерял.', '<b>Броня только от пуль.</b> Хватит и близкого взрыва, попадать точно не обязательно.'], [358, 284, 253, 126]],
    tung: ['Ракеты на восемь километров, пушки на четыре. Дальше восьми она тебя не достанет.', ['<b>С девяти километров ракетой с камерой.</b> Пустил и отвернул, ответить ей нечем.', '<b>В мотор сзади.</b> Он горячий, тепловой глаз цепляется именно за него.', '<b>Резко меняй курс, если она пустила.</b> Наводчик держит крест руками и не успевает.'], [283, 126, 253, 358]] }[k];
  m.appendChild(X.el('<section class="sec"><div class="wrap"><div class="hw"><div class="rv" data-t><h2>Куда бить</h2><p class="lead" style="margin-top:18px">' + Z[0] + '</p></div><ol class="stp rv" style="--i:1" data-t>' + Z[1].map(function (q) { return '<li>' + q + '</li>'; }).join('') + '</ol></div></div></section>'));
  m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Чем бить</h2><div class="gw" style="margin-top:28px">' + Z[2].map(function (i) { return X.cw(i, K.A[i]); }).join('') + '</div></div></section>'));
  m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2>Другие цели</h2><div class="go" style="margin-top:26px"></div></div></section>'));
  $('.go', m).appendChild(X.seg(Object.keys(N).map(function (q) { return [q, N[q]]; }), k, function (v) { location.hash = '#v/' + v; }, 'Цель'));
  return { t: N[k], off: st.off };
});
})();
