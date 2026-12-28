// Выкатка: разделы, страницы машин и оружия, поиск. Адрес страницы хранит всё, что выбрано.
import { M, ARMS, EX, MODES, WORDS, VER, MORE, su25At } from './data.js';
const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)], app = $('#app'), big = matchMedia('(min-width:900px)');
const st = (() => { try { return JSON.parse(localStorage.getItem('vk2')) || {}; } catch (e) { return {}; } })(); st.mode = st.mode || 0; st.set = st.set || 0; st.mod = st.mod || 0;
const save = () => { try { localStorage.setItem('vk2', JSON.stringify(st)); } catch (e) { /* без памяти тоже работает */ } };
const pr = b => `aria-pressed="${!!b}"`, back = '<svg viewBox="0 0 8 13" aria-hidden="true"><path d="M7 1L1.500 6.500 7 12"/></svg>', num = n => String(n).replace('.', ','), kg = n => n.toLocaleString('ru') + ' кг';
let page = null, cur = {}, stage = null;

// ---------- 3D: картинка сразу, модель поверх неё, когда загрузится
class Stage {
  constructor(el, cb) { this.el = el; this.cb = cb; this.q = []; this.dead = false; }
  async start(run) {
    try { const { V3 } = await import('./v3.js'); if (this.dead) return; this.v = new V3(this.el, { on: (k, a, h) => k === 'frame' ? this.frame(a) : this.cb(k, a, h) }); await run(this.v); if (this.dead) return; this.ready = 1; this.q.forEach(f => f(this.v)); this.q = []; requestAnimationFrame(() => requestAnimationFrame(() => this.el.classList.add('ok'))); }
    catch (e) { console.warn(e); if (!this.dead) { this.el.insertAdjacentHTML('beforeend', '<p class="er">3D здесь не запустилось. Всё остальное на странице работает.</p>'); } }
  }
  do(f) { if (this.ready) f(this.v); else this.q.push(f); }
  names(L, on) { this.box = this.box || (this.el.insertAdjacentHTML('beforeend', '<div class="lb"></div>'), $('.lb', this.el)); this.box.innerHTML = (L || []).map(l => `<button type="button" data-lb="${l.id}" ${pr(l.id === on)}><i></i><span>${l.n}</span></button>`).join(''); this.ls = Object.fromEntries($$('button', this.box).map(b => [b.dataset.lb, b])); this.do(v => v.labels((L || []).map(l => ({ id: l.id, p: l.p })))); this.lw = 0; }
  frame(L) {
    if (!this.ls) return; if (!this.lw) { this.lw = {}; for (const k in this.ls) this.lw[k] = this.ls[k].offsetWidth - 22; } const W = this.el.clientWidth, H = this.el.clientHeight, put = [], ord = L.slice().sort((a, b) => (this.ls[b.l.id]?.getAttribute('aria-pressed') === 'true') - (this.ls[a.l.id]?.getAttribute('aria-pressed') === 'true'));
    for (const p of ord) { const b = this.ls[p.l.id]; if (!b) continue; const w = this.lw[p.l.id], r = [p.x + 6, p.y - 14, p.x + w, p.y + 14], hit = r[2] > W - 4 || put.some(q => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1]); if (!hit) put.push(r); put.push([p.x - 9, p.y - 9, p.x + 9, p.y + 9]); b.classList.toggle('hid', hit); b.style.transform = `translate(${p.x.toFixed(1)}px,${p.y.toFixed(1)}px)`; b.style.display = p.on && p.x > 0 && p.x < W && p.y > 0 && p.y < H ? '' : 'none'; }
  }
  stop() { this.dead = true; if (this.v) this.v.destroy(); }
}

