/* Главная. Первый экран: что это за сайт, поиск своей машины и машина дня.
   Ниже: недавнее, четыре двери в каталог, мотор, который раскрывается прокруткой, с чего начать, разделы */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, D = document, H = D.documentElement, esc = X.esc;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
function sm(a, b, x) { x = cl((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }
/* машина дня меняется в полночь по часам игрока */
var DAY = ['su_25', 'mi_28nm', 'a_10a_early', 'ka_50', 'mig_29_9_12_sniper', 'su_25tm', 'f_14d', 'jh_7a_prototype', 'j_15'];
function today() { var d = new Date(), n = Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5), L = DAY.filter(function (i) { return K.by[i]; }); return K.by[L[((n - 20814) % L.length + L.length) % L.length]]; }
var NF = 44;
/* что игрок открывал: до восьми последних машин, только в его браузере */
X.seen = function (id) { var L = X.mem('seen') || []; if (id) { L = [id].concat(L.filter(function (z) { return z !== id; })).slice(0, 8); X.mem('seen', L); } return L; };

X.route('home', function (a, m) {
  var p = today(), nk = K.nick(p), sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); }), nh = K.P.filter(K.heli).length, np = K.P.length - nh, still = matchMedia('(prefers-reduced-motion:reduce)').matches, seen = X.seen().map(function (i) { return K.by[i]; }).filter(Boolean);
  var im = function (id) { return '<img src="img/b/' + id + '.webp" alt="" loading="lazy" decoding="async">'; };
  m.innerHTML = '<section class="h9"><div class="h9m"><div class="stg"></div><img class="h9p" src="img/b/' + p.id + '.webp" alt=""></div>' +
    '<div class="h9t"><h1>Купил машину? <span>Разберись за минуту</span></h1><p class="lead">Помощник по War Thunder. Чем бить, как навести и что внутри у твоей техники.</p>' +
    '<button type="button" class="h9f">' + X.I.find + '<span>Найти свою машину</span></button></div>' +
    '<a class="h9d" href="#p/' + p.id + '"><small>Машина дня</small><strong>' + esc(K.name(p)) + (nk ? ' «' + esc(nk.n) + '»' : '') + '</strong><span class="btn a">Разобрать</span></a></section>' +
    (seen.length ? '<section class="sec h9s"><div class="wrap"><h2 class="rv">Недавно смотрел</h2><div class="h9r">' + seen.map(X.cp).join('') + '</div></div></section>' : '') +
    '<section class="sec h9c"><div class="wrap"><h2 class="rv">Вся техника</h2><div class="h9g">' +
      '<a class="g1 rv" href="#planes"><div><h3>Самолёты</h3><p>' + np + ' машин<span>. Премы всех стран и старшие ранги СССР.</span></p></div>' + im('mig_29_9_12_sniper') + '</a>' +
      '<a class="g2 rv" style="--i:1" href="#planes/heli"><div><h3>Вертолёты</h3><p>' + nh + ' машин<span>, от Ми‑4 до «Михалыча».</span></p></div>' + im('ka_50') + '</a>' +
      '<a class="g3 rv" href="#tanks"><div><h3>Танки</h3><p>Где у них снаряды, туда и целься.</p></div><img src="img/v/t72.webp" alt="" loading="lazy" decoding="async"></a>' +
      '<a class="g4 rv" style="--i:1" href="#v/pantsir"><div><h3>Зенитки</h3><p>Кто достаёт тебя за 20 километров.</p></div><img src="img/v/pantsir.webp" alt="" loading="lazy" decoding="async"></a></div></div></section>' +
    '<section class="hs" style="height:300svh"><div class="hk dkn"><div class="hl nt on"><canvas></canvas></div><div class="ht w on"><h2>Моторы</h2><p class="lead">102 штуки. Заведи, замедли, загляни в цилиндр. Этот стоял на «Спитфайре» и «Мустанге».</p><p class="cta"><a class="btn a" href="#e/merlin">Завести</a><a class="btn o" href="#engines">Все моторы</a></p></div></div></section>' +
    '<section class="sec"><div class="wrap"><h2 class="rv">С чего начать</h2><ol class="st3"><li class="rv"><a href="#planes" data-find><h3>Найди свою машину</h3><p>На её странице готовые подвесы и совет, что брать первым.</p></a></li><li class="rv" style="--i:1"><a href="#keys"><h3>Поставь кнопки</h3><p>Раскладка для правши, где всё под рукой. Каждая кнопка объяснена.</p></a></li><li class="rv" style="--i:2"><a href="#learn"><h3>Пройди урок</h3><p>Сначала смотришь, как надо, потом делаешь сам. По минуте на урок.</p></a></li></ol></div></section>' +
    '<section class="sec" style="padding-top:0"><div class="wrap"><div class="bn"><a class="b1 rv" href="#arms"><div><h2>Оружие</h2><p>' + K.A.length + ' ракет, бомб и торпед. Что летит на тепло, что на лазер, что просто падает.</p></div><div class="lw" aria-hidden="true">' + [253, 352, 126, 56, 307, 336].map(function (i) { return X.wimg(i); }).join('') + '</div></a><a class="b2 dk rv" href="#l/spo"><h2>СПО</h2><p>Почему пищит и куда крутить.</p><canvas class="sc" data-s="spo" width="600" height="600"></canvas></a><a class="b3 dk rv" href="#radars"><h2>Радар</h2><p>Какой режим включить и с какой дальности пускать.</p><canvas class="sc" data-s="radar" width="600" height="600"></canvas></a><a class="b4 rv" href="#dict"><h2>Словарь</h2><p>Нажал на слово, и всё понятно.</p><div class="wd" aria-hidden="true">' + ['НАР', 'ПРР', 'нотч', 'БВБ', 'КАБ', 'ОЛС', 'СНДЦ', 'ГСН', 'CCIP', 'MSL'].map(function (w) { return '<span>' + w + '</span>'; }).join('') + '</div></a><a class="b6 rv" href="#games"><div><h2>Мини‑игры</h2><p>Кто пищит? Пускать или рано? Куда бить танк? По минуте, без загрузки.</p></div><div class="qz" aria-hidden="true"><b>Р‑73, до врага 3 км, он уходит</b><span class="y">Пускай</span><span>Рано</span></div></a><a class="b5 rv" href="#planes/ussr6"><h2>6 ранг СССР</h2><p>Кого качать первым.</p>' + X.pimg(K.by.su_25 || K.by.su_25k, 1) + '</a></div></div></section>' +
    (sale.length ? '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Сейчас со скидкой</h2><div class="gp">' + sale.slice(0, 8).map(X.cp).join('') + '</div>' + (sale.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#planes/sale">Все со скидкой</a></p>' : '') + '</div></section>' : '');

  var api = null, dead = false, box = $('.h9', m), st = $('.h9 .stg', m), po = $('.h9p', m), hs = $('.hs', m), eng = $('.hl', hs), cv = $('canvas', eng), cx = cv.getContext('2d'), F = [], fN = -1, want = 0, raf = 0;
  $('.h9f', m).onclick = X.find; $('[data-find]', m).onclick = function (e) { e.preventDefault(); X.find(); };
  /* пока 3D собирается, стоит готовая картинка. Коснулся: крутится, нажал коротко: открылась страница */
  X.plane3d(st, p, { pins: false, auto: false, bare: true, az: .62, el: .2, pad: innerWidth < 720 ? 1.08 : 1.2, onhit: function (h) { if (h) location.hash = '#p/' + p.id; }, name: function () { return 'Открыть ' + K.name(p); }, top: function () { return innerWidth < 720 ? 4 : 30; }, bot: function () { return innerWidth < 720 ? 4 : 30; } })
    .then(function (q) { if (!q) return; if (dead) { q.destroy(); return; } api = q; st.api = q; if (innerWidth > 719) q.shift(.02, 0, 1); q.ready.then(function (ok) { if (dead || !ok) return; setTimeout(function () { box.classList.add('go'); }, 260); setTimeout(frames, 1500); on(); }); }).catch(function () { frames(); });

  /* кадры мотора: сначала каждый восьмой, потом все остальные */
  function frames() {
    if (F.on || dead) return; F.on = 1; var O = []; [8, 4, 2, 1].forEach(function (s) { for (var i = 0; i < NF; i += s) if (O.indexOf(i) < 0) O.push(i); }); if (O.indexOf(NF - 1) > 6) { O.splice(O.indexOf(NF - 1), 1); O.splice(6, 0, NF - 1); }
    var n = 0, go = function () { if (dead || n >= O.length) return; var i = O[n++], g = new Image(); g.decoding = 'async'; g.onload = function () { (g.decode ? g.decode().catch(function () {}) : Promise.resolve()).then(function () { F[i] = g; if (Math.abs(i - want) < 8) paint(1); go(); }); }; g.onerror = go; g.src = 'img/eng/s/' + (i < 10 ? '0' : '') + i + '.webp'; };
    go(); go(); go(); go();
  }
  function paint(f) {
    var i, b = -1; for (i = 0; i < NF; i++) if (F[i] && (b < 0 || Math.abs(i - want) < Math.abs(b - want))) b = i; if (b < 0 || b === fN && !f) return; fN = b;
    var w = eng.clientWidth, h = eng.clientHeight, pr = Math.min(2, devicePixelRatio || 1), n = w < 720, g = F[b], s, x, y; if (!w) return; if (cv.width !== Math.round(w * pr) || cv.height !== Math.round(h * pr)) { cv.width = Math.round(w * pr); cv.height = Math.round(h * pr); }
    s = n ? Math.max(w / 1180, h * .42 / 1000) : Math.max(w * (w / h > 1.25 ? .86 : 1.0) / 1600, h * .74 / 1000); if (!n) s = Math.min(s, h * 1.02 / 1000); x = n ? (w - 1600 * s) / 2 : w / h > 1.25 ? w - 1600 * s * .93 : (w - 1600 * s) / 2; y = n ? h * .60 - 500 * s : h * (w / h > 1.25 ? .5 : .385) - 500 * s;
    cx.setTransform(pr, 0, 0, pr, 0, 0); cx.clearRect(0, 0, w, h); cx.drawImage(g, x, y, 1600 * s, 1000 * s);
    var gr; cx.globalCompositeOperation = 'destination-in'; gr = cx.createLinearGradient(x, 0, x + 1600 * s, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.12, '#000'); gr.addColorStop(.92, '#000'); gr.addColorStop(1, 'rgba(0,0,0,' + (n ? 0 : 1) + ')'); cx.fillStyle = gr; cx.fillRect(0, 0, w, h); gr = cx.createLinearGradient(0, y, 0, y + 1000 * s); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.12, '#000'); gr.addColorStop(.86, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, w, h); cx.globalCompositeOperation = 'source-over';
  }
  function on() {
    raf = 0; if (dead) return; var h = innerHeight, r = hs.getBoundingClientRect(), u = cl(-r.top / Math.max(1, r.height - h), 0, 1), near = r.top < h * 1.2 && r.bottom > 0; if (r.top < h * 2) frames();
    if (near) { want = Math.round((sm(.06, .92, u) * .5 + cl((u - .06) / .86, 0, 1) * .5) * (NF - 1)); paint(); }
    H.classList.toggle('nt', r.top <= 60 && r.bottom > 60);
  }
  function ask() { if (!raf) raf = requestAnimationFrame(on); }
  function rs() { fN = -1; ask(); }
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', rs); on(); if (still) want = NF - 1;
  var sc = X.scopes ? X.scopes(m, p) : null;
  return { off: function () { dead = true; H.classList.remove('nt'); removeEventListener('scroll', ask); removeEventListener('resize', rs); if (raf) cancelAnimationFrame(raf); if (api) api.destroy(); if (sc) sc(); } };
});
})();
