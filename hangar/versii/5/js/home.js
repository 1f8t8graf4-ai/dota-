/* Главная: одна сцена на всю прокрутку. Самолёт снаружи, внутри и по частям, потом мотор в тёмном цеху, ворота, вертолёт, танк. */
(function () {
'use strict';
var X = window.X, K = window.K, $ = X.$, $$ = X.$$, D = document, H = D.documentElement;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
function sm(a, b, x) { x = cl((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }
function mix(a, b, k) { return a + (b - a) * k; }
/* границы сцен в долях высоты окна. Телефон листает короче */
var CUT = { air: [0, 2.7], eng: [2.7, 4.9], heli: [4.9, 6.2], tank: [6.2, 7.6] }, END = 7.6;
var ACT = [['air', 'Самолёты'], ['eng', 'Моторы'], ['heli', 'Вертолёты'], ['tank', 'Танки']];
var NF = 44;
/* ключи камеры самолёта: момент, азимут, высота, расстояние, сдвиг x, y */
function keys() {
  var w = innerWidth / innerHeight > 1.25, n = innerWidth < 720;
  return [[0, .58, .2, w ? 1.24 : n ? 1.06 : 1, w ? .16 : 0, w ? .055 : n ? .01 : -.02], [.62, 1.0, .16, w ? .84 : n ? 1.12 : 1.0, w ? .1 : 0, n ? .07 : w ? -.06 : -.08], [1.0, 1.16, .2, w ? .9 : n ? 1.1 : 1.04, w ? .1 : 0, n ? .07 : w ? -.06 : -.08], [1.35, 1.14, .3, w ? 1.04 : n ? 1.12 : 1.1, w ? .1 : 0, n ? .07 : -.08], [1.75, 1.0, .3, w ? 1.06 : n ? 1.14 : 1.12, w ? .1 : 0, n ? .07 : -.08], [2.2, .9, .34, w ? 1.74 : n ? 1.84 : 1.5, w ? .06 : 0, n ? .07 : w ? -.05 : -.1], [2.7, .74, .36, w ? 1.5 : n ? 1.6 : 1.36, w ? .04 : 0, n ? .07 : w ? -.03 : -.08]];
}
function at(KY, u) { var i = 0; while (i < KY.length - 2 && u > KY[i + 1][0]) i++; var a = KY[i], b = KY[i + 1], k = sm(a[0], b[0], u), r = []; for (var j = 1; j < 6; j++) r.push(mix(a[j], b[j], k)); return r; }

X.route('home', function (a, m) {
  var HL = ['a_10a_early', 'su_25tm', 'j_15', 'jh_7a_prototype', 'mig_29_9_12_sniper'], hn = (+X.mem('hn') || 0) % HL.length, hero = K.by[X.mem('hero') || HL[hn]], sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); });
  var nh = K.P.filter(K.heli).length, np = K.P.length - nh, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  m.innerHTML = '<section class="hs" style="height:' + (END + 1) * 100 + 'svh"><div class="hk">' +
    '<div class="hl on" data-l="air"><div class="stg"></div></div><div class="hl" data-l="heli"><div class="stg"></div></div><div class="hl" data-l="tank"><div class="stg"></div></div><div class="hl nt" data-l="eng"><canvas></canvas></div><div class="hd" aria-hidden="true"><i></i><i></i></div>' +
    '<div class="ht h0 on"><h1>Разбери технику до винтика</h1><div class="lv" role="group" aria-label="Попробуй на самолёте">' + [['cut', 'Вырез'], ['xray', 'Рентген'], ['explode', 'По частям'], ['gear', 'Шасси']].map(function (q) { return '<button type="button" data-v="' + q[0] + '" aria-pressed="false">' + q[1] + '</button>'; }).join('') + '</div><div><p class="lead">' + np + ' самолётов, ' + nh + ' вертолётов и танки из War Thunder. Кто это, чем бьёт, как на нём выжить.</p><p class="cta"><a class="btn a" href="#planes">Выбрать машину</a><a class="btn o" href="#l/fly">Первый урок</a></p></div></div>' +
    '<div class="ht"><h2>Снаружи</h2><p class="lead">Каждый стоит в своей раскраске. Крути, приближай, жми на детали.</p></div>' +
    '<div class="ht"><h2>Внутри</h2><p class="lead">Мотор, баки, кресло, пушка, провода. Разрежь и посмотри, что где лежит.</p></div>' +
    '<div class="ht"><h2>По частям</h2><p class="lead">У каждой детали своя история: зачем придумали, кто сделал, где ещё стоит.</p></div>' +
    '<div class="ht w"><h2>Моторы</h2><p class="lead">102 двигателя. Заведи, замедли, загляни в цилиндр. Этот стоял на «Спитфайре» и «Мустанге».</p><p class="cta"><a class="btn a" href="#e/merlin">Завести</a><a class="btn o" href="#engines">Все моторы</a></p></div>' +
    '<div class="ht"><h2>Вертолёты</h2><p class="lead">От Ми‑4 до «Михалыча». Возьми ручку и посмотри, как она двигает лопасти.</p><p class="cta"><a class="btn a" href="#planes/heli">Все вертолёты</a><a class="btn o" href="#vint/mi">Как держит винт</a></p></div>' +
    '<div class="ht"><h2>Танки и зенитки</h2><p class="lead">Где у него снаряды, туда и целься.</p><p class="cta tks">' + [['t72', 'Т‑72'], ['leo', 'Леопард 2'], ['abrams', 'Абрамс'], ['pantsir', 'Панцирь'], ['tung', 'Тунгуска']].map(function (t) { return '<a class="btn o" href="#v/' + t[0] + '">' + t[1] + '</a>'; }).join('') + '</p></div>' +
    '<nav class="hr" aria-label="Что внутри">' + ACT.map(function (q) { return '<button type="button" data-g="' + q[0] + '"><i></i><span>' + q[1] + '</span></button>'; }).join('') + '</nav></div></section>' +
    '<section class="sec"><div class="wrap"><h2 class="rv">С чего начать</h2><ol class="st3"><li class="rv"><a href="#keys"><h3>Поставь кнопки</h3><p>Раскладка для правши, где всё под рукой. Каждая кнопка объяснена.</p></a></li><li class="rv" style="--i:1"><a href="#learn"><h3>Пройди уроки</h3><p>Сначала смотришь, как надо, потом делаешь сам. По минуте на урок.</p></a></li><li class="rv" style="--i:2"><a href="#p/su_25tm"><h3>Возьми штурмовик</h3><p>Су‑39 прощает ошибки: 16 ракет по танкам и камера, которая держит цель.</p></a></li></ol></div></section>' +
    '<section class="sec" style="padding-top:0"><div class="wrap"><div class="bn"><a class="b1 rv" href="#arms"><div><h2>Оружие</h2><p>' + K.A.length + ' ракет, бомб и торпед. Что летит на тепло, что на лазер, что просто падает.</p></div><div class="lw" aria-hidden="true">' + [253, 352, 126, 56, 307, 336].map(function (i) { return X.wimg(i); }).join('') + '</div></a><a class="b2 dk rv" href="#l/spo"><h2>СПО</h2><p>Почему пищит и куда крутить.</p><canvas class="sc" data-s="spo" width="600" height="600"></canvas></a><a class="b3 dk rv" href="#radars"><h2>Радар</h2><p>Какой режим включить и с какой дальности пускать.</p><canvas class="sc" data-s="radar" width="600" height="600"></canvas></a><a class="b4 rv" href="#dict"><h2>Словарь</h2><p>Нажал на слово, и всё понятно.</p><div class="wd" aria-hidden="true">' + ['НАР', 'ПРР', 'нотч', 'БВБ', 'КАБ', 'ОЛС', 'СНДЦ', 'ГСН', 'CCIP', 'MSL'].map(function (w) { return '<span>' + w + '</span>'; }).join('') + '</div></a><a class="b6 rv" href="#games"><div><h2>Мини‑игры</h2><p>Кто пищит? Пускать или рано? Куда бить танк? По минуте, без загрузки.</p></div><div class="qz" aria-hidden="true"><b>Р‑73, до врага 3 км, он уходит</b><span class="y">Пускай</span><span>Рано</span></div></a><a class="b5 rv" href="#planes/ussr6"><h2>6 ранг СССР</h2><p>Кого качать первым.</p>' + X.pimg(K.by.su_25 || K.by.su_25k, 1) + '</a></div></div></section>' +
    (sale.length ? '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Сейчас со скидкой</h2><div class="gp">' + sale.slice(0, 8).map(X.cp).join('') + '</div>' + (sale.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#planes/sale">Все со скидкой</a></p>' : '') + '</div></section>' : '');
  var hs = $('.hs', m), hk = $('.hk', m), T = $$('.ht', m), L = {}, api = {}, dead = false, step = -1, md = '', KY = keys(), raf = 0, busy = {}, hot = 0; $$('.hl', m).forEach(function (q) { L[q.dataset.l] = q; });
  var ds = $$('.hd i', m), dr = $('.hd', m), seg = $$('.hr button', m), cv = $('canvas', L.eng), cx = cv.getContext('2d'), F = [], fN = -1, want = 0;

  /* кадры мотора: сначала каждый восьмой, потом все остальные */
  function frames() {
    if (F.on) return; F.on = 1; var O = []; [8, 4, 2, 1].forEach(function (s) { for (var i = 0; i < NF; i += s) if (O.indexOf(i) < 0) O.push(i); }); if (O.indexOf(NF - 1) > 6) { O.splice(O.indexOf(NF - 1), 1); O.splice(6, 0, NF - 1); }
    var n = 0, go = function () { if (dead || n >= O.length) return; var i = O[n++], g = new Image(); g.decoding = 'async'; g.onload = function () { (g.decode ? g.decode().catch(function () {}) : Promise.resolve()).then(function () { F[i] = g; if (Math.abs(i - want) < 8) paint(1); go(); }); }; g.onerror = go; g.src = 'img/eng/s/' + (i < 10 ? '0' : '') + i + '.webp'; };
    go(); go(); go(); go();
  }
  function paint(f) {
    var i, b = -1; for (i = 0; i < NF; i++) if (F[i] && (b < 0 || Math.abs(i - want) < Math.abs(b - want))) b = i; if (b < 0 || b === fN && !f) return; fN = b;
    var w = L.eng.clientWidth, h = L.eng.clientHeight, pr = Math.min(2, devicePixelRatio || 1), n = w < 720, g = F[b], s, x, y; if (!w) return; if (cv.width !== Math.round(w * pr) || cv.height !== Math.round(h * pr)) { cv.width = Math.round(w * pr); cv.height = Math.round(h * pr); }
    s = n ? Math.max(w / 1180, h * .42 / 1000) : Math.max(w * (w / h > 1.25 ? .86 : 1.0) / 1600, h * .74 / 1000); if (!n) s = Math.min(s, h * 1.02 / 1000); x = n ? (w - 1600 * s) / 2 : w / h > 1.25 ? w - 1600 * s * .93 : (w - 1600 * s) / 2; y = n ? h * .60 - 500 * s : h * (w / h > 1.25 ? .5 : .385) - 500 * s;
    cx.setTransform(pr, 0, 0, pr, 0, 0); cx.clearRect(0, 0, w, h); cx.drawImage(g, x, y, 1600 * s, 1000 * s);
    /* края кадра уходят в темноту */
    var gr; cx.globalCompositeOperation = 'destination-in'; gr = cx.createLinearGradient(x, 0, x + 1600 * s, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.12, '#000'); gr.addColorStop(.92, '#000'); gr.addColorStop(1, 'rgba(0,0,0,' + (n ? 0 : 1) + ')'); cx.fillStyle = gr; cx.fillRect(0, 0, w, h); gr = cx.createLinearGradient(0, y, 0, y + 1000 * s); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(.12, '#000'); gr.addColorStop(.86, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, w, h); cx.globalCompositeOperation = 'source-over';
  }
  /* 3D ставим заранее, когда окно свободно, а спрятанное спит */
  function put(k) {
    if (api[k] || busy[k] || dead) return; busy[k] = 1; var st = $('.stg', L[k]), n = innerWidth < 720, w = innerWidth / innerHeight > 1.25;
    var run = function () { if (dead) return; var P = k === 'heli' ? X.plane3d(st, K.by.mi_28nm || K.by.ka_50, { pins: false, auto: false, az: .5, el: .13, fit: .94 }) : X.three().then(function () { return X.js('versii/5/js/tank.js'); }).then(function () { st.classList.add('wait'); return dead ? null : TANK.mount(st, 't72', { pins: false, spots: [], auto: false, az: .5, el: .24, fit: .94 }); });
      P.then(function (q) { if (!q) return; if (dead) { q.destroy(); return; } api[k] = q; st.api = q; q.zz = true; who = ''; on(1); q.st.d = q.st.td = far(k); q.ready.then(function () { on(1); }); }).catch(function () { st.classList.add('v3-no'); }); };
    (window.requestIdleCallback || setTimeout)(run, { timeout: 900 });
  }
  X.plane3d($('.stg', L.air), hero, { pins: false, auto: false, az: .58, el: .2, fit: .92 }).then(function (q) { if (!q) return; if (dead) { q.destroy(); return; } api.air = q; $('.stg', L.air).api = q; who = ''; var V = KY[0]; q.shift(V[4], V[5], 1); q.st.d = q.st.td = V[3]; q.ready.then(function () { if (!still && scrollY < 60) q.intro(2.4); on(1); setTimeout(frames, 1800); }); }).catch(function () { $('.stg', L.air).classList.add('v3-no'); frames(); });

  function far(k) { var n = innerWidth < 720, w = innerWidth / innerHeight > 1.25; return k === 'heli' ? (n ? 1.2 : w ? 1.12 : 1.26) : n ? 1.7 : w ? 1.45 : 1.5; }
  function put2(q, k, x) { var n = innerWidth < 720, w = innerWidth / innerHeight > 1.25; q.shift((w ? .1 : 0) + x, n ? .1 : k === 'heli' ? (w ? .02 : -.05) : w ? .02 : -.04); }
  /* холст у всех сцен общий: рисует только та, что на экране */
  var who = '';
  function stage(k) { if (who === k || k && !api[k]) return; who = k; for (var z in api) if (z !== k) api[z].sleep(true); if (k) api[k].sleep(false); }
  /* кнопки первого экрана: режут и просвечивают самолёт сразу, прокрутка возвращает как было */
  var man = '';
  function live(k) { var q = api.air, B = $$('.lv button', m); if (!q || !q.live) return; if (k === 'gear') { var g = B[3].getAttribute('aria-pressed') !== 'true'; q.act('gear', g ? 1 : 0); B[3].setAttribute('aria-pressed', g); return; } man = man === k ? '' : k; q._m = man || 'paint'; q.mode(q._m); if (man) q.amount(man === 'cut' ? .5 : 1); B.forEach(function (b, i) { if (i < 3) b.setAttribute('aria-pressed', b.dataset.v === man); }); }
  $('.lv', m).onclick = function (e) { var b = e.target.closest('button'); if (b) live(b.dataset.v); };
  function mode(q, n, amt) { if (q._m !== n) { q._m = n; q.mode(n); } if (n !== 'paint') q.amount(amt); }
  function on(f) {
    raf = 0; if (dead) return; var h = innerHeight, r = hs.getBoundingClientRect(), u = cl(-r.top / h, 0, END), out = r.bottom < 0, k, i;
    /* самолёт */
    var q = api.air, A = u < 3.2; L.air.classList.toggle('on', A); if (A && !out) stage('air'); if (q) { if (A && !(u < .02 && !q._m)) { var V = at(KY, Math.min(u, 2.7)); if (man && u > .16) live(man); if (!man && (q.cur.k < .01 || u > .3)) { mode(q, u < .98 ? 'paint' : u < 1.72 ? 'cut' : 'explode', u < 1.72 ? sm(.98, 1.3, u) * (1 - sm(1.6, 1.72, u)) : sm(1.72, 2.25, u)); } q.view(V[0], V[1], V[2]); q.shift(V[3], V[4]); } }
    /* мотор: круг темноты раскрывается из середины машины */
    var e0 = sm(2.55, 3.05, u), E = u > 2.5 && u < 4.94; L.eng.classList.toggle('on', E); if (E) { L.eng.style.clipPath = e0 < 1 ? 'circle(' + (e0 * 78).toFixed(2) + 'vmax at 56% 48%)' : 'none'; want = Math.round(sm(0, 1, (u - 2.85) / 1.65) * .5 * (NF - 1) + cl((u - 2.85) / 1.65, 0, 1) * .5 * (NF - 1)); cv.style.opacity = (1 - sm(4.62, 4.92, u)).toFixed(3); paint(); }
    if (u > .9) frames(); if (u > 2.6) put('heli'); if (u > 4.2) put('tank');
    /* ворота цеха: закрыты, пока темно, потом разъезжаются */
    var d0 = sm(4.62, 4.92, u), d1 = sm(4.95, 5.36, u), DR = u > 4.6 && u < 5.4; dr.classList.toggle('on', DR); if (DR) { dr.style.opacity = d0.toFixed(3); ds[0].style.transform = 'translateX(' + (-101 * d1).toFixed(2) + '%)'; ds[1].style.transform = 'translateX(' + (101 * d1).toFixed(2) + '%)'; dr.style.setProperty('--g', (1 - d1).toFixed(3)); }
    /* вертолёт уезжает, танк приезжает */
    var s0 = sm(6.02, 6.32, u), s1 = sm(6.32, 6.62, u), HE = u > 4.7 && u < 6.32, TA = u >= 6.32; L.heli.classList.toggle('on', HE); L.tank.classList.toggle('on', TA); 
    if (!out && (HE || TA)) stage(HE ? 'heli' : 'tank'); if (out) stage('');
    if (q = api.heli) { if (HE) { q.view(mix(.28, 1.1, cl((u - 4.95) / 1.6, 0, 1)), .13, far('heli')); put2(q, 'heli', -1.35 * s0); var sp = u > 5.15 ? 1 : 0; if (q.live && hot !== sp) { hot = sp; q.act('eng', sp); } } }
    if (q = api.tank) { if (TA) { mode(q, u > 6.62 ? 'cut' : 'paint', sm(6.62, 7.1, u)); q.view(mix(.3, .96, cl((u - 6.1) / 1.5, 0, 1)), .27, far('tank')); put2(q, 'tank', 1.35 * (1 - s1)); if (u < 6.36) q.shift(1.4, q.st.uy, 1); } }
    /* подписи и полоса */
    var s = u < .42 ? 0 : u < 1.0 ? 1 : u < 1.72 ? 2 : u < 2.62 ? 3 : u < 3.02 ? -1 : u < 4.66 ? 4 : u < 5.32 ? -1 : u < 6.1 ? 5 : u < 6.5 ? -1 : 6;
    if (s !== step) { step = s; T.forEach(function (t, i) { t.classList.toggle('on', i === s); t.inert = i !== s; }); }
    ACT.forEach(function (c, i) { var b = CUT[c[0]], v = cl((u - b[0]) / (b[1] - b[0]), 0, 1); seg[i].firstChild.style.transform = 'scaleX(' + v.toFixed(3) + ')'; if (v > 0 && v < 1 || i === 3 && v === 1 || i === 0 && v === 0) seg[i].setAttribute('aria-current', 'step'); else seg[i].removeAttribute('aria-current'); });
    var dark = u > 2.86 && u < 5.15 && !out; hk.classList.toggle('dkn', dark); hk.classList.toggle('mid', u > 5 && u < 5.34); H.classList.toggle('nt', dark && r.top <= 0);
  }
  function ask() { if (!raf) raf = requestAnimationFrame(function () { on(); }); }
  function rs() { KY = keys(); fN = -1; ask(); }
  $('.hr', m).onclick = function (e) { var b = e.target.closest('button'); if (!b) return; var k = b.dataset.g, y = { air: 0, eng: 3.75, heli: 5.62, tank: 7.25 }[k], t0 = hs.offsetTop + y * innerHeight; frames(); if (k === 'heli' || k === 'tank') { put('heli'); put('tank'); } scrollTo({ top: t0, behavior: still ? 'auto' : 'smooth' }); };
  X.mem('hn', hn + 1); addEventListener('scroll', ask, { passive: true }); addEventListener('resize', rs); on();
  var sc = X.scopes ? X.scopes(m, hero) : null;
  return { off: function () { dead = true; H.classList.remove('nt'); removeEventListener('scroll', ask); removeEventListener('resize', rs); for (var k in api) api[k].destroy(); if (sc) sc(); } };
});
})();