// ---------- страница машины
const TABS = [['', 'Обзор'], ['w', 'Вооружение'], ['b', 'В бою'], ['u', 'Устройство'], ['h', 'История']];
const VIEWS = [['paint', 'Снаружи'], ['cut', 'Разрез'], ['xray', 'Рентген']];
const kgOf = s => kg(s.kg), armOf = n => M.su25.sets[st.set].p[n];
function spec(m) { const k = st.mode === 2 ? 2 : 0; return `<table><tr><th>${k ? 'Аркада' : 'Реалистичные бои'}</th><th>Куплен</th><th>Изучен</th></tr>${m.spec.map(r => { const ch = k && r[5] !== r[3]; return `<tr><td>${r[0]}</td><td class="k">${r[2 + k]}</td><td class="v">${r[3 + k]}${r[1] && r[3 + k] ? ' ' + r[1] : ''}${ch ? `<small>в РБ ${r[3]}</small>` : ''}</td></tr>`; }).join('')}</table>`; }
const own = L => L.filter(x => x[2] === undefined || x[2] === st.mod), notes = (L, g) => own(L).map(x => `<p class="nt ${g || ''}"><b>${x[0]}</b> ${x[1]}</p>`).join('');
const how = L => `<ol class="how">${L.map(x => `<li>${x}</li>`).join('')}</ol>`;
const gun = g => `<h2>${g.n}</h2><div class="scr"><table><tr>${g.h.map(x => `<th>${x}</th>`).join('')}</tr>${g.r.map(r => `<tr>${r.map(x => `<td>${x}</td>`).join('')}</tr>`).join('')}</table></div>`;
const facts = a => [['Наведение', a.g], a.pen && ['Пробитие', a.pen + ' мм'], a.kg && ['Масса' + (a.pod ? ' одной' : ''), kg(a.kg)], a.e && ['Взрывчатка', num(a.e) + ' кг'], a.d && ['Дальность', a.d], a.cnt && ['В машине', a.cnt + ' штуки'], a.max && ['На самолёт', 'до ' + a.max]].filter(Boolean).map(x => `<dt>${x[0]}</dt><dd>${x[1]}</dd>`).join('');
const about = p => `<p>${st.mod && p.d1 || p.d}</p>${p.r && p.r.length ? `<dl>${own(p.r).map(r => `<dt>${r[0]}</dt><dd>${r[1]}</dd>`).join('')}</dl>` : ''}${p.et ? `<div class="btns"><a class="btn" href="#/${p.ex ? 'poligon/' + p.ex : st.mod && p.to1 || p.to}">${st.mod && p.et1 || p.et}</a></div>` : ''}`;
const PN = {
  '': m => `<p class="lead">${m.lead}</p><h2>Преимущества</h2>${notes(m.good, 'g')}<h2>Ограничения</h2>${notes(m.bad)}<h2>Характеристики</h2>${spec(m)}<p class="ver">Данные игры, версия ${VER}</p>`,
  w: (m, id) => id === 'su25' ? suArms(m) : bmpArms(m),
  b: m => `${m.fight.map((f, i) => `<section class="stp"><h3>${i + 1}. ${f[0]}</h3><p>${f[1]}</p>${f[2] ? `<a href="#/poligon/${f[2]}">${f[3]}</a>` : ''}</section>`).join('')}${cur.id === 'bmp1' ? '<a class="btn o" href="#/karty/aral">Маршрут на карте «Аральское море»</a>' : ''}`,
  u: (m, id, a) => m.parts.map(p => { const on = p.id === a; return `<button class="prt" data-part="${p.id}" aria-expanded="${on}">${p.n}</button>${on ? `<div class="prd">${about(p)}</div>` : ''}`; }).join(''),
  h: m => m.hist.map(h => `<section class="yr"><b>${h[0]}</b><div><p>${h[1]}</p><a href="${h[2]}" target="_blank" rel="noopener">${h[3]}</a></div></section>`).join('')
};
function suArms(m) {
  const s = m.sets[st.set], n = cur.a && s.p[cur.b] ? +cur.b : +Object.keys(s.p).find(k => s.p[k] !== 348), id = s.p[n], a = ARMS[id]; cur.node = n;
  return `${m.sets.map((q, i) => `<button class="set" data-set="${i}" ${pr(i === st.set)}><b>${q.n}</b><i>${kgOf(q)}</i><span>${q.s}</span>${i === st.set ? `<p>${q.y}</p>` : ''}</button>`).join('')}
<div class="nd" role="group" aria-label="Узлы подвески, слева направо">${Array.from({ length: 11 }, (_, i) => i + 1).map(k => s.p[k] ? `<button data-node="${k}" ${pr(k === n)} aria-label="Узел ${k}: ${ARMS[s.p[k]].n}">${k}</button>` : `<span aria-hidden="true">${k}</span>`).join('')}</div>
<div class="arm"><img src="img/o${id}.webp" alt="" loading="lazy"><h3>${a.n}<small>узел ${n}</small></h3><p class="sub">${a.t}</p><dl>${facts(a)}</dl><div class="btns"><a class="btn" href="#/o/${id}">Открыть ${a.n}</a>${a.ex ? `<a class="btn o" href="#/poligon/${a.ex}">${id === 355 ? 'На полигон' : 'Пуск на примере Х‑25МЛ'}</a>` : ''}</div></div>${gun(m.gun)}`;
}
function bmpArms(m) {
  const d = m.mod, on = st.mod;
  return `<h2>Что меняет модуль «${d.n}»</h2><div class="md2">${d.q.map(r => `<span>${r[0]}</span><span class="${on ? '' : 'cur'}">${r[1]}</span><span class="${on ? 'cur' : ''}">${r[2]}</span>`).join('')}</div><p class="nt" style="margin-top:14px">${d.say[on]}</p>
<h2>Чем стрелять</h2><div class="wl">${m.ammo.filter(k => k !== (on ? 'm14' : 'm113')).map(wrow).join('')}</div><div class="btns"><a class="btn" href="#/poligon/stvol">Проверить, достаёт ли пушка</a></div>${gun(m.gun)}`;
}
const wrow = k => { const a = ARMS[k]; return `<a href="#/o/${k}"><img src="img/o${k}.webp" alt="" loading="lazy"><div><b>${a.n}</b><span>${a.t}</span></div><i>${a.pen ? a.pen + ' мм' : num(a.e) + ' кг'}</i></a>`; };
const modeBox = m => `<div class="mode"><div class="seg" role="group" aria-label="Режим боя">${m.br.map((b, i) => b ? `<button data-mode="${i}" ${pr(i === st.mode)}><b>${b}</b>${MODES[i]}</button>` : '').join('')}</div><p aria-live="polite">${m.say[st.mode] || m.say[0]}</p>${m.mod ? `<div class="seg one mod" role="group" aria-label="Модуль ${m.mod.n}"><button data-mod="0" ${pr(!st.mod)}>${m.mod.off}</button><button data-mod="1" ${pr(st.mod)}>${m.mod.on}</button></div>` : ''}</div>`;
function hangSu(v) { const s = M.su25.sets[st.set]; return v.hang(Object.keys(s.p).map(n => ({ key: +n, id: s.p[n], at: su25At(+n, ARMS[s.p[n]]) }))); }
const hangBmp = v => v.hang(st.mod ? [{ key: 'm', id: '9m113', at: [3.02, 2.11, -.10] }] : [{ key: 'm', id: '9m14', at: [2.16, 1.925, 0] }]);

