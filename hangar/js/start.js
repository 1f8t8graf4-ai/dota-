/* «Купил? Начни тут»: кого бьём, до трёх комплектов, что делать по шагам и чего не брать.
   Комплекты лежат в data/start.js и проверены tools/start.py. Вешает их та же 3D-подвеска, что ниже на странице */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, esc = X.esc;
var I = { who: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.500"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>', when: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>', fear: '<path d="M12 4 2.800 19.500h18.400zM12 10v4.500M12 17.200v.1"/>', open: '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.500-2"/>' };
function ic(k) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + I[k] + '</svg>'; }
function sum(s) { var m = {}, o = []; s.w.forEach(function (z) { if (!m[z[1]]) { m[z[1]] = { i: z[1], q: 0 }; o.push(m[z[1]]); } m[z[1]].q += z[2]; }); return o.sort(function (a, b) { return (K.A[a.i].k === 'ir') - (K.A[b.i].k === 'ir'); }); }

X.hasStart = function (p) { return !!(window.START && START[p.id]); };
/* выбранный комплект один на всю страницу: карточка здесь и самолёт с подвесками ниже показывают одно и то же */
function put(s, q) { s.L = q.w.map(function (z) { return { t: z[0], i: z[1], a: K.A[z[1]], q: z[2] }; }); s.kt = q; return s; }
/* помним выбор, чтобы после урока вернуться к тому же комплекту */
var MEM = {};
X.startSets = function (p, S) { var by = {}, mm = MEM[p.id]; START[p.id].t.forEach(function (t) { by[t.k] = t.s[mm && mm[0] === t.k ? mm[1] : 0]; }); var O = S.map(function (s) { return by[s.g] ? put(Object.assign({}, s, { n: START[p.id].t.filter(function (t) { return t.k === s.g; })[0].n }), by[s.g]) : s; }); START[p.id].t.forEach(function (t, i) { if (!O.some(function (s) { return s.g === t.k; })) O.splice(i, 0, put({ g: t.k, n: t.n }, by[t.k])); }); if (mm) O.go = mm[0]; return O; };
/* как назвать набор: одинаково в карточке и у самолёта */
X.kitTab = function (p, q) { var r = ''; START[p.id].t.forEach(function (t) { var i = t.s.indexOf(q); if (i >= 0) r = t.s.length < 2 ? 'Один разумный вариант' : i === 0 ? 'Проще освоить' : q.h ? 'Сложнее' : !q.need && !p.prem ? 'Доступно сразу' : 'Ещё вариант'; }); return r; };
/* короткое имя: главное оружие без ракет для защиты */
function short(s) { var S = sum(s), G = S.filter(function (z) { return !/^(ir|sarh|arh)$/.test(K.A[z.i].k); }); return (G.length ? G : S).slice(0, 2).map(function (z) { return K.nb(K.A[z.i].n.replace(/^9К127 /, '').replace(/ M247$/, '')); }).join(' + '); }
function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
function lead(s) { var S = sum(s), G = S.filter(function (z) { return !/^(ir|sarh|arh)$/.test(K.A[z.i].k); }); return K.inside((G.length ? G : S).map(function (z) { return { a: K.A[z.i], q: z.q }; })); }
X.kit = function (m, p, S0, bay) {
  var D = window.START && START[p.id]; if (!D) return null; var mm = MEM[p.id], ti = mm ? Math.max(0, D.t.findIndex(function (t) { return t.k === mm[0]; })) : 0, si = mm ? mm[1] : 0;
  function tab(s) { return X.kitTab(p, s); }
  /* сказать самолёту внизу, что выбрали */
  function tell(go) { var g = D.t[ti].k, s = D.t[ti].s[si], q = S0.filter(function (z) { return z.g === g; })[0]; MEM[p.id] = [g, si]; if (q) put(q, s); var b = bay(); if (b) b.wear(g, s, go); }
  var sec = X.el('<section class="sec sta" id="start"><div class="wrap"><h2 class="rv">Купил? Начни тут</h2><p class="lead rv">Танковые РБ' + (D.t.length > 1 ? '' : ', задача одна: ' + esc(D.t[0].n.toLowerCase())) + '. ' + (p.prem ? 'Машина премиальная, всё оружие уже открыто. ' : '') + (D.t.length > 1 ? 'Выбери, кого бить.' : '') + '</p><div class="rv stq"' + (D.t.length > 1 ? '' : ' hidden') + '></div><div class="stb"><div class="stl" role="tablist" aria-label="Комплект"></div><div class="std" role="tabpanel" data-t></div></div><div class="stn" data-t></div></div></section>');
  m.appendChild(sec); var L = $('.stl', sec), d = $('.std', sec);
  $('.stq', sec).appendChild(X.seg(D.t.map(function (t, i) { return [String(i), t.n]; }), String(ti), function (v) { ti = +v; si = 0; draw(); tell(); }, 'Кого бьём'));
  function draw() {
    var S = D.t[ti].s; L.hidden = S.length < 2; sec.classList.toggle('one', S.length < 2);
    L.innerHTML = S.map(function (s, i) { var w = sum(s)[0]; return '<button type="button" role="tab" data-i="' + i + '" aria-selected="' + (i === si) + '" aria-label="' + esc(s.n) + '. ' + tab(s) + '"><em>' + cap(lead(s)) + '</em>' + X.pile(w.i, w.q) + '<strong>' + esc(short(s)) + '</strong><small>' + tab(s) + (p.prem || !s.need ? '' : '. ' + (s.need ? 'Открыть: ' + esc(s.need) : 'Открыто сразу')) + '</small></button>'; }).join('');
    var s = S[si]; d.innerHTML = '<div class="sth">' + '<em>' + tab(s) + '</em>' + '<h3>' + cap(K.inside(sum(s).map(function (z) { return { a: K.A[z.i], q: z.q }; }))) + '</h3><p class="snm">' + esc(K.nb(s.n)) + '</p>' + (p.prem ? '' : '<p class="ndo' + (s.need ? '' : ' y') + '">' + ic('open') + (s.need ? 'Нужно открыть: ' + esc(s.need) : 'Открыто сразу после покупки') + '</p>') + '<p class="swy">' + X.k(esc(s.y)) + (s.u ? ' <a href="' + esc(s.u) + '" target="_blank" rel="noopener">Гайд на вики</a>' : '') + '</p></div>' +
      '<div class="stw">' + sum(s).map(function (z) { return '<a href="#w/' + z.i + '">' + X.pile(z.i, z.q) + '<b>' + esc(K.nb(K.A[z.i].n)) + ' ×' + z.q + '</b></a>'; }).join('') + '</div>' +
      '<ol class="stp">' + s.how.map(function (t) { return '<li>' + X.k(esc(t)) + '</li>'; }).join('') + '</ol>' +
      '<ul class="stf"><li>' + ic('who') + '<p>' + X.k(esc(s.who)) + '</p></li><li>' + ic('when') + '<p>' + X.k(esc(s.when)) + '</p></li><li class="w">' + ic('fear') + '<p>' + X.k(esc(s.fear)) + '</p></li>' + (s.swap ? '<li>' + ic('open') + '<p>' + X.k(esc(s.swap)) + '</p></li>' : '') + '</ul>' +
      '<p class="cta"><button type="button" class="btn a" data-h>' + (K.heli(p) ? 'Показать на модели' : 'Посмотреть на самолёте') + '</button></p>';
    $('.stn', sec).innerHTML = D.no.length ? '<h3>Не бери</h3><div>' + D.no.map(function (z) { return '<a href="#w/' + z[0] + '">' + X.wimg(z[0]) + '<span><b>' + esc(K.nb(K.A[z[0]].n)) + '</b>' + X.k(esc(z[1])) + '</span></a>'; }).join('') + '</div>' : '';
    X.terms(sec);
  }
  L.onclick = function (e) { var b = e.target.closest('button'); if (!b || +b.dataset.i === si) return; si = +b.dataset.i; draw(); tell(); $$('button', L)[si].focus({ preventScroll: true }); if (innerWidth < 900) { var r = d.getBoundingClientRect(); if (r.top > innerHeight * .72) d.scrollIntoView({ block: 'center', behavior: 'smooth' }); } };
  L.onkeydown = function (e) { var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!k) return; e.preventDefault(); var n = D.t[ti].s.length; si = (si + k + n) % n; draw(); tell(); $$('button', L)[si].focus(); };
  d.addEventListener('click', function (e) { if (e.target.closest('[data-h]')) tell(true); });
  /* внизу сменили задачу — карточка идёт следом */
  sec.goal = function (g) { var n = D.t.findIndex(function (t) { return t.k === g; }); if (n < 0 || n === ti) return; ti = n; var q = S0.filter(function (z) { return z.g === g; })[0]; si = q ? Math.max(0, D.t[n].s.indexOf(q.kt)) : 0; var sg = $('.stq .seg', sec); if (sg) sg.set(String(n)); MEM[p.id] = [g, si]; draw(); };
  draw(); return sec;
};
})();
