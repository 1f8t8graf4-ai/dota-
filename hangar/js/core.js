/* Каркас: загрузка, адреса, шапка, поиск, слова, переключатели */
(function () {
'use strict';
var D = document, W = window, X = W.X = {}, $ = X.$ = function (s, r) { return (r || D).querySelector(s); }, $$ = X.$$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
var main = $('#main'), V = '327';
X.esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
/* [Кнопка] → клавиша; сочетание и знак после клавиши не разрываются на две строки */
X.k = function (s) { return String(s).replace(/(?:\[[^\]]+\]\s*\+\s*)*\[[^\]]+\][.,:;!?»)]*/g, function (m) { var h = m.replace(/\[([^\]]+)\]/g, function (z, q) { return '<kbd>' + (X.keyText ? X.keyText(q) : q) + '</kbd>'; }); return /\]$/.test(m) && m.indexOf('+') < 0 ? h : '<span class="nw">' + h + '</span>'; }); };
X.mem = function (k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem('vk3_' + k)); localStorage.setItem('vk3_' + k, JSON.stringify(v)); } catch (e) { return null; } };
X.el = function (h) { var t = D.createElement('template'); t.innerHTML = h.trim(); return t.content.firstElementChild; };
X.I = { x: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>', find: '<svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>' };
X.wkey = function (i) { return String(i).replace(/^g:/, 'g_').replace(/[^A-Za-zА-Яа-яЁё0-9_-]/g, '_'); };
/* сколько висит, столько и видно: копии картинки стопкой, не больше пяти */
X.pile = function (i, q) { var a = window.K && K.A[i], n = Math.max(1, Math.min(5, a && a.k === 'rk' && (a.C || 100) < 200 ? Math.max(1, Math.min(4, Math.round(q / 16))) : q)), h = ''; for (var k = 0; k < n; k++) h += X.wimg(i).replace('<img ', '<img style="--k:' + k + '" '); return '<span class="pile" style="--n:' + n + '">' + h + '</span>'; };
X.wimg = function (i) { return '<img src="img/w/' + encodeURIComponent(X.wkey(i)) + '.webp" alt="" loading="lazy" decoding="async">'; };
X.pimg = function (p, big) { return big ? '<img src="img/b/' + p.id + '.webp" alt="" loading="lazy" decoding="async">' : '<img src="img/s/' + p.id + '.webp" srcset="img/s/' + p.id + '.webp 440w, img/b/' + p.id + '.webp 1280w" sizes="(min-width:1240px) 292px, (min-width:900px) 326px, (min-width:600px) 46vw, 92vw" alt="" loading="lazy" decoding="async">'; };

/* тяжёлое грузим, только когда понадобилось */
var js = {};
X.js = function (u) { return js[u] = js[u] || new Promise(function (ok, no) { var s = D.createElement('script'); s.src = u + '?' + V; s.onload = ok; s.onerror = function () { delete js[u]; no(new Error(u)); }; D.head.appendChild(s); }); };
X.json = function (u) { return js[u] = js[u] || fetch(u + '?' + V).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }).catch(function (e) { delete js[u]; throw e; }); };
X.three = function () { return X.js('js/three.min.js').then(function () { return X.js('js/v3d.js'); }).then(function () { return Promise.all([X.js('js/fit.js'), X.js('js/live.js')]); }).then(function () { return Promise.all([X.js('js/inside.js').then(function () { return X.js('js/sys.js'); }), X.js('js/ord.js').then(function () { return X.js('data/ordspec.js'); })]); }); };

/* бегунок */
X.seg = function (L, cur, cb, label) {
  var s = X.el('<div class="seg" role="group"' + (label ? ' aria-label="' + label + '"' : '') + '><b></b>' + L.map(function (l) { return '<button type="button" data-v="' + l[0] + '">' + l[1] + '</button>'; }).join('') + '</div>'), th = s.firstChild;
  function put(v, q) {
    $$('button', s).forEach(function (b) {
      var on = b.dataset.v === v; b.setAttribute('aria-pressed', on);
      if (on) { var f = function () { if (!b.offsetWidth) return; th.style.width = b.offsetWidth + 'px'; th.style.transform = 'translateX(' + b.offsetLeft + 'px)'; if (q && s.scrollWidth > s.clientWidth) s.scrollTo({ left: b.offsetLeft - (s.clientWidth - b.offsetWidth) / 2, behavior: 'smooth' }); }; f(); requestAnimationFrame(f); }
    }); s._v = v;
  }
  s.onclick = function (e) { var b = e.target.closest('button'); if (!b || s._v === b.dataset.v && !s.re) return; put(b.dataset.v, 1); cb(b.dataset.v); };
  s.set = function (v) { put(v, 1); }; put(cur);
  if (W.ResizeObserver) new ResizeObserver(function () { put(s._v); }).observe(s);
  if (D.fonts && D.fonts.ready) D.fonts.ready.then(function () { put(s._v); });
  return s;
};