function machine(id, tab, a, b, full) {
  const m = M[id]; if (!m) return list(); if (!m.br[st.mode]) { st.mode = 0; save(); }
  const same = page === 'm:' + id; cur = { id, tab, a, b, full, vm: same ? cur.vm : 'paint' };
  if (!same) {
    open('m:' + id, m.n);
    app.innerHTML = `<div class="mc"><div class="lf"><header class="hd"><a class="crumb" href="#/">${back}Техника</a><h1>${m.n}<span>${m.nick}</span></h1><p>${m.who}</p></header><div class="st"><img class="po" src="img/${id}.webp" alt="${m.n}">${eye(id)}</div><div class="vb chips" role="group" aria-label="Вид">${VIEWS.map(v => `<button data-vm="${v[0]}" ${pr(v[0] === 'paint')}>${v[1]}</button>`).join('')}</div>${over()}</div><div class="rt"><div id="mode"></div><nav class="tabs" aria-label="Страница машины"></nav><div class="pn" id="pn"></div></div></div>`;
    stage = new Stage($('.st'), pick); stage.start(async v => { await v.load(id, m.v3); await (id === 'su25' ? hangSu(v) : hangBmp(v)); });
  }
  $('#mode').innerHTML = modeBox(m); $('.tabs').innerHTML = TABS.map(t => `<a href="#/${id}${t[0] ? '/' + t[0] : ''}" ${t[0] === tab ? 'aria-current="page"' : ''}>${t[1]}</a>`).join(''); $('.tabs [aria-current]').scrollIntoView({ block: 'nearest', inline: 'center' });
  if (tab === 'w' && id === 'su25' && a !== undefined && m.sets[a]) { st.set = +a; save(); }
  $('#pn').innerHTML = PN[tab](m, id, a); if (!full && (tab === 'w' || tab === 'u')) { st.last = location.hash; save(); }
  insp(full, full && a && partOf(id, a)); look(m, same);
}
// что показывает модель на каждой вкладке
function look(m, same) {
  const { id, tab, a } = cur, p = tab === 'u' && partOf(id, a);
  const mode = p ? p.m || cur.vm : same && tab === 'u' ? cur.vm : 'paint'; vm(mode);
  stage.names(tab === 'u' ? p && !m.parts.includes(p) ? [...m.parts, p] : m.parts : [], a);
  stage.do(v => {
    if (id === 'su25') hangSu(v).then(() => { if (cur.id === id) v.markW(cur.tab === 'w' ? cur.node : null); }); else hangBmp(v).then(() => v.markW(p && p.id === 'raketa' && st.mod ? 'm' : null));
    if (p) { v.focus(p.p, p.v); if (p.id === 'raketa' && st.mod) v.markW('m'); } else { v.mark(null); if (same || tab === 'w') v.view(tab === 'w' ? id === 'su25' ? [.56, -.16, big.matches ? .86 : 1.02] : [.74, .3, big.matches ? .8 : 1] : m.v3.view); }
  });
}
function vm(k) { cur.vm = k; $$('[data-vm]').forEach(b => b.setAttribute('aria-pressed', b.dataset.vm === k)); stage.do(v => { if (v.mode !== k) v.set(k); }); }
function pick(k, x) {
  if (k === 'node' && cur.full) return go(`#/o/${cur.id === 'su25' ? M.su25.sets[st.set].p[x] : st.mod ? 'm113' : 'm14'}/3d`); if (k === 'node' && cur.id === 'su25') return go(`#/su25/w/${st.set}/${x}`); if (k === 'node') return go(`#/o/${st.mod ? 'm113' : 'm14'}`);
  if (k === 'start') return seen();
  if (k === 'pick' && cur.full && !x) return cur.id ? cur.a && swap(`#/${cur.id}/3d`) : cur.sec >= 0 && sect(cur.sec);
  if (k === 'pick' && cur.id && x) { const p = [...M[cur.id].parts, ...cur.full ? MORE[cur.id] : []].find(q => q.p.includes(x)); if (p) cur.full ? swap(`#/${cur.id}/3d/${p.id}`) : go(`#/${cur.id}/u/${p.id}`); }
  if (k === 'pick' && cur.arm && x) { const i = ARMS[cur.arm].q.findIndex(q => q[0] === x); if (i >= 0) sect(i); }
}
const go = h => { if (location.hash !== h) location.hash = h; }, swap = h => { history.replaceState(history.state, '', h); route(); };

