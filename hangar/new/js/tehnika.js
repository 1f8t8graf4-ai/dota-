// Ангар: одна живая машина в зале, рядом имя, рейтинг и три входа, внизу лента готовых машин
import { M, ARMS, MODES } from './data.js';
import { OSM } from './osm-data.js';

// сюда машина попадает, когда у неё готовы модель, сводка, вооружение и история
export const READY = ['su25', 'bmp1'];
const num = n => String(n).replace('.', ','), HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.2S3.6 15.300 3.600 9.400A4.700 4.700 0 0 1 12 6.500a4.700 4.700 0 0 1 8.400 2.900c0 5.900-8.400 10.800-8.400 10.800Z"/></svg>';
const OLD = { su_25: 'su25' }, own = x => READY.includes(OLD[x] || x) ? OLD[x] || x : '';   // раньше любимая хранилась под другим именем
// машина дня меняется в полночь по часам зрителя
const day = () => { const d = new Date(); return READY[Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5) % READY.length]; };
const today = () => new Date().toLocaleDateString('ru', { day: 'numeric', month: 'long' });
let seen = '';
export const now = st => seen || own(st.one) || day();
export const pick = id => { seen = id; };
export const story = id => (M[id].tale || OSM[id].tale)[0];
export const wcard = k => { const a = ARMS[k]; return `<a class="wc" href="#/o/${k}"><img src="img/o${k}.webp" alt="" loading="lazy"><b>${a.n}</b><span>${a.t}</span><i>${a.pen ? 'Пробитие ' + a.pen + ' мм' : 'Взрывчатка ' + num(a.e) + ' кг'}</i></a>`; };

// всё, что лежит поверх машины на главной
export function deck(id, st) {
  const m = M[id], fav = own(st.one) === id, b = '#/' + id;
  return `<div class="hm4" data-id="${id}"><section class="hm-t"><p class="hm-d">${fav ? 'Твоя любимая' : id === day() ? 'Машина дня, ' + today() : 'В ангаре'}</p><h2>${m.n}${m.nick ? `<span>${m.nick}</span>` : ''}</h2><p class="hm-w">${m.who}</p>
<dl>${m.br.map((x, i) => x ? `<div><dt>${MODES[i]}</dt><dd>${x}</dd></div>` : '').join('')}</dl>
<nav class="hm-n" aria-label="${m.n}"><a href="${b}"><b>Как играть</b><span>${m.sv[0].v}</span></a><a href="${b}/w"><b>Чем стрелять</b><span>${id === 'su25' ? 'Пять готовых наборов' : 'Пушка и ракеты'}</span></a><a href="${b}/h"><b>История</b><span>${story(id)}</span></a></nav>
<button type="button" class="hrt" data-one="${id}" aria-pressed="${fav}" aria-label="${fav ? 'Убрать из любимых' : 'Открывать первой'}">${HEART}<span>${fav ? 'Открывается первой' : 'Открывать первой'}</span></button></section>
<div class="lane" role="group" aria-label="Ангар">${READY.map(k => `<button type="button" data-car="${k}" aria-pressed="${k === id}"><img src="img/k/${k === 'su25' ? 'su_25' : k}.webp" alt=""><b>${M[k].n}</b><i>${M[k].br[0]}</i></button>`).join('')}</div></div>`;
}
export function love(id, st, save) { st.one = own(st.one) === id ? '' : id; save(); }
