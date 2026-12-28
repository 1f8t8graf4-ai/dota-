/* Комплекты «Начни тут»: лежат в data/start.js, проверены tools/start.py. Показывает их вкладка «Подвесы» (bay.js) */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc;
var I = { who: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.500"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>', when: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>', fear: '<path d="M12 4 2.800 19.500h18.400zM12 10v4.500M12 17.200v.1"/>', open: '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.500-2"/>' };
function ic(k) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + I[k] + '</svg>'; }
X.hasStart = function (p) { return !!(window.START && START[p.id]); };
/* как назвать набор: одинаково в карточке и у самолёта */
X.kitTab = function (p, q) { var r = ''; START[p.id].t.forEach(function (t) { var i = t.s.indexOf(q); if (i >= 0) r = t.s.length < 2 ? 'Один разумный вариант' : i === 0 ? 'Проще освоить' : q.h ? 'Сложнее' : !q.need && !p.prem ? 'Доступно сразу' : 'Ещё вариант'; }); return r; };
/* куски рассказа о комплекте: что открыть, кого и когда бить, чего бояться, чего не брать */
X.kitNeed = function (s) { return '<p class="ndo' + (s.need ? '' : ' y') + '">' + ic('open') + (s.need ? 'Нужно открыть: ' + esc(s.need) : 'Открыто сразу после покупки') + '</p>'; };
X.kitRisk = function (s) { return '<ul class="stf"><li>' + ic('who') + '<p>' + X.k(esc(s.who)) + '</p></li><li>' + ic('when') + '<p>' + X.k(esc(s.when)) + '</p></li><li class="w">' + ic('fear') + '<p>' + X.k(esc(s.fear)) + '</p></li>' + (s.swap ? '<li>' + ic('open') + '<p>' + X.k(esc(s.swap)) + '</p></li>' : '') + '</ul>'; };
X.kitNo = function (D) { return '<h3 class="vhq">Не бери</h3><div class="bno">' + D.no.map(function (z) { return '<a href="#w/' + z[0] + '">' + X.wimg(z[0]) + '<span><b>' + esc(K.nb(K.A[z[0]].n)) + '</b>' + X.k(esc(z[1])) + '</span></a>'; }).join('') + '</div>'; };
})();