// ---------- осмотр на весь экран: #/su25/3d, #/su25/3d/pushka, #/o/355/3d
const RK = [['Спереди', 0, .1], ['Сбоку', 1.5708, .05], ['Сзади', 3.1416, .16], ['Сверху', 1.5708, 1.44], ['Снизу', 1.5708, -1.2]], wide = matchMedia('(min-width:900px),(orientation:landscape) and (max-height:520px)'), touch = matchMedia('(pointer:coarse)').matches;
const eye = id => `<a class="btn osm" href="#/${id}/3d"><svg viewBox="0 0 18 18" aria-hidden="true"><path d="M6.500 1.500h-5v5M11.500 1.500h5v5M6.500 16.500h-5v-5M11.500 16.500h5v-5"/></svg>Осмотреть</a>`;
const over = () => `<div class="ov"><button type="button" class="ox">Закрыть</button><p class="oh">${touch ? 'Крути пальцем, двумя приближай и двигай.' : 'Крути мышью, колесом приближай, правой кнопкой двигай.'} Нажми на любую деталь.</p><div class="rk chips" role="group" aria-label="Откуда смотреть">${RK.map((r, i) => `<button type="button" data-rk="${i}">${r[0]}</button>`).join('')}</div><div class="ic" aria-live="polite"></div></div>`;
const partOf = (id, a) => M[id].parts.find(q => q.id === a) || cur.full && MORE[id].find(q => q.id === a) || null;
let came = false;
function seen() { if (cur.full && !st.osm) { st.osm = 1; save(); } if (cur.full) document.body.classList.add('oks'); }
function insp(on, p) {
  const B = document.body.classList, was = B.contains('insp'); on = !!on; B.toggle('insp', on); if (on !== was) { $$('.top,.bot,.rt').forEach(e => { e.inert = on; }); B.toggle('oks', !!st.osm); if (stage) stage.do(v => { v.full(on); v.view(v.cfg.view, 1); }); }
  if (!on) return; const c = $('.ic'); c.innerHTML = p ? `<div><h2>${p.n}</h2><button type="button" class="icx" aria-label="Убрать описание">×</button></div>${about(p)}` : ''; c.classList.toggle('on', !!p); c.scrollTop = 0; $('.ov').classList.toggle('has', !!p);
  room();
}
function room() { if (!cur.full || !stage) return; const c = $('.ic.on'), H = innerHeight, x = c && wide.matches ? (c.offsetWidth + 28) / 2 : 0, y = c && !wide.matches ? (H - c.getBoundingClientRect().top) / 2 - 26 : wide.matches ? 0 : 34; stage.do(v => v.pad(x, y)); }
function shut() { if (came) history.back(); else go(cur.id ? '#/' + cur.id : '#/o/' + cur.arm); }
addEventListener('resize', room);

