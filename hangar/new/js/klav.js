// Клавиши: открыть свою раскладку (.blk), посмотреть старые версии, назначить действия, скачать файл.
// Файлы остаются в памяти этого браузера и никуда не отправляются.
import { ACT, BASE } from './klav-data.js';
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const nrm = s => s.toLowerCase().replace(/ё/g, 'е').replace(/[‑\s.\-,«»()/]/g, '');
const pr = b => `aria-pressed="${!!b}"`;

/* ---------- клавиатура: [код, подпись, ширина] ---------- */
const g = w => [0, '', w];
const ROWS = [
  [[1, 'Esc'], g(1), [59, 'F1'], [60, 'F2'], [61, 'F3'], [62, 'F4'], g(.5), [63, 'F5'], [64, 'F6'], [65, 'F7'], [66, 'F8'], g(.5), [67, 'F9'], [68, 'F10'], [87, 'F11'], [88, 'F12'], g(.25), [183, 'Druck'], [70, 'Rollen'], [197, 'Pause']],
  [[41, '^'], [2, '1'], [3, '2'], [4, '3'], [5, '4'], [6, '5'], [7, '6'], [8, '7'], [9, '8'], [10, '9'], [11, '0'], [12, 'ß'], [13, '´'], [14, '←', 2], g(.25), [210, 'Einfg'], [199, 'Pos1'], [201, 'Bild ↑'], g(.25), [69, 'Num'], [181, '÷'], [55, '×'], [74, '−']],
  [[15, 'Tab', 1.5], [16, 'Q'], [17, 'W'], [18, 'E'], [19, 'R'], [20, 'T'], [21, 'Z'], [22, 'U'], [23, 'I'], [24, 'O'], [25, 'P'], [26, 'Ü'], [27, '+'], [28, 'Enter', 1.5], g(.25), [211, 'Entf'], [207, 'Ende'], [209, 'Bild ↓'], g(.25), [71, 'Num 7'], [72, 'Num 8'], [73, 'Num 9'], [78, 'Num +']],
  [[58, 'Caps', 1.75], [30, 'A'], [31, 'S'], [32, 'D'], [33, 'F'], [34, 'G'], [35, 'H'], [36, 'J'], [37, 'K'], [38, 'L'], [39, 'Ö'], [40, 'Ä'], [43, '#', 2.25], g(3.5), [75, 'Num 4'], [76, 'Num 5'], [77, 'Num 6']],
  [[42, 'Shift', 1.25], [86, '<'], [44, 'Y'], [45, 'X'], [46, 'C'], [47, 'V'], [48, 'B'], [49, 'N'], [50, 'M'], [51, ','], [52, '.'], [53, '-'], [54, 'Shift', 2.75], g(1.25), [200, '↑'], g(1.25), [79, 'Num 1'], [80, 'Num 2'], [81, 'Num 3'], [156, 'Num ↵']],
  [[29, 'Strg', 1.25], [219, 'Win', 1.25], [56, 'Alt', 1.25], [57, 'Пробел', 6.25], [184, 'Alt Gr', 1.25], [220, 'Win', 1.25], [221, 'Menü', 1.25], [157, 'Strg', 1.25], g(.25), [203, '←'], [208, '↓'], [205, '→'], g(.25), [82, 'Num 0', 2], [83, 'Num ,']]
];
const MOUSE = [['m0', 'ЛКМ'], ['m2', 'Колесо'], ['m1', 'ПКМ'], ['m3', 'Мышь 4'], ['m4', 'Мышь 5']];
const NAME = {}, CODE = {}; ROWS.flat().forEach(k => { if (k[0]) NAME[k[0]] = k[1]; }); MOUSE.forEach(m => { NAME[m[0]] = m[1]; }); NAME[14] = 'Backspace'; NAME[54] = 'Shift справа'; NAME[157] = 'Strg справа'; NAME[220] = 'Win справа';
Object.entries({ Escape: 1, Minus: 12, Equal: 13, Backspace: 14, KeyQ: 16, KeyW: 17, KeyE: 18, KeyR: 19, KeyT: 20, KeyY: 21, KeyU: 22, KeyI: 23, KeyO: 24, KeyP: 25, BracketLeft: 26, BracketRight: 27, Enter: 28, ControlLeft: 29, KeyA: 30, KeyS: 31, KeyD: 32, KeyF: 33, KeyG: 34, KeyH: 35, KeyJ: 36, KeyK: 37, KeyL: 38, Semicolon: 39, Quote: 40, Backquote: 41, ShiftLeft: 42, Backslash: 43, KeyZ: 44, KeyX: 45, KeyC: 46, KeyV: 47, KeyB: 48, KeyN: 49, KeyM: 50, Comma: 51, Period: 52, Slash: 53, ShiftRight: 54, NumpadMultiply: 55, AltLeft: 56, Space: 57, CapsLock: 58, NumLock: 69, ScrollLock: 70, Numpad7: 71, Numpad8: 72, Numpad9: 73, NumpadSubtract: 74, Numpad4: 75, Numpad5: 76, Numpad6: 77, NumpadAdd: 78, Numpad1: 79, Numpad2: 80, Numpad3: 81, Numpad0: 82, NumpadDecimal: 83, IntlBackslash: 86, F11: 87, F12: 88, NumpadEnter: 156, ControlRight: 157, NumpadDivide: 181, AltRight: 184, Home: 199, ArrowUp: 200, PageUp: 201, ArrowLeft: 203, ArrowRight: 205, End: 207, ArrowDown: 208, PageDown: 209, Insert: 210, Delete: 211 }).forEach(([k, v]) => { CODE[k] = v; }); for (let i = 1; i <= 9; i++) CODE['Digit' + i] = i + 1; CODE.Digit0 = 11; for (let i = 1; i <= 10; i++) CODE['F' + i] = 58 + i;
const MODS = [['', 'Просто'], ['56', 'с Alt'], ['42', 'с Shift'], ['29', 'с Strg']], isMod = k => k === '56' || k === '42' || k === '29';
const CLS = [['a', 'Самолёт'], ['h', 'Вертолёт'], ['t', 'Танк и зенитка'], ['*', 'Всё']];

