/* Страница машины. Слева модель и пять ракурсов, справа вкладки: короткая сводка, подвесы, радар, история.
   Нажал деталь на модели — её рассказ встаёт справа на место сводки */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc, nf = K.nf, pl = K.pl;
function wide() { return innerWidth >= 1000; }
function li(s) { return '<li>' + X.k(s) + '</li>'; }

/* место среди похожих по рейтингу: самолёт с самолётами, вертолёт с вертолётами */
function mates(p, k) { var H = !!K.heli(p); return K.P.filter(function (q) { return q !== p && !!K.heli(q) === H && Math.abs(q.h - p.h) <= (H ? 1.7 : 1) && q[k]; }); }
function place(p, k, low) { var L = mates(p, k); if (!p[k] || L.length < 5) return null; var b = L.filter(function (q) { return low ? q[k] > p[k] : q[k] < p[k]; }).length, e = L.filter(function (q) { return q[k] === p[k]; }).length; return (b + e / 2) / L.length; }
function word(v, L) { return v >= .9 ? L[0] : v >= .62 ? L[1] : v >= .38 ? L[2] : v >= .12 ? L[3] : L[4]; }
function bars(p) {
  var R = [['spd', 0, 'Скорость', nf(Math.round((p.spd || 0) / 10) * 10, 0) + ' км/ч', ['быстрее почти всех', 'быстрее многих', 'как у всех', 'медленнее многих', 'догонит почти любой']],
    ['turn', 1, 'Вираж', p.turn ? nf(p.turn, 0) + ' с на круг' : '', ['перекрутит почти любого', 'крутится лучше многих', 'как у всех', 'в карусель не лезь', 'разворачивается как автобус']],
    ['climb', 0, 'Набор высоты', p.climb ? nf(p.climb, p.climb < 10 ? 1 : 0) + ' м/с' : '', ['вверх уходит от всех', 'лезет бодро', 'как у всех', 'лезет неохотно', 'вверх почти не едет']]]
    .filter(function (q) { return !(K.heli(p) && q[0] === 'turn'); }).map(function (q) { var v = place(p, q[0], q[1]); return v == null ? '' : '<div class="vb" style="--v:' + Math.max(.03, Math.min(1, v)).toFixed(3) + '"><span>' + q[2] + '</span><b>' + q[3] + '</b><i></i><small>' + word(v, q[4]) + '</small></div>'; }).join('');
  return R ? '<div class="vbs">' + R + '</div><p class="cap">Полоска показывает место среди похожих по рейтингу машин с этого сайта.</p>' : '';
}
/* короткая игровая сводка: что это, чего ждать, как играть */
/* чем машина интересна: первое оружие из первого набора, на нём и урок */
function lead(p) {
  var D = window.START && START[p.id], w = D && D.t[0] && D.t[0].s[0] && D.t[0].s[0].w[0], S = K.sets(p), q; if (w) q = [w[1], D.t[0].s[0].w.reduce(function (s, z) { return s + (z[1] === w[1] ? z[2] : 0); }, 0)]; else if (S.length) { var z = K.sum(S[0])[0]; if (z) q = [z.i, z.q]; }
  if (!q || !K.A[q[0]]) return null; var a = K.A[q[0]], L = X.lesson(a, q[0], p, q[1]); return { h: L.h, t: L.on ? 'Урок: ' + (L.n || 'как бить') : 'Попробовать ' + K.nb(a.n), on: L.on };
}
function col(c, n, L) { return L.length ? '<div><h3 class="' + c + '">' + n + '</h3><ul>' + L.map(li).join('') + '</ul></div>' : ''; }
function sumH(p) {
  var x = K.tx(p), T = K.traits(p), W = p.w.length, s = K.sale(p), pr = K.price(p), E = (window.EXP || {})[p.id], Y = (window.BOY || {})[p.id], l = W ? lead(p) : null;
  return '<p class="vmo">' + x[1].replace(/ — /g, '\u00a0— ') + '</p>' + (x[2] ? '<p class="vbg">' + x[2] + '</p>' : '') +
    (E ? '<div class="vex"><h3>Чего ждать <i title="Моё мнение, не цифры игры">имхо</i></h3><p><b>Бери, если</b> ' + E[0] + '.</p><p><b>Пропусти, если</b> ' + E[1] + '.</p></div>' : '') +
    '<div class="vgb">' + col('ok', 'Порадует', T.good) + col('no', 'Взбесит', T.bad) + '</div>' +
    (Y ? '<div class="vst"><h3>Как пройдёт бой</h3><ol>' + Y.map(function (q) { return '<li><b>' + q[0] + '</b><p>' + X.k(q[1]) + '</p>' + (q[2] ? '<a class="lnk" href="' + q[2] + '">' + q[3] + '</a>' : '') + '</li>'; }).join('') + '</ol></div>' : x[3] ? '<div class="vho"><h3>Как играть</h3><p>' + X.k(x[3]) + '</p></div>' : '') +
    '<p class="cta">' + (W ? '<button type="button" class="btn a" data-go="set">Что повесить</button>' : '') + (l && !l.on ? '<a class="btn o" href="' + l.h + '">' + esc(l.t) + '</a>' : '<a class="btn o" href="' + (K.heli(p) ? '#l/heli' : '#l/fly/' + p.id) + '">Полетать</a>') + '</p>' +
    bars(p) + '<p class="vpr">' + (s ? '<b class="vsl">Скидка</b> ' : '') + pr[0] + (pr[1] ? ', ' + pr[1] : '') + '</p>';
}
/* то, что нужно только любопытным */
function histH(p) {
  var t = K.type(p), e = K.eng(p), f = K.firm(t.firm), nk = K.nick(p), kin = K.kin(p), fam = K.planesOf(t.firm).filter(function (q) { return q !== p && kin.indexOf(q) < 0; }).sort(function (a, b) { return Math.abs(a.h - p.h) - Math.abs(b.h - p.h); }), KL = kin.slice(0, 6), L = KL.concat(fam.slice(0, Math.max(0, 6 - KL.length)));
  return '<p class="vbg">' + t.hist + '</p><dl class="fx">' + [
    ['Почему ' + (nk ? nk.n : ''), nk && nk.w], ['Код НАТО', t.nato ? t.nato + ' <button type="button" class="tm q" data-w="nato" aria-label="Что такое код НАТО">?</button>' : ''], ['На заводе', t.idx], ['Фирма', f ? '<a class="lnk" href="#f/' + f.k + '">' + f.n + '</a>' : ''], ['Первый полёт', t.year], ['Двигатель', '<a class="lnk" href="#e/' + e.k + '">' + e.e[2] + (e.n > 1 ? ' ×' + e.n : '') + '</a>']
  ].filter(function (q) { return q[1]; }).map(function (q) { return '<div><dt>' + q[0] + '</dt><dd>' + q[1] + '</dd></div>'; }).join('') + '</dl>' + (f ? '<p class="vfm">' + f.t + '</p>' : '') +
    (L.length ? '<h3 class="vhq">Похожие</h3><div class="vkn">' + L.map(function (q) { return '<a href="#p/' + q.id + '">' + X.pimg(q) + '<b>' + esc(K.name(q)) + '</b><small>' + K.br(q.g || q.h) + '</small></a>'; }).join('') + '</div>' : '');
}
function radH(p) {
  var R = K.radar(p), Q = K.rwr(p), RD = K.rdr(p), QS = K.spo ? K.spo(p) : null, ra = RD ? '#r/' + RD.k + '/' + p.id : '#l/radar';
  return (R ? '<div class="vrd"><a class="cvl" href="' + ra + '" aria-label="Включить радар"><canvas class="sc" data-s="radar" width="640" height="640"></canvas></a><h2>' + R.n + '</h2>' + (RD ? '<p>' + RD.t + '</p>' : '') + R.L.map(function (l) { return '<p>' + X.k(l) + '</p>'; }).join('') + '<p class="cta"><a class="btn a" href="' + ra + '">Включить радар</a><a class="lnk" href="#l/radar">Как читать экран</a></p></div>' : '') +
    (Q ? '<div class="vrd"><a class="cvl" href="#s/' + p.id + '" aria-label="Включить СПО"><canvas class="sc" data-s="spo" width="640" height="640"></canvas></a><h2>' + (QS ? QS.n : 'СПО') + '</h2><p>СПО: слышит чужие радары и пищит.</p>' + Q.L.map(function (l) { return '<p>' + l + '</p>'; }).join('') + '<p class="cta"><a class="btn' + (R ? ' o' : ' a') + '" href="#s/' + p.id + '">Включить СПО</a><a class="lnk" href="#l/spo">Понять, кто пищит</a></p></div>' : '');
}
function gunsH(p) { return '<h2>Только своё</h2><p class="vbg">Под крыло ничего не вешается, бьёшь тем, что внутри.</p><div class="gw">' + K.guns(p).map(function (g) { return '<a class="cw" href="#w/' + encodeURIComponent('g:' + g.n) + '">' + X.wimg('g:' + g.n) + '<strong>' + esc(K.nb(g.n)) + (g.q > 1 ? ' ×' + g.q : '') + '</strong><small>' + nf(g.i.c) + ' мм' + (g.mg ? ', пулемёт' : '') + '</small></a>'; }).join('') + '</div>'; }