/* графика: одна настройка на весь сайт */
var VQ = W.VQ = { v: 'auto', L: [], N: [['auto', 'Авто'], ['mid', 'Средние'], ['high', 'Высокие'], ['ultra', 'Ультра']], T: { auto: 'Чётко, пока видеокарта успевает. Крутишь: может стать мягче, остановился: снова резко.', mid: 'Для слабого компьютера и старого телефона.', high: 'Чётко почти всегда, даже на ходу.', ultra: 'Полное разрешение экрана, до 4К. Нужна сильная видеокарта.' } };
try { var vq0 = localStorage.getItem('vk_gq'); if (VQ.T[vq0]) VQ.v = vq0; } catch (e) {}
VQ.set = function (v) { VQ.v = v; try { localStorage.setItem('vk_gq', v); } catch (e) {} VQ.L.slice().forEach(function (f) { f(v); }); };
VQ.on = function (f) { VQ.L.push(f); return function () { var i = VQ.L.indexOf(f); if (i >= 0) VQ.L.splice(i, 1); }; };
/* счётчик кадров: видно, тянет ли видеокарта. Включается в «Графике» */
VQ.meter = function (v) {
  if (v != null) { try { localStorage.setItem('vk_fps', v ? '1' : ''); } catch (e) {} } else { try { v = localStorage.getItem('vk_fps') === '1'; } catch (e) { v = false; } }
  var d = VQ.fps; if (!v) { if (d) d.remove(); VQ.fps = null; return; } if (d) return; d = VQ.fps = X.el('<div class="fps" aria-hidden="true"></div>'); D.body.appendChild(d); var n = 0, t0 = performance.now(), mx = 0, lt = t0;
  (function go(t) { if (VQ.fps !== d) return; requestAnimationFrame(go); if (!t) return; mx = Math.max(mx, t - lt); lt = t; n++; if (t - t0 > 500) { var c = [].filter.call(D.querySelectorAll('canvas'), function (q) { var b = q.getBoundingClientRect(); return b.width > 200 && b.bottom > 0 && b.top < innerHeight; }).sort(function (a, b) { return b.width * b.height - a.width * a.height; })[0]; d.innerHTML = '<b>' + Math.round(n * 1000 / (t - t0)) + '</b> к/с, худший ' + Math.round(mx) + ' мс' + (c ? '<br>' + c.width + '×' + c.height : ''); n = 0; mx = 0; t0 = t; } })();
};
/* насколько близко: ползунок, плюс, минус и «Вписать». d: 1 — модель целиком, меньше — ближе */
X.zoomer = function (get, set, near) {
  near = near || .14; var R = X.el('<div class="zmr" role="group" aria-label="Приближение"><button type="button" data-z="-1" aria-label="Дальше"><svg viewBox="0 0 24 24"><path d="M6 12h12"/></svg></button><input class="sld" type="range" min="0" max="100" value="0" aria-label="Насколько близко"><button type="button" data-z="1" aria-label="Ближе"><svg viewBox="0 0 24 24"><path d="M12 6v12M6 12h12"/></svg></button><button type="button" data-z="0" class="zf">Вписать</button></div>'), i = $('input', R), hold = 0, dead = false;
  function pos(d) { return Math.max(0, Math.min(100, Math.log(Math.max(near, d)) / Math.log(near) * 100)); }
  function show(v) { i.value = v; i.style.setProperty('--v', v + '%'); R.classList.toggle('zmd', v > 2); }
  function to(v) { v = Math.max(0, Math.min(100, v)); set(Math.pow(near, v / 100), v < .5); show(v); hold = performance.now() + 700; }
  i.oninput = function () { to(+i.value); }; R.onclick = function (e) { var b = e.target.closest('button'); if (!b) return; var z = +b.dataset.z; to(z ? +i.value + z * 18 : 0); };
  (function sync() { if (dead) return; setTimeout(sync, 180); if (!R.isConnected || performance.now() < hold) return; var d = get(); if (d != null) { var v = pos(d); if (Math.abs(v - i.value) > .8) show(v); } })();
  show(0); R.off = function () { dead = true; }; return R;
};
/* колесо над моделью: вверх — ближе. Вниз — дальше, а когда модель уже целиком, листается страница */
X.wheelz = function (el, get, set, near) {
  var till = 0; near = near || .14; function f(e) { if (e.ctrlKey || e.metaKey || e.defaultPrevented) return; var d = get(); if (d == null) return; var up = e.deltaY < 0; if (up ? scrollY > 4 : d > .985) { if (!up && e.timeStamp < till) e.preventDefault(); return; } e.preventDefault(); var q = Math.max(near, Math.min(1, d * (1 + Math.max(-120, Math.min(120, e.deltaY)) * .0016))); set(q, q >= .999); till = e.timeStamp + 320; }
  el.addEventListener('wheel', f, { passive: false }); return function () { el.removeEventListener('wheel', f); };
};
VQ.box = function () { var d = X.el('<div class="vq"><h4>Графика</h4><p></p></div>'), p = $('p', d), s = X.seg(VQ.N, VQ.v, function (v) { VQ.set(v); p.textContent = VQ.T[v]; }, 'Качество картинки'); s.classList.add('sm'); d.insertBefore(s, p); p.textContent = VQ.T[VQ.v]; var c = X.el('<label class="ck"><input type="checkbox"' + (VQ.fps ? ' checked' : '') + '><span>Показывать кадры в секунду</span></label>'); $('input', c).onchange = function () { VQ.meter(this.checked); }; d.appendChild(c); return d; };