/* ---------- файл .blk ---------- */
const order = L => [...L].sort((x, y) => (isMod(y) - isMod(x)) || 0);
const combo = (L, t) => order(L).join('.') + (t ? '*' + t : ''), split = c => { const [k, t] = c.split('*'); return { k: k.split('.'), t: +t || 0 }; };
function hot(text) { const m = /\bhotkeys\s*\{/.exec(text); if (!m) return null; let d = 1, i = m.index + m[0].length; const a = i; while (i < text.length && d) { const c = text[i++]; if (c === '{') d++; else if (c === '}') d--; } return d ? null : [a, i - 1]; }
const ENT = /^[ \t]*([\w]+)[ \t]*\{([^{}]*)\}[ \t]*(?:\r?\n)?(?:[ \t]*\r?\n)?/gm;
export function read(text) { const h = hot(text); if (!h) return null; const o = {}; for (const m of text.slice(...h).matchAll(ENT)) { const L = []; let t = 0; for (const q of m[2].matchAll(/(\w+)\s*:\s*\w+\s*=\s*(-?[\w.]+)/g)) { if (q[1] === 'keyboardKey') L.push(q[2]); else if (q[1] === 'mouseButton') L.push('m' + q[2]); else if (q[1] === 'activationType') t = +q[2]; } o[m[1]] = o[m[1]] || []; if (L.length) o[m[1]].push(combo(L, t)); else if (/\S/.test(m[2])) o[m[1]].push('?' + m[2].trim()); } return o; }
const body = (id, L, nl) => L.length ? L.map(c => { const { k, t } = split(c); return `    ${id}{${nl}${k.map(x => x[0] === 'm' ? `      mouseButton:i=${x.slice(1)}${nl}` : `      keyboardKey:i=${x}${nl}`).join('')}${t ? `      activationType:i=${t}${nl}` : ''}    }${nl}${nl}`; }).join('') : `    ${id}{}${nl}${nl}`;
// меняем в тексте файла только то, что изменил человек: чувствительность, оси и остальное остаются как были
export function write(text, was, now) {
  const nl = text.includes('\r\n') ? '\r\n' : '\n', h = hot(text), same = (a, b) => JSON.stringify(a) === JSON.stringify(b), diff = [...new Set([...Object.keys(was), ...Object.keys(now)])].filter(k => !same(was[k], now[k])); if (!diff.length) return text;
  const src = text.slice(...h), first = {}, D = new Set(diff); let out = src.replace(ENT, (m, id) => { if (!D.has(id)) return m; if (first[id]) return ''; first[id] = 1; return now[id] ? body(id, now[id], nl) : ''; });
  for (const id of diff) if (!first[id] && now[id]) { let at = -1; for (const m of out.matchAll(ENT)) if (m[1] > id) { at = m.index; break; } const b = body(id, now[id], nl); if (at < 0) { const e = out.search(/[ \t]*$/); out = out.slice(0, e).replace(/(\r?\n)?$/, nl) + b.replace(new RegExp(nl + nl + '$'), nl) + out.slice(e); } else out = out.slice(0, at) + b + out.slice(at); }
  return text.slice(0, h[0]) + out + text.slice(h[1]);
}
const EMPTY = 'controls{\r\n  version:i=5\r\n  appliedFallbacksVer:i=3\r\n\r\n  basePresetPaths{\r\n    default:t="config/hotkeys/hotkey.keyboard_shooter_ver3.blk"\r\n  }\r\n\r\n  hotkeys{\r\n  }\r\n\r\n  axes{}\r\n\r\n  params{}\r\n\r\n  deviceMapping{}\r\n}\r\n';

/* ---------- страница ---------- */
export function klav(app) {
  const KEY = 'vk-klav', S = (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } })(); S.f = S.f || []; S.c = S.c || 'a'; S.cur = S.cur ?? -1; S.mod = '';
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { say('Браузер не дал сохранить. Скачай файл, чтобы ничего не потерять.'); } };
  let sel = null, was = {}, now = {}, undo = [], cmp = null, q = '', msg = '', keep = false, twin = null, tm = 0;
  const file = () => S.f[S.cur], act = id => ACT[id] || [id, '', 'x'], eff = (o, id) => o[id] || BASE[id] || [];
  const inC = (id, c = S.c) => c === '*' || act(id)[2].includes(c), ids = o => new Set([...Object.keys(BASE), ...Object.keys(o)]), nm = c => split(c).k.map(k => NAME[k] || 'код ' + k).join(' + ');
  const full = id => act(id)[1] && nrm(act(id)[1]) !== nrm(act(id)[0]) ? act(id)[0] : '', short = id => act(id)[1] || act(id)[0], RANK = {}; Object.keys(ACT).forEach((k, i) => { RANK[k] = i; });
  // кто на клавише
  function map(o) { const M = {}; for (const id of ids(o)) if (inC(id)) for (const c of eff(o, id)) { if (c[0] === '?') continue; const s = split(c), m = s.k.filter(isMod), r = s.k.filter(k => !isMod(k)); const put = (k, l) => { (M[k] = M[k] || []).push({ id, c, t: s.t, l }); }; if (!r.length) m.forEach(k => put(k, m.length > 1 ? 'x' : '')); else if (r.length === 1 && m.length < 2) put(r[0], m[0] || ''); else r.forEach(k => put(k, 'x')); } return M; }
  function open(i) { S.cur = i; const f = file(); was = f ? read(f.t) || {} : {}; now = f && f.w ? JSON.parse(JSON.stringify(f.w)) : JSON.parse(JSON.stringify(was)); undo = []; twin = null; save(); }
  const changed = () => [...new Set([...Object.keys(was), ...Object.keys(now)])].filter(k => JSON.stringify(eff(was, k)) !== JSON.stringify(eff(now, k)));
  function edit(f) { undo.push(JSON.stringify(now)); if (undo.length > 200) undo.shift(); f(); if (!file()) { S.f.push({ n: 'Моя раскладка', t: EMPTY }); S.cur = S.f.length - 1; was = {}; } if (changed().length) file().w = now; else delete file().w; save(); }
  function say(t) { msg = t; clearTimeout(tm); tm = setTimeout(() => { msg = ''; const e = app.querySelector('.kmsg'); if (e) e.textContent = ''; }, 6000); const e = app.querySelector('.kmsg'); if (e) e.textContent = t; }
  const twinOf = id => { const a = id.endsWith('_HELICOPTER') ? [id.slice(0, -11)] : [id + '_HELICOPTER', id + '_HELI']; return a.find(x => ACT[x]); };

  app.innerHTML = `<div class="pg kl"><h1>Клавиши</h1><p class="lead">Нажми на клавишу и выбери, что она делает. Потом скачай файл и загрузи его в игру.</p>
<div class="kv"></div><div class="kf"><div class="chips kc" role="group" aria-label="Для чего"></div><div class="chips km" role="group" aria-label="С какой клавишей"></div></div>
<div class="kbw"><div class="kb" role="group" aria-label="Клавиатура"></div><div class="mo" role="group" aria-label="Мышь"></div></div><p class="ktip"></p><div class="kp"></div><div class="kd"></div><input type="file" id="kfile" multiple hidden></div>`;
  const $ = s => app.querySelector(s), fi = $('#kfile');
  function top() {
    $('.kv').innerHTML = `<div class="chips" role="group" aria-label="Раскладки"><button data-f="-1" ${pr(S.cur < 0)}>Стандарт игры</button>${S.f.map((f, i) => `<button data-f="${i}" ${pr(i === S.cur)}>${esc(f.n)}${f.w ? ' <i>изменена</i>' : ''}</button>`).join('')}<button class="add" data-add>Открыть файл</button></div>
${S.f.length ? `<div class="kvs">${S.f.length + 1 > 1 ? `<label>Сравнить с <select id="kcmp"><option value="">ничем</option>${[[-1, 'Стандарт игры'], ...S.f.map((f, i) => [i, f.n])].filter(x => x[0] !== S.cur).map(x => `<option value="${x[0]}" ${cmp === x[0] ? 'selected' : ''}>${esc(x[1])}</option>`).join('')}</select></label>` : ''}${file() ? '<button data-ren>Переименовать</button><button data-del>Убрать из списка</button>' : ''}</div>` : '<p class="khelp">Открой свой файл <b>.blk</b> из игры, можно сразу несколько версий. Они останутся в этом браузере и никуда не отправятся.</p>'}`;
    $('.kc').innerHTML = CLS.map(c => `<button data-c="${c[0]}" ${pr(c[0] === S.c)}>${c[1]}</button>`).join(''); $('.km').innerHTML = MODS.map(m => `<button data-m="${m[0]}" ${pr(m[0] === S.mod)}>${m[1]}</button>`).join('');
  }
  const other = () => cmp === null ? null : cmp < 0 ? {} : S.f[cmp].w || read(S.f[cmp].t) || {};
  function board() {
    const M = map(now), o = other(), O = o && map(o), sig = (X, k) => JSON.stringify((X[k] || []).filter(a => a.l === S.mod).map(a => a.id + a.c).sort());
    const cap = (k, w, cls = '') => { const L = (M[k] || []), A = L.filter(a => a.l === S.mod), n = [...new Set(A.slice().sort((x, y) => !!x.t - !!y.t || (RANK[x.id] ?? 1e4) - (RANK[y.id] ?? 1e4)).map(a => short(a.id)))], main = A.some(a => act(a.id)[1]), df = O && sig(M, k) !== sig(O, k); return `<button class="k ${cls} ${A.length ? 'on' : ''} ${df ? 'df' : ''} ${isMod(String(k)) && String(k) === S.mod ? 'hd2' : ''}" style="--kw:${w || 1}" data-k="${k}" ${pr(sel === String(k))} aria-label="${esc(NAME[k])}: ${esc(n.join(', ') || 'свободна')}"><b>${esc(cls === 'm' ? NAME[k] : ROWS.flat().find(r => r[0] === k)[1].replace(/^Num (?=.)/, ''))}</b><span${main ? '' : ' class="lo"'}>${esc(n[0] || '')}</span>${n.length > 1 ? `<em>+${n.length - 1}</em>` : ''}${L.length > A.length ? '<i></i>' : ''}</button>`; };
    $('.kb').innerHTML = ROWS.map((r, i) => `<div class="kr${i ? '' : ' f'}">${r.map(k => k[0] ? cap(k[0], k[2]) : `<s style="--kw:${k[2]}"></s>`).join('')}</div>`).join(''); $('.mo').innerHTML = MOUSE.map(m => cap(m[0], 1, 'm')).join('');
    $('.ktip').innerHTML = matchMedia('(pointer:coarse)').matches ? 'Клавиатуру можно двигать вбок. Точка: у клавиши есть и другие сочетания.' : 'Можно нажать клавишу и на своей клавиатуре. Точка: у клавиши есть и другие сочетания.';
  }
  const kn = () => (S.mod && sel !== S.mod ? NAME[S.mod] + ' + ' : '') + NAME[sel], target = t => combo(S.mod && sel !== S.mod ? [S.mod, sel] : [sel], t);
  function panel() {
    const P = $('.kp'); let h = '';
    if (cmp !== null) { const o = other(), D = [...new Set([...ids(now), ...ids(o)])].filter(id => inC(id) && JSON.stringify([...eff(now, id)].sort()) !== JSON.stringify([...eff(o, id)].sort())); h += `<section class="kdif"><h2>Чем отличается: ${D.length}</h2>${D.length ? `<div class="scr"><table><tr><th>Действие</th><th>${esc(cmp < 0 ? 'Стандарт' : S.f[cmp].n)}</th><th>Здесь</th></tr>${D.map(id => `<tr><td>${esc(short(id))}${full(id) ? `<small class="g">${esc(full(id))}</small>` : ''}</td><td class="k">${esc(eff(o, id).map(nm).join(', ') || 'нет')}</td><td class="v">${esc(eff(now, id).map(nm).join(', ') || 'нет')}</td></tr>`).join('')}</table></div>` : '<p class="sub">Для этой техники всё одинаково.</p>'}</section>`; }
    if (!sel) { P.innerHTML = h; return; }
    const L = (map(now)[sel] || []).sort((x, y) => !!x.t - !!y.t || (RANK[x.id] ?? 1e4) - (RANK[y.id] ?? 1e4)), A = L.filter(a => a.l === S.mod), R = L.filter(a => a.l !== S.mod), row = a => `<li><div><b>${esc(short(a.id))}</b>${full(a.id) ? `<span>${esc(full(a.id))}</span>` : ''}${a.l !== S.mod ? `<span class="w">${esc(nm(a.c))}</span>` : ''}</div><div class="seg one" role="group" aria-label="Как нажимать"><button data-t="0" data-id="${a.id}" data-cb="${a.c}" ${pr(!a.t)}>Нажать</button><button data-t="1" data-id="${a.id}" data-cb="${a.c}" ${pr(a.t === 1)}>Держать</button></div><button class="rm" data-rm="${a.id}" data-cb="${a.c}">Убрать</button></li>`;
    h += `<div class="kg"><section><h2>${esc(kn())}</h2>${A.length ? `<ul class="ka">${A.map(row).join('')}</ul>` : '<p class="sub">Свободна. Выбери действие в списке.</p>'}${twin ? `<p class="ktw">Сделать так же ${ACT[twin.id][2].includes('h') ? 'в вертолёте' : 'в самолёте'}? <button data-tw>Да</button></p>` : ''}${R.length ? `<h3>Эта же клавиша вместе с другими</h3><ul class="ka">${R.map(row).join('')}</ul>` : ''}</section>
<section><label class="kq"><span>Что поставить на ${esc(kn())}</span><input id="kq" type="search" placeholder="Лазер, захват, шасси" autocomplete="off" value="${esc(q)}"></label><label class="kk"><input type="checkbox" id="kkeep" ${keep ? 'checked' : ''}> Оставить и на старой клавише</label><div class="kl2" tabindex="-1"></div></section></div>`;
    P.innerHTML = h; list();
  }
  function list() {
    const e = $('.kl2'); if (!e) return; const w = nrm(q), on = new Set((map(now)[sel] || []).filter(a => a.l === S.mod).map(a => a.id)), T = Object.keys(ACT).filter(id => inC(id) && !on.has(id) && (!w || nrm(act(id)[1] + act(id)[0]).includes(w))), a = T.filter(id => act(id)[1]), b = T.filter(id => !act(id)[1]);
    const row = id => { const c = eff(now, id).filter(c => c[0] !== '?').map(nm).join(', '); return `<button data-put="${id}"><span><b>${esc(short(id))}</b>${full(id) ? `<small>${esc(full(id))}</small>` : ''}</span><i>${esc(c)}</i></button>`; };
    e.innerHTML = (a.map(row).join('') + (b.length ? `<h3>${a.length ? 'Остальные' : 'Действия'}</h3>${b.map(row).join('')}` : '')) || '<p class="sub">Такого действия нет. Попробуй другое слово или кнопку «Всё».</p>'; e.scrollTop = 0;
  }
  function foot() { const n = changed().length; $('.kd').innerHTML = `<p class="kmsg" aria-live="polite">${esc(msg)}</p>${undo.length ? '<button class="btn o" data-undo>Отменить</button>' : ''}<button class="btn" data-dl ${file() ? '' : 'disabled'}>Скачать${n ? `, изменений: ${n}` : ''}</button>`; }
  const all = () => { top(); board(); panel(); foot(); };
  function dl() {
    const f = file(), v = Math.max(0, ...S.f.map(x => +(/(\d+)/.exec(x.n) || [0, 0])[1])), nn = f.w ? (v ? `knopki_${v + 1}` : 'moi_knopki') : f.n.replace(/^Версия (\d+)$/, 'knopki_$1').replace(/[\\/:*?"<>|\s]+/g, '_');
    const d = document.createElement('dialog'); d.className = 'kdl'; d.innerHTML = `<form method="dialog"><h2>Скачать раскладку</h2><label><span>Имя файла</span><input id="kn" value="${esc(nn)}" autocomplete="off" spellcheck="false"></label><p class="sub">Чувствительность мыши и остальные настройки останутся как в исходном файле.</p>${f.t === EMPTY ? '<p class="nt">Ты начал со стандарта игры. Если у тебя уже есть свои настройки, лучше открой свой файл из игры и меняй его.</p>' : ''}<div class="btns"><button type="button" class="btn" data-go>Скачать файл</button><button class="btn o" value="x">Закрыть</button></div></form>`;
    document.body.append(d); d.addEventListener('close', () => d.remove()); d.addEventListener('click', e => { if (e.target === d) d.close(); }); d.querySelector('[data-go]').onclick = () => {
      const name = (d.querySelector('#kn').value.trim() || nn).replace(/\.blk$/i, '') + '.blk', t = write(f.t, read(f.t) || {}, now), a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([t], { type: 'application/octet-stream' })); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4e3);
      // скачанное остаётся в списке отдельной версией, исходная не портится
      if (f.w) { const m = /(\d+)/.exec(name); delete f.w; S.f.unshift({ n: m ? 'Версия ' + m[1] : name.replace(/\.blk$/, ''), t }); if (cmp !== null && cmp >= 0) cmp++; open(0); all(); } d.querySelector('form').innerHTML = `<h2>Готово</h2><p><b>${esc(name)}</b> скачан. В игре открой «Управление» и загрузи этот файл там же, где сохранял свою раскладку.</p><div class="btns"><button class="btn" value="x">Закрыть</button></div>`;
    }; d.showModal();
  }
  async function load(L) { let ok = 0, bad = []; for (const f of L) { const t = await f.text(); if (!read(t)) { bad.push(f.name); continue; } const m = /(\d+)/.exec(f.name.replace(/\(\d+\)/, '')), n = m ? 'Версия ' + m[1] : f.name.replace(/\.blk$/i, ''), i = S.f.findIndex(x => x.t === t); if (i >= 0) { S.cur = i; ok++; continue; } S.f.push({ n: S.f.some(x => x.n === n) ? n + ', ' + f.name : n, t }); ok++; S.cur = S.f.length - 1; } if (ok) { const c = S.f[S.cur]; S.f.sort((a, b) => (+(/(\d+)/.exec(b.n) || [0, -1])[1]) - (+(/(\d+)/.exec(a.n) || [0, -1])[1])); cmp = null; open(L.length > 1 ? 0 : S.f.indexOf(c)); all(); } say(bad.length ? `Не похоже на раскладку игры: ${bad.join(', ')}` : ok > 1 ? `Открыто файлов: ${ok}` : ''); }
  const pickKey = (k, focus) => { if (isMod(k) && focus) { S.mod = S.mod === k ? '' : k; } sel = k; twin = null; top(); board(); panel(); if (!focus && innerWidth < 900) $('.kp').scrollIntoView({ block: 'start', behavior: 'smooth' }); };
  const click = e => {
    const t = e.target.closest('button'); if (!t || !app.contains(t)) return; const d = t.dataset;
    if (d.f !== undefined) { open(+d.f); if (cmp === S.cur) cmp = null; all(); }
    else if (d.add !== undefined) fi.click(); else if (d.c) { S.c = d.c; twin = null; save(); all(); } else if (d.m !== undefined) { S.mod = d.m; twin = null; top(); board(); panel(); }
    else if (d.k) { pickKey(d.k); $(`[data-k="${d.k}"]`).focus({ preventScroll: true }); }
    else if (d.put) { const id = d.put, c = target(0); edit(() => { const o = eff(now, id); now[id] = keep ? [...o.filter(x => x !== c), c] : [c]; }); const tw = twinOf(id); twin = tw && !eff(now, tw).includes(c) ? { id: tw, c } : null; q = ''; all(); say(`${short(id)}: теперь ${nm(c)}`); }
    else if (d.tw !== undefined) { const w = twin; edit(() => { now[w.id] = [w.c]; }); twin = null; all(); say(`${act(w.id)[0]}: тоже ${nm(w.c)}`); }
    else if (d.rm) { edit(() => { now[d.rm] = eff(now, d.rm).filter(c => c !== d.cb); }); twin = null; all(); say(`${short(d.rm)}: снято с ${nm(d.cb)}`); }
    else if (d.t !== undefined) { const s = split(d.cb); if (s.t !== +d.t) { edit(() => { now[d.id] = eff(now, d.id).map(c => c === d.cb ? combo(s.k, +d.t) : c); }); all(); } }
    else if (d.undo !== undefined) { now = JSON.parse(undo.pop()); if (changed().length) file().w = now; else delete file().w; twin = null; save(); all(); say('Отменено'); }
    else if (d.dl !== undefined) dl();
    else if (d.ren !== undefined) { const n = prompt('Название версии', file().n); if (n && n.trim()) { file().n = n.trim(); save(); all(); } }
    else if (d.del !== undefined) { const f = file(); S.f.splice(S.cur, 1); cmp = null; open(S.f.length ? 0 : -1); all(); say(`${f.n}: убрана из списка. Файл на компьютере остался.`); }
  };
  const input = e => { if (e.target.id === 'kq') { q = e.target.value; list(); } else if (e.target.id === 'kkeep') keep = e.target.checked; else if (e.target.id === 'kcmp') { cmp = e.target.value === '' ? null : +e.target.value; board(); panel(); } };
  const chg = e => { if (e.target === fi) { load([...fi.files]); fi.value = ''; } };
  // настоящая клавиатура: клавиша выбирает себя на рисунке
  const key = e => { if (e.repeat || e.metaKey || /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName) || document.querySelector('dialog[open]')) return; const c = CODE[e.code]; if (!c || e.code === 'Tab') return; const b = document.activeElement; if ((c === 28 || c === 57) && b && b.matches('button,a')) return; if (c === 1) return; e.preventDefault(); const k = String(c); if (isMod(k)) { S.mod = k; top(); board(); return; } S.mod = e.altKey && c !== 184 ? '56' : e.shiftKey ? '42' : e.ctrlKey ? '29' : ''; pickKey(k, 0); }, up = e => { const k = String(CODE[e.code]); if (isMod(k) && S.mod === k && !sel) { S.mod = ''; top(); board(); } };
  const over = e => { e.preventDefault(); }, drop = e => { e.preventDefault(); if (e.dataTransfer.files.length) load([...e.dataTransfer.files]); };
  app.addEventListener('click', click); app.addEventListener('input', input); app.addEventListener('change', chg); addEventListener('keydown', key); addEventListener('keyup', up); app.addEventListener('dragover', over); app.addEventListener('drop', drop);
  open(S.f[S.cur] ? S.cur : S.f.length ? 0 : -1); all();
  return { stop() { app.removeEventListener('click', click); app.removeEventListener('input', input); app.removeEventListener('change', chg); removeEventListener('keydown', key); removeEventListener('keyup', up); app.removeEventListener('dragover', over); app.removeEventListener('drop', drop); } };
}
