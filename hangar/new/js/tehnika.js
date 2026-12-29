// Главная: одна машина в зале (любимая или машина дня) и выбор по фильтрам
import { M, ARMS, MODES, VER } from './data.js';
import { OSM } from './osm-data.js';

const RM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'], PAGE = { su_25: 'su25', bmp1: 'bmp1' }, FULL = ['su25', 'bmp1'], KEY = { su25: 'su_25', bmp1: 'bmp1' };
const GUNS = { su25: ['355', '356', '439', '363', '366', '186', '348'], bmp1: ['m113', 'm14', 'pg9', 'og9'] };
const KIND = ['Истребители', 'Штурмовики', 'Бомбардировщики', 'Вертолёты', 'Лёгкие танки'], N = s => parseFloat(String(s).replace(',', '.')) || 0, pr = b => `aria-pressed="${!!b}"`, num = n => String(n).replace('.', ',');
const HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.2S3.6 15.300 3.600 9.400A4.700 4.700 0 0 1 12 6.500a4.700 4.700 0 0 1 8.400 2.900c0 5.900-8.400 10.800-8.400 10.800Z"/></svg>';
export const story = id => (M[id].tale || OSM[id].tale)[0];
export const wcard = k => { const a = ARMS[k]; return `<a class="wc" href="#/o/${k}"><img src="img/o${k}.webp" alt="" loading="lazy"><b>${a.n}</b><span>${a.t}</span><i>${a.pen ? 'Пробитие ' + a.pen + ' мм' : 'Взрывчатка ' + num(a.e) + ' кг'}</i></a>`; };
// машина дня меняется в полночь по часам зрителя
const day = () => { const d = new Date(); return FULL[Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5) % FULL.length]; };
const today = () => new Date().toLocaleDateString('ru', { day: 'numeric', month: 'long' });

let LIB = null; const lib = async () => LIB || (LIB = await import('./list.js').then(L => ({ NAT: L.NAT, ALL: [...L.LIST, ['bmp1', 'БМП‑1', 'ussr', 'Лёгкие танки', '7,7', '', '7,7', 5, 0]] })));