// ---------- страница оружия
let CARRY = null;
function weapon(id, full) {
  const a = ARMS[id]; if (!a) return list(); if (page === 'o:' + id && stage) { cur.full = full; insp(full, full && cur.sec >= 0 && wpart()); return; } open('o:' + id, a.n); cur = { arm: id, vm: 'paint', full, sec: -1 }; const bmp = isNaN(id), L = a.len, home = bmp ? '#/bmp1/w' : '#/su25/w', from = st.last && st.last.startsWith(bmp ? '#/bmp1' : '#/su25') ? st.last : home, node = from.match(/w\/\d\/(\d+)/);
  app.innerHTML = `<div class="mc"><div class="lf"><header class="hd"><a class="crumb" href="${from}">${back}${bmp ? 'БМП‑1' : 'Су‑25'}${node ? ', узел ' + node[1] : ''}</a><h1>${a.n}${a.nick ? `<span>${a.nick}</span>` : ''}</h1><p>${a.t}</p></header><div class="st"><img class="po" src="img/o${id}b.webp" alt="${a.n}">${eye('o/' + id)}</div><div class="vb chips" role="group" aria-label="Вид">${VIEWS.slice(0, 2).map(v => `<button data-vm="${v[0]}" ${pr(v[0] === 'paint')}>${v[1]}</button>`).join('')}</div>${over()}</div><div class="rt"><div class="pn"><p class="lead">${a.lead}</p><dl>${facts(a)}</dl>${a.ex ? `<div class="btns"><a class="btn" href="#/poligon/${a.ex}">${id === '355' ? 'Попробовать на полигоне' : 'Упражнение на примере Х‑25МЛ'}</a></div>` : id === 'pg9' ? '<div class="btns"><a class="btn" href="#/poligon/stvol">Проверить, достаёт ли пушка</a></div>' : ''}<h2>Как применять</h2>${how(a.use)}<p class="nt"><b>${a.no[0]}</b> ${a.no[1]}</p><h2>Что внутри</h2><div id="ins"></div><div id="car"></div></div></div></div>`;
  ins(-1); stage = new Stage($('.st'), pick); stage.start(v => v.weapon(a.m || id, { len: L, w: L * .3, h: L * .3, mid: [L / 2, 0, 0], view: [.66, .2, 1] }).then(() => { if (cur.arm === id) v.view([.66, .2, 1], 1); })); insp(full);
  if (!bmp) import('./list.js').then(q => { CARRY = q.CARRY; if (cur.arm !== id) return; const C = CARRY[id]; $('#car').innerHTML = `<h2>Кто носит</h2>${C.map(c => c[2] === 'su_25' ? `<a class="row" href="#/su25/w"><b>${c[0]}</b><i>${c[1]}</i></a>` : `<div class="row off">${c[0]}<i>${c[1]}</i></div>`).join('')}<p class="ver">БР в танковых РБ, версия ${VER}</p>`; });
}
const ins = i => { $('#ins').innerHTML = ARMS[cur.arm].q.map((q, k) => `<button class="prt" data-ins="${k}" aria-expanded="${k === i}">${q[1]}</button>${k === i ? `<div class="prd">${q[2]}</div>` : ''}`).join(''); };
function sect(i) { const a = ARMS[cur.arm], on = cur.sec === i; cur.sec = on ? -1 : i; ins(cur.sec); if (!on) vm('cut'); stage.names(cur.vm === 'cut' ? a.q.map((q, k) => ({ id: String(k), n: q[1], p: [q[0]] })) : [], String(cur.sec)); stage.do(v => v.mark(on ? null : a.q[i][0])); if (cur.full) insp(true, !on && wpart()); }
const wpart = () => { const q = ARMS[cur.arm].q[cur.sec]; return { n: q[1], d: q[2] }; };

