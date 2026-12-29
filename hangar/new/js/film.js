// История как кино: одна глава на экран, камера сама подлетает к тому, о чём речь.
import { makeAir, PIC } from './air.js';
import { snd } from './osm-act.js';
const $ = (s, r) => (r || document).querySelector(s), slow = matchMedia('(prefers-reduced-motion:reduce)');
export function makeFilm({ stage, cur, big, pane, leave }) {
  let F = null, el = null, air = null, i = 0, lock = 0, acc = 0, own = 0, tm = 0, tp = null;
  const N = () => F.ch.length, last = () => i === N(), text = c => `<p class="fd4">${c.d}</p><h2>${c.h}</h2><p>${c.t}</p>${c.n ? `<div class="fk"><b>${c.n[0].replace(' ', '&nbsp;')}</b><span>${c.n[1]}</span></div>` : ''}`;
  const title = () => `<p class="fd4">${F.who}</p><h1>${F.title}</h1><p>${F.sub}</p>`;
  function show(k, first) {
    k = Math.max(0, Math.min(N(), k)); if (k === i && !first) return; i = k; const c = i ? F.ch[i - 1] : F, t = $('.ft', el);
    el.dataset.at = i ? 'ch' : 'ti'; el.dataset.m = c.cam.m || ''; el.classList.toggle('lt', !!c.hall); if (air) air.set(c); const sv = $('.fpic', el); sv.innerHTML = c.svg ? PIC[c.svg] : ''; $('.fcap', el).textContent = c.cap || ''; clearTimeout(tm); el.classList.add('out');
    const put = () => { t.innerHTML = i ? text(c) : title(); t.scrollTop = 0; el.classList.remove('out'); }; if (first || slow.matches) put(); else tm = setTimeout(put, 260);
    $('[data-f="-1"]', el).disabled = !i; $('[data-f="1"]', el).textContent = !i ? 'Начать' : last() ? F.end : 'Дальше';
    el.querySelectorAll('.fp button').forEach((b, k) => { b.setAttribute('aria-current', k + 1 === i ? 'step' : 'false'); b.classList.toggle('was', k + 1 < i); });
    $('header em', el).textContent = i ? `${i} из ${N()}` : ''; stage().do(v => v.film({ ...c.cam, bg: c.bg, hall: c.hall }));
  }
  const step = d => { if (d > 0 && last()) return leave(own); show(i + d); };
  const wheel = e => { if (e.ctrlKey) return; const x = e.target.closest?.('.ft'); if (x && x.scrollHeight > x.clientHeight + 40) return; e.preventDefault(); e.stopPropagation(); const now = Date.now(); if (now < lock) return; acc = now - (wheel.t || 0) > 250 ? e.deltaY : acc + e.deltaY; wheel.t = now; if (Math.abs(acc) < 40) return; const d = Math.sign(acc); acc = 0; lock = now + 950; if (d > 0 && last()) return; step(d); };
  const keys = e => {
    if (!el || e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key, b = e.target.closest?.('button'); if ((k === ' ' || k === 'Enter') && b) return;
    if (k === 'Escape') leave(own); else if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(k)) { if (!last()) step(1); } else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(k)) step(-1); else if (k === 'Home') show(0); else if (k === 'End') show(N()); else return; e.preventDefault(); e.stopPropagation();
  };
  const down = e => { tp = e.target.closest('button') ? null : [e.clientX, e.clientY]; }, up = e => { if (!tp) return; const x = e.clientX - tp[0], y = e.clientY - tp[1], t = $('.ft', el), sc = t.scrollHeight > t.clientHeight + 40; tp = null; const d = Math.abs(x) > Math.abs(y) ? x : sc ? 0 : y; if (Math.abs(d) < 46 || d < 0 && last()) return; step(d < 0 ? 1 : -1); };
  return {
    // сколько места занимает текст: модель встаёт в свободную часть
    pad: () => !el || !i ? { r: big.matches ? -innerWidth * .24 : 0, b: big.matches ? 0 : innerHeight * .2 } : big.matches ? { r: $('.ft', el).offsetWidth + 40, b: 30 } : { r: 0, b: innerHeight * .46 },
    open(c, data, same) {
      if (el) return; F = data; own = same; i = 0; cur().film = 1; document.body.classList.add('flmo'); document.body.insertAdjacentHTML('beforeend', `<section class="flm4" tabindex="-1" aria-label="История: ${F.title}"><i class="fs4" aria-hidden="true"></i><div class="fpic"></div><p class="fcap"></p><header><b>${c.n}</b><span>${F.title}</span><em></em><button type="button" class="fsnd" data-f="snd" aria-pressed="${snd.on}">Звук</button><button type="button" class="oxx" data-f="x" aria-label="Закрыть историю">×</button></header><div class="ft" aria-live="polite"></div><footer><button type="button" class="btn o" data-f="-1">Назад</button><div class="fp" role="group" aria-label="Главы">${F.ch.map((q, k) => `<button type="button" data-ch="${k + 1}" aria-label="${k + 1}. ${q.h}"><i></i></button>`).join('')}</div><button type="button" class="btn" data-f="1">Начать</button></footer></section>`);
      el = document.body.lastElementChild; el.onclick = e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.f === 'x') leave(own); else if (b.dataset.f === 'snd') b.setAttribute('aria-pressed', air.toggle()); else if (b.dataset.f) step(+b.dataset.f); else if (b.dataset.ch) show(+b.dataset.ch); };
      air = makeAir(el, snd); addEventListener('wheel', wheel, { passive: false, capture: true }); el.addEventListener('pointerdown', down); el.addEventListener('pointerup', up); addEventListener('keydown', keys, true); pane(0); show(0, 1); el.focus({ preventScroll: true }); requestAnimationFrame(() => el && el.classList.add('in'));
    },
    shut() { if (!el) return; clearTimeout(tm); if (air) air.stop(); air = null; removeEventListener('keydown', keys, true); removeEventListener('wheel', wheel, true); el.remove(); el = null; document.body.classList.remove('flmo'); stage()?.do(v => v.film && v.film(null)); $('.flmb')?.focus({ preventScroll: true }); }
  };
}
