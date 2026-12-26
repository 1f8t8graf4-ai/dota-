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
    art.innerHTML = '<a class="bk lnk" href="#dict">Все слова</a><h2>' + d.t + '</h2>' + PIC.html(d.p) + '<p class="big">' + X.k(d.s) + '</p><p class="ex"><b>Например.</b> ' + X.k(d.e) + '</p><p class="more">' + (L ? '<a class="btn a" href="#l/' + L[0] + '">' + L[1] + '</a>' : '') + '<a class="lnk" href="#dict/' + n + '">' + DICT[n].t + '</a></p>';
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

/* ---------- кнопки ---------- */
X.route('keys', function (a, m) {
  var mode = KEYS[a] ? a : 'air', sel = null;
  m.innerHTML = '<div class="wrap sec"><h1>Кнопки</h1><p class="lead" style="margin-top:20px">Раскладка для правши. Мышь делает всё, пока целишься, левая рука не уходит с WASD. Нажми на любую кнопку.</p><div class="km" style="margin-top:28px"></div><div class="kb"><div class="kx" aria-hidden="false"></div><div class="ms"></div></div><div class="kq" aria-live="polite"></div></div><section class="sec" style="padding-top:0"><div class="wrap"><h2 class="kt"></h2><div class="kl"></div></div></section>';
  $('.km', m).appendChild(X.seg([['air', 'Самолёт'], ['tank', 'Танк'], ['spaa', 'Зенитка']], mode, function (v) { mode = v; sel = null; draw(); X.set('keys/' + v); }, 'На чём'));
  var MS = '<svg viewBox="0 0 220 300" role="group" aria-label="Мышь"><path class="bd" d="M110 8C50 8 26 52 26 110v86c0 60 34 96 84 96s84-36 84-96v-86C194 52 170 8 110 8z"/><path class="mk" data-k="LMB" tabindex="0" role="button" d="M106 12C56 13 32 52 32 108v14h74z"/><path class="mk" data-k="RMB" tabindex="0" role="button" d="M114 12c50 1 74 40 74 96v14h-74z"/><rect class="mk" data-k="Wheel" tabindex="0" role="button" x="96" y="44" width="28" height="56" rx="14"/><path class="mk" data-k="M5" tabindex="0" role="button" d="M12 118q-6 18-4 38l18 0v-42z"/><path class="mk" data-k="M4" tabindex="0" role="button" d="M8 162q0 22 6 40l12-4v-36z"/></svg>';
  function nm(k) { return { LMB: 'Левая кнопка мыши', RMB: 'Правая кнопка мыши', Wheel: 'Колесо, нажать', M4: 'Мышь 4, боковая ближе к тебе', M5: 'Мышь 5, боковая дальше', Space: 'Пробел', Ctrl: 'Strg, он же Ctrl' }[k] || k.replace(/^D(\d)$/, '$1'); }
  var SH = { air: { D1: 'тепло', D2: 'лазер', D3: '◎ пушка', D4: '◎ НАР', D5: 'КОЭП', D0: 'заряд', R: 'выбор', T: 'цель', U: 'бомба', F: 'крыло', G: 'шасси', H: 'тормоз', J: 'прыг', Y: 'держи', X: 'камера', C: 'голова', V: 'вид', B: 'БВБ', F1: 'базы', Ctrl: 'НАР', Space: 'пустить' }, tank: { D1: 'лом', D2: 'кума', D3: 'фугас', D4: 'ракета', D5: 'арта', D6: 'тушить', R: 'сверху', G: 'дым', H: 'дым', V: 'засвет', F: 'чинить', X: 'ракета', B: 'бинокль', Q: 'ближе', E: 'дальше', Space: 'пулемёт' }, spaa: { X: 'ракета', T: 'цель', Y: 'метка', R: 'радар', C: 'экран', V: 'засвет' } };
  function find(k) { return KEYS[mode].L.filter(function (q) { return q[0] === k; })[0]; }
  function card(q) { return '<h3>' + q[1] + '</h3><p class="kn">' + nm(q[0]) + '</p><dl class="kd"><dt>Зачем</dt><dd>' + X.k(q[2]) + '</dd><dt>Когда жать</dt><dd>' + X.k(q[3]) + '</dd>' + (q[4] ? '<dt>Если держать</dt><dd>' + X.k(q[4]) + '</dd>' : '') + (q[5] ? '<dt>Вместе с Alt</dt><dd>' + X.k(q[6]) + '</dd>' : '') + '</dl>'; }
  function pick(k) { var q = find(k); if (!q) return; sel = k; $('.kq', m).innerHTML = '<div class="kc">' + card(q) + '</div>'; mark(); }
  function mark() { $$('[data-k]', $('.kb', m)).forEach(function (b) { var q = find(b.dataset.k); b.classList.toggle('has', !!q); b.classList.toggle('sel', b.dataset.k === sel); if (b.tagName !== 'BUTTON') b.setAttribute('aria-label', q ? nm(b.dataset.k) + ': ' + q[1] : nm(b.dataset.k)); else { b.disabled = !q; var s = $('small', b); if (s) s.textContent = q ? SH[mode][b.dataset.k] || q[1] : ''; } }); }
  function draw() {
    $('.kx', m).innerHTML = KEYS.rows.map(function (r) { return '<div class="kr">' + r.map(function (k) { return '<button type="button" class="kk" data-k="' + k[0] + '" style="flex:' + (k[2] || 1) + '"><b>' + k[1] + '</b><small></small></button>'; }).join('') + '</div>'; }).join('');
    $('.ms', m).innerHTML = MS; mark(); $('.kt', m).textContent = 'Всё по порядку: ' + KEYS[mode].n.toLowerCase();
    $('.kl', m).innerHTML = KEYS[mode].L.map(function (q) { return '<div class="ki" data-t><span class="kv2"><kbd>' + ({ LMB: 'ЛКМ', RMB: 'ПКМ', Wheel: 'Колесо', M4: 'Мышь 4', M5: 'Мышь 5', Space: 'Пробел', Ctrl: 'Strg' }[q[0]] || nm(q[0])) + '</kbd></span><div><h3>' + q[1] + '</h3><p>' + X.k(q[2]) + '</p></div><div><p>' + X.k(q[3]) + '</p>' + (q[4] ? '<p><b>Держать.</b> ' + X.k(q[4]) + '</p>' : '') + (q[5] ? '<p><b>С Alt.</b> ' + X.k(q[6]) + '</p>' : '') + '</div></div>'; }).join('');
    X.terms($('.kl', m)); pick(mode === 'spaa' ? 'Wheel' : 'M4');
  }
  $('.kb', m).onclick = function (e) { var b = e.target.closest('[data-k]'); if (b) pick(b.dataset.k); };
  $('.kb', m).onkeydown = function (e) { if ((e.key === 'Enter' || e.key === ' ') && e.target.tagName !== 'BUTTON') { var b = e.target.closest('[data-k]'); if (b) { e.preventDefault(); pick(b.dataset.k); } } };
  draw(); return { t: 'Кнопки' };
});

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
  { k: 'radar', n: 'Радар по полочкам', s: 'Каждая чёрточка, палочка и надпись на экране.', p: 'radar:all', g: 'Экраны' },
  { k: 'spo', n: 'СПО: кто на тебя смотрит', s: 'Буквы, кружки, писк. Кто светит и куда крутить.', p: 'spo:lock', g: 'Экраны' },
  { k: 'heat', n: 'Тепловая ракета', s: 'Захват, звук, ловушки врага, пуск в лоб и в хвост.', p: 'top:ir', g: 'Воздух' },
  { k: 'radarm', n: 'Радарная ракета', s: 'С подсветом и со своим радаром. Зона пуска.', p: 'top:arh', g: 'Воздух' },
  { k: 'dodge', n: 'Уйти от ракеты', s: 'Тепловая, радарная, зенитная. Три разных спасения.', p: 'top:notch', g: 'Выжить' },
  { k: 'arm', n: 'Снять зенитку', s: 'ПРР летит на того, кто светит.', p: 'top:arm', g: 'Выжить' }
];
X.route('learn', function (a, m) {
  var done = X.mem('done') || {}, n = LS.filter(function (l) { return done[l.k]; }).length;
  m.innerHTML = '<div class="wrap sec"><h1>Уроки</h1><p class="lead" style="margin-top:20px">Сначала показываю, как надо, потом делаешь сам. Кнопки такие же, как в игре.' + (n ? ' Пройдено ' + n + ' из ' + LS.length + '.' : '') + '</p><ol class="ll">' + LS.map(function (l, i) { return '<li class="rv"><a href="#l/' + l.k + '">' + PIC.html(l.p) + '<span><h2>' + l.n + '</h2><p>' + l.s + '</p></span>' + (done[l.k] ? '<em>Пройден</em>' : '') + '</a></li>'; }).join('') + '</ol><h2 style="margin-top:clamp(56px,8vw,100px)">Куда бить</h2><p class="lead" style="margin-top:16px">Пять машин, которые встретишь чаще всего. Где тонко, там и бей.</p><div class="gw">' + [['t72', 'Т‑72'], ['leo', 'Леопард 2'], ['abrams', 'Абрамс'], ['pantsir', 'Панцирь‑С1'], ['tung', 'Тунгуска']].map(function (v) { return '<a class="cw vh" href="#v/' + v[0] + '"><img src="img/v/' + v[0] + '.webp" alt="" loading="lazy"><strong>' + v[1] + '</strong></a>'; }).join('') + '</div></div>';
  var stop = PIC.live(m); return { t: 'Уроки', off: stop };
});