// ---------- техника
let nat = 'ussr';
async function list() {
  open('list', 'Техника'); cur = {}; const card = id => { const m = M[id]; return `<div class="cw"><a class="card" href="#/${id}"><img src="img/${id}.webp" alt=""><div><b>${m.n}</b><span>${m.nick}</span><i>${m.br[m.br[st.mode] ? st.mode : 0]}</i></div></a>${eye(id)}</div>`; };
  app.innerHTML = `<div class="pg"><h1>Техника</h1><div class="chips" role="group" aria-label="Режим боя">${MODES.map((x, i) => `<button data-lm="${i}" ${pr(i === st.mode)}>${x}</button>`).join('')}</div><div class="big">${card('su25')}${card('bmp1')}</div><h2>Оружие</h2><div class="wl">${['355', '356', '363', 'm113', 'm14', 'pg9'].map(wrow).join('')}</div><h2>Боевые рейтинги</h2><div class="chips" id="nat"></div><div id="all"></div></div>`;
  const L = await import('./list.js'); if (page !== 'list') return;
  const draw = () => { $('#nat').innerHTML = Object.keys(L.NAT).map(k => `<button data-nat="${k}" ${pr(k === nat)}>${L.NAT[k]}</button>`).join(''); const G = {}; L.LIST.filter(r => r[2] === nat).forEach(r => (G[r[3]] = G[r[3]] || []).push(r)); $('#all').innerHTML = Object.keys(G).sort().map(g => `<h2>${g}</h2><div class="cols">${G[g].sort((p, q) => parseFloat(p[4 + st.mode].replace(',', '.')) - parseFloat(q[4 + st.mode].replace(',', '.'))).map(r => r[0] === 'su_25' ? `<a class="row" href="#/su25"><b>${r[1]}</b><i>${r[4 + st.mode]}</i></a>` : `<div class="row off">${r[1]}<i>${r[4 + st.mode]}</i></div>`).join('')}</div>`).join('') + `<p class="ver">Самолёты и вертолёты, версия ${VER}. Страницы готовы у Су‑25 и БМП‑1, остальные машины добавляем.</p>`; }; draw(); page === 'list' && (list.draw = draw);
}

// ---------- карты, полигон, бои
const ecard = (h, img, n, s) => `<a class="card s" href="${h}"><img src="img/${img}.webp" alt=""><div style="display:block"><b>${n}</b><br><span>${s}</span></div></a>`;
function range() { open('range', 'Полигон'); cur = {}; app.innerHTML = `<div class="pg"><h1>Полигон</h1><p class="lead">Короткие упражнения на ошибки, из‑за которых теряют машину.</p><div class="big">${ecard('#/poligon/stvol', 'ex-stvol', EX.stvol.n, EX.stvol.s)}${ecard('#/poligon/laser', 'ex-laser', EX.laser.n, EX.laser.s)}</div></div>`; }
function maps() { open('maps', 'Карты'); cur = {}; app.innerHTML = `<div class="pg"><h1>Карты</h1><div class="big">${ecard('#/karty/aral', 'aral', 'Аральское море', 'Превосходство. Маршрут по первой линии и через город')}</div></div>`; }
async function sub(key, title, file, fn, arg) { open(key, title); cur = {}; app.innerHTML = ''; try { const q = await import(file); if (page === key) stage = q[fn](app, arg) || null; } catch (e) { console.error(e); if (page === key) app.innerHTML = '<div class="pg"><h1>' + title + '</h1><p class="lead">Страница не загрузилась. Обнови её ещё раз.</p></div>'; } }
async function battles(id) { open('battles', 'Бои'); cur = {}; let q = null; if (window.VK_BOI) { q = await import('./boi.js').catch(() => null); if (page !== 'battles') return; } if (q) { stage = q.boi(app, id) || null; return; } app.innerHTML = '<div class="pg"><h1>Бои</h1><p class="lead">Здесь откроется разбор боя по повтору: карта, твой путь, пуски и попадания, и кнопка «За 10 секунд до».</p><p class="sub" style="margin-top:14px">Разбор уже работает на одном бое. Откроем его всем, когда Gaijin ответит, можно ли читать файлы повторов на сайте.</p></div>'; }

