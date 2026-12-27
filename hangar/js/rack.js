/* «С оружием»: всё, что вешается на машину, разложено перед ней рядами по назначению.
   Навёл: имя и чем бьёт. Нажал: камера подлетает, видно трафареты, рядом кнопки «Повесить», «Внутри» и «Попробовать». */
(function () {
'use strict';
var X = window.X, K = window.K, T = null, PI = Math.PI, esc = X.esc;
var GR = [['a', 'По самолётам', ['ir', 'sarh', 'arh', 'cmd_aa']], ['b', 'Ракеты по земле', ['agt', 'agi', 'agl', 'beam', 'cmd', 'arm', 'ash']], ['c', 'Точные бомбы', ['gbt', 'gbl', 'gbs']], ['d', 'Простые бомбы', ['bm', 'cl', 'np', 'tp']], ['e', 'Без наведения', ['rk']]];
var BK = {}, FL = null, BL = null, ST = null;
function std(p) { return new T.MeshStandardMaterial(p); }
/* изделие одним‑двумя кусками: корпус с раскраской и всё остальное одним цветом на вершину */
function bake(i) {
  if (BK[i]) return BK[i]; var a = K.A[i], small = a.k === 'rk' && (a.C || 100) < 200, G = new T.Group(), L, D, U = V3D.unif(1);
  if (small && X.pod3) { var pd = X.pod3(i, a.C > 100 ? 5 : a.C > 75 ? 20 : a.C > 65 ? 7 : 16); G.add(pd.g.clone()); L = pd.L; D = pd.D; return (BK[i] = { g: G, L: L, D: D, pod: 1 }); }
  var q = ORD.make(a, { thumb: true })(U), B = [[], [], []], tx = null, gl = null; L = q.center[0] * 2; D = q.sp && q.sp.D || (a.C || 200) / 1000; q.skin.updateMatrixWorld(true);
  q.skin.traverse(function (m) { if (!m.isMesh || !m.visible) return; var g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(), k = m.material.map ? 0 : m.material.transparent ? 2 : 1; g.applyMatrix4(m.matrixWorld); if (k === 0) tx = m.material.map; if (k === 2) gl = m.material; B[k].push([g, m.material.color]); });
  B.forEach(function (S, k) {
    if (!S.length) return; var n = 0, o = 0, z; S.forEach(function (s) { n += s[0].attributes.position.count; }); var P = new Float32Array(n * 3), N = new Float32Array(n * 3), V = new Float32Array(k ? n * 3 : n * 2);
    S.forEach(function (s) { var g = s[0], c = g.attributes.position.count, u = g.attributes.uv; P.set(g.attributes.position.array.subarray(0, c * 3), o * 3); N.set(g.attributes.normal.array.subarray(0, c * 3), o * 3); if (k) for (z = 0; z < c; z++) { V[(o + z) * 3] = s[1].r; V[(o + z) * 3 + 1] = s[1].g; V[(o + z) * 3 + 2] = s[1].b; } else if (u) V.set(u.array.subarray(0, c * 2), o * 2); o += c; g.dispose(); });
    var g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3)); g.setAttribute(k ? 'color' : 'uv', new T.BufferAttribute(V, k ? 3 : 2));
    G.add(new T.Mesh(g, k === 0 ? std({ map: tx, roughness: .44, metalness: .12, side: T.DoubleSide }) : k === 1 ? std({ vertexColors: true, roughness: .42, metalness: .25, side: T.DoubleSide }) : std({ color: gl.color, roughness: .06, metalness: .3, transparent: true, opacity: .8 })));
  });
  G.children.forEach(function (m) { m.position.x = -L / 2; }); G.userData.a = a; return (BK[i] = { g: G, L: L, D: D, tx: tx });
}
/* подставка: две стойки с чашкой, как в оружейной */
function cradle() { if (ST) return ST; var P = [[0, 0], [.15, 0], [.15, .018], [.05, .035], [.028, .07], [.024, .30], [.05, .35], [.085, .40], [.085, .42], [0, .40]].map(function (q) { return new T.Vector2(q[0], q[1]); }); return (ST = new T.LatheGeometry(P, 22)); }
function blot() { if (BL) return BL; var c = document.createElement('canvas'); c.width = c.height = 128; var x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(0,0,0,.85)'); g.addColorStop(.5, 'rgba(0,0,0,.42)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return (BL = new T.CanvasTexture(c)); }

