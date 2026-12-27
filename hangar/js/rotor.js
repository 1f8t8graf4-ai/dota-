/* Как вертолёт держится в воздухе: живой механизм винта. Ручка, шаг и педали двигают настоящую тарелку автомата перекоса */
(function () {
'use strict';
var $ = X.$, $$ = X.$$;
function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
var TYP = {
  mi: { t: 'Один винт и хвост', ids: /^mi_/, o: { nb: 5 }, s: 'Так устроены Ми‑24, Ми‑28 и Ми‑8' },
  ka: { t: 'Два винта навстречу', ids: /^ka_/, o: { nb: 3, co: 1 }, s: 'Так устроены Ка‑50, Ка‑52 и Ка‑29' }
};
/* шаги: [узел, что происходит, положение органов {c,f,s,y,m1,m2}, живая демонстрация] */
var WAY = {
  mi: [['inp', 'Слева приходят валы от двух моторов. Каждый крутит редуктор сам по себе.', {}], ['mcx', 'Один заглох. Ролики в муфте отпустили его вал, а второй мотор тянет дальше. Заглохнут оба, винт продолжит крутиться от воздуха снизу, и вертолёт сядет.', { m1: 0 }], ['plan', 'Турбина делает 15 тысяч оборотов в минуту, винт Ми‑24 всего 240. Шестерни меняют скорость на силу.', {}], ['swr', 'Рычаг шага вверх. Тарелка поехала вверх, все пять лопастей стали круче, вертолёт пошёл вверх.', { c: 1 }, 'c'], ['sws', 'Ручка вперёд. Тарелка наклонилась. Сзади лопасть берёт круче, спереди положе, и так на каждом обороте.', { f: 1 }, 'f'], ['flap', 'Поэтому сзади лопасти взлетают, спереди опускаются. Весь круг винта лёг вперёд и потащил вертолёт за собой.', { f: 1 }], ['tail', 'Винт крутят в одну сторону, а корпус рвётся в другую. Его держит хвостовой винт: туда отсюда идёт вал. Педалями меняешь его силу, и нос поворачивается.', { y: 1 }, 'y']],
  ka: [['inp', 'Слева приходят валы от двух моторов. Каждый крутит редуктор сам по себе.', {}], ['mcx', 'Один заглох. Ролики в муфте отпустили его вал, а второй мотор тянет дальше.', { m1: 0 }], ['plan', 'Здесь вращение делится на два вала. Один внутри другого, крутятся навстречу.', {}], ['hub2', 'Верхний винт толкает корпус в одну сторону, нижний в другую. Силы гасят друг друга, поэтому хвостовой винт не нужен.', {}], ['swr', 'Рычаг шага вверх. Обе тарелки поднялись, все шесть лопастей стали круче.', { c: 1 }, 'c'], ['thru', 'Ручка вперёд. Нижняя тарелка наклонилась, а эти тяги передали наклон верхней. Оба винта легли вперёд вместе.', { f: 1 }, 'f'], ['link2', 'Педаль. Верхний винт берёт круче, нижний положе. Подъём тот же, а равновесие нарушилось, и корпус крутится на месте.', { y: 1 }, 'y']]
};
var IC = { on: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v8M6.6 6.6a7.6 7.6 0 1 0 10.8 0"/></svg>', x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>' };

X.route('vint', function (k, m) {
  var Y = TYP[k]; if (!Y) { location.hash = '#vint/mi'; return; }
  var S = { c: .35, f: 0, s: 0, y: 0, m1: 1, m2: 1, step: -1, hint: 6, last: '', dem: null, dt: 0, hold: 0 }, api = null, run = null, dead = false, way = WAY[k], PD = { top: 90, bot: 200, left: 0, right: 0 }, V = { a: 0, y: 0, r: 0, u: 0, k: 's' };
  var R = X.el('<section class="eng vint"><div class="stg wait" role="img" aria-label="Механизм винта вертолёта"><p class="nogl">Твой браузер не показывает 3D. Рассказ ниже.</p></div><div class="mot"><h1>Почему он не падает</h1><p>' + Y.t + '. ' + Y.s + '</p></div>'
    + '<aside class="moc" hidden><button type="button" class="mox" aria-label="Закрыть">' + IC.x + '</button><p class="mon"></p><h2></h2><p class="mop"></p><div class="mor"><button type="button" class="mb1" data-d="-1">Назад</button><button type="button" class="mb1 w" data-d="1">Дальше</button></div></aside>'
    + '<div class="vmi" aria-hidden="true"><i></i></div>'
    + '<div class="mok"><div class="mom"></div><div class="mod"><div class="vpd" role="slider" tabindex="0" aria-label="Ручка: стрелками наклоняй винт" aria-valuetext="прямо"><i></i><span>вперёд</span></div><div class="mow"><p class="mol" aria-live="polite"></p><div class="vsl"><label><span>Шаг винта</span><input class="sld" data-k="c" type="range" min="0" max="100" value="35" aria-label="Шаг винта"></label><label><span>Педали</span><input class="sld" data-k="y" type="range" min="-100" max="100" value="0" aria-label="Педали"></label></div></div><div class="mob"><span>Моторы</span><button type="button" class="mb2 on" data-m="m1" aria-pressed="true" aria-label="Первый мотор">1</button><button type="button" class="mb2 on" data-m="m2" aria-pressed="true" aria-label="Второй мотор">2</button></div></div></div></section>');
  m.appendChild(R);
  var st = $('.stg', R), et = $('.mot', R), ek = $('.mok', R), em = $('.mom', R), card = $('.moc', R), el = $('.mol', R), pd = $('.vpd', R), nb = $('i', pd), mi = $('.vmi i', R), IS = {}; $$('input', R).forEach(function (i) { IS[i.dataset.k] = i; });
  var sw = X.seg([['mi', 'Миль'], ['ka', 'Камов']], k, function (v) { location.hash = '#vint/' + v; }, 'Чей вертолёт'); em.appendChild(sw);
  var seg = X.seg([['whole', 'Целый'], ['cut', 'Разрез'], ['open', 'По частям']], 'cut', function (v) { S.step = -1; shut(); if (api) { api.mode(v); if (v === 'open') run.show = 0; else run.show = 1; } pads(); }, 'Вид'); em.appendChild(seg);
  var bw = X.el('<button type="button" class="mb1 w how">Как это работает</button>'); em.appendChild(bw); bw.onclick = function () { go(0); };
  function pads() { var h = R.clientHeight, ph = R.clientWidth < 720; PD.top = et.offsetTop + et.offsetHeight + (ph ? 2 : 0); PD.bot = h - ek.offsetTop + (ph ? 10 : 20); var wide = R.clientWidth > 760, lb = api && api.modeName === 'open' && wide && card.hidden ? Math.min(178, R.clientWidth * .165) : 0; PD.left = lb; PD.right = !card.hidden && !ph ? Math.min(340, R.clientWidth * .34) : lb; if (ph) { var dk = $('.mod', R); card.style.bottom = card.hidden ? '' : h - (ek.offsetTop + dk.offsetTop) + 8 + 'px'; if (!card.hidden) PD.bot = h - card.offsetTop + 6; } }
  function open(t, d, n) { $('h2', card).textContent = t; $('.mop', card).textContent = d; $('.mon', card).textContent = n || ''; $('.mon', card).hidden = !n; $('.mor', card).hidden = !n; card.hidden = false; card.classList.remove('in'); void card.offsetWidth; card.classList.add('in'); R.classList.add('hc'); pads(); }
  function shut() { if (card.hidden) return; card.hidden = true; R.classList.remove('hc'); S.step = -1; S.dem = null; pads(); }
  function put(q) { ['c', 'f', 's', 'y'].forEach(function (z) { S[z] = q[z] == null ? (z === 'c' ? .35 : 0) : q[z]; }); ['m1', 'm2'].forEach(function (z) { S[z] = q[z] == null ? 1 : q[z]; }); ui(); }
  function ui() { IS.c.value = Math.round(S.c * 100); IS.y.value = Math.round(S.y * 100); IS.c.style.setProperty('--v', IS.c.value + '%'); IS.y.style.setProperty('--v', (S.y + 1) * 50 + '%'); nb.style.transform = 'translate(' + (S.s * 27).toFixed(1) + 'px,' + (-S.f * 27).toFixed(1) + 'px)'; pd.setAttribute('aria-valuetext', S.f > .3 ? 'вперёд' : S.f < -.3 ? 'назад' : S.s > .3 ? 'вправо' : S.s < -.3 ? 'влево' : 'прямо'); $$('[data-m]', R).forEach(function (b) { var on = S[b.dataset.m] > .5; b.setAttribute('aria-pressed', on); b.classList.toggle('on', on); }); }
  $('.mox', card).onclick = function () { shut(); if (api) api.focus(null); put({}); };
  function go(i) { if (!api) return; if (i < 0 || i >= way.length) { shut(); api.focus(null); put({}); return; } var w = way[i], u = api.model.by[w[0]]; if (api.modeName !== 'cut') { seg.set('cut'); api.mode('cut'); } run.show = 1; S.step = i; put(w[2]); S.dem = w[3] || null; S.dt = 0; api.focus(w[0], { plan: 1.7, mcx: 1.4, swr: 1.5, sws: 1.9, flap: 1.25, hub2: 1.7, thru: 1.2, link2: 1.2, tail: 1.5 }[w[0]] || 1.2); var vw = u.view || [.62, .18]; api.view(vw[0], vw[1]); S.hint = 0; open(u.t, w[1], (i + 1) + ' из ' + way.length); $('[data-d="-1"]', card).disabled = i === 0; $('[data-d="1"]', card).textContent = i === way.length - 1 ? 'Готово' : 'Дальше'; }
  $$('.mor button', card).forEach(function (b) { b.onclick = function () { go(S.step + +b.dataset.d); }; });
  function grab() { S.dem = null; S.hint = 0; }
  $$('input', R).forEach(function (i) { i.oninput = function () { grab(); S[i.dataset.k] = i.value / 100; ui(); }; i.onchange = function () { if (i.dataset.k === 'y') { S.y = 0; ui(); } }; });
  $$('[data-m]', R).forEach(function (b) { b.onclick = function () { S.hint = 0; S[b.dataset.m] = S[b.dataset.m] ? 0 : 1; ui(); }; });
  function mv(e) { var b = pd.getBoundingClientRect(), x = (e.clientX - b.left - b.width / 2) / (b.width * .36), y = (e.clientY - b.top - b.height / 2) / (b.height * .36), l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } S.s = x; S.f = -y; ui(); }
  pd.onpointerdown = function (e) { grab(); S.hold = 1; pd.setPointerCapture(e.pointerId); mv(e); e.preventDefault(); pd.focus({ preventScroll: true }); }; pd.onpointermove = function (e) { if (S.hold) mv(e); }; pd.onpointerup = pd.onpointercancel = function () { S.hold = 0; S.f = S.s = 0; ui(); };
  pd.onkeydown = function (e) { var q = { ArrowUp: [1, 0], ArrowDown: [-1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[e.key]; if (!q) return; e.preventDefault(); grab(); S.f = q[0]; S.s = q[1]; ui(); }; pd.onkeyup = pd.onblur = function () { if (!S.hold) { S.f = S.s = 0; ui(); } };
  function txt() {
    if (!S.m1 && !S.m2) return 'Моторы стоят. Винт ещё крутится от встречного воздуха, хватит на одну мягкую посадку.';
    if (S.hint > 0) return 'Потяни круг слева, это ручка. Или нажми на любую деталь.';
    if (Math.abs(S.y) > .15) return k === 'mi' ? 'Главный винт не меняется вообще. Сильнее или слабее тянет хвостовой, и нос поворачивается.' : 'Верхний винт взял одно, нижний другое. Подъём тот же, корпус крутится.';
    if (S.f > .25) return 'Тарелка легла вперёд, винт за ней. Вертолёт пошёл вперёд.'; if (S.f < -.25) return 'Винт лёг назад. Так тормозят.'; if (S.s > .25) return 'Винт лёг вправо, вертолёт пошёл вправо.'; if (S.s < -.25) return 'Винт лёг влево, вертолёт пошёл влево.';
    if (S.c > .6) return 'Лопасти круче, подъём больше. Лезет вверх. В игре это [W].'; if (S.c < .16) return 'Лопасти почти плоские. Винт крутится так же быстро, а подъёма нет. В игре это [S].';
    if (!S.m1 || !S.m2) return 'Летит на одном моторе. Муфта отцепила мёртвый, чтобы он не тормозил винт.';
    return 'Висит. Подъём ровно такой, сколько весит вертолёт.';
  }
  function say() { var s = txt(); if (s === S.last) return; S.last = s; el.innerHTML = X.k ? X.k(s) : s; }
  var MI = { mi: { s: [117, 27], f: [90, 27], t: [117, 90] }, ka: { s: [80, 27], f: [81, 27], t: [80, 81] } }[k];
  function tick(dt) {
    S.hint -= dt; if (S.dem) { S.dt += dt; var w = .5 - .5 * Math.cos(S.dt * 1.5); if (S.dem === 'c') S.c = .10 + .9 * w; else if (S.dem === 'f') S.f = -.2 + 1.2 * w; else S.y = Math.sin(S.dt * 1.2); ui(); }
    var n = S.m1 || S.m2 ? 1 : .55, d = 1 - Math.exp(-dt * 1.2); run.n += (n - run.n) * d; run.col = S.c; run.f = S.f; run.s = S.s; run.yaw = S.y; run.m1 += ((S.m1 ? 1 : 0) - run.m1) * d * 1.4; run.m2 += ((S.m2 ? 1 : 0) - run.m2) * d * 1.4;
    /* силуэт рядом: что делает вертолёт */
    var vk = Math.abs(S.y) > .15 ? 't' : Math.abs(S.s) > Math.max(.2, Math.abs(S.f)) ? 'f' : 's', e = 1 - Math.exp(-dt * 5); if (vk !== V.k) { V.k = vk; V.a = 0; mi.className = vk; var z = MI[vk]; mi.style.width = z[0] + 'px'; mi.style.height = z[1] + 'px'; mi.style.webkitMaskImage = mi.style.maskImage = 'url(img/h/' + k + '_' + vk + '.webp)'; }
    var ta = vk === 's' ? -S.f * 11 : vk === 'f' ? S.s * 14 : 0; if (vk === 't') V.a += S.y * dt * 60; else V.a += (ta - V.a) * e; V.y += (((S.c - .35) * -30) - V.y) * e * .6; V.x = (V.x || 0) + ((vk === 's' ? -S.f * 14 : vk === 'f' ? S.s * 14 : 0) - (V.x || 0)) * e * .5; mi.style.transform = 'translate(-50%,-50%) translate(' + V.x.toFixed(1) + 'px,' + V.y.toFixed(1) + 'px) rotate(' + V.a.toFixed(1) + 'deg)'; say();
  }
  V.k = ''; ui();
  var zg = function () { return api ? api.go.d : null; }, zs = function (d, fit) { if (!api) return; if (fit) { shut(); api.home(); } else api.zoom(d / api.go.d); }, zm = X.zoomer(zg, zs, .16), zw = X.wheelz(st, zg, zs, .16); $('.mom', R).appendChild(zm);
  var ro = window.ResizeObserver ? new ResizeObserver(pads) : null; if (ro) { ro.observe(R); ro.observe(et); ro.observe(ek); }
  function night() { document.documentElement.classList.toggle('nt', !dead && R.getBoundingClientRect().bottom > 90); } addEventListener('scroll', night, { passive: true }); night(); pads();
  X.js('js/three.min.js').then(function () { return X.js('js/mech.js'); }).then(function () { return X.js('js/m-rot.js'); }).then(function () {
    if (dead) return; pads(); try { api = MECH.mount(st, { build: function () { return MOT.rotor(Y.o); }, az: .5, el: .13, edge: 1, top: function () { return PD.top; }, bot: function () { return PD.bot; }, left: function () { return PD.left; }, right: function () { return PD.right; }, onpick: function (u) { if (u) { S.step = -1; S.dem = null; open(u.t, u.d); } else { shut(); put({}); } } }); } catch (x) { st.classList.remove('wait'); st.classList.add('no'); return; }
    api.ready.then(function () { if (dead) return; run = api.D.run; run.show = 1; way = way.filter(function (w) { return api.model.by[w[0]]; }); api.tick = tick; R._api = api; });
  }).catch(function () { st.classList.remove('wait'); st.classList.add('no'); });
  var L = K.P.filter(function (p) { return Y.ids.test(p.id); }).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); });
  m.appendChild(X.el('<section class="sec"><div class="wrap"><div class="who"><div data-t class="rv"><p class="big">Крыло держит самолёт, пока он летит. У вертолёта крылья крутятся сами, поэтому он может стоять на месте.</p><p>Управляют им только углом лопастей. Обороты винта в полёте почти не меняются: больше шаг, больше подъём.</p></div><dl class="fx rv" style="--i:1"><div><dt>Винт Ми‑24</dt><dd>около 240 оборотов в минуту</dd></div><div><dt>Винт Ми‑8</dt><dd>около 192 оборотов в минуту</dd></div><div><dt>Зато у турбины</dt><dd>15 тысяч</dd></div><div><dt>В игре</dt><dd><kbd>W</kbd> вверх, <kbd>S</kbd> вниз, мышь показывает, куда лететь</dd></div></dl></div></div></section>'));
  m.appendChild(X.el('<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Кто так летает</h2><div class="gp">' + L.map(X.cp).join('') + '</div></div></section>'));
  return { t: 'Как летает вертолёт', off: function () { dead = true; zm.off(); zw(); removeEventListener('scroll', night); document.documentElement.classList.remove('nt'); if (ro) ro.disconnect(); if (api) api.destroy(); } };
});
})();