X.route('p', function (a, m) {
  var z = a.split('/'), id = z[0], p = K.by[id]; if (!p) { location.hash = '#planes'; return; } X.seen(id);
  var W = p.w.length, S = K.sets(p), nt = (window.GUIDE && GUIDE.notes || {})[id] || {}, T = [['info', 'Сводка']]; if (W || p.guns.length) T.push(['set', W ? 'Подвесы' : 'Оружие']); if (K.radar(p) || K.rwr(p)) T.push(['eye', 'Радар']); T.push(['hist', 'История']);
  var tab = T.some(function (q) { return q[0] === z[1]; }) ? z[1] : 'info', bay = null, sc = null, vw = null, V = X.views(p), done = {};
  var R = X.el('<div class="vx" data-tab="' + tab + '"><div class="vxl"></div><div class="vxr"><div class="vxt" role="tablist" aria-label="О машине">' + T.map(function (q) { return '<button type="button" role="tab" id="t-' + q[0] + '" aria-controls="vxp" data-k="' + q[0] + '" aria-selected="' + (q[0] === tab) + '">' + q[1] + '</button>'; }).join('') + '</div><div class="vxc" hidden></div><div class="vxp" id="vxp" role="tabpanel">' + T.map(function (q) { return '<div class="vp-' + q[0] + '"' + (q[0] === tab ? '' : ' hidden') + '></div>'; }).join('') + '</div></div></div>');
  m.appendChild(R); var L = $('.vxl', R), C = $('.vxc', R), P = $('.vxp', R), tabs = $('.vxt', R);
  var st = X.vstage(L, p, { hang: function (i) { go('set'); if (bay) bay.hang(i); }, sink: function (el) {
    if (!el) { C.hidden = true; C.textContent = ''; P.hidden = false; tabs.classList.remove('vbk'); return true; }
    if (!wide() || tab === 'set') return false; C.textContent = ''; C.appendChild(el); C.hidden = false; P.hidden = true; tabs.classList.add('vbk'); top(); return true;
  } });
  /* пять ракурсов вместо прокрутки */
  var vb = X.el('<div class="vxv" role="group" aria-label="С какой стороны смотреть">' + V.map(function (q) { return '<button type="button" data-v="' + q[0] + '" aria-pressed="false">' + q[1] + '</button>'; }).join('') + '</div>'), vc = X.el('<div class="vxq" aria-live="polite"></div>'); st.el.appendChild(vb); st.el.appendChild(vc);
  function eng(v) { var q = st.api(); if (q && q.can && q.can('eng')) q.act('eng', v); }
  function see(k) { var q = st.api(); if (!q) return; var o = V.filter(function (y) { return y[0] === k; })[0]; if (vw === k || !o) { if (vw === 'b' || vw === 'f') eng(0); vw = null; q.focus(null); q.view(.62, .2, 1); } else { if (vw) eng(0); vw = k; q.focus(null); q.view(o[2], o[3], 1); if (o[5]) eng(1); } mark(); }
  function mark() { $$('button', vb).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === vw); }); var o = V.filter(function (y) { return y[0] === vw; })[0], n = o && o[4]; vc.classList.toggle('on', !!n); if (n) vc.innerHTML = '<b>' + (o[6] ? '<u>' + o[6] + '</u>' : '') + String(n[0]).replace(/[\u00a0 ]/g, '\u2005') + '<i>' + n[1] + '</i></b><p>' + n[2] + '</p>'; }
  vb.onclick = function (e) { var b = e.target.closest('button'); if (b) { st.set('paint'); see(b.dataset.v); } };
  L.addEventListener('pointerdown', function (e) { if (vw && e.target.closest('.stg') && !e.target.closest('button')) { if (V.some(function (o) { return o[0] === vw && o[5]; })) eng(0); vw = null; mark(); } });
  function top() { var y = R.getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hd')) || 0; if (wide() ? scrollY > y : false) scrollTo({ top: y }); else if (!wide()) { var r = tabs.getBoundingClientRect().top; if (r <= 62) { var y2 = $('.vxr', R).getBoundingClientRect().top + scrollY - 60; if (scrollY > y2) scrollTo({ top: y2 }); } } }
  function fill(k) {
    if (done[k]) return; done[k] = 1; var b = $('.vp-' + k, P);
    if (k === 'set' && W) { bay = X.bay({ l: L, r: b, top: top }, p, S, nt); return; }
    b.setAttribute('data-t', ''); b.innerHTML = k === 'info' ? sumH(p) : k === 'eye' ? radH(p) : k === 'hist' ? histH(p) : gunsH(p); X.terms(P); if (k === 'eye' && X.scopes) sc = X.scopes(b, p);
  }
  function go(k, quiet) {
    var q = st.api(); if (q && q.sel) { q.focus(null); } var cx = $('.prt .x', R); if (cx) cx.click();
    if (k === tab && !quiet) { top(); return; } tab = k; R.dataset.tab = k; $$('button', tabs).forEach(function (b) { b.setAttribute('aria-selected', b.dataset.k === k); b.tabIndex = b.dataset.k === k ? 0 : -1; }); $$('.vxp>div', R).forEach(function (d) { d.hidden = d.className !== 'vp-' + k; }); fill(k); if (!quiet) { X.set('p/' + id + (k === 'info' ? '' : '/' + k)); top(); }
  }
  tabs.onclick = function (e) { var b = e.target.closest('button'); if (b) go(b.dataset.k); };
  tabs.onkeydown = function (e) { var d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; e.preventDefault(); var i = T.findIndex(function (q) { return q[0] === tab; }); go(T[(i + d + T.length) % T.length][0]); $('[aria-selected=true]', tabs).focus(); };
  R.addEventListener('click', function (e) { var b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
  go(tab, 1);
  return { t: p.n, off: function () { st.off(); if (bay) bay.off(); if (sc) sc(); } };
});
})();