X.rack = function (api, p, R, o) {
  T = window.THREE; var MX = null, stg = X.$('.stg', R), on = false, G = null, CR = null, C2 = [], tS = 0, IT = [], HD = [], raf = 0, sel = null, hov = null, grp = null, last = 0, t0 = 0, box = null, tags = X.el('<div class="vyt" aria-label="Вооружение"></div>'), chips = X.el('<div class="vyc" role="group" aria-label="Что показать"></div>'), AZ = .74, cx = {}, v = new T.Vector3();
  var W = K.arms(p).filter(function (w) { return GR.some(function (g) { return g[2].indexOf(w.k) >= 0; }); }), have = GR.map(function (g) { return [g[0], g[1], W.filter(function (w) { return g[2].indexOf(w.k) >= 0; })]; }).filter(function (g) { return g[2].length; }), many = W.length > (R.clientHeight < 800 ? 9 : 15);
  /* главное: то, что висит в советах, и по паре лучших в каждой группе */
  var adv = {}; (o.sets || []).concat(K.sets(p) || []).forEach(function (s) { (s.L || []).forEach(function (q) { if (q && q.i != null) adv[q.i] = 1; }); });
  function pickMain(g) { var A = g[2].filter(function (w) { return adv[w.i]; }), B = g[2].filter(function (w) { return !adv[w.i]; }), n = g[0] === 'b' ? 4 : 3; return A.concat(B).slice(0, Math.max(n, Math.min(A.length, 5))); }
  function list() { return have.filter(function (g) { return !grp || grp === 'all' || g[0] === grp; }).map(function (g) { return [g[0], g[1], many && !grp ? pickMain(g) : g[2]]; }); }
  function clear() { if (!G) return; api.root.remove(G); (api.norefl || []).splice((api.norefl || []).indexOf(G), 1); G.traverse(function (m) { if (m.userData.own) { m.geometry.dispose(); if (m.material.map && m.material.map !== BL) m.material.map.dispose(); m.material.dispose(); } }); G = null; IT = []; HD = []; tags.innerHTML = ''; sel = hov = null; }
  function own(m) { m.userData.own = 1; return m; }
  function build() {
    clear(); G = new T.Group(); var ph = R.clientWidth < 720, geo = api.geo, b = geo.box, ca = Math.cos(AZ), sa = Math.sin(AZ), C = new T.Vector3(-ca, 0, sa), S = new T.Vector3(sa, 0, ca), Y = geo.sd ? geo.sd.y0 : -geo.L * .12, dk = X.dark();
    var d0 = Math.max(-b.min.x * ca, Math.max(-b.min.z, b.max.z) * sa * .8) * (geo.heli ? .62 : .74) + (ph ? 1.2 : .6), rows = null, gl = list(), HW = 3.5, bs = 0;
    /* короткие группы встают в один ряд; ширину ряда берём ту, при которой всё крупнее */
    function plan(max) { var rows = [], row = null; gl.forEach(function (g) { var gw = 0, A = g[2].map(function (w) { var q = bake(w.i), wd = Math.max(q.L + (ph ? .7 : .95), (w.a.n.length + 4) * (ph ? .17 : .23), ph ? 2.4 : 2.85); gw += wd; return [w, q, wd]; }), join = !ph && row && row.w + HW + gw <= max; A.forEach(function (e, n) { if (!n && join) row.w += HW; else if (!n || row.w + e[2] > max) { row = { w: 0, I: [], h: 0, H: [] }; rows.push(row); } if (!n && !ph) row.H.push([g[1], row.w + (e[2] - e[1].L) / 2]); row.I.push([e[0], e[1], row.w + e[2] / 2]); row.w += e[2]; row.h = Math.max(row.h, e[1].D); }); }); return rows; }
    (ph ? [8.5] : [19, 23, 27, 31, 37, 43]).forEach(function (m) { var R1 = plan(m), w = 0, h = geo.L * .43; R1.forEach(function (r) { w = Math.max(w, r.w); h += (2.5 + r.h) * .47; }); var s = Math.min((stg.clientWidth - 70) / (w + HW), (stg.clientHeight - 230) / h); if (s > bs * 1.03) { bs = s; rows = R1; } });
    /* на низком экране ряды раздвигаем, иначе подписи ложатся на соседей */
    var gp = ph ? 0 : Math.min(.7, Math.max(0, 62 / (.47 * bs) - 2.45) / 2);
    var y = d0, stands = [], th = AZ - PI / 2, wmax = 0; rows.forEach(function (r) { wmax = Math.max(wmax, r.w); });
    rows.forEach(function (r) {
      y += r.h * .5 + (ph ? 1.1 : 1.21 + gp); var x0 = -r.w / 2;
      r.H.forEach(function (h) { var e = X.el('<strong class="vyh">' + h[0] + '</strong>'), P = new T.Vector3().copy(C).multiplyScalar(y + .1).addScaledVector(S, x0 + h[1]); P.y = Y + .42 + r.I[0][1].D / 2; tags.appendChild(e); HD.push({ e: e, P: P }); });
      r.I.forEach(function (e, n) {
        var q = e[1], g = new T.Group(), m = q.g.clone(), hs = .42 + q.D / 2; g.position.copy(C).multiplyScalar(y + .1).addScaledVector(S, x0 + e[2]); g.position.y = Y; m.position.y = hs; g.rotation.y = th + (q.pod ? .72 : .16); g.add(m); G.add(g);
        [-.22, .20].forEach(function (k) { stands.push([g, k * q.L]); });
        var sh = own(new T.Mesh(new T.PlaneGeometry(q.L * 1.25, Math.max(.9, q.D * 3.4)), new T.MeshBasicMaterial({ map: blot(), transparent: true, depthWrite: false, opacity: dk ? .85 : .42 }))); sh.rotation.x = -PI / 2; sh.position.y = .008; g.add(sh);
        var hb = own(new T.Mesh(new T.BoxGeometry(q.L, Math.max(.7, q.D * 1.6), Math.max(.6, q.D * 1.6)), new T.MeshBasicMaterial({ visible: false }))); hb.position.y = hs; g.add(hb);
        var a = e[0].a, tg = X.el('<button type="button" class="vyn"><b>' + esc(K.nb(a.n)) + '</b><i>×' + e[0].q + '</i><span>' + K.short(a) + '</span></button>'), it = { w: e[0], a: a, i: e[0].i, q: q, g: g, m: m, hb: hb, tg: tg, n: IT.length, y: hs }; hb.userData.it = it; IT.push(it); tags.appendChild(tg);
        tg.onclick = function () { choose(it); }; tg.onmouseenter = function () { hot(it); }; tg.onmouseleave = function () { hot(null); };
      });
      y += r.h * .5 + (ph ? 1.2 : 1.25 + gp);
    });
    var SM = std({ color: dk ? 0x6d7a84 : 0x9aa4ab, roughness: .28, metalness: .95 }), I = CR = new T.InstancedMesh(cradle(), SM, stands.length), M = new T.Matrix4(), M2 = new T.Matrix4(); stands.forEach(function (s, n) { s[0].updateMatrix(); M2.makeTranslation(s[1], 0, 0); M.copy(s[0].matrix).multiply(M2); I.setMatrixAt(n, M); s[0].userData.st = (s[0].userData.st || []).concat(s[1]); }); G.add(I); C2 = [0, 1].map(function () { var m = new T.Mesh(cradle(), SM); m.visible = false; G.add(m); return m; });
    var fl = own(new T.Mesh(new T.PlaneGeometry(wmax + 9, y - d0 + 5), new T.MeshBasicMaterial({ map: floorTex(), transparent: true, depthWrite: false, opacity: dk ? .9 : .5 }))); fl.rotation.x = -PI / 2; var fg = new T.Group(); fg.add(fl); fg.rotation.y = th; fg.position.copy(C).multiplyScalar((d0 + y) / 2); fg.position.y = Y + .004; fl.renderOrder = -2; G.add(fg);
    G.position.y = 0; api.root.add(G); (api.norefl = api.norefl || []).push(G); cx = { pl: ph && rows.length < 3, w: wmax, d0: d0, d1: y, y: Y, C: C, S: S, ph: ph }; t0 = performance.now(); frame(true);
  }
  function floorTex() { if (FL) return FL; var c = document.createElement('canvas'); c.width = c.height = 256; var x = c.getContext('2d'), g = x.createRadialGradient(128, 128, 20, 128, 128, 128); g.addColorStop(0, 'rgba(52,72,88,.55)'); g.addColorStop(.6, 'rgba(34,48,60,.30)'); g.addColorStop(1, 'rgba(20,28,36,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 256); return (FL = new T.CanvasTexture(c)); }
  function dist(w) { var c = api.cam; return w / 2 / (Math.tan(c.fov * PI / 360) * Math.max(.42, stg.clientWidth / stg.clientHeight)); }
  /* камера: берём самый крупный план, при котором всё влезает между боками и нижними кнопками */
  var TC = null, q1 = null;
  function shot(k, D, el, tx) { var W1 = stg.clientWidth, H1 = stg.clientHeight, vw = api.vb; TC.fov = api.cam.fov; TC.aspect = W1 / H1; TC.near = .1; TC.far = 900; TC.setViewOffset(W1, H1, -vw.x * W1, -vw.y * H1, W1, H1); q1.copy(cx.C).multiplyScalar(k).addScaledVector(cx.S, tx || 0); q1.y = cx.y + .5; TC.position.copy(cx.C).multiplyScalar(Math.cos(el) * D).add(q1); TC.position.y += Math.sin(el) * D; TC.lookAt(q1); TC.updateProjectionMatrix(); TC.updateMatrixWorld(true); }
  function lims() { var W1 = stg.clientWidth, H1 = stg.clientHeight, a = 1e9, b = -1e9, d = -1e9, u = 1e9; IT.forEach(function (q) { [[-q.q.L / 2, 0], [q.q.L / 2, 0], [0, 1]].forEach(function (z) { v.set(z[0], z[1] ? -.04 : q.y, z[1] ? .34 + q.q.D * .5 : 0).applyMatrix4(q.g.matrix).project(TC); var x = (v.x * .5 + .5) * W1, y = (-v.y * .5 + .5) * H1; if (z[1]) { d = Math.max(d, y + 26); a = Math.min(a, x - 55); b = Math.max(b, x + 55); } else { a = Math.min(a, x); b = Math.max(b, x); u = Math.min(u, y); } }); }); if (HD.length) HD.forEach(function (h) { v.copy(h.P).project(TC); a = Math.min(a, (v.x * .5 + .5) * W1 - h.e.offsetWidth - 14); }); if (!cx.ph || cx.pl) (api.geo.hp || []).forEach(function (q) { v.copy(q).project(TC); u = Math.min(u, (-v.y * .5 + .5) * H1); }); return [a, b, d, u]; }
  function home(now) {
    if (!on || !G || !IT.length) return; TC = TC || new T.PerspectiveCamera(); q1 = q1 || new T.Vector3(); sel = null; mark(); alone(); IT.forEach(function (q) { q.g.updateMatrix(); });
    var st = api.st, H1 = stg.clientHeight, W1 = stg.clientWidth, tx = 0, yb = H1 - (cx.ph ? 18 : 158), el = cx.ph ? .60 : .47, D, k = 0, n, m, L, lo, hi, pd = cx.ph ? 8 : 34; for (D = 9; D < 140; D *= 1.045) { lo = cx.d0 - 14; hi = cx.d1 + 14; for (n = 0; n < 14; n++) { k = (lo + hi) / 2; shot(k, D, el, tx); L = lims(); if (L[2] > yb) lo = k; else hi = k; } for (m = 0; m < 3; m++) { tx += ((L[0] + L[1]) / 2 - W1 / 2) / W1 * 2 * D * Math.tan(TC.fov * PI / 360) * W1 / H1; shot(k, D, el, tx); L = lims(); } if (L[0] >= pd && L[1] <= W1 - pd && L[3] > (cx.ph ? cx.pl ? 6 : H1 * .10 : 22)) break; }
    q1.copy(cx.C).multiplyScalar(k).addScaledVector(cx.S, tx); st.tx = q1.x; st.ty = cx.y + .5; st.tz = q1.z; st.td = D / api.base; api.view(AZ, el); if (now) { st.az = AZ; }
  }
  function choose(it) {
    if (!it) { home(); return; } sel = it; mark(); alone(); var st = api.st, wide = R.clientWidth >= 720, D = Math.max(dist(it.q.L * (wide ? 1.95 : 1.25)), it.q.L * .9), P = it.g.position; st.tx = P.x; st.ty = P.y + it.y * (wide ? .72 : .7); st.tz = P.z; st.td = D / api.base; api.view(AZ - .06, .22); fine(it);
    var a = it.a, F = AFOF(a), g = AGOF(a.k), z = X.lesson(a, it.i, p, it.w.q);
    o.paper({ n: K.nb(a.n), t: '<p class="vyk">' + g[2].replace(/ы$/, 'ы') + (F && F[2] ? ', ' + F[2] : '') + '</p><p>' + (F ? F[4] : g[4]) + '</p><dl class="kv">' + [['Возьмёт', it.w.q + ' шт'], ['Весит', K.nf(a.m, 0) + ' кг'], ['Взрывчатка', a.e ? K.nf(a.e, 1) + ' кг' : ''], ['Как бьёт', K.short(a)]].filter(function (q) { return q[1]; }).map(function (q) { return '<dt>' + q[0] + '</dt><dd>' + q[1] + '</dd>'; }).join('') + '</dl>', more: '<a class="btn a sml" href="' + z.h + '" data-try>' + (z.on ? 'Пример на ' + esc(z.on) : 'Попробовать') + '</a><button type="button" class="btn sml" data-in>Что внутри</button>' + (o.hang ? '<button type="button" class="btn o sml" data-hang>Повесить</button>' : '') });
    var pr = X.$('.prt', R); if (!pr) return; pr.classList.add('vyp'); X.$('.x', pr).onclick = function () { o.paper(null); api.shift(0, 0); home(); }; X.$('[data-in]', pr).onclick = function () { X.look3(it.i, { p: p, q: it.w.q, hang: o.hang ? function () { o.hang(it.i); } : null }); }; var h = X.$('[data-hang]', pr); if (h) h.onclick = function () { o.hang(it.i); };
  }
  /* выбрали одно: соседей убираем, чтобы ничего не лезло в кадр */
  function alone() { if (!G) return; IT.forEach(function (q) { q.g.visible = !sel || q === sel; }); CR.visible = !sel; clearTimeout(tS); if (sel) tS = setTimeout(function () { if (sel && api.mesh) { api.mesh.visible = false; api.redraw(); } }, 420); else if (api.mesh) api.mesh.visible = !cx.ph || cx.pl; api.solo = !!sel || cx.ph && !cx.pl; C2.forEach(function (m, n) { m.visible = !!sel; if (sel) { m.position.set(sel.g.userData.st[n], 0, 0).applyEuler(sel.g.rotation).add(sel.g.position); } }); api.redraw(); }
  /* подлетели: раскраска в полную чёткость */
  function fine(it) { if (it.q.fine || !it.q.tx) return; it.q.fine = 1; setTimeout(function () { if (!on) return; var s = ORD.make(it.a, { thumb: true, fine: true })(V3D.unif(1)), t = null; s.skin.traverse(function (m) { if (m.material && m.material.map) t = m.material.map; if (m.geometry) m.geometry.dispose(); }); if (t) it.q.g.traverse(function (m) { if (m.material && m.material.map) { m.material.map.dispose(); m.material.map = t; m.material.needsUpdate = true; } }); api.redraw(); }, 420); }
  function hot(it) { if (hov === it) return; hov = it; mark(); }
  function mark() { IT.forEach(function (q) { q.tg.classList.toggle('on', q === hov || q === sel); q.tg.classList.toggle('dim', !!sel && q !== sel); }); stg.style.cursor = hov ? 'pointer' : ''; }
  var RC = null;
  function hit(x, y) { if (!G) return null; var c = api.cam, r = stg.getBoundingClientRect(); RC = RC || new T.Raycaster(); RC.setFromCamera(new T.Vector2((x - r.left) / r.width * 2 - 1, 1 - (y - r.top) / r.height * 2), c); var H = RC.intersectObjects(IT.map(function (q) { return q.hb; }), false); return H.length ? H[0].object.userData.it : null; }
  function mv(e) { if (e.pointerType === 'mouse' && !e.buttons) hot(hit(e.clientX, e.clientY)); }
  /* каждый кадр: появление и подписи под изделиями */
  function frame(once) {
    if (!on || !G) return; if (once !== true) raf = requestAnimationFrame(frame); var t = performance.now() - t0, mvg = false, W1 = stg.clientWidth, H1 = stg.clientHeight, cam = api.cam;
    IT.forEach(function (q) { var k = Math.max(0, Math.min(1, (t - q.n * 34) / 520)); k = 1 - Math.pow(1 - k, 3); if (q.k !== k) { q.k = k; q.m.position.y = q.y + (1 - k) * .55; q.m.visible = k > .02; mvg = true; } }); if (mvg) api.redraw();
    api.root.updateMatrixWorld(true);
    IT.forEach(function (q) { v.set(0, -.04, .34 + q.q.D * .5).applyMatrix4(q.g.matrixWorld).project(cam); var x = (v.x * .5 + .5) * W1, y = (-v.y * .5 + .5) * H1, off = v.z > 1 || x < -40 || x > W1 + 40 || y < 0 || y > H1; q.px = x; q.py = y; if (q.off !== off) { q.off = off; q.tg.style.visibility = off ? 'hidden' : ''; } if (!off) q.tg.style.transform = 'translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px) translateX(-50%)'; q.tg.style.setProperty('--o', q.k); });
    HD.forEach(function (h) { v.copy(h.P).applyMatrix4(api.root.matrixWorld).project(cam); h.e.style.transform = 'translate(' + ((v.x * .5 + .5) * W1).toFixed(1) + 'px,' + ((-v.y * .5 + .5) * H1).toFixed(1) + 'px) translate(-100%,-50%)'; h.e.style.opacity = sel ? 0 : Math.min(1, t / 700); });
  }
  function draw() { chips.innerHTML = (many ? [[null, 'Главное'], ['all', 'Всё ' + W.length]] : [[null, 'Всё']]).concat(have.length > 1 ? have.map(function (g) { return [g[0], g[1]]; }) : []).map(function (g) { return '<button type="button" data-g="' + (g[0] || '') + '" aria-pressed="' + ((g[0] || null) === grp) + '">' + g[1] + '</button>'; }).join(''); }
  chips.onclick = function (e) { var b = e.target.closest('button'); if (!b) return; grp = b.dataset.g || null; draw(); o.paper(null); api.shift(0, 0); build(); home(); };
  return {
    n: W.length,
    on: function () { if (on) return; on = true; api.flat = 1; stg.appendChild(tags); R.appendChild(chips); if (R.clientWidth < 720 && have.length > 1 && !grp) grp = (have.filter(function (g) { return g[2].length > 1; })[0] || have[0])[0]; draw(); api.hm = function () { if (sel) choose(sel); else home(); }; api.deaf = function (x, y) { var r = stg.getBoundingClientRect(); choose(hit(x + r.left, y + r.top)); if (!sel) o.paper(null), api.shift(0, 0); }; stg.addEventListener('pointermove', mv); X.three().then(function () { if (!on) return; build(); home(); frame(); }); },
    off: function () { if (!on) return; on = false; clearTimeout(tS); if (api.mesh) api.mesh.visible = true; api.flat = api.solo = 0; cancelAnimationFrame(raf); clear(); tags.remove(); chips.remove(); api.hm = api.deaf = null; stg.style.cursor = ''; stg.removeEventListener('pointermove', mv); o.paper(null); api.shift(0, 0); if (api.home) api.home(); if (api.st) { api.view(.62, .2); } },
    pick: function (i) { var q = IT.filter(function (z) { return z.i === i; })[0]; choose(q); }, items: function () { return IT; }
  };
};
})();
