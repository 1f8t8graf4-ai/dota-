/* Словарь, кнопки, список уроков */
(function () {
'use strict';
var $ = X.$, $$ = X.$$, esc = X.esc;

/* ---------- словарь: слева слова, справа одно слово крупно ---------- */
X.route('dict', function (id, m) {
  var K0 = Object.keys(DICT), cur = DICT[id] ? id : null, q = '', stop = null, wide = matchMedia('(min-width:860px)');
  m.innerHTML = '<div class="wrap sec dc"><div class="dl"><h1>Словарь</h1><label class="inp" style="margin-top:24px">' + X.I.find + '<input type="search" placeholder="Что непонятно?" aria-label="Найти слово" autocomplete="off"></label><nav class="dw" aria-label="Слова"></nav></div><article class="dv" aria-live="polite"></article></div>';
  var nav = $('.dw', m), art = $('.dv', m), inp = $('input', m);
  function list() {
    var z = q.toLowerCase().replace(/ё/g, 'е'), L = K0.filter(function (k) { var d = DICT[k]; return !z || (d.t + ' ' + d.s).toLowerCase().replace(/ё/g, 'е').indexOf(z) >= 0; });
    nav.innerHTML = L.length ? DGR.map(function (g) { var a = L.filter(function (k) { return DICT[k].g === g[0]; }); return a.length ? '<h3>' + g[1] + '</h3><ul>' + a.map(function (k) { return '<li><a href="#dict/' + k + '" data-k="' + k + '"' + (k === cur ? ' aria-current="true"' : '') + '>' + DICT[k].t + '</a></li>'; }).join('') + '</ul>' : ''; }).join('') : '<p class="cap" style="margin-top:22px">Такого слова тут нет. Попробуй иначе.</p>';
  }
  function show(k, scroll) {
    cur = k; var d = DICT[k]; if (stop) stop(); stop = null;
    if (!d) { art.innerHTML = ''; m.firstChild.classList.remove('one'); return; }
    m.firstChild.classList.add('one');
    var i = K0.indexOf(k), n = K0[(i + 1) % K0.length], L = lessonFor(k);
    art.innerHTML = '<a class="bk lnk" href="#dict">Все слова</a><h2>' + d.t + '</h2>' + PIC.html(d.p) + '<p class="big">' + X.k(d.s) + '</p><p class="ex"><b>Например.</b> ' + X.k(d.e) + '</p><p class="more">' + (/^(psk|spr|tws|bvb|pd|sdc|irst|notch)$/.test(k) ? '<a class="btn a" href="#when">Когда его включать</a>' : L ? '<a class="btn a" href="#l/' + L[0] + '">' + L[1] + '</a>' : '') + '<a class="lnk" href="#dict/' + n + '">' + DICT[n].t + '</a></p>';
    stop = PIC.live(art); $$('a', nav).forEach(function (a) { if (a.dataset.k === k) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    var on = $('[aria-current]', nav); if (on && wide.matches && !scroll) nav.scrollTop = on.offsetTop - nav.offsetTop - nav.clientHeight * .4;
    if (scroll && !wide.matches) scrollTo(0, 0);
  }
  inp.oninput = function () { q = this.value; list(); };
  m.onclick = function (e) { var a = e.target.closest('a[href^="#dict"]'); if (!a) return; e.preventDefault(); e.stopPropagation(); var k = a.getAttribute('href').split('/')[1]; X.set('dict' + (k ? '/' + k : '')); show(k, true); };
  if (!cur && wide.matches) cur = 'spo'; list(); show(cur);
  return { t: cur && DICT[cur] ? DICT[cur].t : 'Словарь', off: function () { if (stop) stop(); m.onclick = null; } };
});
var LF = { spo: 'spo', rtr: 'arm', radar: 'radar', psk: 'radar', spr: 'radar', tws: 'radar', bvb: 'radar', pd: 'radar', sdc: 'radar', irst: 'radar', zone: 'radarm', sarh: 'radarm', arh: 'radarm', crank: 'radarm', ir: 'heat', front: 'heat', irccm: 'heat', flare: 'dodge', multi: 'dodge', notch: 'dodge', arm: 'arm', band: 'arm', nar: 'rockets', ccip: 'rockets', kab: 'gbt', gsn: 'cam', lock: 'cam', tochka: 'cam', beam: 'beam', laser: 'laser', tgp: 'laser', ccrp: 'bombs', poi: 'bombs', he: 'bombs', retard: 'bombs', napalm: 'bombs', guns: 'guns', thermal: 'cam', turn: 'fly', energy: 'fly' };
function lessonFor(k) { var l = LF[k] && (window.LS || []).filter(function (q) { return q.k === LF[k]; })[0]; return l ? [l.k, 'Урок: ' + l.n] : null; }

/* ---------- уроки ---------- */
window.LS = [
  { k: 'fly', n: 'Полёт', s: 'Мышь — куда лететь. Газ, вираж, не воткнуться в землю.', p: 'top:turn', g: 'Сначала' },
  { k: 'guns', n: 'Пушка', s: 'По самолёту с упреждением и по танку в крышу.', p: 'top:lead', g: 'Сначала' },
  { k: 'rockets', n: 'Ракеты без наведения', s: 'НАР с вычислителем и на глаз.', p: 'hud:ccip', g: 'По земле' },
  { k: 'bombs', n: 'Бомбы', s: 'Кружок, точка на земле и сброс вслепую.', p: 'side:ccrp', g: 'По земле' },
  { k: 'cam', n: 'Ракета с камерой', s: 'Мэверик, Х‑29Т, KD‑88: захват танка и захват точки.', p: 'seek:tv', g: 'По земле' },
  { k: 'gbt', n: 'Бомба с камерой', s: 'КАБ‑500Кр: с какой высоты и откуда.', p: 'seek:point', g: 'По земле' },
  { k: 'laser', n: 'Лазер', s: 'Х‑25, Х‑29Л, GBU‑12. Камера под крылом и лазер в носу.', p: 'side:laser', g: 'По земле' },
  { k: 'beam', n: 'Вихрь', s: 'Держи крест, ракета едет внутри луча.', p: 'side:beam', g: 'По земле' },
  { k: 'heli', n: 'Вертолёт: из‑за холма', s: 'Висеть, выглянуть, ударить «Вихрем» и спрятаться.', p: 'side:heli', g: 'По земле' },
  { k: 'lmurz', n: 'ЛМУР: захват до пуска', s: 'Выглянул, схватил танк, пустил и сразу за холм.', p: 'side:heli', g: 'По земле' },
  { k: 'lmur', n: 'Сесть в ракету', s: 'ЛМУР (УПР) у «Михалыча»: пустил не глядя, потом рулишь её камерой.', p: 'side:lmur', g: 'По земле' },
  { k: 'radar', n: 'Радар по полочкам', s: 'Каждая чёрточка, палочка и надпись на экране.', p: 'radar:all', g: 'Экраны' },
  { k: 'spo', n: 'СПО: кто на тебя смотрит', s: 'Буквы, кружки, писк. Кто светит и куда крутить.', p: 'spo:lock', g: 'Экраны' },
  { k: 'heat', n: 'Тепловая ракета', s: 'Захват, звук, ловушки врага, пуск в лоб и в хвост.', p: 'top:ir', g: 'Воздух' },
  { k: 'radarm', n: 'Радарная ракета', s: 'С подсветом и со своим радаром. Зона пуска.', p: 'top:arh', g: 'Воздух' },
  { k: 'dodge', n: 'Уйти от ракеты', s: 'Тепловая, радарная, зенитная. Три разных спасения.', p: 'top:notch', g: 'Выжить' },
  { k: 'arm', n: 'Снять зенитку', s: 'ПРР летит на того, кто светит.', p: 'top:arm', g: 'Выжить' }
];
X.route('learn', function (a, m) {
  var done = X.mem('done') || {}, n = LS.filter(function (l) { return done[l.k]; }).length;
  m.innerHTML = '<div class="wrap sec"><h1>Уроки</h1><p class="lead" style="margin-top:20px">Сначала показываю, как надо, потом делаешь сам. Кнопки такие же, как в игре.' + (n ? ' Пройдено ' + n + ' из ' + LS.length + '.' : '') + '</p>' + [['Сначала', 'Взлететь и попасть из пушки'], ['По земле', 'Танки, базы и точки'], ['Экраны', 'Понять, что показывает и почему пищит'], ['Воздух', 'Сбить другого'], ['Выжить', 'Чтобы не сбили тебя']].map(function (z) { var Z = LS.filter(function (l) { return l.g === z[0]; }), k = Z.filter(function (l) { return done[l.k]; }).length; return '<div class="lch rv"><h2>' + z[0] + '</h2><p>' + z[1] + (k ? '. Пройдено ' + k + ' из ' + Z.length : '') + '</p></div><ol class="ll">' + Z.map(function (l) { return '<li class="rv"><a href="#l/' + l.k + '">' + PIC.html(l.p) + '<span><h3>' + l.n + '</h3><p>' + l.s + '</p></span>' + (done[l.k] ? '<em>Пройден</em>' : '') + '</a></li>'; }).join('') + '</ol>'; }).join('') + '<a class="whc2 rv" href="#games"><div><h2>Мини‑игры</h2><p>Проверь себя за минуту: кто пищит, пускать или рано, какой режим, куда бить танк.</p></div></a><a class="whc2 rv" href="#brif"><div><h2>Маршрут до боя</h2><p>Двадцать три карты из игры. Нарисуй, куда ехать, и посмотри свой ролик, пока грузится катка.</p></div></a><a class="whc2 rv" href="#when"><div><h2>Какой режим включить</h2><p>Восемь ситуаций, восемь режимов радара. Нажал не тот, и сразу видно почему.</p><span class="btn">Попробовать</span></div>' + PIC.html('top:doppler') + '</a><h2 style="margin-top:clamp(56px,8vw,100px)">Куда бить</h2><p class="lead" style="margin-top:16px">Пять машин, которые встретишь чаще всего. Где тонко, там и бей.</p><div class="gw">' + [['t72', 'Т‑72'], ['leo', 'Леопард 2'], ['abrams', 'Абрамс'], ['pantsir', 'Панцирь‑С1'], ['tung', 'Тунгуска']].map(function (v) { return '<a class="cw vh" href="#v/' + v[0] + '"><img src="img/v/' + v[0] + '.webp" alt="" loading="lazy"><strong>' + v[1] + '</strong></a>'; }).join('') + '</div></div>';
  var stop = PIC.live(m); return { t: 'Уроки', off: stop };
});

/* сам урок живёт в js/game.js */
X.route('l', function (a, m) {
  var q = a.split('/'), l = LS.filter(function (z) { return z.k === q[0]; })[0]; if (!l) { location.hash = '#learn'; return; }
  var dead = false, g = null; m.innerHTML = '<div class="gm wait"></div>';
  if (l.k === 'radar' || l.k === 'spo') { X.js('js/snd.js').then(function () { return X.js('js/sams.js'); }).then(function () { return X.js('js/tour.js'); }).then(function () { if (!dead) g = TOUR.open($('.gm', m), l); }).catch(function (e) { console.error(e); }); return { t: l.n, off: function () { dead = true; if (g) g.close(); } }; }
  Promise.all([X.three(), X.js('js/snd.js')]).then(function () { return Promise.all([X.js('js/world.js'), X.js('js/fly.js')]); }).then(function () { return X.js('js/game.js'); }).then(function () { return X.js('js/lessons.js'); }).then(function () { if (!dead) g = GAME.open($('.gm', m), l, q[1] || '', q[2] || '', +q[3] || 0); }).catch(function (e) { console.error(e); if (!dead) $('.gm', m).innerHTML = '<div class="wrap sec"><h2>' + esc(l.n) + '</h2><p class="lead">3D здесь не запускается. Обнови страницу или открой её в другом браузере.</p></div>'; });
  return { t: l.n, off: function () { dead = true; if (g) g.close(); } };
});
})();