// ---------- переходы
function open(key, title) { if (stage) { stage.stop(); stage = null; } if (document.body.classList.contains('insp')) insp(false); page = key; document.title = title + ' · Выкатка'; scrollTo(0, 0); }
const SEC = { karty: 'k', poligon: 'p', klavishi: 'l', boi: 'b' };
// ---------- новый осмотр: Су‑25 и Х‑25МЛ, модели с нуля
const NEW = { su25: ['Су‑25, осмотр', '#/su25'], 355: ['Х‑25МЛ, осмотр', '#/o/355'] };
async function osmotr(id, part) {
  if (page === 'z:' + id) { if (stage && stage.osm) stage.sel(part); return; }
  open('z:' + id, NEW[id][0]); cur = {}; const h = id === 'su25' ? '#/su25/3d' : '#/o/355/3d';
  try { const q = await import('./osm.js'); if (page === 'z:' + id) stage = q.osm(app, id, part, { close: () => hi > 0 ? history.back() : go(NEW[id][1]), url: a => { if (page === 'z:' + id) { history.replaceState(history.state, '', h + (a ? '/' + a : '')); prev = location.hash; } } }); } catch (e) { if (page === 'z:' + id) app.innerHTML = '<div class="pg"><h1>Осмотр не открылся</h1><p>Проверь связь и обнови страницу.</p></div>'; throw e; }
}
let prev = '', hi = 0;
function route(e) {
  if (history.state && history.state.i !== undefined) hi = history.state.i; else { hi = e ? hi + 1 : 0; history.replaceState({ i: hi }, ''); }
  if (e && e.type === 'hashchange') { const h = location.hash; if (/\/3d$/.test(h) && !/\/3d/.test(prev)) came = !!prev; else if (!/\/3d/.test(h)) came = false; } prev = location.hash || '#/';
  const [a, b, c, d] = location.hash.replace(/^#\/?/, '').split('/'), s = SEC[a] || 't'; $$('[data-s]').forEach(x => x.dataset.s === s ? x.setAttribute('aria-current', 'page') : x.removeAttribute('aria-current')); if ($('#dlg').open) $('#dlg').close();
  if (b === '3d' && a === 'su25') return osmotr('su25', c); if (a === 'o' && b === '355' && c === '3d') return osmotr('355', d);
  if (M[a]) return b === '3d' ? machine(a, 'u', c, d, 1) : machine(a, PN[b || ''] ? b || '' : '', c, d); if (a === 'o') return weapon(b, c === '3d');
  if (a === 'karty') return b === 'aral' ? sub('aral', 'Аральское море', './map.js', 'aral', c) : maps();
  if (a === 'poligon') return b === 'stvol' ? sub('stvol', EX.stvol.n, './range.js', 'stvol', c) : b === 'laser' ? sub('laser', EX.laser.n, './range.js', 'laser', c) : range();
  if (a === 'klavishi') return sub('klavishi', 'Клавиши', './klav.js', 'klav');
  if (a === 'boi') return battles(b); list();
}
addEventListener('hashchange', route);
document.addEventListener('click', e => {
  const t = e.target.closest('button,a'); if (!t) return; const d = t.dataset;
  if (d.mode !== undefined || d.lm !== undefined) { st.mode = +(d.mode ?? d.lm); save(); if (d.lm !== undefined) { const y = scrollY; list().then(() => scrollTo(0, y)); } else { $('#mode').innerHTML = modeBox(M[cur.id]); $(`[data-mode="${st.mode}"]`).focus({ preventScroll: true }); if (!cur.tab) $('#pn').innerHTML = PN[''](M[cur.id]); } }
  else if (d.nat) { nat = d.nat; list.draw(); }
  else if (d.vm) { vm(d.vm); if (cur.arm) { const a = ARMS[cur.arm]; cur.sec = -1; ins(-1); stage.names(d.vm === 'cut' ? a.q.map((q, k) => ({ id: String(k), n: q[1], p: [q[0]] })) : [], ''); stage.do(v => v.mark(null)); } }
  else if (d.set !== undefined) { st.set = +d.set; save(); const h = `#/su25/w/${d.set}`; if (location.hash === h) route(); else history.replaceState(history.state, '', h), route(); }
  else if (d.node) { history.replaceState(history.state, '', `#/su25/w/${st.set}/${d.node}`); route(); $(`[data-node="${d.node}"]`)?.focus({ preventScroll: true }); }
  else if (d.mod !== undefined) { st.mod = +d.mod; save(); route(); }
  else if (t.classList.contains('ox')) shut(); else if (t.classList.contains('icx')) { if (cur.arm) sect(cur.sec); else swap(`#/${cur.id}/3d`); }
  else if (d.rk) { const r = RK[d.rk]; seen(); stage.do(v => v.from(r[1], r[2])); }
  else if (d.part || d.lb) { if (cur.arm) return sect(+d.lb); const id = d.part || d.lb, on = cur.a === id; if (cur.full) return swap(`#/${cur.id}/3d${on ? '' : '/' + id}`); history.replaceState(history.state, '', `#/${cur.id}/u${on ? '' : '/' + id}`); route(); const n = $(`[data-part="${id}"]`); if (n && d.part) { n.focus({ preventScroll: true }); if (big.matches) n.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); else scrollTo({ top: Math.max(0, $('.st').offsetTop - 60), behavior: 'smooth' }); } }
  else if (d.ins) sect(+d.ins);
  else if (t.id === 'fnd') find(); else if (t.id === 'qx') $('#dlg').close();
});

