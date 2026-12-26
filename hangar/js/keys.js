/* Кнопки: клавиатура и мышь на экране. Нажал на свою — подсветилась. Слой Alt, раскладки QWERTZ и QWERTY, проверка себя */
(function () {
'use strict';
var X = window.X, $ = X.$, $$ = X.$$, D = document;
/* раскладка: у немцев Y и Z поменяны местами. Узнаём сами, помним выбор */
var LAY = null; try { LAY = localStorage.getItem('vk_lay'); } catch (e) {}
var auto = !LAY; LAY = LAY || 'z';
X.lay = function () { return LAY; };
function put(v, hand) { if (LAY === v) return; LAY = v; if (hand) { auto = false; try { localStorage.setItem('vk_lay', v); } catch (e) {} } dispatchEvent(new Event('lay')); }
if (auto && navigator.keyboard && navigator.keyboard.getLayoutMap) { try { navigator.keyboard.getLayoutMap().then(function (m) { var q = m.get('KeyY'); if (q === 'y') put('y'); else if (q === 'z') put('z'); }, function () {}); } catch (e) {} }
/* наша метка → подпись на раскладке читателя */
var MAP = {}; KEYS.rows.forEach(function (r) { r.forEach(function (k) { if (k instanceof Array) MAP[k[0]] = k; }); });
var MN = { LMB: 'ЛКМ', RMB: 'ПКМ', Wheel: 'Колесо', M4: 'Мышь 4', M5: 'Мышь 5' };
function lab(k) { var q = MAP[k]; return MN[k] || (q ? (LAY === 'y' ? q[3] : q[2]) || q[2] || q[0] : k); }
X.keyLab = lab;
/* в текстах пишем по‑немецки: [Y], [Strg]. Для QWERTY меняем на лету */
X.keyText = function (s) { if (LAY !== 'y') return s; return { Y: 'Z', Z: 'Y', Strg: 'Ctrl', Ende: 'End', '´': '=', '^': '`', '#': '\\' }[s] || s; };

var MS = '<svg viewBox="0 0 240 320" role="group" aria-label="Мышь"><defs><linearGradient id="msg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e3e6e1"/></linearGradient></defs><path class="bd" d="M124 10C62 10 36 56 36 116v92c0 64 36 102 88 102s88-38 88-102v-92C212 56 186 10 124 10z"/><path class="mk" data-k="LMB" tabindex="0" role="button" d="M119 16C68 18 42 58 42 116v16h77z"/><path class="mk" data-k="RMB" tabindex="0" role="button" d="M129 16c51 2 77 42 77 100v16h-77z"/><rect class="mk wh" data-k="Wheel" tabindex="0" role="button" x="110" y="46" width="28" height="60" rx="14"/><path class="mk" data-k="M5" tabindex="0" role="button" d="M22 120q-7 20-5 44l20 0v-50z"/><path class="mk" data-k="M4" tabindex="0" role="button" d="M17 170q0 26 7 46l14-5v-41z"/></svg>';

X.route('keys', function (a, m) {
  var mode = KEYS[a] && KEYS[a].L ? a : 'air', alt = false, sel = null, quiz = null, held = {};
  m.innerHTML = '<div class="wrap sec kbw"><h1>Кнопки</h1><p class="lead kbl">Нажми любую: на экране или прямо на своей клавиатуре.</p><div class="kbt"></div><div class="kb"><div class="kx"><div class="kxi"></div></div><div class="kms"></div><div class="kq" aria-live="polite"></div></div></div><section class="sec" style="padding-top:0"><div class="wrap"><h2 class="kt"></h2><div class="kl"></div></div></section>';
  var top = $('.kbt', m), kb = $('.kb', m), kx = $('.kxi', m), ms = $('.kms', m), kq = $('.kq', m);
  top.appendChild(X.seg([['air', 'Самолёт'], ['heli', 'Вертолёт'], ['tank', 'Танк'], ['spaa', 'Зенитка']], mode, function (v) { mode = v; alt = false; sel = null; quiz = null; draw(); X.set('keys/' + v); }, 'На чём'));
  var ab = X.el('<button type="button" class="btn o sm" aria-pressed="false">С Alt</button>'), qb = X.el('<button type="button" class="btn sm">Проверить себя</button>'), ly = X.seg([['z', 'QWERTZ'], ['y', 'QWERTY']], LAY, function (v) { put(v, true); }, 'Раскладка'); ly.classList.add('sm', 'lay2');
  top.appendChild(ab); top.appendChild(qb); top.appendChild(ly);
  ab.onclick = function () { layer(!alt); }; qb.onclick = function () { quiz ? stop() : start(); };
  function L() { return KEYS[mode][alt ? 'A' : 'L']; }
  function find(k, all) { var q = L().filter(function (q) { return q[0] === k; })[0]; return q || all && KEYS[mode].L.filter(function (q) { return q[0] === k; })[0]; }
  function layer(v) { alt = v; if (quiz) stop(); ab.setAttribute('aria-pressed', v ? 'true' : 'false'); ab.classList.toggle('on', v); kb.classList.toggle('alt', v); mark(); pick(find(sel) ? sel : v ? (find('M4') ? 'M4' : 'R') : 'M4'); list(); }
  function board() {
    kx.innerHTML = KEYS.rows.map(function (r) { return '<div class="kr">' + r.map(function (k) { return typeof k === 'number' ? '<i style="flex:' + (k || 11) + '"></i>' : '<button type="button" class="kk" data-k="' + X.esc(k[0]) + '" style="flex:' + (k[4] || 1) + '"><b>' + X.esc(lab(k[0])) + '</b><small></small></button>'; }).join('') + '</div>'; }).join('');
    ms.innerHTML = '<div class="msl"></div>' + MS;
  }
  function nm(k) { var q = { LMB: 'Левая кнопка мыши', RMB: 'Правая кнопка мыши', Wheel: 'Колесо, нажать', M4: 'Мышь 4: боковая, ближе к тебе', M5: 'Мышь 5: боковая, дальше' }[k]; return (alt ? 'Alt + ' : '') + (q || lab(k)); }
  function mark() {
    $$('[data-k]', kb).forEach(function (b) {
      if (b.classList.contains('ml')) return; var k = b.dataset.k, q = find(k); b.classList.toggle('has', !!q || alt && k === 'Alt'); b.classList.toggle('sel', !quiz && k === sel); b.dataset.c = q ? q[2] : '';
      if (b.tagName === 'BUTTON') { b.disabled = !q && !(k === 'Alt'); var s = $('small', b); s.textContent = quiz ? '' : q ? q[1] : k === 'Alt' ? (alt ? 'слой' : 'ещё') : ''; b.setAttribute('aria-label', lab(k) + (q ? ': ' + q[3] : '')); } else b.setAttribute('aria-label', MN[k] + (q ? ': ' + q[3] : ''));
    });
    $('.msl', ms).innerHTML = quiz ? '' : ['LMB', 'RMB', 'Wheel', 'M5', 'M4'].map(function (k) { var q = find(k); return q ? '<button type="button" class="ml l-' + k + (k === sel ? ' cur' : '') + '" data-k="' + k + '" data-c="' + q[2] + '"><b>' + MN[k] + '</b>' + q[1] + '</button>' : ''; }).join('');
  }
  function pick(k) {
    var q = find(k); if (!q) return; sel = k; var o = !alt && KEYS[mode].A.filter(function (z) { return z[0] === k; })[0];
    kq.innerHTML = '<div class="kc" data-c="' + q[2] + '" data-t><p class="kn"><i></i>' + KEYS.cat[q[2]] + '</p><h3>' + q[3] + '</h3><p class="kp">' + nm(k) + '</p>' + (q[4] ? '<p class="kw">' + X.k(q[4]) + '</p>' : '') + (q[5] ? '<p><b>Когда.</b> ' + X.k(q[5]) + '</p>' : '') + (q[6] ? '<p><b>Держать.</b> ' + X.k(q[6]) + '</p>' : '') + (o ? '<p class="ka"><button type="button" class="lnk" data-alt="' + X.esc(k) + '">Вместе с Alt: ' + o[3].toLowerCase().replace(/ртр/, 'РТР').replace(/олс/, 'ОЛС').replace(/нар\b/, 'НАР') + '</button></p>' : '') + '</div>';
    X.terms(kq); mark();
  }
  function list() {
    $('.kt', m).textContent = alt ? 'Вместе с Alt: ' + KEYS[mode].n.toLowerCase() : 'Всё по порядку: ' + KEYS[mode].n.toLowerCase();
    $('.kl', m).innerHTML = Object.keys(KEYS.cat).map(function (c) { var Q = L().filter(function (q) { return q[2] === c && (q[4] || q[5]); }); if (!Q.length) return ''; return '<h3 class="kh" data-c="' + c + '"><i></i>' + KEYS.cat[c] + '</h3>' + Q.map(function (q) { return '<div class="ki" data-t><span class="kv2">' + (alt ? '<kbd>Alt</kbd> ' : '') + '<kbd>' + X.esc(lab(q[0])) + '</kbd></span><div><h4>' + q[3] + '</h4><p>' + X.k(q[4] || '') + '</p></div><div>' + (q[5] ? '<p>' + X.k(q[5]) + '</p>' : '') + (q[6] ? '<p><b>Держать.</b> ' + X.k(q[6]) + '</p>' : '') + '</div></div>'; }).join(''); }).join('');
    X.terms($('.kl', m));
  }
  function draw() { ab.setAttribute('aria-pressed', 'false'); ab.classList.remove('on'); kb.classList.remove('alt', 'qz'); qb.textContent = 'Проверить себя'; board(); mark(); pick(mode === 'spaa' ? 'Wheel' : 'M4'); list(); }

  /* ---- проверка: что нажать ---- */
  function start() { layer(false); var Q = KEYS[mode].Q.slice().sort(function () { return Math.random() - .5; }).slice(0, 8); quiz = { Q: Q, i: 0, ok: 0, lock: 0 }; kb.classList.add('qz'); qb.textContent = 'Закончить'; mark(); ask(); if (innerWidth < 720) kq.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
  function stop() { quiz = null; kb.classList.remove('qz'); qb.textContent = 'Проверить себя'; mark(); pick(sel || 'M4'); }
  function ask() { var q = quiz.Q[quiz.i]; $$('.good,.miss', kb).forEach(function (b) { b.classList.remove('good', 'miss'); }); kq.innerHTML = '<div class="kc qzc"><p class="kn">' + (quiz.i + 1) + ' из ' + quiz.Q.length + '</p><h3>' + q[0] + '</h3><p class="kw">Что жмёшь?</p></div>'; quiz.lock = 0; quiz.bad = 0; }
  function hit(k) { $$('[data-k]', kb).forEach(function (b) { if (b.dataset.k === k) b.classList.add('good'); }); }
  function answer(k) {
    if (!quiz || quiz.lock) return; var q = quiz.Q[quiz.i], ok = k === q[1];
    if (!ok) { $$('[data-k]', kb).forEach(function (b) { if (b.dataset.k === k) { b.classList.remove('miss'); void b.getBoundingClientRect(); b.classList.add('miss'); } }); if (!quiz.bad) { quiz.bad = 1; $('.kw', kq).textContent = 'Нет. ' + q[2]; hit(q[1]); } return; }
    quiz.lock = 1; if (!quiz.bad) quiz.ok++; hit(k); $('.kw', kq).textContent = quiz.bad ? 'Вот так.' : 'Точно.'; kq.firstChild.classList.add('yes');
    var me = quiz; setTimeout(function () { if (quiz !== me) return; if (++quiz.i < quiz.Q.length) ask(); else { var n = quiz.ok, all = quiz.Q.length; stop(); kq.innerHTML = '<div class="kc qzc"><p class="kn">Готово</p><h3>' + n + ' из ' + all + '</h3><p class="kw">' + (n === all ? 'Руки уже знают. Иди летай.' : n > all / 2 ? 'Неплохо. Пройди ещё раз, вопросы перемешаются.' : 'Нормально для начала. Глянь на клавиатуру и давай ещё раз.') + '</p><p class="ka"><button type="button" class="btn sm" data-again>Ещё раз</button></p></div>'; } }, quiz.bad ? 1300 : 750);
  }
  function press(k) { if (quiz) answer(k); else if (k === 'Alt') layer(!alt); else pick(k); }
  m.addEventListener('click', function (e) { var g = e.target.closest('[data-again]'); if (g) { start(); return; } var z = e.target.closest('[data-alt]'); if (z) { sel = z.dataset.alt; layer(true); return; } });
  kb.addEventListener('click', function (e) { var b = e.target.closest('[data-k]'); if (b && !b.disabled) press(b.dataset.k); });
  kb.addEventListener('contextmenu', function (e) { if (e.target.closest('.kms')) { e.preventDefault(); press('RMB'); } });
  kb.addEventListener('keydown', function (e) { if ((e.key === 'Enter' || e.key === ' ') && e.target.tagName !== 'BUTTON') { var b = e.target.closest('[data-k]'); if (b) { e.preventDefault(); press(b.dataset.k); } } });
  /* своя клавиатура и мышь */
  var CD = {}; Object.keys(MAP).forEach(function (k) { CD[MAP[k][1]] = k; });
  function seen() { var r = kb.getBoundingClientRect(); return r.bottom > 80 && r.top < innerHeight - 60; }
  function kd(e) {
    if (e.ctrlKey && !/^Control/.test(e.code) || e.metaKey || /INPUT|TEXTAREA|SELECT/.test(D.activeElement.tagName) || D.querySelector('dialog[open]') || !seen()) return;
    if (auto && e.code === 'KeyY' && /^[yz]$/i.test(e.key)) put(e.key.toLowerCase());
    var k = CD[e.code] || { AltRight: 'Alt', ShiftRight: 'Shift', ControlRight: 'Ctrl' }[e.code]; if (!k || k === 'Tab' || k === 'Esc') return;
    if (/^(Space|Alt|F1|Back|←|→|↑|↓|Ende|#|\/|-)$/.test(k) || e.altKey) e.preventDefault(); if (e.repeat) return;
    if (k === 'Alt') { held.alt = alt; if (!quiz && !alt) layer(true); held.on = 1; } else if (e.altKey && !quiz) { held.used = 1; if (!alt) layer(true); press(k); } else press(k);
    $$('[data-k]', kb).forEach(function (b) { if (b.dataset.k === k) b.classList.add('dn'); });
  }
  function ku(e) { var k = CD[e.code]; if (e.code === 'AltLeft' || e.code === 'AltRight') { k = 'Alt'; if (held.on && !held.alt && alt) layer(false); held = {}; } $$('.dn', kb).forEach(function (b) { if (b.dataset.k === k) b.classList.remove('dn'); }); }
  function md(e) { if (!seen() || e.button < 1 || e.pointerType && e.pointerType !== 'mouse') return; if (e.button === 2 && !e.target.closest('.kb')) return; var k = { 1: 'Wheel', 3: 'M4', 4: 'M5' }[e.button]; if (k) { e.preventDefault(); press(k); } }
  function mu(e) { if (seen() && (e.button === 3 || e.button === 4)) e.preventDefault(); }
  function lay() { board(); mark(); list(); ly.set(LAY); }
  addEventListener('keydown', kd); addEventListener('keyup', ku); addEventListener('mousedown', md); addEventListener('mouseup', mu); addEventListener('lay', lay);
  draw();
  return { t: 'Кнопки', off: function () { removeEventListener('keydown', kd); removeEventListener('keyup', ku); removeEventListener('mousedown', md); removeEventListener('mouseup', mu); removeEventListener('lay', lay); } };
});
})();