/* появление блоков */
var io = 'IntersectionObserver' in W ? new IntersectionObserver(function (a) { a.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' }) : null;
/* левый край содержимого в пикселях */
X.edge = function () { var w = document.documentElement.clientWidth, g = Math.max(18, Math.min(56, w * .042)); return Math.max(g, (w - 1320) / 2 + g); };
/* первые ряды карточек, остальное по кнопке */
X.rows = function (g, n) {
  var C = [].slice.call(g.children), all = false, b = document.createElement('button'); b.type = 'button'; b.className = 'btn o alb'; b.textContent = 'Показать все ' + C.length;
  function f() { if (!g.isConnected) { removeEventListener('resize', f); return; } var c = getComputedStyle(g).gridTemplateColumns.split(' ').length, l = all ? C.length : c * n(c); if (C.length - l < 2) l = C.length; C.forEach(function (e, i) { e.hidden = i >= l; }); b.hidden = l >= C.length; }
  g.after(b); b.onclick = function () { var y = C.filter(function (e) { return e.hidden; })[0]; all = true; f(); if (y) y.focus({ preventScroll: true }); }; addEventListener('resize', f); f();
};
X.reveal = function (r) { $$('.rv', r).forEach(function (e) { if (io) io.observe(e); else e.classList.add('on'); }); };

/* слова: первое упоминание в блоке подчёркнуто */
var rx = null, ids = [];
function build() {
  ids = Object.keys(DICT).filter(function (k) { return DICT[k].r; }).sort(function (a, b) { return DICT[b].r.length - DICT[a].r.length; });
  rx = new RegExp('(^|[^А-Яа-яЁёA-Za-z0-9‑-])(?:' + ids.map(function (k) { return '(' + DICT[k].r.replace(/\((?!\?)/g, '(?:') + ')'; }).join('|') + ')(?![А-Яа-яЁёA-Za-z0-9])');
}
X.terms = function (root) {
  if (!W.DICT) return; if (!rx) build();
  $$('[data-t]', root).forEach(function (box) {
    var used = {}, w = D.createTreeWalker(box, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { return n.parentElement.closest('a,button,kbd,h1,h2,h3,h4,.tm,.num,[data-nt]') ? 2 : 1; } }), L = [], n, cnt = 0;
    while ((n = w.nextNode())) L.push(n);
    L.forEach(function (n) {
      var t = n, g = 0;
      while (t && g++ < 5 && cnt < 7) {
        var m = rx.exec(t.nodeValue); if (!m) break;
        var i = 2; while (i < m.length && m[i] === undefined) i++;
        var id = ids[i - 2], q = t.splitText(m.index + m[1].length), r = q.splitText(m[i].length);
        if (!used[id]) { used[id] = 1; cnt++; var b = D.createElement('button'); b.type = 'button'; b.className = 'tm'; b.dataset.w = id; b.textContent = q.nodeValue; q.replaceWith(b); }
        t = r;
      }
    });
  });
};
var pop = $('#pop');
X.word = function (id, at) {
  var d = DICT[id]; if (!d) return;
  pop.innerHTML = '<button type="button" class="ic x" aria-label="Закрыть">' + X.I.x + '</button><h4>' + d.t + '</h4><p>' + X.k(d.s) + '</p><p class="more"><a class="lnk" href="#dict/' + id + '">Подробнее с картинкой</a></p>';
  pop.hidden = false;
  var r = at.getBoundingClientRect(), w = pop.offsetWidth, h = pop.offsetHeight, x = Math.max(12, Math.min(innerWidth - w - 12, r.left + r.width / 2 - w / 2)), y = r.bottom + 10;
  if (y + h > innerHeight - 10) y = Math.max(10, r.top - h - 10);
  pop.style.left = x + 'px'; pop.style.top = y + 'px'; pop._at = at;
};
function shut() { if (!pop.hidden) pop.hidden = true; }
D.addEventListener('click', function (e) {
  var t = e.target.closest('.tm');
  if (t) { e.preventDefault(); if (!pop.hidden && pop._at === t) shut(); else X.word(t.dataset.w, t); return; }
  if (!pop.hidden && (!pop.contains(e.target) || e.target.closest('.x,a'))) shut();
});
D.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') shut();
  if ((e.key === '/' || (e.key === 'k' || e.key === 'л') && (e.ctrlKey || e.metaKey)) && !/INPUT|TEXTAREA|SELECT/.test(D.activeElement.tagName) && !D.body.classList.contains('play')) { e.preventDefault(); X.find(); }
});
addEventListener('scroll', function () { shut(); $('#top').classList.toggle('s', scrollY > 8); }, { passive: true });