// ---------- поиск
const nrm = s => String(s).toLowerCase().replace(/[‑\s.\-«»"]/g, '').replace(/ё/g, 'е');
let IX = null; const index = () => IX || (IX = [
  ...Object.keys(M).map(k => ({ h: '#/' + k, n: M[k].n, s: M[k].cls + ', ' + M[k].c, q: nrm(M[k].n + M[k].nick) + ' ' + (WORDS[k] || '') })),
  ...Object.keys(ARMS).map(k => ({ h: '#/o/' + k, n: ARMS[k].n, s: ARMS[k].t, q: nrm(ARMS[k].n + (ARMS[k].nick || '') + ARMS[k].t) + ' ' + (WORDS[k] || '') })),
  { h: '#/klavishi', n: 'Клавиши', s: 'Раскладка управления', q: nrm('Клавиши кнопки управление раскладка настройка клавиатура мышь') + ' blk hotkey' },
  { h: '#/karty/aral', n: 'Аральское море', s: 'Карта', q: nrm('Аральское море') + ' ' + WORDS.aral }, ...Object.keys(EX).map(k => ({ h: '#/poligon/' + k, n: EX[k].n, s: 'Упражнение', q: nrm(EX[k].n) + ' ' + WORDS[k] })),
  ...Object.keys(M).flatMap(k => M[k].parts.map(p => ({ h: `#/${k}/u/${p.id}`, n: p.n, s: M[k].n, q: nrm(p.n + M[k].n), w: 1 })))]);
let sel = 0;
function found() { const v = nrm($('#q').value), L = index().filter(x => v ? x.q.split(' ').some(w => w.includes(v)) : !x.w).sort((a, b) => (a.w || 0) - (b.w || 0)).slice(0, 14); sel = 0; $('#qr').innerHTML = L.length ? L.map((x, i) => `<a href="${x.h}" aria-selected="${i === 0 && !!v}"><b>${x.n}</b><span>${x.s}</span></a>`).join('') : '<p>Такого пока нет. Готовы Су‑25, БМП‑1, их оружие и карта «Аральское море».</p>'; }
function find() { const d = $('#dlg'); if (d.open) return; d.showModal(); $('#q').value = ''; found(); $('#q').focus(); }
$('#q').addEventListener('input', found); $('#dlg').addEventListener('click', e => { if (e.target.id === 'dlg') e.target.close(); const a = e.target.closest('a'); if (a) $('#dlg').close(); });
$('#q').addEventListener('keydown', e => { const L = $$('#qr a'); if (e.key === 'Enter' && L[sel]) { e.preventDefault(); L[sel].click(); } if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(0, Math.min(L.length - 1, sel + (e.key === 'ArrowDown' ? 1 : -1))); L.forEach((x, i) => x.setAttribute('aria-selected', i === sel)); L[sel]?.scrollIntoView({ block: 'nearest' }); } });
addEventListener('keydown', e => { if (e.key === 'Escape' && cur.full && !$('#dlg').open) { const c = $('.icx'); c ? c.click() : shut(); } });
addEventListener('keydown', e => { if (cur.full) return; if ((e.key === '/' || ((e.ctrlKey || e.metaKey) && e.code === 'KeyK')) && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); find(); } });
route();