export function home({ app, st, save, alive }) {
  const F = st.fl = st.fl || {}, $ = s => app.querySelector(s); let show = 0, R = [], io = null;
  const hit = (r, skip) => (skip === 'k' || !F.k || r[3] === F.k) && (skip === 'n' || !F.n || r[2] === F.n) && (skip === 'r' || !F.r || r[7] === F.r) && (skip === 'f' || !F.f || (F.f === 'love' ? (st.love || []).includes(r[0]) : F.f === 'full' ? !!PAGE[r[0]] : F.f === 'prem' ? r[8] : !r[8]));
  const loved = id => (st.love || []).includes(id), heart = (id, n) => `<button type="button" class="hrt" data-love="${id}" ${pr(loved(id))} aria-label="${loved(id) ? 'Убрать из любимых' : 'В любимые'}: ${n}">${HEART}</button>`;

  // ---------- машина в зале
  function hall() {
    const fav = st.one, row = fav && LIB && LIB.ALL.find(r => r[0] === fav), id = fav ? PAGE[fav] : day(), box = $('.zal'); if (!box) return;
    if (fav && !id && !row) return; const m = id && M[id], f = id && OSM[id] && OSM[id].film, key = id ? KEY[id] : fav, name = m ? m.n : row[1], to = id ? '#/' + id : `../?old#p/${fav}`, br = m ? m.br : [row[4], row[5], row[6]];
    box.dataset.id = key; box.innerHTML = (id ? `<a class="zal-p" href="${to}" aria-label="Открыть ${name}"><picture><source media="(max-aspect-ratio:1/1)" srcset="img/zal-${id}-v.webp"><img src="img/zal-${id}.webp" alt="${name} в белом зале" draggable="false" fetchpriority="high"></picture></a>`
      : `<a class="zal-p gen" href="${to}" aria-label="Открыть ${name}"><picture><source media="(max-aspect-ratio:1/1)" srcset="img/zal-v.webp"><img src="img/zal.webp" alt="" draggable="false"></picture><b aria-hidden="true">${name}</b><img class="mod" src="img/k/${fav}.webp" alt="${name}" draggable="false"></a>`)
      + `<div class="zal-t"><p class="zal-d">${fav ? 'Твоя любимая' : 'Машина дня, ' + today()}</p><h2>${m ? `<a href="${to}/h${f ? '/film' : ''}">${story(id)}</a>` : `<a href="${to}">${name}</a>`}</h2><p class="zal-w">${m ? m.who + (m.nick ? ', ' + m.nick : '') : `${LIB.NAT[row[2]]}, ${RM[row[7]]} ранг`}</p><dl>${br.map((b, i) => b ? `<div><dt>${MODES[i]}</dt><dd>${b}</dd></div>` : '').join('')}</dl><div class="btns"><a class="btn" href="${to}">Открыть</a>${f ? `<a class="btn o" href="${to}/h/film">Смотреть историю</a>` : m ? `<a class="btn o" href="${to}/h">История</a>` : ''}<button type="button" class="btn o fvb" data-one="${key}" ${pr(!!fav)}>${HEART}<span>${fav ? 'Любимая' : 'Сделать любимой'}</span></button></div></div>`;
  }
  // ---------- фильтры
  const opt = (g, v, t, n) => { const on = F[g] === v; return `<button type="button" data-fg="${g}" data-fv="${v}" ${pr(on)} ${n || on ? '' : 'disabled'}>${t}<i>${n}</i></button>`; };
  function filters() {
    const A = LIB.ALL, c = (g, t) => A.filter(r => hit(r, g) && t(r)).length, on = ['k', 'n', 'r', 'f'].filter(g => F[g]).length;
    $('#flt').innerHTML = `<section><h3>Вид</h3><div>${KIND.map(k => opt('k', k, k, c('k', r => r[3] === k))).join('')}</div></section><section><h3>Страна</h3><div>${Object.keys(LIB.NAT).map(n => opt('n', n, LIB.NAT[n], c('n', r => r[2] === n))).join('')}</div></section><section class="rgs"><h3>Ранг</h3><div>${RM.slice(1).map((t, i) => opt('r', i + 1, t, c('r', r => r[7] === i + 1))).join('')}</div></section><section><h3>Ещё</h3><div>${opt('f', 'love', 'Любимые', c('f', r => loved(r[0])))}${opt('f', 'full', 'Полная страница', c('f', r => PAGE[r[0]]))}${opt('f', 'prem', 'Премиумные', c('f', r => r[8]))}${opt('f', 'tree', 'Из ветки', c('f', r => !r[8]))}</div></section>`;
    $('.vyb').dataset.n = on; $('.fbt span').textContent = on ? 'Фильтры: ' + on : 'Фильтры'; $('.frs').hidden = !on;
  }
  const card = r => { const p = PAGE[r[0]], b = r[4 + st.mode] || r[4]; return `<article class="kt${p ? ' full' : ''}"><a href="${p ? '#/' + p : '../?old#p/' + r[0]}"><img src="img/k/${r[0]}.webp" alt="" loading="lazy" width="720" height="360"><b>${r[1]}</b><span>${LIB.NAT[r[2]]}, ${RM[r[7]]} ранг</span><i>${b}</i></a>${heart(r[0], r[1])}</article>`; };
  function grid(keep) {
    const up = st.up !== 1; R = LIB.ALL.filter(r => hit(r)).sort((a, b) => (!!PAGE[b[0]] - !!PAGE[a[0]]) || (up ? 1 : -1) * (N(b[4 + st.mode] || b[4]) - N(a[4 + st.mode] || a[4])) || a[1].localeCompare(b[1], 'ru'));
    show = keep ? Math.max(show, 24) : 24; const w = R.length % 100, e = w > 10 && w < 15 ? 0 : w % 10; $('.vn').innerHTML = `<b>${R.length}</b> ${e === 1 ? 'машина' : e > 1 && e < 5 ? 'машины' : 'машин'}`;
    $('#kts').innerHTML = R.length ? R.slice(0, show).map(card).join('') : '<p class="nof">По таким фильтрам ничего нет. Сними один из них.</p>'; $('.mor').hidden = show >= R.length;
  }
  const more = () => { if (show >= R.length) return; $('#kts').insertAdjacentHTML('beforeend', R.slice(show, show += 24).map(card).join('')); $('.mor').hidden = show >= R.length; };
  const all = keep => { filters(); grid(keep); };

  const now = st.one ? PAGE[st.one] : day();
  app.innerHTML = `<div class="lt4"><h1 class="vh">Техника War Thunder</h1><section class="zal" aria-label="${st.one ? 'Любимая машина' : 'Машина дня'}"></section>
<section class="vyb" data-n="0"><div class="vh4"><h2>Выбрать машину</h2><button type="button" class="btn o fbt" data-fopen aria-expanded="false"><span>Фильтры</span></button></div><aside id="flt" aria-label="Фильтры"></aside><div class="vr4"><div class="vtop"><p class="vn" aria-live="polite"></p><button type="button" class="frs" data-freset hidden>Сбросить</button><div class="seg vmd" role="group" aria-label="Боевой рейтинг в режиме">${MODES.map((x, i) => `<button type="button" data-hm="${i}" ${pr(i === st.mode)}>${x}</button>`).join('')}</div><button type="button" class="btn o srt" data-sort>${st.up === 1 ? 'Сначала низкий рейтинг' : 'Сначала высокий рейтинг'}</button></div><div id="kts" class="kts"></div><button type="button" class="btn o mor" data-more hidden>Показать ещё</button></div></section>
<div class="pg wide"><div id="gn">${now ? `<h2>Вооружение ${M[now].n}</h2><div class="wg" style="--n:${GUNS[now].length}">${GUNS[now].map(wcard).join('')}</div>` : ''}</div><p class="ver">Здесь премиумные самолёты и вертолёты всех стран, ветка СССР с шестого ранга и БМП‑1. Полные страницы пока у Су‑25 и БМП‑1, остальные машины открываются в старом виде. Модели нарисованы нами, рейтинги из игры, версия ${VER}.</p></div></div>`;
  if (!st.one || PAGE[st.one]) hall();
  app.onclick = e => {
    const b = e.target.closest('button'); if (!b || !app.contains(b)) return; const d = b.dataset, foc = s => { const q = $(s); q && q.focus({ preventScroll: true }); };
    if (d.fg) { const v = d.fg === 'r' ? +d.fv : d.fv; F[d.fg] = F[d.fg] === v ? '' : v; save(); all(); foc(`[data-fg="${d.fg}"][data-fv="${d.fv}"]`); }
    else if (d.freset !== undefined) { for (const k of ['k', 'n', 'r', 'f']) F[k] = ''; save(); all(); foc('.fbt'); }
    else if (d.fopen !== undefined) { const o = $('.vyb').classList.toggle('fop'); b.setAttribute('aria-expanded', o); }
    else if (d.hm !== undefined) { st.mode = +d.hm; save(); app.querySelectorAll('[data-hm]').forEach(q => q.setAttribute('aria-pressed', +q.dataset.hm === st.mode)); grid(1); }
    else if (d.sort !== undefined) { st.up = st.up === 1 ? 0 : 1; save(); b.textContent = st.up === 1 ? 'Сначала низкий рейтинг' : 'Сначала высокий рейтинг'; grid(); }
    else if (d.more !== undefined) more();
    else if (d.love) { const L = st.love = st.love || [], i = L.indexOf(d.love); if (i < 0) L.push(d.love); else L.splice(i, 1); save(); b.setAttribute('aria-pressed', i < 0); b.setAttribute('aria-label', (i < 0 ? 'Убрать из любимых: ' : 'В любимые: ') + (LIB.ALL.find(r => r[0] === d.love) || [])[1]); filters(); if (F.f === 'love') grid(1); }
    else if (d.one) { st.one = st.one ? '' : d.one; if (st.one && !loved(st.one)) (st.love = st.love || []).push(st.one); save(); hall(); all(1); foc('.fvb'); }
  };
  lib().then(() => { if (!alive()) return; if (st.one && !PAGE[st.one]) hall(); all(); io = new IntersectionObserver(q => q[0].isIntersecting && alive() && more(), { rootMargin: '600px' }); io.observe($('.mor')); });
  return { stop() { io && io.disconnect(); app.onclick = null; } };
}