/* вид: тёмная студия по умолчанию, светлая по желанию */
X.dark = function () { return D.documentElement.dataset.th === 'd'; };
X.look = function (d) { D.documentElement.dataset.th = d ? 'd' : 'l'; try { localStorage.setItem('vk_th', d ? 'd' : 'l'); } catch (e) {} };
/* откуда пришли в урок: туда же и вернём */
X.out = function () { var e = X.exit; return e && e.k === 'p' ? ['#' + e.h, 'Назад к ' + e.t] : e && e.k !== 'learn' && e.k !== 'home' ? ['#' + e.h, 'Назад'] : ['#learn', 'Все уроки']; };
/* адреса */
var R = X.routes = {}, clean = null, pos = {}, cur = null, link = false, first = true;
X.route = function (k, f) { R[k] = f; };
var NV = { stat: 'stat', r: 'radars', s: 'radars', radars: 'radars', games: 'games', tanks: 'planes', brif: 'brif', planes: 'planes', engines: 'engines', p: 'planes', e: 'engines', f: 'planes', arms: 'arms', w: 'arms', v: 'planes', vint: 'planes', learn: 'learn', when: 'radars', l: 'learn', dict: 'dict', keys: 'keys' };
/* запоминаем, где на экране была нажатая ссылка. Вернулся — держим её на том же месте, пока страница достраивается. Начал листать сам — отпускаем */
var AN = {};
function hold(h) {
  var o = AN[h]; if (!o) return; var end = performance.now() + 7000, ok = 0, off = false, E = ['wheel', 'touchstart', 'pointerdown', 'keydown'], stop = function () { off = true; };
  E.forEach(function (n) { addEventListener(n, stop, { passive: true, capture: true }); });
  (function f() {
    if (off || cur !== h || ok > 45 || performance.now() > end) { E.forEach(function (n) { removeEventListener(n, stop, { capture: true }); }); return; }
    var e = $$('a[href="' + o.a + '"]', main)[o.i]; if (e) { var d = e.getBoundingClientRect().top - o.t; if (Math.abs(d) > 1) { scrollTo({ top: scrollY + d, behavior: 'instant' }); ok = 0; } else ok++; }
    requestAnimationFrame(f);
  })();
}
function go() {
  var h = decodeURIComponent(location.hash.slice(1)) || 'home', i = h.indexOf('/'), k = i < 0 ? h : h.slice(0, i), a = i < 0 ? '' : h.slice(i + 1), f = R[k];
  if (!f) { k = 'home'; a = ''; f = R.home; }
  var back = !link && !first; link = false;
  if (cur && cur !== h) pos[cur] = scrollY;
  var draw = function () {
    if (clean) { try { clean(); } catch (e) { console.error(e); } } clean = null;
    D.body.classList.remove('menu', 'play'); $('#brg').setAttribute('aria-expanded', 'false'); main.textContent = ''; cur = h;
    var r; try { r = f(a, main) || {}; } catch (e) { console.error(e); r = {}; main.innerHTML = '<div class="wrap sec"><h2>Здесь что‑то сломалось</h2><p class="lead">Обнови страницу. Не помогло — вернись в <a class="lnk" href="#planes">самолёты</a></p></div>'; }
    clean = r.off; if (k !== 'l') X.exit = { h: h, k: k, t: r.t || '' }; D.title = (r.t ? r.t + ' · ' : '') + 'Выкатка';
    $$('#nav a').forEach(function (q) { if (q.hash === '#' + NV[k]) q.setAttribute('aria-current', 'page'); else q.removeAttribute('aria-current'); }); var mo = $('#more'), mi = $('#mre [aria-current]'); mo.classList.toggle('in', !!mi); mo.textContent = mi ? $('b', mi).textContent : 'Ещё'; mshut(); X.navi();
    X.terms(main); X.reveal(main); scrollTo(0, back ? pos[h] || 0 : 0); if (back) hold(h);
    requestAnimationFrame(function () { main.classList.remove('go'); });
    if (!first && !back) main.focus({ preventScroll: true }); first = false;
  };
  if (first) { draw(); return; }
  if (D.startViewTransition && !matchMedia('(prefers-reduced-motion:reduce)').matches && !D.hidden) { var vt = D.startViewTransition(draw); ['ready', 'finished', 'updateCallbackDone'].forEach(function (z) { if (vt[z]) vt[z].catch(function () {}); }); return; }
  main.classList.add('go'); setTimeout(draw, 150);
}
/* нарисовать страницу заново на том же месте: нужно, когда видеокарта сбросила картинку */
X.again = function () { pos[decodeURIComponent(location.hash.slice(1)) || 'home'] = scrollY; link = false; go(); };
/* пилюля в шапке: стоит на своём разделе, едет за мышью и возвращается */
var nv = $('#nav'), nvi = X.el('<i class="nvi" aria-hidden="true"></i>'); nv.insertBefore(nvi, nv.firstChild);
X.navi = function (a) { a = a || $('#nav>a[aria-current]') || $('#nav .in'); if (!a || !a.offsetWidth) { nvi.style.opacity = 0; return; } if (nvi.style.opacity === '0' || !nvi.style.opacity) nvi.classList.remove('go'); nvi.style.transform = 'translateX(' + a.offsetLeft + 'px)'; nvi.style.width = a.offsetWidth + 'px'; void nvi.offsetWidth; nvi.classList.add('go'); nvi.style.opacity = 1; };
nv.addEventListener('pointerover', function (e) { var a = e.target.closest('#nav>a,#more'); if (a && e.pointerType === 'mouse') X.navi(a); }); nv.addEventListener('pointerleave', function () { X.navi(); });
if (D.fonts && D.fonts.ready) D.fonts.ready.then(function () { X.navi(); }); addEventListener('resize', function () { X.navi(); });
/* «Ещё»: всё, что нужно реже */
function mshut() { $('#more').setAttribute('aria-expanded', 'false'); nv.classList.remove('mo'); }
$('#more').onclick = function () { var v = !nv.classList.contains('mo'); nv.classList.toggle('mo', v); this.setAttribute('aria-expanded', v); if (v) $('#mre').style.left = Math.min(this.offsetLeft, nv.offsetWidth - $('#mre').offsetWidth) + 'px'; };
D.addEventListener('pointerdown', function (e) { if (nv.classList.contains('mo') && !nv.contains(e.target)) mshut(); });
D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nv.classList.contains('mo')) { mshut(); $('#more').focus(); } });
/* сменить адрес без перерисовки */
X.set = function (h) { history.replaceState(null, '', '#' + h); cur = decodeURIComponent(h); if (X.exit && X.exit.k === cur.split('/')[0]) X.exit.h = cur; };
D.addEventListener('click', function (e) {
  var a = e.target.closest('a[href^="#"]'); if (!a) return;
  if (a.dataset.skip != null) { e.preventDefault(); main.focus(); return; }
  if (a.dataset.to != null) { e.preventDefault(); var t = D.getElementById(a.dataset.to); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); return; }
  if (main.contains(a) && a.dataset.back == null) { var hr = a.getAttribute('href'); AN[cur] = { a: hr, i: $$('a[href="' + hr + '"]', main).indexOf(a), t: a.getBoundingClientRect().top }; }
  link = a.dataset.back == null; setTimeout(function () { link = false; }, 400); /* data-back: вернуться на то же место страницы */
  if (sd.open) sd.close(); if (a.hash === location.hash) { D.body.classList.remove('menu'); scrollTo({ top: 0, behavior: 'smooth' }); }
});

