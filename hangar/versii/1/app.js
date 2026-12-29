(function () {
  'use strict';
  const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
  const G = window.GUIDE, KEYS = window.KEYS, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches, OUT = 'cubic-bezier(.16,1,.3,1)', IO = 'cubic-bezier(.65,0,.35,1)';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const view = $('#view'), live = $('#live');
  const N = {
    usa: ['США', 'Американский'], ussr: ['СССР', 'Советский'], germany: ['Германия', 'Немецкий'], britain: ['Британия', 'Британский'], japan: ['Япония', 'Японский'],
    china: ['Китай', 'Китайский'], italy: ['Италия', 'Итальянский'], france: ['Франция', 'Французский'], sweden: ['Швеция', 'Шведский'], israel: ['Израиль', 'Израильский']
  };
  const HEX = { usa: '#3E66B0', ussr: '#C93A2B', germany: '#E9B83A', britain: '#17706A', japan: '#F1AEB0', china: '#E8743A', italy: '#2F7F4E', france: '#A9B8F0', sweden: '#7DB7D9', israel: '#CDBF98' };
  const ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'];
  let P = [], by = {}, bySlug = {}, off = [];
  const slug = id => id.replace(/_/g, '-'), href = p => '#p-' + slug(p.id), im = (p, big) => !p.img ? 'versii/1/img/none.svg' : window.PACK ? PACK.src(p.id, big) : `img/${big ? 'b' : 's'}/${p.id}.webp`;
  const num = (v, d) => v == null ? '' : Number(v).toLocaleString('ru-RU', { maximumFractionDigits: d == null ? 1 : d }), br = v => v.toFixed(1).replace('.', ',');
  const plural = (n, a, b, c) => { const x = n % 100, y = n % 10; return x > 10 && x < 20 ? c : y === 1 ? a : y > 1 && y < 5 ? b : c; };
  const SALE_END = 1798801200;
  const onSale = p => p.p.usd && p.p.usd.old && p.p.usd.until * 1000 > Date.now();
  const byKind = (p, order) => order.map(k => { const L = p.w.filter(a => a.k === k); return L.length ? [k, L] : null; }).filter(Boolean);

  /* ---------- слова про цену, силу и слабость ---------- */
  function price(p, short) {
    const q = p.p; if (!p.prem) return short ? 'в ветке' : 'Прокачивается в обычной ветке СССР.';
    if (q.usd) return short ? `${num(q.usd.usd, 2)} $` : onSale(p) ? `${num(q.usd.usd, 2)} $ вместо ${num(q.usd.old, 2)} $, до 1 января` : `${num(q.usd.usd, 2)} $ в магазине Gaijin`;
    if (q.gold) return short ? `${num(q.gold)} орлов` : `${num(q.gold)} золотых орлов прямо в ангаре`;
    if (q.mk) return short ? 'на рынке' : 'Ивентовый. Купон продают игроки на рынке Gaijin';
    if (q.ev) return short ? 'ивент' : 'Давали за ивент. Сейчас купить нельзя';
    if (q.clan) return short ? 'полк' : 'Открывается за очки полка';
    return short ? 'не продаётся' : 'Продавался набором. Сейчас в магазине его нет';
  }
  function verdict(p) {
    const n = G.notes[p.id]; if (n) return n.v;
    const g = byKind(p, G.groundOrder)[0], a = byKind(p, G.airOrder)[0], bm = Math.max(0, ...p.w.filter(x => x.k === 'bm').map(x => (x.m || 0) * x.q));
    if (g && ['agi', 'agt', 'gbt', 'agl', 'beam', 'gbl', 'gbs'].includes(g[0])) return `Бьёт точно: ${G.kinds[g[0]].n.toLowerCase()}, до ${g[1][0].q} ${plural(g[1][0].q, 'штуки', 'штук', 'штук')}.`;
    if (p.cls === 'exp_bomber' || bm > 3500) return `Бомбовоз: ${num(bm / 1000)} тонны на базу или в толпу.`;
    if (a && a[0] !== 'ir') return `Истребитель с радарными ракетами. Первый пуск за тобой.`;
    if (a) return `Истребитель с тепловыми ракетами. Заходи со спины.`;
    if (p.turn && p.turn < 16) return `Юла. Круг за ${num(p.turn)} секунды, живёт в вираже.`;
    if (p.guns.reduce((s, x) => s + x[1], 0) >= 6) return `Много стволов. Одна хорошая очередь решает.`;
    if (p.cls === 'exp_assault') return `Штурмовик: пушки, бомбы и НАРы по земле.`;
    return p.climb > 20 ? `Быстро лезет вверх. Набрал высоту, ударил, ушёл.` : `Простой и понятный. Держи скорость и бей сверху.`;
  }
  const defLand = p => { const L = byKind(p, G.groundOrder); if (!L.length) return 'Кроме пушек по земле нечем. Бери его в воздушный бой.'; const k = L[0][0]; return `Начни с ${ { agi: 'ракет с тепловизором', agt: 'ракет с камерой', gbt: 'бомб с камерой', agl: 'лазерных ракет', beam: 'ракет по лучу', gbl: 'лазерных бомб', gbs: 'бомб по координатам', cl: 'кассет', rk: 'НАРов', bm: 'бомб', cmd: 'НАРов, если они есть', np: 'напалма', arm: 'ракет по радарам', ash: 'корабельных ракет', tp: 'торпед' }[k]}: ${L[0][1][0].n}, до ${L[0][1][0].q} шт.`; };
  function defAir(p) {
    const L = byKind(p, G.airOrder), t = p.turn; if (L.length) { const k = L[0][0], a = L[0][1][0]; return `${a.n}, до ${a.q} шт. ` + (k === 'ir' ? ((a.front || 0) > 2500 ? 'Видят врага даже спереди.' : 'Захватывают почти только сзади.') : k === 'arh' ? 'Пустил издалека и отвернул.' : 'Держи захват до попадания.'); }
    if (!t) return 'Только пушки. Бей сверху и уходи.';
    return t < 18 ? `Затягивай в вираж: круг за ${num(t)} секунды.` : t < 24 ? 'Держи высоту, бей с пикирования, один круг и вверх.' : 'В вираж не лезь. Удар, прямая, набор высоты.';
  }
  function fears(p) {
    const x = p.x, r = [];
    if (p.h >= 8 && !x.rwr) r.push(['Радар его видит, а он об этом не знает', 'СПО нет. Держись холмов и своих.']);
    if (p.h >= 8 && !x.cm) r.push(['Тепловые ракеты', 'Ловушек нет. Убирай газ и резко сворачивай.']);
    if (p.h >= 8.5 && p.spd < 1060) r.push(['Быстрые истребители', `Максимум ${num(p.spd, 0)} км/ч. Не убежишь, прячься за своими и у земли.`]);
    if (p.turn >= 32 && p.cls !== 'exp_bomber') r.push(['Карусель', `Круг за ${num(p.turn, 0)} секунд. Любой вираж заканчивай, не начиная.`]);
    if (p.h >= 9 && !p.w.some(a => G.airOrder.includes(a.k))) r.push(['Бой один на один', 'Ракет по самолётам нет, только пушки.']);
    if (p.cls === 'exp_bomber' && p.h < 9) r.push(['Атака снизу и спереди', 'Там стрелков меньше. Держи высоту и строй.']);
    if (p.h < 8 && p.cls !== 'exp_bomber' && p.climb < 14) r.push(['Те, кто выше', `Набирает ${num(p.climb)} м/с. Лезь сбоку от врага, не под ним.`]);
    if (p.h < 8 && p.spd < 560) r.push(['Погоня', `Максимум ${num(p.spd, 0)} км/ч. От быстрых не уйдёшь, разворачивайся лбом.`]);
    if (!r.length) r.push(['Собственная жадность', 'Слабых мест почти нет. Один заход, одна цель, домой.']);
    return r.slice(0, 3);
  }

  /* ---------- маршруты ---------- */
  const scrolls = new Map(); let cur = null, route = '';
  const kill = () => { off.forEach(f => f()); off = []; };
  const on = (el, ev, f, o) => { el.addEventListener(ev, f, o); off.push(() => el.removeEventListener(ev, f, o)); };
  function parse() { const h = decodeURIComponent(location.hash.slice(1)); if (h.startsWith('p-')) return ['plane', bySlug[h.slice(2)]]; if (h === 'hangar') return ['hangar']; if (h === 'keys') return ['keys']; if (['ussr', 'attack', 'sale', 'pick', 'tricks'].includes(h)) return ['home', null, h]; return ['home']; }
  function render(first) {
    let [name, arg, anchor] = parse(); if (name === 'plane' && !arg) name = 'home';
    const key = name + (arg ? arg.id : '');
    if (cur) scrolls.set(cur, scrollY);
    if (cur === key && name === 'home') { if (anchor) go(anchor); else scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' }); mark(); return; }
    const swap = () => { kill(); view.className = 'v-' + name; ({ home, hangar, keys, plane })[name](arg); cur = key; const y = pop ? scrolls.get(key) || 0 : 0; pop = false; scrollTo(0, y); if (anchor) go(anchor, true); mark(); if (!first) view.focus({ preventScroll: true }); };
    if (first || still || !document.startViewTransition) { swap(); return; }
    document.documentElement.dataset.vt = name; const v = document.startViewTransition(swap); v.finished.finally(() => { delete document.documentElement.dataset.vt; $$('[data-vtc]').forEach(e => { e.style.viewTransitionName = ''; delete e.dataset.vtc; }); });
    v.ready.catch(() => { });
  }
  function go(id, now) { const e = document.getElementById(id); if (e) e.scrollIntoView({ behavior: now || still ? 'auto' : 'smooth', block: 'start' }); }
  function mark() { const r = parse(), h = r[0] === 'hangar' || r[0] === 'plane' ? '#hangar' : r[0] === 'keys' ? '#keys' : ''; $$('#nav a').forEach(a => a.getAttribute('href') === h ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')); }
  let pop = false; addEventListener('popstate', () => { pop = true; }); addEventListener('hashchange', () => render());
  document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (!a) return; pop = false; setTimeout(() => { pop = false; }, 0); if (a.getAttribute('href') === location.hash) { e.preventDefault(); render(); return; } const i = $('img.craft-img', a); if (i && a.hash.startsWith('#p-') && !still) { $$('[style*="view-transition-name"]').forEach(x => { x.style.viewTransitionName = ''; }); const h = $('.craft', view); if (h) h.style.viewTransitionName = 'none'; i.style.viewTransitionName = 'craft'; i.dataset.vtc = 1; } }, true);

  /* ---------- общий кусок: название во всю ширину ---------- */
  function letters(el, text) { el.innerHTML = [...text].map((c, i) => `<span class="l"><i style="--i:${i}">${c === ' ' ? '&nbsp;' : esc(c)}</i></span>`).join(''); }
  function fit(el, box, maxH) { el.style.fontSize = '100px'; const a = el.firstElementChild, z = el.lastElementChild; if (!a) return; const w = z.offsetLeft + z.offsetWidth - a.offsetLeft || 1, W = box.clientWidth * (innerWidth < 700 ? .94 : .955); el.style.fontSize = Math.floor(Math.min(W / w * 100, maxH)) + 'px'; }

  /* ================= ГЛАВНАЯ ================= */
  const SHOW = ['su_25tm', 'a_10a_early', 'j_22m1a', 'f_14d', 'mig_29_9_12_sniper', 'av_8b_na', 'saab_jas39_pre_serie', 'jh_7a_prototype', 'f_2a_adtw', 'su_25k', 'mirage_f1c_200', 'kfir_canard'];
  function home() {
    const R = SHOW.map(i => by[i]).filter(Boolean), prem = P.filter(p => p.prem).length;
    view.innerHTML = `
    <section class="stage" aria-label="Выкатка">
      <div class="flood" id="fl0"></div><div class="flood" id="fl1"></div>
      <div class="apron" aria-hidden="true"><b class="taxi"></b><b class="taxi t2"></b><span class="stand" id="stand"></span></div>
      <div class="clouds" aria-hidden="true"><i></i><i></i></div>
      <div class="big" id="big" aria-hidden="true"></div>
      <a class="craft" id="craft" href="#home"><img class="craft-img" id="craftI" alt="" width="1280" height="640" fetchpriority="high"></a>
      <div class="s-copy"><h1>Все премы War Thunder.<br>Какой взять и как на нём воевать</h1>
        <div class="row"><a class="btn" href="#pick">Подобрать самолёт</a><a class="btn ghost" href="#hangar">Весь ангар, ${prem}</a></div></div>
      <div class="s-info" id="sInfo"></div>
      <div class="strip" role="group" aria-label="Какой самолёт выкатить">
        <button class="round" id="sPause" aria-label="Остановить смену самолётов">${ic('pause')}</button>
        <div class="strip-in">${R.map((p, i) => `<button class="th" data-i="${i}" data-c="${p.c}" aria-label="${esc(p.n)}"><img src="${im(p)}" alt="" width="440" height="220"><b></b></button>`).join('')}</div>
      </div>
    </section>

    <section class="pick wrap" id="pick" aria-label="Подбор">
      <div class="say" id="say"></div>
      <div class="found" id="found"></div>
    </section>

    <section class="ussr" id="ussr" data-c="ussr" aria-labelledby="ussrH">
      <div class="wrap ussr-in">
        <h2 id="ussrH">6 ранг СССР</h2>
        <div class="tabs" role="tablist" aria-label="Куда летим"><button role="tab" id="tLand" aria-selected="true">Бить танки</button><button role="tab" id="tAir" aria-selected="false">Драться в воздухе</button><i class="ink"></i></div>
        <div class="peek"><ol class="ranks" id="ranks"></ol><div class="peek-pic" aria-hidden="true"><img id="peekA" alt=""><img id="peekB" alt=""></div></div>
      </div>
    </section>

    <section class="atk" id="attack" data-c="germany" aria-labelledby="atkH">
      <div class="wrap"><h2 id="atkH">Как бить каждым оружием</h2><div id="atkBox"></div></div>
    </section>

    <section class="sale wrap" id="sale" aria-labelledby="saleH"></section>

    <section class="race" id="race" data-c="britain" aria-labelledby="rcH"><div class="wrap">
      <div class="race-h"><h2 id="rcH">Десять километров по прямой</h2><button class="btn" id="rcGo">Ещё раз</button></div><div class="lanes" id="lanes"></div></div>
    </section>

    <section class="tricks" id="tricks" data-c="japan" aria-labelledby="trH"><div class="wrap">
      <h2 id="trH">Хитрости</h2><div class="trk" id="trk"></div></div>
    </section>

    <section class="kt wrap" aria-labelledby="ktH">
      <div><h2 id="ktH">Одни пальцы на самолёт, танк и зенитку</h2><p>Раскладка для правши. Мышь делает всё, что нужно, пока целишься. Левая рука не уходит с WASD.</p><a class="btn dark" href="#keys">Открыть кнопки</a></div>
      <div class="kt-pic" id="ktPic" aria-hidden="true"></div>
    </section>`;
    stage(R); picker(); ussr(); attackBox($('#atkBox'), G.groundOrder.filter(k => !['ash', 'tp', 'np'].includes(k)).concat(['ir', 'sarh', 'arh'])); sale(); race(); tricks(); teaser();
  }
  const ic = n => ({
    pause: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M8 5v14M16 5v14" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M8 5.500v13l10.500-6.500z" fill="currentColor"/></svg>',
    arrow: '<svg class="arr" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    find: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500" fill="none" stroke="currentColor" stroke-width="2.400"/><path d="m15.500 15.500 5 5" stroke="currentColor" stroke-width="2.400" stroke-linecap="round"/></svg>'
  }[n]);

  function stage(R) {
    const st = $('.stage'), big = $('#big'), craft = $('#craft'), img = $('#craftI'), info = $('#sInfo'), stand = $('#stand'), F = [$('#fl0'), $('#fl1')], T = $$('.th'); let i = -1, fl = 0, busy = false, want = null, bar = null, paused = still, vis = true, alive = true;
    const size = () => fit(big, st, st.clientHeight * (innerWidth < 700 ? .24 : .6)); const ro = new ResizeObserver(size); ro.observe(st); off.push(() => { alive = false; ro.disconnect(); bar && bar.cancel(); }); document.fonts && document.fonts.ready.then(() => alive && size());
    const load = async p => { if (window.PACK) await PACK.pull(p.id, 1); const a = new Image(); a.src = im(p, 1); return a.decode().catch(() => { }); };
    function fill(p) { letters(big, p.n); size(); craft.href = href(p); craft.setAttribute('aria-label', p.n + ', открыть'); stand.textContent = br(p.h); info.innerHTML = `<p class="v">${esc(verdict(p))}</p><p class="m">${N[p.c][0]}, ${ROM[p.r]} ранг, ${esc(price(p, 1))}</p><a class="more" href="${href(p)}">Как на нём летать ${ic('arrow')}</a>`; }
    const anims = [];
    async function show(n, from) {
      if (busy) { want = n; return; } n = (n + R.length) % R.length; if (n === i) return; busy = true; const p = R[n], first = i < 0; T.forEach((b, k) => b.setAttribute('aria-pressed', k === n)); bar && bar.cancel(); keep(T[n]);
      await load(p); if (!alive) return;
      if (still) { st.dataset.c = p.c; F[0].style.background = HEX[p.c]; img.src = im(p, 1); fill(p); i = n; busy = false; return; }
      const dx = st.clientWidth, back = F[fl], front = F[fl = 1 - fl];
      if (!first) {
        big.querySelectorAll('i').forEach((l, k) => l.animate([{ transform: 'none' }, { transform: 'translateY(-150%)' }], { duration: 380, delay: k * 16, easing: 'cubic-bezier(.7,0,.84,0)', fill: 'forwards' }));
        info.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, fill: 'forwards' });
        const out = craft.animate([{ transform: 'none' }, { transform: `translate(${dx * .98}px,${dx * .2}px) scale(1.16)` }], { duration: 760, easing: 'cubic-bezier(.6,0,.9,.35)', fill: 'forwards' });
        await new Promise(r => setTimeout(r, 470)); if (!alive) return; out.finished.catch(() => { }); await out.finished.catch(() => { }); if (!alive) return;
      }
      const o = from ? from.getBoundingClientRect() : null, sr = st.getBoundingClientRect(), ox = o ? o.left + o.width / 2 - sr.left : sr.width * .5, oy = o ? o.top + o.height / 2 - sr.top : sr.height * .74;
      front.style.background = HEX[p.c]; front.style.zIndex = 1; back.style.zIndex = 0; front.style.clipPath = 'none';
      front.animate([{ clipPath: `circle(0px at ${ox}px ${oy}px)` }, { clipPath: `circle(${Math.hypot(sr.width, sr.height)}px at ${ox}px ${oy}px)` }], { duration: first ? 1 : 820, easing: 'cubic-bezier(.5,0,.2,1)' });
      st.dataset.c = p.c; document.querySelector('meta[name=theme-color]').content = HEX[p.c]; img.src = im(p, 1); fill(p); live.textContent = '';
      big.querySelectorAll('i').forEach((l, k) => l.animate([{ transform: 'translateY(135%)' }, { transform: 'none' }], { duration: 900, delay: 120 + k * 34, easing: OUT, fill: 'backwards' }));
      stand.animate([{ opacity: 0 }, { opacity: .11 }], { duration: 700, delay: 500, fill: 'backwards' });
      info.getAnimations().forEach(a => a.cancel()); [...info.children].forEach((e, k) => e.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 620 + k * 70, easing: OUT, fill: 'backwards' }));
      craft.getAnimations().forEach(a => a.cancel());
      // выкатывается по рулёжке, тормозит, клюёт носом
      craft.animate([{ transform: `translate(${-dx * .92}px,${-dx * .19}px) scale(.8)` }, { transform: 'none' }], { duration: 1500, easing: 'cubic-bezier(.12,.72,.18,1)' });
      img.animate([{ transform: 'none', offset: 0 }, { transform: 'none', offset: .52 }, { transform: 'translateY(.5%) rotate(.55deg)', offset: .74 }, { transform: 'none', offset: 1 }], { duration: 1900, easing: 'ease-in-out' });
      st.querySelectorAll('.taxi').forEach((t, k) => t.animate([{ backgroundPositionX: '0px' }, { backgroundPositionX: '-220px' }], { duration: 1500, easing: 'cubic-bezier(.12,.72,.18,1)' }));
      i = n; setTimeout(() => { if (!alive) return; busy = false; if (want != null && want !== i) { const w = want; want = null; show(w); } else { want = null; clock(); } }, 1100);
    }
    function keep(b) { const s = b.parentElement; s.scrollTo({ left: b.offsetLeft - s.clientWidth / 2 + b.offsetWidth / 2, behavior: still ? 'auto' : 'smooth' }); }
    function clock() { if (still || paused || !vis || document.hidden) return; bar && bar.cancel(); bar = $('b', T[i]).animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 6500, easing: 'linear' }); bar.onfinish = () => { if (alive) show(i + 1); }; }
    T.forEach((b, k) => on(b, 'click', () => show(k, b)));
    const pb = $('#sPause'); if (still) pb.hidden = true; on(pb, 'click', () => { paused = !paused; pb.innerHTML = ic(paused ? 'play' : 'pause'); pb.setAttribute('aria-label', paused ? 'Запустить смену самолётов' : 'Остановить смену самолётов'); if (paused) bar && bar.cancel(); else clock(); });
    const io = new IntersectionObserver(e => { vis = e[0].isIntersecting; st.classList.toggle('off', !vis); if (!vis) bar && bar.pause(); else if (bar && bar.playState === 'paused') bar.play(); else if (i >= 0 && !busy) clock(); }, { threshold: .2 }); io.observe(st); off.push(() => io.disconnect());
    on(document, 'visibilitychange', () => { if (document.hidden) bar && bar.pause(); else if (bar && bar.playState === 'paused' && vis) bar.play(); });
    if (fine && !still) { let raf = 0; on(st, 'pointermove', e => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5; st.style.setProperty('--px', x.toFixed(3)); st.style.setProperty('--py', y.toFixed(3)); }); }); }
    let sx = null; on(st, 'touchstart', e => { sx = e.target.closest('.strip') ? null : e.touches[0].clientX; }, { passive: true }); on(st, 'touchend', e => { if (sx == null) return; const d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 60) show(i + (d < 0 ? 1 : -1)); sx = null; }, { passive: true });
    st.dataset.c = R[0].c; F[0].style.background = HEX[R[0].c]; show(0); R.slice(1, 3).forEach(load);
  }

  /* ---------- подбор одной фразой ---------- */
  const Q = { what: 'land', br: 11.7, buy: 'any' };
  function power(p, land) {
    const q = a => Math.pow(Math.min(a.q, 16), .55), sum = (ks, w) => { const L = p.w.filter(a => ks.includes(a.k)); return L.length ? Math.max(...L.map(q)) * w : 0; }, x = p.x;
    if (land) return Math.max(sum(['agi'], 10), sum(['agt'], 8.6), sum(['gbt'], 7.6), sum(['agl'], 6.4), sum(['beam'], 6.6), sum(['gbl'], 6.2), sum(['gbs'], 4)) + sum(['rk'], 1.1) + sum(['cl'], 1) + sum(['bm'], .8) + (x.ccipr ? 1.2 : 0) + (x.ccipb ? 1.2 : 0) + (x.th ? 3 : 0) + (x.tgp ? 2.4 : 0) + (x.rwr ? 1.4 : 0) + Math.min(3, (x.cm || 0) / 120) + sum(['ir', 'arh'], .6) + (p.cls === 'exp_assault' ? 1.5 : 0) + p.guns.reduce((s, g) => s + g[1], 0) * .12;
    const front = Math.max(0, ...p.w.filter(a => a.k === 'ir').map(a => (a.front || 0) / 1000)), era = p.h;
    return sum(['arh'], 6) + sum(['sarh'], 3.4) + sum(['ir'], 2.2) + Math.min(front, 4) * 1.6 + (p.turn ? (era < 8.5 ? 190 : 150) / p.turn : 0) + p.climb / (era < 8.5 ? 3 : 26) + p.spd / (era < 8.5 ? 120 : 340) + (x.rwr ? 1 : 0) + Math.min(2, (x.cm || 0) / 60) - (p.cls === 'exp_bomber' ? 14 : p.cls === 'exp_assault' ? 4 : 0);
  }
  const buyOk = { any: p => p.p.gold || p.p.usd || p.p.mk || !p.prem, gold: p => p.p.gold, usd: p => p.p.usd, sale: onSale, mk: p => p.p.mk, free: p => !p.prem };
  const BRS = [2.7, 4, 5.3, 6.3, 7.3, 8.3, 9.3, 9.7, 10.3, 11, 11.7, 12.3, 13, 13.7];
  function picker() {
    const box = $('#say'), sel = (k, L) => `<span class="pickw"><select data-q="${k}" aria-label="${{ what: 'Что делать', br: 'Рейтинг', buy: 'Как купить' }[k]}">${L.map(([v, t]) => `<option value="${v}"${String(Q[k]) === String(v) ? ' selected' : ''}>${t}</option>`).join('')}</select><span class="ghosttxt" aria-hidden="true"></span></span>`;
    box.innerHTML = `<h2>Хочу ${sel('what', [['land', 'бить танки'], ['air', 'драться в воздухе']])} на рейтинге ${sel('br', BRS.map(v => [v, br(v)]))}, самолёт ${sel('buy', [['any', 'любой'], ['gold', 'за золотых орлов'], ['usd', 'за деньги'], ['sale', 'со скидкой'], ['mk', 'с рынка'], ['free', 'без према, из ветки СССР']])}</h2>`;
    const w = () => $$('select', box).forEach(s => { s.nextElementSibling.textContent = s.selectedOptions[0].textContent; });
    $$('select', box).forEach(s => on(s, 'change', () => { Q[s.dataset.q] = s.dataset.q === 'br' ? +s.value : s.value; w(); res(true); })); w(); res();
    function res(anim) {
      const land = Q.what === 'land', k = land ? 'g' : 'h', wd = [.75, 1.2, 2, 9]; let L = []; for (const d of wd) { L = P.filter(p => p[k] <= Q.br + .01 && p[k] >= Q.br - d && buyOk[Q.buy](p) && p.img); if (L.length >= 3) break; }
      L = L.map(p => [power(p, land) + (p[k] - Q.br) * .9 + (G.notes[p.id] ? .8 : 0), p]).sort((a, b) => b[0] - a[0]).slice(0, 3).map(x => x[1]);
      const f = $('#found'), was = new Map($$('[data-id]', f).map(e => [e.dataset.id, e.getBoundingClientRect()]));
      f.innerHTML = L.length ? L.map((p, i) => { const n = G.notes[p.id], g = land ? (n && n.land) || defLand(p) : (n && n.air) || defAir(p); return `<a class="fd${i ? '' : ' first'}" data-id="${p.id}" data-c="${p.c}" href="${href(p)}"><img class="craft-img" src="${im(p, !i)}" alt="" width="1280" height="640"><span class="nm">${esc(p.n)}</span><span class="wy">${esc(g)}</span><span class="pr"><b>${br(p[k])}</b> ${esc(price(p, 1))}${onSale(p) ? ` <s>${num(p.p.usd.old, 2)} $</s>` : ''}</span></a>`; }).join('') : `<p class="none">С такими условиями никого нет. Поменяй рейтинг или способ покупки.</p>`;
      if (!anim || still) return;
      $$('[data-id]', f).forEach((e, i) => { const a = was.get(e.dataset.id), b = e.getBoundingClientRect(); if (a) e.animate([{ transform: `translate(${a.left - b.left}px,${a.top - b.top}px) scale(${a.width / b.width},${a.height / b.height})`, transformOrigin: '0 0' }, { transform: 'none', transformOrigin: '0 0' }], { duration: 620, easing: OUT }); else { e.animate([{ clipPath: 'inset(0 100% 0 0 round 14px)' }, { clipPath: 'inset(0 0 0 0 round 14px)' }], { duration: 640, delay: i * 80, easing: OUT, fill: 'backwards' }); $('img', e).animate([{ transform: 'translate(-34%,-7%)' }, { transform: 'none' }], { duration: 950, delay: i * 80, easing: OUT, fill: 'backwards' }); } });
    }
  }

  /* ---------- 6 ранг СССР ---------- */
  function ussr() {
    const ol = $('#ranks'), A = $('#peekA'), B = $('#peekB'), tl = $('#tLand'), ta = $('#tAir'), ink = $('.ussr .ink'); let top = A;
    const peek = p => { if (!p || top.dataset.id === p.id) return; const n = top === A ? B : A, o = top; n.src = im(p, 1); n.dataset.id = p.id; top = n; n.style.zIndex = 2; o.style.zIndex = 1; const go = () => { if (still) { n.style.opacity = 1; o.style.opacity = 0; return; } n.getAnimations().forEach(a => a.cancel()); o.getAnimations().forEach(a => a.cancel()); n.animate([{ opacity: 0, transform: 'translate(-30%,-7%)' }, { opacity: 1, transform: 'none' }], { duration: 620, easing: OUT, fill: 'forwards' }); o.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translate(20%,5%)' }], { duration: 300, easing: 'ease-in', fill: 'forwards' }); }; (window.PACK ? PACK.pull(p.id, 1).then(() => { n.src = im(p, 1); return n.decode(); }) : n.decode()).then(go, go); };
    function list(k, anim) {
      const L = G.ussr[k].map(([id, t]) => [by[id], t]).filter(x => x[0]);
      ol.innerHTML = L.map(([p, t]) => `<li><a href="${href(p)}" data-id="${p.id}"><img class="craft-img" src="${im(p)}" alt="" loading="lazy" width="440" height="220"><span class="nm">${esc(p.n)}</span><span class="wy">${esc(t)}</span><span class="b">${br(k === 'land' ? p.g : p.h)}${p.prem ? '<em>прем</em>' : ''}</span></a></li>`).join('');
      if (anim && !still) $$('li', ol).forEach((e, i) => e.animate([{ opacity: 0, transform: 'translateX(-28px)' }, { opacity: 1, transform: 'none' }], { duration: 460, delay: i * 45, easing: OUT, fill: 'backwards' }));
      $$('a', ol).forEach(a => { a.onpointerenter = a.onfocus = () => { $$('a', ol).forEach(x => x.classList.toggle('on', x === a)); peek(by[a.dataset.id]); }; }); $('a', ol).classList.add('on'); peek(L[0][0]);
    }
    const tab = (b, k, an) => { [tl, ta].forEach(x => x.setAttribute('aria-selected', x === b)); ink.style.width = b.offsetWidth + 'px'; ink.style.transform = `translateX(${b.offsetLeft}px)`; list(k, an); };
    on(tl, 'click', () => tab(tl, 'land', 1)); on(ta, 'click', () => tab(ta, 'air', 1)); tab(tl, 'land'); const f = () => { const b = $('.ussr [aria-selected=true]'); if (b) { ink.style.width = b.offsetWidth + 'px'; ink.style.transform = `translateX(${b.offsetLeft}px)`; } }; on(window, 'resize', f); document.fonts && document.fonts.ready.then(f);
  }

  /* ---------- «Как бить» ---------- */
  function attackBox(box, kinds, p) {
    if (!kinds.length) return; let k = kinds[0], ctl;
    box.innerHTML = `<div class="atk-k" role="tablist" aria-label="Оружие">${kinds.map(x => `<button role="tab" data-k="${x}" aria-selected="${x === k}">${G.kinds[x].n}${p ? `<small>${esc(p.w.filter(a => a.k === x).slice(0, 1).map(a => a.n + ', до ' + a.q)[0] || '')}</small>` : ''}</button>`).join('')}</div>
    <div class="atk-m"><div class="scr"><canvas role="img" aria-label="Схема атаки сбоку"></canvas><div class="ctl"><button class="round" aria-label="Пауза">${ic('pause')}</button><input type="range" min="0" max="1000" value="0" aria-label="Промотать атаку"></div></div>
    <div class="how"><p class="lead"></p><ol></ol><p class="bad"></p></div></div>`;
    const lead = $('.lead', box), ol = $('.how ol', box), bad = $('.bad', box), rg = $('input', box), pb = $('.ctl button', box), T = $$('[data-k]', box); let si = -1, drag = false;
    const text = an => { const g = G.kinds[k]; lead.textContent = g.s; ol.innerHTML = g.how.map((t, i) => `<li><button data-s="${i}">${esc(t)}</button></li>`).join(''); bad.innerHTML = `<b>Ошибка.</b> ${esc(g.bad)}`; si = -1; if (an && !still) [lead, ...ol.children, bad].forEach((e, i) => e.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: i * 40, easing: OUT, fill: 'backwards' })); };
    text(); ctl = window.Attack($('canvas', box), { kind: k, on(t, s) { if (!drag) rg.value = t * 1000; rg.style.setProperty('--v', t); if (s !== si) { si = s; $$('li', ol).forEach((l, i) => { l.classList.toggle('now', i === s); l.classList.toggle('was', i < s); }); } }, state(r) { pb.innerHTML = ic(r ? 'pause' : 'play'); pb.setAttribute('aria-label', r ? 'Пауза' : 'Пустить'); } }); off.push(() => ctl.kill());
    T.forEach(b => on(b, 'click', () => { k = b.dataset.k; T.forEach(x => x.setAttribute('aria-selected', x === b)); text(1); ctl.set(k); b.scrollIntoView({ block: 'nearest', inline: 'center', behavior: still ? 'auto' : 'smooth' }); }));
    on(box, 'keydown', e => { const i = T.indexOf(e.target); if (i < 0 || !/Arrow(Left|Right|Up|Down)/.test(e.key)) return; e.preventDefault(); const n = T[(i + (/Right|Down/.test(e.key) ? 1 : -1) + T.length) % T.length]; n.focus(); n.click(); });
    on(ol, 'click', e => { const b = e.target.closest('[data-s]'); if (b) ctl.stepAt(+b.dataset.s); }); on(pb, 'click', () => ctl.toggle());
    on(rg, 'input', () => { drag = true; if (ctl.running) ctl.toggle(); ctl.seek(rg.value / 1000); }); on(rg, 'change', () => { drag = false; if (!ctl.running) ctl.toggle(); });
  }

  /* ---------- скидки ---------- */
  function sale() {
    const s = $('#sale'), L = P.filter(onSale).sort((a, b) => b.h - a.h); if (!L.length) { s.remove(); return; }
    s.innerHTML = `<div class="sale-h"><h2 id="saleH">Минус 50 % до 1 января</h2><p class="cd" id="cd" role="timer"></p></div><div class="sl">${L.map(p => `<a class="so" data-c="${p.c}" href="${href(p)}"><span class="pic"><img class="craft-img" src="${im(p)}" alt="" loading="lazy" width="440" height="220"></span><span class="nm">${esc(p.n)}</span><span class="wy">${esc(verdict(p))}</span><span class="pr"><s>${num(p.p.usd.old, 2)} $</s><b>${num(p.p.usd.usd, 2)} $</b></span></a>`).join('')}</div>`;
    const cd = $('#cd'); let prev = ''; const tk = () => { let d = Math.max(0, SALE_END - Date.now() / 1000 | 0); const v = [d / 86400 | 0, d / 3600 % 24 | 0, d / 60 % 60 | 0, d % 60].map(x => String(x).padStart(2, '0')), now = v.join(''); if (!prev) cd.innerHTML = v.map((x, i) => `<span>${[...x].map(c => `<i><b>${c}</b></i>`).join('')}<small>${['дней', 'часов', 'минут', 'секунд'][i]}</small></span>`).join(''); else $$('i', cd).forEach((e, i) => { if (now[i] !== prev[i]) { const o = $('b', e), n = document.createElement('b'); n.textContent = now[i]; if (still) { o.replaceWith(n); return; } e.append(n); n.animate([{ transform: 'translateY(100%)' }, { transform: 'none' }], { duration: 380, easing: OUT }); o.style.position = 'absolute'; o.animate([{ transform: 'none' }, { transform: 'translateY(-100%)' }], { duration: 380, easing: OUT }).onfinish = () => o.remove(); } }); prev = now; };
    tk(); const iv = setInterval(tk, 1000); off.push(() => clearInterval(iv));
  }

  /* ---------- гонка: скорости настоящие, 1 секунда на экране = 10 секунд в игре ---------- */
  function race() {
    const L = ['mig_25pd', 'f-104s_cb', 'jh_7a_prototype', 'su_25tm', 'a_10a_early', 'po-2m'].map(i => by[i]).filter(Boolean), box = $('#lanes'), sec = p => 36000 / p.spd, say = s => s < 60 ? `${Math.round(s)} с` : `${s / 60 | 0} мин ${Math.round(s % 60)} с`; let A = [];
    box.innerHTML = L.map(p => `<a class="lane" href="${href(p)}"><span class="run"><img class="craft-img" src="${im(p)}" alt="" width="440" height="220"></span><span class="nm">${esc(p.n)}</span><span class="tm">${num(p.spd, 0)} км/ч</span><b>${say(sec(p))}</b></a>`).join('');
    const R = $$('.lane', box), go = () => { A.forEach(a => a.cancel()); if (still) { R.forEach(l => l.classList.add('fin')); return; } A = R.map((l, i) => { l.classList.remove('fin'); const run = $('.run', l), a = run.animate([{ transform: 'translateX(0)' }, { transform: `translateX(${Math.min($('.tm', l).offsetLeft, $('b', l).offsetLeft) - run.offsetWidth - 6}px)` }], { duration: sec(L[i]) * 100, delay: 300, easing: 'cubic-bezier(.3,.2,.8,.92)', fill: 'both' }); a.onfinish = () => l.classList.add('fin'); return a; }); };
    on($('#rcGo'), 'click', go); let once = false; const io = new IntersectionObserver(e => { if (e[0].isIntersecting && !once) { once = true; go(); } A.forEach(a => { if (a.playState !== 'finished') { if (e[0].isIntersecting) a.play(); else a.pause(); } }); }, { threshold: .35 }); io.observe(box); off.push(() => { io.disconnect(); A.forEach(a => a.cancel()); });
  }

  /* ---------- хитрости: стопка ---------- */
  function tricks() {
    const b = $('#trk'), L = G.tricks; let i = 0; b.innerHTML = `<div class="tk-l" role="tablist" aria-label="Хитрости">${L.map((t, k) => `<button role="tab" data-t="${k}" aria-selected="${!k}">${esc(t[0])}</button>`).join('')}</div><div class="tk-c" id="tkc" aria-live="polite"></div>`;
    const c = $('#tkc'); const show = (k, an) => { i = k; $$('[data-t]', b).forEach((x, n) => x.setAttribute('aria-selected', n === k)); c.innerHTML = `<p>${esc(L[k][1])}</p>`; if (an && !still) c.firstChild.animate([{ clipPath: 'inset(0 0 100% 0)', transform: 'translateY(22px)' }, { clipPath: 'inset(0 0 0 0)', transform: 'none' }], { duration: 520, easing: OUT }); };
    $$('[data-t]', b).forEach(x => { on(x, 'click', () => show(+x.dataset.t, 1)); if (fine) on(x, 'pointerenter', () => +x.dataset.t !== i && show(+x.dataset.t, 1)); }); show(0);
  }

  /* ---------- клавиатура ---------- */
  function board() { const R = KEYS.rows; return `<div class="kb">${R.map(r => `<div class="kr">${r.map(([k, t, w, cut]) => `<button class="key${cut ? ' cut' : ''}" data-k="${k}" style="--w:${w || 1}"><span>${t}</span></button>`).join('')}</div>`).join('')}</div>
    <div class="ms"><svg viewBox="0 0 200 300" aria-hidden="true"><path class="mb" d="M100 6c52 0 84 34 84 92v96c0 60-32 98-84 98s-84-38-84-98V98C16 40 48 6 100 6z"/><path class="key2" data-k="LMB" d="M94 12C50 14 22 44 22 98v30h72z"/><path class="key2" data-k="RMB" d="M106 12c44 2 72 32 72 86v30h-72z"/><rect class="key2" data-k="Wheel" x="85" y="44" width="30" height="58" rx="15"/><path class="key2" data-k="M5" d="M16 142h20c6 0 9 3 9 9v26c0 6-3 9-9 9H16z"/><path class="key2" data-k="M4" d="M16 194h20c6 0 9 3 9 9v24c0 6-3 9-9 9h-15c-3-12-5-26-5-42z"/><text x="56" y="82">ЛКМ</text><text x="142" y="82">ПКМ</text><text x="66" y="170" class="lt">5</text><text x="66" y="221" class="lt">4</text></svg></div>`; }
  function teaser() { const b = $('#ktPic'); b.innerHTML = board(); $$('button', b).forEach(x => { x.tabIndex = -1; x.disabled = true; }); const S = KEYS.main.map(m => m.k); let i = 0; const f = () => { $$('.on', b).forEach(x => x.classList.remove('on')); const e = $(`[data-k="${S[i]}"]`, b); e && e.classList.add('on'); i = (i + 1) % S.length; }; f(); if (still) return; let iv = 0; const io = new IntersectionObserver(e => { clearInterval(iv); if (e[0].isIntersecting) iv = setInterval(f, 900); }); io.observe(b); off.push(() => { clearInterval(iv); io.disconnect(); }); }
  function keys() {
    let mode = 'air', pt = 0;
    view.innerHTML = `<section class="keys" data-c="sweden"><div class="wrap"><h1>Кнопки для правши</h1><p class="sub">Одна кнопка, одна работа: на самолёте, танке и зенитке. Для первых вылетов хватит пяти: R, Мышь 5, Пробел, Мышь 4 и ЛКМ.</p>
      <div class="tabs" role="tablist" aria-label="Техника">${Object.entries(KEYS.modes).map(([k, t]) => `<button role="tab" data-m="${k}" aria-selected="${k === mode}">${t}</button>`).join('')}<i class="ink"></i></div>
      <div class="desk" id="desk">${board()}</div><p class="said" id="said" aria-live="polite"></p><div class="plays" id="plays"></div></div></section>
      <section class="wrap jobs"><h2>Десять кнопок на всё</h2><div class="jt" id="jt"></div></section>
      <section class="wrap jobs"><h2 id="moreH"></h2><div class="mr" id="mr"></div><p class="gun" id="rare"></p></section>
      <section class="blk" data-c="germany"><div class="wrap"><h2>Файл для игры</h2><ol class="blks"><li>Скачай из чата файл <b>knopki_pravsha.blk</b>. Он сделан из твоего: нужное встало под пальцы, редкое ушло на Alt и Shift, остальное как было.</li><li>В игре открой «Управление» и загрузи файл там же, где сохранял свой.</li><li>Проверь в пробном вылете. Не понравилось: так же загрузи старый «настройк2и.blk», и всё вернётся.</li></ol></div></section>`;
    const desk = $('#desk'), said = $('#said'), pl = $('#plays'), ink = $('.keys .ink'), T = $$('[data-m]');
    const map = () => { const m = {}; KEYS.main.forEach(x => { if (x[mode]) m[x.k] = [x.job, x[mode], 1]; }); KEYS.more[mode].forEach(([k, t]) => { if (!m[k]) m[k] = [t, '', 0]; }); if (mode === 'air') { m.W = ['Газ больше', '', 0]; m.S = ['Газ меньше', '', 0]; m.A = ['Крен влево', '', 0]; m.D = ['Крен вправо', '', 0]; m.Q = m.E = ['Нос вбок', '', 0]; } else { 'WASD'.split('').forEach(k => { m[k] = ['Ехать', '', 0]; }); m.Q = ['Дальность в прицеле больше', '', 0]; m.E = ['Дальность в прицеле меньше', '', 0]; } m.Backquote = mode === 'air' ? ['Та же камера, что на X', '', 0] : null; m.Alt = m.Alt || ['Держать: появится мышка', '', 0]; m.Tab = ['Кто сколько набил', '', 0]; m.M = ['Карта', '', 0]; return m; };
    let M = {};
    const nameOf = k => KEYS.mouse[k] || ({ Backquote: '^', Less: '<', Space: 'Пробел', Ctrl: 'Strg' })[k] || k;
    const press = (k, txt) => { clearTimeout(pt); $$('.on', desk).forEach(e => e.classList.remove('on')); const e = $(`[data-k="${k}"]`, desk); if (!e) return; e.classList.add('on'); const m = M[k]; said.innerHTML = txt ? `<b>${esc(nameOf(k))}</b> ${esc(txt)}` : m ? `<b>${esc(nameOf(k))}</b> ${esc(m[0])}${m[1] ? `. ${esc(m[1])}` : ''}` : `<b>${esc(nameOf(k))}</b> Свободна`; };
    let play = 0; const stopPlay = () => { clearTimeout(play); play = 0; $$('.now', pl).forEach(e => e.classList.remove('now')); };
    function run(i) { stopPlay(); const s = KEYS.plays[mode][i][1], row = $$('.pw', pl)[i], st = $$('li', row); let n = 0; row.classList.add('now'); const f = () => { st.forEach((e, k) => e.classList.toggle('at', k === n)); if (n >= s.length) { row.classList.remove('now'); st.forEach(e => e.classList.remove('at')); return; } press(s[n][0], s[n][1]); n++; play = setTimeout(f, 1250); }; f(); }
    function set(m, an) {
      mode = m; stopPlay(); T.forEach(b => b.setAttribute('aria-selected', b.dataset.m === m)); const b = T.find(x => x.dataset.m === m); ink.style.width = b.offsetWidth + 'px'; ink.style.transform = `translateX(${b.offsetLeft}px)`; M = map();
      $$('[data-k]', desk).forEach(e => { const x = M[e.dataset.k]; e.classList.toggle('main', !!(x && x[2])); e.classList.toggle('used', !!x); });
      pl.innerHTML = KEYS.plays[m].map(([t, s], i) => `<div class="pw"><button data-p="${i}">${ic('play')}<span>${esc(t)}</span></button><ol>${s.map(x => `<li><kbd>${esc(nameOf(x[0]))}</kbd></li>`).join('')}</ol></div>`).join('');
      $('#jt').innerHTML = `<div class="jr jh" aria-hidden="true"><i></i><i></i>${Object.entries(KEYS.modes).map(([k, n]) => `<span class="${k === m ? 'cur' : ''}">${n}</span>`).join('')}</div>` + KEYS.main.map(x => `<button class="jr" data-j="${x.k}"><kbd>${esc(nameOf(x.k))}</kbd><b>${esc(x.job)}</b>${Object.keys(KEYS.modes).map(k => `<span class="${k === m ? 'cur' : ''}">${esc(x[k] || '')}</span>`).join('')}</button>`).join('');
      $('#moreH').textContent = { air: 'Остальное на самолёте', tank: 'Остальное на танке', spaa: 'Остальное на зенитке' }[m];
      $('#mr').innerHTML = KEYS.more[m].map(([k, t]) => `<button class="mm" data-j="${k}"><kbd>${esc(nameOf(k))}</kbd><span>${esc(t)}</span></button>`).join(''); $('#rare').textContent = KEYS.rare[m]; press('M5');
      if (an && !still) { $$('.key.main,.key2.main', desk).forEach((e, i) => e.animate([{ transform: 'translateY(6px)' }, { transform: 'none' }], { duration: 420, delay: i * 30, easing: OUT })); $$('.jr,.mm').forEach((e, i) => e.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: Math.min(i, 12) * 24, easing: OUT, fill: 'backwards' })); }
    }
    T.forEach(b => on(b, 'click', () => set(b.dataset.m, 1))); $$('[data-k]', desk).forEach(e => { on(e, 'click', () => { stopPlay(); press(e.dataset.k); }); if (fine) on(e, 'pointerenter', () => { if (!play) press(e.dataset.k); }); });
    on(view, 'click', e => { const p = e.target.closest('[data-p]'), j = e.target.closest('[data-j]'); if (p) run(+p.dataset.p); if (j) { stopPlay(); press(j.dataset.j); desk.scrollIntoView({ block: 'center', behavior: still ? 'auto' : 'smooth' }); } }); off.push(stopPlay);
    set('air'); const f = () => { const b = $('.keys [aria-selected=true]'); ink.style.width = b.offsetWidth + 'px'; ink.style.transform = `translateX(${b.offsetLeft}px)`; }; on(window, 'resize', f); document.fonts && document.fonts.ready.then(f);
  }

  /* ================= АНГАР ================= */
  const F = { q: '', c: '', use: '', buy: '', r: '', sort: 'h' };
  const norm = s => s.toLowerCase().replace(/ё/g, 'е').replace(/[^a-zа-я0-9]/g, ''), LAT = { а: 'a', б: 'b', в: 'v', г: 'g', д: 'd', е: 'e', ж: 'j', з: 'z', и: 'i', й: 'i', к: 'k', л: 'l', м: 'm', н: 'n', о: 'o', п: 'p', р: 'r', с: 's', т: 't', у: 'u', ф: 'f', х: 'h', ц: 'c', ч: 'ch', ш: 'sh', щ: 'sh', ы: 'y', э: 'e', ю: 'yu', я: 'ya', ь: '', ъ: '' };
  const tr = s => [...norm(s)].map(c => LAT[c] != null ? LAT[c] : c).join('');
  const USE = { land: ['Бить танки', p => p.w.some(a => ['agi', 'agt', 'gbt', 'agl', 'beam', 'gbl', 'gbs'].includes(a.k))], air: ['Воздух', p => p.cls === 'exp_fighter'], bomb: ['Бомбить базы', p => p.cls === 'exp_bomber' || p.w.some(a => a.k === 'bm' && a.m * a.q > 3500)], night: ['Видит ночью', p => p.x.th] };
  const BUY = { gold: ['За орлы', p => p.p.gold], usd: ['За деньги', p => p.p.usd], sale: ['Со скидкой', onSale], mk: ['На рынке', p => p.p.mk] };
  const SORT = { h: ['Рейтинг', (a, b) => b.h - a.h || b.g - a.g], spd: ['Скорость', (a, b) => b.spd - a.spd], turn: ['Вираж', (a, b) => (a.turn || 99) - (b.turn || 99)], climb: ['Подъём', (a, b) => b.climb - a.climb], sl: ['Доход', (a, b) => b.sl - a.sl] };
  function hangar() {
    const chip = (g, k, t, c) => `<button class="chip" data-g="${g}" data-v="${k}"${c ? ` data-c="${c}"` : ''} aria-pressed="${F[g] === k}">${t}</button>`;
    view.innerHTML = `<section class="hg wrap"><div class="hg-h"><h1>Ангар</h1><label class="find">${ic('find')}<input id="q" type="search" placeholder="Су-39, Hornet, Viggen" value="${esc(F.q)}" aria-label="Найти самолёт" autocomplete="off"></label></div>
      <div class="flt" role="group" aria-label="Фильтры"><div class="fr">${Object.entries(N).map(([k, n]) => chip('c', k, n[0], k)).join('')}</div>
      <div class="fr">${Object.entries(USE).map(([k, x]) => chip('use', k, x[0])).join('')}<span class="gap"></span>${Object.entries(BUY).map(([k, x]) => chip('buy', k, x[0])).join('')}</div>
      <div class="fr sm"><span class="cnt" id="cnt" aria-live="polite"></span><label class="srt">Сначала <select id="srt" aria-label="Порядок">${Object.entries(SORT).map(([k, x]) => `<option value="${k}"${F.sort === k ? ' selected' : ''}>${x[0]}</option>`).join('')}</select></label></div></div>
      <div class="grid" id="grid"></div></section>`;
    const g = $('#grid'), cards = new Map();
    P.forEach(p => { const a = document.createElement('a'); a.className = 'cd1'; a.href = href(p); a.dataset.c = p.c; a.dataset.id = p.id; a.innerHTML = `<img class="craft-img" src="${im(p)}" alt="" loading="lazy" decoding="async" width="440" height="220"><span class="nm">${esc(p.n)}</span><span class="b">${br(p.h)}</span><span class="pr">${onSale(p) ? `<s>${num(p.p.usd.old, 0)}</s> ` : ''}${esc(price(p, 1))}</span>`; cards.set(p.id, a); });
    const val = { spd: p => num(p.spd, 0) + ' км/ч', turn: p => num(p.turn) + ' с', climb: p => num(p.climb, 0) + ' м/с', sl: p => '×' + num(p.sl), h: p => br(p.h) };
    function draw(an) {
      const q = norm(F.q), qt = tr(F.q), L = P.filter(p => (p.prem || p.r6) && (!F.c || p.c === F.c) && (!F.use || USE[F.use][1](p)) && (!F.buy || BUY[F.buy][1](p)) && (!q || norm(p.n).includes(q) || norm(p.f || '').includes(q) || tr(p.n).includes(qt) || p.id.replace(/[^a-z0-9]/g, '').includes(qt))).sort(SORT[F.sort][1]);
      const H = innerHeight + 200, was = new Map(); if (an && !still) $$('.cd1', g).forEach(e => { const r = e.getBoundingClientRect(); if (r.bottom > -200 && r.top < H) was.set(e.dataset.id, r); });
      L.forEach(p => { $('.b', cards.get(p.id)).textContent = val[F.sort](p); }); g.replaceChildren(...L.map(p => cards.get(p.id))); if (!L.length) g.innerHTML = '<p class="none">Никого. Сними один из фильтров.</p>';
      $('#cnt').textContent = `${L.length} ${plural(L.length, 'самолёт', 'самолёта', 'самолётов')}`;
      if (!an || still) return; let n = 0;
      for (const e of g.children) { const b = e.getBoundingClientRect(); if (b.top > H) break; const a = was.get(e.dataset.id); if (a) { if (Math.abs(a.left - b.left) + Math.abs(a.top - b.top) > 1) e.animate([{ transform: `translate(${a.left - b.left}px,${a.top - b.top}px)` }, { transform: 'none' }], { duration: 520, easing: OUT }); } else { e.animate([{ opacity: 0, transform: 'scale(.94)' }, { opacity: 1, transform: 'none' }], { duration: 380, delay: Math.min(n++, 10) * 28, easing: OUT, fill: 'backwards' }); } }
    }
    on(view, 'click', e => { const b = e.target.closest('.chip'); if (!b) return; const { g: gr, v } = b.dataset; F[gr] = F[gr] === v ? '' : v; $$(`.chip[data-g="${gr}"]`).forEach(x => x.setAttribute('aria-pressed', x.dataset.v === F[gr])); draw(1); });
    let qt = 0; on($('#q'), 'input', e => { F.q = e.target.value; clearTimeout(qt); qt = setTimeout(() => draw(1), 110); }); on($('#srt'), 'change', e => { F.sort = e.target.value; draw(1); }); draw();
  }

  /* ================= САМОЛЁТ ================= */
  const SHAPE = {
    ms: '<path d="M2 12h34l8-3.500 14 3.500-14 3.500-8-3.500" /><path d="M2 5l9 7-9 7z"/><path d="M26 4l8 8-8 8z"/><rect x="4" y="9.400" width="42" height="5.200" rx="2.600"/>',
    bm: '<path d="M4 4l12 5h26c8 0 16 1.500 18 3-2 1.500-10 3-18 3H16L4 20l4-8z"/>', rk: '<path d="M2 7l8 5-8 5zM8 9.500h38l12 2.500-12 2.500H8z"/>', tk: '<path d="M4 12c6-5 14-6 28-6s22 1 28 6c-6 5-14 6-28 6S10 17 4 12z"/>'
  };
  const shp = k => k === 'bm' || k === 'cl' || k[0] === 'g' ? 'bm' : k === 'rk' ? 'rk' : k === 'np' || k === 'tp' ? 'tk' : 'ms';
  function plane(p) {
    const n = G.notes[p.id] || {}, land = byKind(p, G.groundOrder), air = byKind(p, G.airOrder), WG = { agi: 10, agt: 8.6, gbt: 7.6, agl: 6.4, beam: 6.6, gbl: 6.2, gbs: 4, arm: 3, cl: 2.4, rk: 2, bm: 1.6, cmd: 1.5, np: 1 }, str = x => (WG[x[0]] || 0) * Math.pow(Math.min(Math.max(...x[1].map(a => a.q)), 16), ['rk', 'bm'].includes(x[0]) ? .2 : .55), kinds = land.filter(x => !['ash', 'tp'].includes(x[0])).sort((a, b) => str(b) - str(a)).slice(0, 7).map(x => x[0]).concat(air.map(x => x[0])), near = P.filter(x => Math.abs(x.h - p.h) <= .7 && x.spd);
    const gun = p.guns.map(([a, b]) => `${esc(a)}${b > 1 ? ' ×' + b : ''}`).join(', '), sid = p.p.usd && p.p.usd.sid;
    view.innerHTML = `<section class="ph" data-c="${p.c}"><div class="clouds" aria-hidden="true"><i></i><i></i></div>
        <h1 class="big" id="pBig" aria-label="${esc(p.f || p.n)}"></h1><div class="craft" style="view-transition-name:craft"><img src="${im(p, 1)}" alt="${esc(p.f || p.n)}" width="1280" height="640" fetchpriority="high"></div>
        <div class="wrap ph-b"><p class="v">${esc(verdict(p))}</p><dl class="brs"><div><dt>Танковый бой</dt><dd>${br(p.g)}</dd></div><div><dt>Воздушный бой</dt><dd>${br(p.h)}</dd></div><div><dt>Аркада</dt><dd>${br(p.a)}</dd></div></dl>
        <p class="buy">${sid ? `<a class="btn" target="_blank" rel="noopener" href="https://store.gaijin.net/story.php?id=${sid}">${esc(price(p))}</a>` : `<span>${esc(price(p))}</span>`}<span>${N[p.c][0]}, ${ROM[p.r]} ранг</span></p></div></section>
      <section class="two wrap"><div><h2>По земле</h2><p>${esc(n.land || defLand(p))}</p></div><div><h2>В воздухе</h2><p>${esc(n.air || defAir(p))}</p></div>${n.joke ? `<p class="joke">${esc(n.joke)}</p>` : ''}${n.link ? `<p class="joke"><a class="more" href="${n.link}" target="_blank" rel="noopener">Большой разбор JH‑7A до последней кнопки ${ic('arrow')}</a></p>` : ''}</section>
      ${kinds.length ? `<section class="atk" data-c="${p.c}" id="attack"><div class="wrap"><h2>Чем бить и как</h2><div id="atkBox"></div></div></section>` : ''}
      <section class="wrap ars"><h2>Что под крылом</h2><p class="gun">Пушки: ${gun || 'нет'}</p><div id="ars"></div></section>
      <section class="wrap num"><h2>Против соседей по рейтингу</h2><p class="gun">Каждая чёрточка — самолёт на рейтинге ${br(Math.max(1, p.h - .7))}–${br(p.h + .7)}. Флажок — твой.</p><div id="nums"></div></section>
      <section class="wrap fear"><h2>Чего бояться</h2><div class="fl">${fears(p).map(([a, b]) => `<div><h3>${esc(a)}</h3><p>${esc(b)}</p></div>`).join('')}</div></section>
      <section class="wrap sim"><h2>Похожие</h2><div class="sm3" id="sim"></div></section>`;
    const big = $('#pBig'), ph = $('.ph'); letters(big, p.n); const size = () => fit(big, ph, innerWidth < 700 ? 150 : Math.min(innerHeight * .5, 480)); size(); const ro = new ResizeObserver(size); ro.observe(ph); off.push(() => ro.disconnect()); document.fonts && document.fonts.ready.then(size); document.querySelector('meta[name=theme-color]').content = HEX[p.c];
    if (!still) { $$('i', big).forEach((l, k) => l.animate && l.animate([{ transform: 'translateY(135%)' }, { transform: 'none' }], { duration: 820, delay: 120 + k * 30, easing: OUT, fill: 'backwards' })); if (!document.documentElement.dataset.vt) $('.ph .craft').animate([{ transform: `translate(${-innerWidth * .7}px,${-innerWidth * .15}px) scale(.84)` }, { transform: 'none' }], { duration: 1300, easing: 'cubic-bezier(.12,.72,.18,1)' }); $$('.ph-b > *').forEach((e, k) => e.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 320 + k * 80, easing: OUT, fill: 'backwards' })); }
    if (kinds.length) attackBox($('#atkBox'), kinds, p);
    // подвеска: силуэты в размер по весу
    const order = [...G.groundOrder, ...G.airOrder], W = p.w.filter(a => !['ash'].includes(a.k) || p.w.length < 8).sort((a, b) => order.indexOf(a.k) - order.indexOf(b.k)), all = W.map((a, i) => { const len = Math.round(26 + Math.pow(Math.min(a.m || 60, 5200), 1 / 3) * 6.200), show = Math.min(a.q, 24); const fact = a.k === 'ir' ? `сзади ${num((a.rear || 0) / 1000)} км${a.front ? `, спереди ${num(a.front / 1000)} км` : ''}` : a.pen && ['agi', 'agt', 'agl', 'beam', 'cmd', 'rk'].includes(a.k) ? `пробивает ${num(a.pen, 0)} мм` : a.e && a.k !== 'cl' ? `${num(a.e, a.e < 10 ? 1 : 0)} кг в тротиле` : ''; return `<div class="ar${i > 7 ? ' hid' : ''}"><div class="ar-t"><b>${esc(a.n)}</b><span>${G.kinds[a.k] ? G.kinds[a.k].n : ''}${fact ? ', ' + fact : ''}</span></div><div class="ar-s" style="--n:${show}" aria-hidden="true">${`<svg viewBox="0 0 62 24" style="width:${len}px">${SHAPE[shp(a.k)]}</svg>`.repeat(show)}</div><span class="q">${a.q > 1 ? 'до ' + a.q : a.q}</span></div>`; });
    $('#ars').innerHTML = all.length ? all.join('') + (all.length > 8 ? `<button class="btn dark" id="arMore">Показать ещё ${all.length - 8}</button>` : '') : '<p class="none">Подвесного оружия нет. Только пушки.</p>';
    const am = $('#arMore'); if (am) on(am, 'click', () => { $$('.ar.hid').forEach((e, i) => { e.classList.remove('hid'); deal(e, i * 60); }); am.remove(); });
    function deal(e, d) { if (still) return; $$('svg', e).forEach((s, i) => s.animate([{ transform: 'translateX(-60px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 520, delay: (d || 0) + i * 26, easing: OUT, fill: 'backwards' })); }
    if (!still) { const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { io.unobserve(x.target); deal(x.target); } }), { threshold: .4 }); $$('.ar:not(.hid)').forEach(e => io.observe(e)); off.push(() => io.disconnect()); }
    // сравнение
    const MET = [['spd', 'Скорость', v => num(v, 0) + ' км/ч', 1], ['climb', 'Подъём', v => num(v, 0) + ' м/с', 1], ['turn', 'Вираж', v => num(v) + ' с', -1], ['cm', 'Ловушки', v => v ? num(v, 0) + ' шт.' : 'нет', 1]];
    const get = (x, k) => k === 'cm' ? x.x.cm || 0 : x[k]; $('#nums').innerHTML = MET.filter(m => m[0] !== 'cm' || p.h >= 8).map(([k, t, f, s]) => { const V = near.map(x => get(x, k)).filter(v => v != null && (v || k === 'cm')).sort((a, b) => a - b), me = get(p, k); if (!me && k !== 'cm') return ''; const cap = V[Math.floor(V.length * .96)] || 1, lo = V[0], hi = Math.max(cap, me), pos = v => { const q = clamp01((v - lo) / ((hi - lo) || 1)); return s > 0 ? q : 1 - q; }, better = V.filter(v => s > 0 ? v < me : v > me).length / Math.max(1, V.length - 1); return `<div class="nr"><b>${t}</b><div class="st" style="--at:${pos(me)}">${V.map(v => `<i style="left:${(pos(v) * 100).toFixed(1)}%"></i>`).join('')}<em></em></div><span class="val">${f(me)}</span><span class="cm">${better > .97 ? 'лучше всех рядом' : better < .03 ? 'хуже всех рядом' : better < .4 ? `хуже, чем у ${Math.round(100 - better * 100)} %` : `лучше, чем у ${Math.round(better * 100)} %`}</span></div>`; }).join('');
    if (!still) { const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { io.unobserve(x.target); const e = $('em', x.target); e.animate([{ transform: `translateX(${-e.offsetLeft}px)` }, { transform: 'none' }], { duration: 1100, easing: OUT }); } }), { threshold: .6 }); $$('.nr .st').forEach(e => io.observe(e)); off.push(() => io.disconnect()); }
    const sig = x => [land.length ? 1 : 0, x.cls === p.cls ? 0 : 3, Math.abs(x.h - p.h) * 1.6, Math.abs(Math.log((x.spd || 1) / (p.spd || 1))) * 3, Math.abs(byKind(x, G.groundOrder).length - land.length) * .3, land[0] && !x.w.some(a => a.k === land[0][0]) ? 1.6 : 0].reduce((a, b) => a + b, 0);
    $('#sim').innerHTML = P.filter(x => x !== p && x.img).map(x => [sig(x), x]).sort((a, b) => a[0] - b[0]).slice(0, 3).map(([, x]) => `<a class="cd1" data-c="${x.c}" href="${href(x)}"><img class="craft-img" src="${im(x)}" alt="" loading="lazy" width="440" height="220"><span class="nm">${esc(x.n)}</span><span class="b">${br(x.h)}</span><span class="pr">${esc(price(x, 1))}</span></a>`).join('');
  }
  const clamp01 = v => v < 0 ? 0 : v > 1 ? 1 : v;

  /* ---------- старт ---------- */
  fetch('versii/1/planes.json').then(r => r.json()).then(d => { P = d; d.forEach(p => { by[p.id] = p; bySlug[slug(p.id)] = p; }); render(true); document.body.classList.add('ok'); addEventListener('scroll', () => document.body.classList.toggle('sc', scrollY > 30), { passive: true }); })
    .catch(() => { view.innerHTML = '<p class="none wrap" style="padding-top:140px">Самолёты не загрузились. Обнови страницу.</p>'; });
})();