/* сам урок живёт в js/game.js */
X.route('l', function (a, m) {
  var q = a.split('/'), l = LS.filter(function (z) { return z.k === q[0]; })[0]; if (!l) { location.hash = '#learn'; return; }
  var dead = false, g = null; m.innerHTML = '<div class="gm wait"></div>';
  if (l.k === 'radar' || l.k === 'spo') { X.js('js/snd.js').then(function () { return X.js('js/sams.js'); }).then(function () { return X.js('js/tour.js'); }).then(function () { if (!dead) g = TOUR.open($('.gm', m), l); }).catch(function (e) { console.error(e); }); return { t: l.n, off: function () { dead = true; if (g) g.close(); } }; }
  Promise.all([X.three(), X.js('js/snd.js')]).then(function () { return Promise.all([X.js('js/world.js'), X.js('js/fly.js')]); }).then(function () { return X.js('js/game.js'); }).then(function () { return X.js('js/lessons.js'); }).then(function () { if (!dead) g = GAME.open($('.gm', m), l, q[1] || '', q[2] || ''); }).catch(function (e) { console.error(e); if (!dead) $('.gm', m).innerHTML = '<div class="wrap sec"><h2>' + esc(l.n) + '</h2><p class="lead">3D здесь не запускается. Обнови страницу или открой её в другом браузере.</p></div>'; });
  return { t: l.n, off: function () { dead = true; if (g) g.close(); } };
});
})();