/* поиск */
var sd = $('#sr'), ix = null;
var norm = function (s) { return String(s).toLowerCase().replace(/ё/g, 'е').replace(/[^a-zа-я0-9|]/g, ''); };
/* как это зовут по‑русски */
var ALS = [[/^AIM-120|^RB 99/, 'амраам|слэммер'], [/^Firestreak/, 'файрстрик'], [/^Red Top/, 'редтоп'], [/^Skyflash|^RB71/, 'скайфлэш'], [/^Derby/, 'дерби'], [/^Python/, 'питон'], [/Magic/, 'мажик|мэджик'], [/^MICA/, 'мика'], [/^AGM-88/, 'харм|harm'], [/^Hydra/, 'гидра'], [/^Zuni/, 'зуни'], [/^SPICE/, 'спайс'], [/^HS 293/, 'хеншель'], [/^PC 1400/, 'фрицикс|фриц'], [/^GBU-39/, 'сдб|sdb'], [/JDAM/, 'джедам|джидам'], [/^Х-25/, 'х25'], [/^Aspid/, 'аспид'], [/^Mistel/, 'мистель'], [/^Спецбоеприпас/, 'унитаз|туалет|толчок|toilet']];
function index() {
  ix = [];
  K.P.forEach(function (p) { var t = K.type(p) || {}, x = K.tx(p); ix.push({ h: '#p/' + p.id, n: K.name(p) + ((K.nick(p) || {}).n ? ' ' + K.nick(p).n : ''), s: K.CLS[p.cls] + ', ' + K.C[p.c] + ', ' + K.br(p.g || p.h), im: 'img/s/' + p.id + '.webp', q: norm([p.n, p.f, p.id, x[0], (K.nick(p) || {}).n, t.nato, t.idx].join('|')), w: 3 }); });
  K.A.forEach(function (a, i) { var g = AGOF(a.k); var F = AFOF(a), z = F && !/^(Red Top|Derby|Aspid|Skyflash|RB71)/.test(a.n) && /^«([^»]+)»/.exec(F[4]), u = /^Спецбоеприпас/.test(a.n); /* прозвище стоит первым словом истории */ ix.push({ h: '#w/' + i, n: K.nb(a.n), s: u ? 'Унитаз с авианосца' : (z ? '«' + z[1] + '». ' : '') + (g ? g[2] : ''), im: 'img/w/' + i + '.webp', q: norm(a.n + (z ? '|' + z[1] : '') + ALS.reduce(function (s, q) { return q[0].test(a.n) ? s + '|' + q[1] : s; }, '')), w: 2 }); });
  Object.keys(GUN.G).forEach(function (g) { ix.push({ h: '#w/' + encodeURIComponent('g:' + g), n: K.nb(g), s: 'Пушки и пулемёты', im: 'img/w/' + encodeURIComponent(X.wkey('g:' + g)) + '.webp', q: norm(g), w: 1 }); });
  EN.forEach(function (e) { ix.push({ h: '#e/' + e[0], n: e[2], s: 'Двигатель, ' + e[3], q: norm(e[2]), w: 1 }); });
  Object.keys(MK).forEach(function (k) { ix.push({ h: '#f/' + k, n: MK[k][0], s: 'Фирма. ' + MK[k][1], q: norm(MK[k][0]), w: 1 }); });
  Object.keys(W.DICT || {}).forEach(function (k) { ix.push({ h: '#dict/' + k, n: DICT[k].t, s: 'Словарь', q: norm(DICT[k].t), w: 2 }); });
  ix.push({ h: '#v/bmp', n: 'БМП‑1', s: 'Лёгкий танк, СССР, 7,7', q: 'бмп1|bmp1|бмп|bmp|копейка', w: 3 });
  [['t72', 'Т‑72', 'т72|танк'], ['leo', 'Леопард 2', 'леопард2|leopard|танк'], ['abrams', 'Абрамс', 'абрамс|abrams|m1|танк'], ['pantsir', 'Панцирь‑С1', 'панцирьс1|pantsir|зенитка'], ['tung', 'Тунгуска', 'тунгуска|2с6|зенитка']].forEach(function (v) { ix.push({ h: '#v/' + v[0], n: v[1], s: 'Куда бить', q: v[2], w: 2 }); });
  (W.LS || []).forEach(function (l) { ix.push({ h: '#l/' + l.k, n: l.n, s: 'Урок', q: norm(l.n + '|' + l.s), w: 1 }); });
}
X.find = function () {
  if (!ix) index();
  if (!sd.innerHTML) {
    sd.innerHTML = '<label class="inp">' + X.I.find + '<input type="search" placeholder="Су‑25, Мэверик, СПО…" aria-label="Что найти" autocomplete="off" spellcheck="false"></label><ul></ul>';
    var ip = $('input', sd), ul = $('ul', sd), sel = 0;
    var draw = function () {
      var q = norm(ip.value), L = q ? ix.map(function (r) { var i = r.q.indexOf(q); return i < 0 ? null : { r: r, v: (i === 0 ? 20 : r.q[i - 1] === '|' ? 15 : 5) + r.w - r.q.length * .02 }; }).filter(Boolean).sort(function (a, b) { return b.v - a.v; }).slice(0, 30) : ['su_25tm', 'a_10a_early', 'mig_29_9_12_sniper', 'jh_7a_prototype'].map(function (i) { return { r: ix.filter(function (z) { return z.h === '#p/' + i; })[0] }; }).filter(function (z) { return z.r; });
      sel = 0;
      ul.innerHTML = L.length ? L.map(function (l, i) { var r = l.r; return '<li><a href="' + r.h + '"' + (i === 0 && q ? ' class="on"' : '') + '>' + (r.im ? '<img src="' + r.im + '" alt="" loading="lazy">' : '<span></span>') + '<span><b>' + X.esc(r.n) + '</b><small>' + X.esc(r.s) + '</small></span></a></li>'; }).join('') : '<li class="cap" style="padding:20px 16px">Такого нет. Попробуй короче: «29», «magic», «нар».</li>';
    };
    ip.oninput = draw;
    ip.onkeydown = function (e) {
      if (e.key === 'Escape') { e.preventDefault(); sd.close(); return; } /* поле поиска само съедает первый Esc */
      var a = $$('a', ul);
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!a.length) return; sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + a.length) % a.length; a.forEach(function (q, i) { q.classList.toggle('on', i === sel); if (i === sel) q.scrollIntoView({ block: 'nearest' }); }); }
      if (e.key === 'Enter' && a[sel]) a[sel].click();
    };
    sd.onclick = function (e) { if (e.target === sd) sd.close(); };
    draw();
  }
  sd.showModal(); var i = $('input', sd); i.focus(); i.select();
};
$('#find').onclick = X.find;
$('#lookb').onclick = function () { X.look(!X.dark()); location.reload(); };
$('#brg').onclick = function () { var o = D.body.classList.toggle('menu'); this.setAttribute('aria-expanded', o); };

X.start = function () { if (window.VQ) VQ.meter();
  Promise.all([X.json('planes.json'), X.json('arms.json'), X.json('sets.json'), X.json('ids.json')]).then(function (q) {
    K.init(q[0], q[1], q[2]); K.live = q[3].l; K.engs = q[3].e; K.bin = q[3].m;
    try { history.scrollRestoration = 'manual'; } catch (e) {}
    addEventListener('hashchange', go); go();
  }).catch(function (e) { console.error(e); main.innerHTML = '<div class="wrap sec"><h2>Не загрузилось</h2><p class="lead">Похоже, пропал интернет. Обнови страницу.</p></div>'; });
};
})();
