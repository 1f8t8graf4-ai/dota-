/* «Купил? Начни тут»: кого бьём, до трёх комплектов, что делать по шагам и чего не брать.
   Комплекты лежат в data/start.js и проверены tools/start.py. Вешает их та же 3D-подвеска, что ниже на странице */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc;
var TIER = { max: ['Дорого', 'Очков много'], mid: ['Дешевле', 'Очков в обрез'], min: ['Копейки', 'Почти пусто'] };
var I = { who: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.500"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>', when: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>', fear: '<path d="M12 4 2.800 19.500h18.400zM12 10v4.500M12 17.200v.1"/>', open: '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.500-2"/>' };
function ic(k) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + I[k] + '</svg>'; }
function sum(s) { var m = {}, o = []; s.w.forEach(function (z) { if (!m[z[1]]) { m[z[1]] = { i: z[1], q: 0 }; o.push(m[z[1]]); } m[z[1]].q += z[2]; }); return o.sort(function (a, b) { return (K.A[a.i].k === 'ir') - (K.A[b.i].k === 'ir'); }); }

X.hasStart = function (p) { return !!(window.START && START[p.id]); };
/* чтобы на одной странице не было двух разных советов: ниже, в «Подвесах», стоит тот же лучший комплект */
X.startSets = function (p, S) { var D = START[p.id].t, by = {}; D.forEach(function (t) { by[t.k] = t.s[0]; t.s[0].g = t.k; }); return S.map(function (s) { var q = by[s.g]; return q ? Object.assign({}, s, { L: q.w.map(function (z) { return { t: z[0], i: z[1], a: K.A[z[1]], q: z[2] }; }) }) : s; }); };
X.kit = function (m, p, hang) {
  var D = window.START && START[p.id]; if (!D) return null; var ti = 0, si = 0;
  /* только купил обычную машину: первым открыт набор без прокачки. На премах открыто всё */
  function first() { var S = D.t[ti].s, i = p.prem ? 0 : S.findIndex(function (s) { return !s.need; }); si = i < 0 ? 0 : i; }
  var sec = X.el('<section class="sec sta" id="start"><div class="wrap"><h2 class="rv">Купил? Начни тут</h2><p class="lead rv">Танковые РБ' + (D.t.length > 1 ? '' : ', задача одна: ' + esc(D.t[0].n.toLowerCase())) + '. ' + (p.prem ? 'Машина премиальная, всё оружие уже открыто. ' : '') + (D.t.length > 1 ? 'Выбери, кого бить, и смотри на свои очки возрождения.' : '') + '</p><div class="rv stq"' + (D.t.length > 1 ? '' : ' hidden') + '></div><div class="stb"><div class="stl" role="tablist" aria-label="Комплект"></div><div class="std" role="tabpanel" data-t></div></div><div class="stn" data-t></div></div></section>');
  m.appendChild(sec); var L = $('.stl', sec), d = $('.std', sec);
  $('.stq', sec).appendChild(X.seg(D.t.map(function (t, i) { return [String(i), t.n]; }), '0', function (v) { ti = +v; first(); draw(); }, 'Кого бьём'));
  function draw() {
    var S = D.t[ti].s; L.hidden = S.length < 2; sec.classList.toggle('one', S.length < 2);
    L.innerHTML = S.map(function (s, i) { var w = sum(s)[0]; return '<button type="button" role="tab" data-i="' + i + '" aria-selected="' + (i === si) + '"><em>' + TIER[s.k][0] + '</em>' + X.wimg(w.i) + '<strong>' + esc(K.nb(s.n)) + '</strong><small>' + TIER[s.k][1] + (s.need || p.prem ? '' : ', открыто сразу') + '</small></button>'; }).join('');
    var s = S[si]; d.innerHTML = '<div class="sth">' + (S.length < 2 ? '<em>Один разумный вариант</em>' : '') + '<h3>' + esc(K.nb(s.n)) + '</h3>' + (p.prem ? '' : '<p class="ndo' + (s.need ? '' : ' y') + '">' + ic('open') + (s.need ? 'Нужно открыть: ' + esc(s.need) : 'Открыто сразу после покупки') + '</p>') + '</div>' +
      '<div class="stw">' + sum(s).map(function (z) { return '<a href="#w/' + z.i + '">' + X.wimg(z.i) + '<b>' + esc(K.nb(K.A[z.i].n)) + ' ×' + z.q + '</b></a>'; }).join('') + '</div>' +
      '<ol class="stp">' + s.how.map(function (t) { return '<li>' + X.k(esc(t)) + '</li>'; }).join('') + '</ol>' +
      '<ul class="stf"><li>' + ic('who') + '<p>' + X.k(esc(s.who)) + '</p></li><li>' + ic('when') + '<p>' + X.k(esc(s.when)) + '</p></li><li class="w">' + ic('fear') + '<p>' + X.k(esc(s.fear)) + '</p></li>' + (s.swap ? '<li>' + ic('open') + '<p>' + X.k(esc(s.swap)) + '</p></li>' : '') + '</ul>' +
      '<p class="cta"><button type="button" class="btn a" data-h>Повесить и посмотреть</button></p>';
    $('.stn', sec).innerHTML = D.no.length ? '<h3>Не бери</h3><div>' + D.no.map(function (z) { return '<a href="#w/' + z[0] + '">' + X.wimg(z[0]) + '<span><b>' + esc(K.nb(K.A[z[0]].n)) + '</b>' + X.k(esc(z[1])) + '</span></a>'; }).join('') + '</div>' : '';
    X.terms(sec);
  }
  L.onclick = function (e) { var b = e.target.closest('button'); if (!b || +b.dataset.i === si) return; si = +b.dataset.i; draw(); $$('button', L)[si].focus({ preventScroll: true }); if (innerWidth < 900) { var r = d.getBoundingClientRect(); if (r.top > innerHeight * .72) d.scrollIntoView({ block: 'center', behavior: 'smooth' }); } };
  L.onkeydown = function (e) { var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!k) return; e.preventDefault(); var n = D.t[ti].s.length; si = (si + k + n) % n; draw(); $$('button', L)[si].focus(); };
  d.addEventListener('click', function (e) { if (e.target.closest('[data-h]') && hang) hang(D.t[ti].s[si]); });
  first(); draw(); return sec;
};
})();
