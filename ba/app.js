(function(){
'use strict';
var B = window.BA, U = B.units, BYID = {};
U.forEach(function(u){ BYID[u.id] = u; });
var KIND = {i:'Пехота', v:'Техника', a:'Арта'};
var $ = function(s, r){ return (r||document).querySelector(s); };
var app = $('#app');

/* ---------- утилиты ---------- */
function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
function md(s){
  s = esc(s);
  s = s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
  s = s.replace(/(^|[\s(«])_(.+?)_(?=$|[\s.,:;)»])/g, '$1<i>$2</i>');
  return s;
}
function fmt(n){ if(n==null) return '—'; return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u2009'); }
function plural(n, a, b, c){ n = Math.abs(n)%100; var d = n%10; if(n>10&&n<20) return c; if(d===1) return a; if(d>=2&&d<=4) return b; return c; }
function store(k, v){ try{ if(v===undefined){ return JSON.parse(localStorage.getItem('ba_'+k)); } localStorage.setItem('ba_'+k, JSON.stringify(v)); }catch(e){ return null; } }
function toast(t){ var d = document.createElement('div'); d.className = 'toast'; d.textContent = t; document.body.appendChild(d); setTimeout(function(){ d.remove(); }, 2600); }
function copy(t){
  if(navigator.clipboard && navigator.clipboard.writeText){ navigator.clipboard.writeText(t).then(function(){ toast('Ссылка скопирована — кидай куда надо'); }, function(){ prompt('Скопируй ссылку:', t); }); }
  else prompt('Скопируй ссылку:', t);
}
function vcls(v){
  v = v||'';
  if(v.indexOf('Имба')===0) return 'imba';
  if(v.indexOf('Выгод')===0) return 'vyg';
  if(v.indexOf('Норма')===0) return 'norm';
  if(v.indexOf('Дороговат')===0) return 'dor';
  if(v.indexOf('Переплат')===0) return 'pere';
  if(v.indexOf('Сломан')===0) return 'slom';
  if(v.indexOf('Дорог')===0) return 'zar';
  return 'nc';
}
var VORD = {imba:0, vyg:1, slom:2, zar:3, norm:4, nc:5, dor:6, pere:7};
function vpill(v){ return '<span class="vd '+vcls(v)+'">'+esc((v||'').split(' (')[0])+'</span>'; }
function mainc(u){ for(var i=0;i<u.comps.length;i++) if(u.comps[i].main) return i; return 0; }
function price(u, c){
  if(c.now!=null) return c.now;
  var vs = c.vars||[], i;
  for(i=0;i<vs.length;i++) if(vs[i].n===c.cn) return vs[i].p;
  for(i=0;i<vs.length;i++) if(vs[i].on) return vs[i].p;
  return null;
}
function sideCls(s){ return s==='РФ' ? 'ru' : 'us'; }
function sec(c, k){ for(var i=0;i<c.secs.length;i++) if(c.secs[i].k.indexOf(k)===0) return c.secs[i]; return null; }
function isNum(s){ s = String(s).replace(/\*\*/g, '').trim(); return /^[<>~≈×]?\s?[−\-+]?\d[\d\s\u2009,.]*\s?(%|с|м|мин|км\/ч|очков)?$/.test(s) || /^\d+ → \d+$/.test(s) || s==='—'; }

/* ---------- шапка ---------- */
function setTab(t){
  document.querySelectorAll('.tabs a').forEach(function(a){ a.classList.toggle('on', a.dataset.t===t); });
}

/* ---------- рендер блоков ---------- */
function renderTable(t, opt){
  opt = opt||{};
  var h = '<div class="tw"><table><thead><tr>';
  t.head.forEach(function(x, i){ h += '<th'+(i&&isNum(t.rows[0]&&t.rows[0][i]||'')?' class="n"':'')+'>'+md(x)+'</th>'; });
  h += '</tr></thead><tbody>';
  t.rows.forEach(function(r){
    var link = r.length > t.head.length ? r[t.head.length] : null;
    var me = /← этот юнит/.test(r[0]) || (opt.me && opt.me(r));
    h += '<tr'+(me?' class="me"':'')+'>';
    for(var i=0;i<t.head.length;i++){
      var x = r[i]==null?'':r[i];
      if(i===0 && link) x = '<a href="#'+link+'">'+esc(x)+'</a>';
      else x = md(x);
      h += '<td'+(i&&isNum(r[i]||'')?' class="n"':'')+'>'+x+'</td>';
    }
    h += '</tr>';
  });
  return h + '</tbody></table></div>';
}
function noteText(x){
  var m = /^Пояснение (П\d)/.exec(x);
  if(m && B.notes[m[1]]) return B.notes[m[1]];
  return x;
}
function blocks(bs, skipNotes){
  var h = '';
  (bs||[]).forEach(function(b){
    if(b.t==='p') h += '<p>'+md(b.x)+'</p>';
    else if(b.t==='li') h += '<ul>'+b.items.map(function(x){ return '<li>'+md(x)+'</li>'; }).join('')+'</ul>';
    else if(b.t==='ol') h += '<ol>'+b.items.map(function(x){ return '<li>'+md(x)+'</li>'; }).join('')+'</ol>';
    else if(b.t==='table') h += renderTable(b);
    else if(b.t==='note'){ if(!skipNotes) h += '<div class="note">'+md(noteText(b.x))+'</div>'; }
    else if(b.t==='h') h += '<h4 style="margin:12px 0 4px">'+md(b.x)+'</h4>';
  });
  return h;
}
function panel(title, sub, body, extra){
  return '<section class="panel"'+(extra||'')+'><div class="ph"><h3>'+title+'</h3>'+(sub?'<span class="mut">'+sub+'</span>':'')+'</div>'+body+'</section>';
}
function fold(title, sub, body, open){
  return '<section class="panel"><details'+(open?' open':'')+'><summary><h3 style="font-size:18px">'+title+'</h3>'+(sub?'<span class="mut sm" style="font-weight:400">'+sub+'</span>':'')+'</summary><div style="padding-top:6px">'+body+'</div></details></section>';
}

/* ---------- оценки ---------- */
var RCOL = ['', 'var(--r1)', 'var(--r2)', 'var(--r3)', 'var(--r4)', 'var(--r5)'];
var RW = ['', 'плохо', 'слабо', 'средне', 'хорошо', 'отлично'];
function rates(c){
  return '<div class="rates">'+(c.rate||[]).map(function(r){
    var bar = '';
    for(var i=1;i<=5;i++) bar += '<i'+(r.s&&i<=r.s?' class="f" style="background:'+RCOL[r.s]+'"':'')+'></i>';
    var tag = r.role==='off' ? '<span class="tag">не его работа</span>' : (r.old!=null ? '<span class="tag new">было '+r.old+' из 5</span>' : '') + (r.tg ? '<span class="tag db">'+esc(r.tg)+'</span>' : '');
    return '<div class="rt'+(r.role==='off'?' off':'')+'"><span class="l">'+esc(r.l)+tag+'</span><span class="bar">'+(r.s?bar:'')+'</span>'+
      '<span class="w">'+(r.s?'<b>'+RW[r.s]+'</b> — ':'')+md(r.x)+'</span></div>';
  }).join('')+'</div>';
}

/* ---------- кого бьёт ---------- */
function kogo(s){
  var cls = {'Бьёт':'w', 'Наравне':'d', 'Проигрывает':'l'};
  var h = '<div class="kb">';
  (s.g||[]).forEach(function(g){
    if(!g.l){ h += '<p>'+md(g.x)+'</p>'; return; }
    h += '<div class="g '+(cls[g.l]||'')+'"><b>'+esc(g.l)+'</b><div class="chips">'+g.c.map(function(ch){
      if(ch[1]==null) return '<span class="mut">'+esc(ch[0])+'</span>';
      var inner = esc(ch[0])+' <i>'+ch[1]+'</i>';
      return ch[2] ? '<a class="chip" href="#'+ch[2]+'">'+inner+'</a>' : '<span class="chip">'+inner+'</span>';
    }).join('')+'</div></div>';
  });
  return h + '</div>';
}

/* ---------- против техники ---------- */
function pctColor(p){ return p>=70?'var(--r5)':p>=40?'var(--r4)':p>=20?'var(--r3)':p>=8?'var(--r2)':'var(--mut)'; }
function vsVeh(s){
  var t = s.b.filter(function(b){ return b.t==='table'; })[0];
  var tbl = '';
  if(t){
    tbl = '<div class="tw"><table><thead><tr>'+t.head.map(function(x, i){ return '<th'+(i?' class="n"':'')+'>'+md(x)+'</th>'; }).join('')+'</tr></thead><tbody>';
    t.rows.forEach(function(r){
      if(!r[1] && !r[2]){ tbl += '<tr><td colspan="3" style="padding-top:12px">'+md(r[0])+'</td></tr>'; return; }
      tbl += '<tr><td>'+md(r[0])+'</td>'+[r[1], r[2]].map(function(x){ var p = parseFloat(x); return '<td class="n" style="color:'+pctColor(p)+';font-weight:700">'+esc(x)+'</td>'; }).join('')+'</tr>';
    });
    tbl += '</tbody></table></div>';
  }
  var nt = s.b.filter(function(b){ return b.t==='note'; }).map(function(b){ return '<div class="note">'+md(noteText(b.x))+'</div>'; }).join('');
  if(s.nothing){
    return '<p><b>'+esc(s.nothing)+'</b></p><details><summary class="sm mut">Цифры, как были в расчёте</summary>'+tbl+nt+'</details>';
  }
  return (s.weak?'<p class="explain">'+esc(s.weak)+'</p>':'')+tbl+nt;
}

/* ---------- цена из частей ---------- */
function parts(s, c, u){
  var P = s.parts||[]; if(!P.length) return blocks(s.b);
  var tot = P.filter(function(p){ return p[0]==='Расчёт'; })[0];
  var items = P.filter(function(p){ return p[0]!=='Расчёт'; });
  var mx = Math.max.apply(null, items.map(function(p){ return Math.abs(p[1]); }).concat([1]));
  var mn = Math.min.apply(null, items.map(function(p){ return p[1]; }).concat([0]));
  var zero = mn<0 ? (-mn/(mx-mn))*100 : 0, scale = 100/(mx-mn||1);
  var h = '<div class="parts">';
  items.forEach(function(p){
    var w = Math.abs(p[1])*scale, left = p[1]<0 ? zero - w : zero;
    h += '<div class="pt"><span>'+esc(p[0])+'</span><span class="tr">'+(mn<0?'<span class="z" style="left:'+zero+'%"></span>':'')+'<i class="'+(p[1]<0?'m':'p')+'" style="left:'+left+'%;width:'+Math.max(w, .8)+'%"></i></span><span class="v"'+(p[1]<0?' style="color:var(--r1)"':'')+'>'+(p[1]>0?'+':'')+String(p[1]).replace('.', ',').replace('-', '−')+'</span></div>';
  });
  if(tot) h += '<div class="pt tot"><span>Итого по расчёту</span><span></span><span class="v">'+tot[1]+'</span></div>';
  h += '</div>';
  var now = price(u, c);
  if(tot && now!=null){
    h += '<p class="explain">Сейчас стоит '+now+'. '+(c.need!=null && c.need!==now
      ? 'По расчёту тянет на '+tot[1]+', поэтому «Надо» '+c.need+': за раз двигаю цену не больше чем на 40% и на 80% от разницы, с округлением до 5.'
      : 'По расчёту '+tot[1]+' — разница в пределах допуска, цену не трогать.')+'</p>';
  }
  h += '<p class="explain"><span style="color:var(--acc2)">Оранжевое</span> добавляет к цене, <span style="color:var(--r1)">красное</span> снимает.</p>';
  return h;
}

/* ---------- бои по дистанциям ---------- */
function dist(s){
  var D = (s.dist||[]);
  if(!D.length) return blocks(s.b);
  var h = '<div class="dist"><div class="half" style="bottom:calc(50% + 10px)"></div>';
  D.forEach(function(d){
    var v = d[1];
    h += '<div class="c">'+(v==null?'<b class="mut">—</b>':'<b>'+v+'%</b><i style="height:calc('+v+'% * .82);background:'+(v>=60?'var(--r5)':v>=45?'var(--r3)':'var(--r1)')+'"></i>')+'<span>'+esc(d[0])+'</span></div>';
  });
  h += '</div><div class="note">Пунктир — половина боёв. Прочерк — на эту дистанцию не достаёт. '+esc(B.notes['П4']||'')+'</div>';
  return h;
}

/* ---------- характеристики ---------- */
function statTiles(x){
  return '<div class="st">'+x.split(' · ').map(function(p){
    var m = /^(\S+)\s+(.*)$/.exec(p.trim());
    return m ? '<div><b>'+esc(m[1])+'</b><span>'+esc(m[2])+'</span></div>' : '<div><b>'+esc(p)+'</b></div>';
  }).join('')+'</div>';
}
function allNums(s){
  var h = '';
  s.b.forEach(function(b){
    if(b.t==='p' && /( · .*){3,}/.test(b.x) && !/\.\s/.test(b.x)) h += statTiles(b.x);
    else h += blocks([b]);
  });
  return h;
}

/* ---------- арта: группа ---------- */
function artGroup(u, c, s){
  var gname = s.k.replace(/^Вся группа:\s*/, '');
  var t = B.artGroups[gname];
  if(!t) return blocks(s.b);
  var own = null;
  t.rows.forEach(function(r){ if(c.cn && r[0]===u.name+' · '+c.cn) own = r[0]; });
  if(!own) t.rows.forEach(function(r){ if(r[0]===u.name || r[0].indexOf(u.name+' · ')===0) own = own||r[0]; });
  var html = renderTable(t, {me:function(r){ return r[0]===own; }});
  var note = own && own!==u.name+' · '+c.cn && c.cn ? ' В таблице у этой машины своя основная комплектация: «'+esc(own)+'».' : '';
  return '<p class="explain">Строка этого юнита подсвечена.'+note+' Цена зарядки — в снабжении: 1000 снабжения = 10 очков.</p>'+html;
}

/* ---------- карточка ---------- */
var ORD = {
  i: ['Оценка', 'Кого бьёт', 'Если приехала', 'Из чего сложилась', 'Вооружение', 'Бои за те же очки', 'Доступность', 'С кем сравнивал'],
  v: ['Оценка', 'Кого бьёт', 'Как посчитана', 'Вооружение', 'За сколько', 'Сколько держит', 'Доступность', 'Грейды', 'С кем сравнивал'],
  a: ['Оценка', 'Что сносит', 'Боекомплект', 'Снаряды по базе', 'Вся группа']
};
var TITLE = {
  'Оценка':'Главное', 'Если приехала техника':'Против техники', 'Из чего сложилась цена':'Почему такая цена',
  'Бои за те же очки':'Бои с пехотой за те же очки', 'Все цифры':'Все цифры и заметки', 'Как посчитана цена':'Почему такая цена'
};
var SUB = {
  'Оценка':'сила сама по себе, один на один — без учёта цены',
  'Кого бьёт':'если врага выставить на те же очки',
  'Если приехала техника':'шанс подбить машину раньше, чем она убьёт отряд',
  'Из чего сложилась цена':'из каких частей сложилась расчётная цена',
  'Бои за те же очки':'сколько боёв выигрывает, если врага выставить на те же очки',
  'С кем сравнивал':'нажми на название — откроется его карточка',
  'Снаряды по базе':'все снаряды машины из базы мода',
  'Сколько держит':'танк и ПТУР — из старого расчёта, стрелковка — по базе мода, бои — новый расчёт',
  'Как посчитана цена':'новый расчёт: бои → цена класса → глаза, скорость, дым, места'
};
function secTitle(k){ for(var p in TITLE) if(k.indexOf(p)===0) return TITLE[p]; return k; }
function secSub(k){ for(var p in SUB) if(k.indexOf(p)===0) return SUB[p]; return ''; }

function hasSec(c, p){ return (c.secs||[]).some(function(s){ return s.k.indexOf(p)===0; }); }
function verdictLine(u, c){
  var now = price(u, c), v = vcls(c.verdict);
  if(u.k==='a'){
    var bits = [];
    if(v==='slom') bits.push('Полный боекомплект стоит дороже, чем продать пустую машину и взять новую.');
    else if(v==='zar') bits.push('Снаряды стоят больше, чем дают: зарядку стоит удешевить.');
    else if(v==='norm') bits.push('Зарядка стоит своих денег.');
    if(c.need!=null && c.bk!=null) bits.push('Зарядка сейчас '+fmt(c.bk)+' снабжения, по расчёту надо '+fmt(c.need)+'.');
    return bits.join(' ');
  }
  if(v==='nc') return 'Этот вариант не считал: '+esc(c.vwhy||'расчёта нет')+'.';
  if(u.k==='v' && hasSec(c, 'Как посчитана')){
    if(c.need!=null && now!=null && c.need!==now)
      return (c.need>now ? 'Дешевле похожих машин своего класса. По новому расчёту цену надо поднять: ' : 'Дороже похожих машин своего класса. По новому расчёту цену надо опустить: ')+now+' → '+c.need+'. Почему — в разделе «Почему такая цена».';
    return 'Цена как у похожих машин своего класса, менять не надо.';
  }
  if(c.need!=null && now!=null && c.need!==now){
    return (c.need>now ? 'Сильнее своей цены. По расчёту цену надо поднять: ' : 'Слабее своей цены. По расчёту цену надо опустить: ')+now+' → '+c.need+'.';
  }
  return 'Цена честная, менять не надо.';
}

function card(u, ci){
  var c = u.comps[ci], now = price(u, c), sc = sideCls(u.side);
  var h = '<article class="cd">';
  h += '<div class="cd-top"><span class="side '+sc+'">'+esc(u.side)+'</span><span>'+esc(KIND[u.k])+' · '+esc(u.cat)+'</span>'+
       (u.cat!==u.g?'<span title="Цены считались в старой группе">(раньше: '+esc(u.g)+')</span>':'')+
       (c.deck?'<span>в колоде '+c.deck+'</span>':'')+(c.transport?'<span>транспорт</span>':'')+
       '<span style="margin-left:auto"><button class="btn sm" data-share>🔗 Ссылка на юнит</button></span></div>';
  h += '<h2>'+esc(u.name)+'</h2>';
  var vs = c.vars||[];
  if(vs.length>1){
    h += '<div class="vars">'+vs.map(function(v){
      var on = u.k==='i' ? v.id===u.id : v.ci===ci;
      var href = u.k==='i' ? (v.id?'#'+v.id:null) : (v.ci!=null?'#'+u.id+(v.ci!==mainc(u)?'~'+v.ci:''):null);
      var inner = esc(v.n)+' <b>'+v.p+'</b>';
      return href ? '<a class="'+(on?'on':'')+'" href="'+href+'">'+inner+'</a>' : '<span class="'+(on?'on':'')+'">'+inner+'</span>';
    }).join('')+'</div>';
  }
  // плитки
  if(u.k==='a'){
    h += '<div class="kpi"><div class="kp"><span>Машина</span><b>'+(now!=null?now:'—')+'</b><em>очков</em></div>'+
      '<div class="kp'+(c.need!=null?' chg':'')+'"><span>Зарядка'+(c.need!=null?' → надо':'')+'</span><b>'+fmt(c.bk)+(c.need!=null?' → '+fmt(c.need):'')+'</b><em>снабжения за полный БК</em></div>'+
      '<div class="kp"><span>Вердикт</span>'+vpill(c.verdict)+(c.vwhy?'<em>'+esc(c.vwhy)+'</em>':'')+'</div></div>';
  } else {
    var chg = c.need!=null && c.need!==now;
    h += '<div class="kpi"><div class="kp"><span>Сейчас</span><b>'+(now!=null?now:'—')+'</b><em>очков в моде</em></div>'+
      (vcls(c.verdict)==='nc' ? '<div class="kp"><span>Надо</span><b>—</b><em>не считал</em></div>' :
      '<div class="kp'+(chg?' chg':'')+'"><span>Надо</span><b>'+(c.need!=null?c.need:now)+'</b><em>'+(chg?'по расчёту':'не менять')+'</em></div>')+
      '<div class="kp"><span>Вердикт</span>'+vpill(c.verdict)+(c.vwhy?'<em>'+esc(c.vwhy)+'</em>':'')+'</div></div>';
  }
  h += '<p class="sum">'+(c.sum||[]).map(md).join(' ')+'</p>';
  h += '<p class="explain">'+verdictLine(u, c)+'</p>';
  if((c.bd||[]).length) h += '<div class="bds">'+c.bd.map(function(b){ return '<div class="bd '+b.t+'"><b>'+esc(b.x)+'</b><span>'+esc(b.d)+'</span></div>'; }).join('')+'</div>';
  h += '</article>';

  // секции по порядку
  var order = ORD[u.k], used = {}, list = [];
  order.forEach(function(p){ c.secs.forEach(function(s, i){ if(!used[i] && s.k.indexOf(p)===0){ used[i] = 1; list.push(s); } }); });
  c.secs.forEach(function(s, i){ if(!used[i] && s.k.indexOf('Все цифры')!==0){ used[i] = 1; list.push(s); } });
  c.secs.forEach(function(s, i){ if(!used[i]){ used[i] = 1; list.push(s); } });

  list.forEach(function(s){
    var k = s.k, body, t = secTitle(k), sub = secSub(k);
    if(s.inh) sub = (sub?sub+' · ':'')+'как в основной комплектации';
    if(k==='Оценка') body = rates(c);
    else if(k.indexOf('Кого бьёт')===0) body = kogo(s)+s.b.filter(function(b){ return b.t==='note'; }).map(function(b){ return '<div class="note">'+md(noteText(b.x))+'</div>'; }).join('');
    else if(k.indexOf('Если приехала')===0) body = vsVeh(s);
    else if(k.indexOf('Из чего сложилась')===0) body = parts(s, c, u);
    else if(k.indexOf('Бои за те же очки')===0) body = dist(s);
    else if(k.indexOf('Вся группа')===0) body = artGroup(u, c, s);
    else if(k.indexOf('Что сносит')===0) body = allNums(s)+(c.art2?'<div class="bd" style="margin-top:8px"><b>Посчитан не весь боекомплект</b><span>'+esc(c.art2)+'</span></div>':'');
    else if(k.indexOf('Все цифры')===0){ h += fold(t, 'рекомендация, характеристики, заметки', allNums(s)); return; }
    else body = blocks(s.b);
    h += panel(t, sub, body);
  });
  if((u.fix||[]).length){
    h += fold('Что поправил по отзыву', u.fix.length+' '+plural(u.fix.length, 'правка', 'правки', 'правок'),
      '<div class="fx">'+u.fix.map(function(f){ return '<div><b>'+esc(f[0])+'</b><span>'+md(f[1])+'</span></div>'; }).join('')+'</div>'+
      '<p class="note">Правки «База мода» сделаны по базе мода (UserData\\MLDatabaseMod\\actual). Остальное — тексты, подписи и то, что парсер собрал неправильно; цифры там из старого расчёта.</p>');
  }
  return h;
}

/* ---------- юниты: список ---------- */
var F = store('f') || {kind:'', side:'', cat:'', v:'', sort:'v', q:''};
function rowsFor(){
  var q = (F.q||'').toLowerCase().trim();
  var L = U.filter(function(u){
    if(F.kind && u.k!==F.kind) return false;
    if(F.side && u.side!==F.side) return false;
    if(F.cat && u.cat!==F.cat) return false;
    var c = u.comps[mainc(u)];
    if(F.v && vcls(c.verdict)!==F.v) return false;
    if(q){
      var hay = (u.name+' '+u.id+' '+u.cat+' '+u.comps.map(function(c){ return c.cn; }).join(' ')).toLowerCase();
      if(hay.indexOf(q)<0) return false;
    }
    return true;
  });
  var key = {
    v: function(u){ var c = u.comps[mainc(u)]; return [VORD[vcls(c.verdict)], -diff(u, c), u.name]; },
    w: function(u){ var c = u.comps[mainc(u)]; return [-VORD[vcls(c.verdict)], diff(u, c), u.name]; },
    n: function(u){ return [u.name.toLowerCase()]; },
    p: function(u){ var c = u.comps[mainc(u)]; return [price(u, c)||0, u.name]; }
  }[F.sort||'v'];
  L.sort(function(a, b){ var x = key(a), y = key(b); for(var i=0;i<x.length;i++){ if(x[i]<y[i]) return -1; if(x[i]>y[i]) return 1; } return 0; });
  return L;
}
function diff(u, c){ var now = price(u, c); if(u.k==='a') return c.need!=null&&c.bk ? (c.bk-c.need)/c.bk : 0; return c.need!=null&&now ? (c.need-now)/now : 0; }
function urow(u, sel){
  var c = u.comps[mainc(u)], now = price(u, c);
  var pr = u.k==='a' ? (now+' <s>· БК '+fmt(c.bk)+'</s>') : (c.need!=null&&c.need!==now ? '<s>'+now+' →</s> '+c.need : now);
  return '<a class="row '+sideCls(u.side)+(sel?' sel':'')+'" href="#'+u.id+'" data-id="'+u.id+'"><span class="nm">'+esc(u.name)+
    '<span class="sub">'+esc(u.cat)+(u.comps.length>1?' · '+u.comps.length+' '+plural(u.comps.length, 'вариант', 'варианта', 'вариантов'):'')+'</span></span>'+
    '<span style="text-align:right"><span class="pr">'+pr+'</span><br>'+vpill(c.verdict)+'</span></a>';
}
function catsFor(kind){
  var s = {}; U.forEach(function(u){ if(!kind || u.k===kind) s[u.cat] = (s[u.cat]||0)+1; });
  return Object.keys(s).sort();
}
function unitsPage(id, ci){
  setTab('units');
  var u = id && BYID[id];
  var h = '<div class="uw'+(u?' card-open':'')+'"><aside class="ul">';
  h += '<div class="fl"><input type="search" id="q" placeholder="Поиск: имя, id, комплектация" value="'+esc(F.q)+'" aria-label="Поиск">';
  h += '<div class="seg" id="fk">'+[['', 'Все'], ['i', 'Пехота'], ['v', 'Техника'], ['a', 'Арта']].map(function(x){ return '<button data-v="'+x[0]+'" class="'+(F.kind===x[0]?'on':'')+'">'+x[1]+'</button>'; }).join('')+'</div>';
  h += '<div class="seg" id="fs">'+[['', 'Обе стороны'], ['РФ', 'РФ'], ['США', 'США']].map(function(x){ return '<button data-v="'+x[0]+'" class="'+(F.side===x[0]?'on':'')+'">'+x[1]+'</button>'; }).join('')+'</div>';
  h += '<div class="two"><select id="fc" aria-label="Тип"><option value="">Все типы</option>'+catsFor(F.kind).map(function(c){ return '<option'+(F.cat===c?' selected':'')+'>'+esc(c)+'</option>'; }).join('')+'</select>';
  h += '<select id="fv" aria-label="Вердикт"><option value="">Все вердикты</option>'+[['imba', 'Имба'], ['vyg', 'Выгодный'], ['norm', 'Норма'], ['dor', 'Дороговат'], ['pere', 'Переплата'], ['slom', 'Сломано'], ['zar', 'Дорогая зарядка'], ['nc', 'Не считал']].map(function(x){ return '<option value="'+x[0]+'"'+(F.v===x[0]?' selected':'')+'>'+x[1]+'</option>'; }).join('')+'</select></div>';
  h += '<select id="fo" aria-label="Порядок">'+[['v', 'Сначала перебафанные'], ['w', 'Сначала переплата'], ['p', 'По цене'], ['n', 'По имени']].map(function(x){ return '<option value="'+x[0]+'"'+(F.sort===x[0]?' selected':'')+'>'+x[1]+'</option>'; }).join('')+'</select></div>';
  h += '<div class="ucnt" id="cnt"></div><div class="ulist" id="ulist"></div></aside><div class="uc" id="uc">';
  if(u){
    h += '<div class="backbar"><a class="btn" href="#units">← К списку</a><span class="sp"></span><a class="btn" id="prev" aria-label="Предыдущий">‹</a><a class="btn" id="next" aria-label="Следующий">›</a></div>';
    h += card(u, ci||0);
  } else {
    h += '<div class="panel empty">Выбери юнит слева.<br><br>Сверху — перебафанные (сильнее своей цены), снизу — переплата.</div>';
  }
  h += '</div></div>';
  app.innerHTML = h;
  fillList(id);
  bindList(id);
  if(u){
    var L = rowsFor(), i = L.findIndex(function(x){ return x.id===id; });
    var pv = $('#prev'), nx = $('#next');
    if(pv){ if(i>0) pv.href = '#'+L[i-1].id; else pv.style.visibility = 'hidden'; }
    if(nx){ if(i>=0 && i<L.length-1) nx.href = '#'+L[i+1].id; else nx.style.visibility = 'hidden'; }
    var sb = $('[data-share]'); if(sb) sb.onclick = function(){ copy(location.href); };
  }
}
function fillList(id){
  var L = rowsFor();
  $('#cnt').textContent = 'Найдено: '+L.length+' из '+U.length;
  $('#ulist').innerHTML = L.length ? L.map(function(u){ return urow(u, u.id===id); }).join('') : '<div class="empty">Ничего не нашлось</div>';
  var sel = $('#ulist .sel'); if(sel && window.innerWidth>=1000) sel.scrollIntoView({block:'nearest'});
}
function bindList(id){
  var save = function(){ store('f', F); fillList(id); };
  $('#q').oninput = function(e){ F.q = e.target.value; save(); };
  $('#fk').onclick = function(e){ var b = e.target.closest('button'); if(!b) return; F.kind = b.dataset.v; F.cat = ''; store('f', F); unitsPage(id, curCi); };
  $('#fs').onclick = function(e){ var b = e.target.closest('button'); if(!b) return; F.side = b.dataset.v; [].forEach.call(this.children, function(x){ x.classList.toggle('on', x===b); }); save(); };
  $('#fc').onchange = function(e){ F.cat = e.target.value; save(); };
  $('#fv').onchange = function(e){ F.v = e.target.value; save(); };
  $('#fo').onchange = function(e){ F.sort = e.target.value; save(); };
}

/* ---------- баланс ---------- */
function balancePage(){
  setTab('balance');
  var IV = U.filter(function(u){ return u.k!=='a'; });
  var over = [], under = [], fair = 0, side = {'РФ':{o:0, u:0, sh:0}, 'США':{o:0, u:0, sh:0}};
  IV.forEach(function(u){
    var c = u.comps[mainc(u)], v = vcls(c.verdict), now = price(u, c);
    if(v==='imba'||v==='vyg'){ over.push(u); side[u.side].o++; }
    else if(v==='dor'||v==='pere'){ under.push(u); side[u.side].u++; }
    else if(v==='norm') fair++;
    if(c.need!=null && now!=null) side[u.side].sh += c.need-now;
  });
  var broken = [];
  U.filter(function(u){ return u.k==='a'; }).forEach(function(u){
    u.comps.forEach(function(c, ci){ if(vcls(c.verdict)==='slom') broken.push([u, ci, c.bk/100/price(u, c)]); });
  });
  broken.sort(function(a, b){ return b[2]-a[2]; });
  var ratio = function(u){ var c = u.comps[mainc(u)]; return (c.need-price(u, c))/price(u, c); };
  over.sort(function(a, b){ return ratio(b)-ratio(a); });
  under.sort(function(a, b){ return ratio(a)-ratio(b); });
  var ru = side['РФ'], us = side['США'];
  var lead = ru.o>us.o ? 'У РФ больше перебафанных юнитов: '+ru.o+' против '+us.o : ru.o<us.o ? 'У США больше перебафанных юнитов: '+us.o+' против '+ru.o : 'Перебафанных поровну: по '+ru.o;
  var sg = function(n){ return (n>0?'+':'')+n; };
  var h = '<div class="hero"><span class="mut sm">Actual Arrow · база мода от 16 декабря · '+U.filter(function(u){ return u.k==='i'; }).length+' отрядов пехоты, '+U.filter(function(u){ return u.k==='v'; }).length+' машин, '+U.filter(function(u){ return u.k==='a'; }).length+' артустановок</span>';
  h += '<h1>'+lead+'</h1><p>Перебафанный — сильнее своей цены, её надо поднять. Если поставить предложенные цены, юниты РФ в сумме подорожают на '+sg(ru.sh)+' очков, США — на '+sg(us.sh)+'.</p></div>';
  h += '<div class="tiles"><a class="tl" href="#units" data-f="over"><b style="color:var(--r5)">'+over.length+'</b><span>перебафаны — цену поднять</span></a>'+
    '<a class="tl" href="#units" data-f="under"><b style="color:#b88cf2">'+under.length+'</b><span>переплата — цену опустить</span></a>'+
    '<a class="tl" href="#units" data-f="norm"><b>'+fair+'</b><span>цена честная, из '+IV.length+' пехоты и техники</span></a>'+
    '<a class="tl" href="#units" data-f="slom"><b style="color:var(--r1)">'+U.filter(function(u){ return u.k==='a' && vcls(u.comps[mainc(u)].verdict)==='slom'; }).length+'</b><span>арта: дешевле продать, чем зарядить (из '+U.filter(function(u){ return u.k==='a'; }).length+')</span></a></div>';
  var bar = function(name, a, b){ var t = a+b||1; return '<div class="sbar"><span>'+name+'</span><span class="tr"><i style="width:'+(a/t*100)+'%;background:var(--ru)">'+a+'</i><i style="width:'+(b/t*100)+'%;background:var(--us)">'+b+'</i></span></div>'; };
  h += panel('РФ против США', '<span style="color:var(--ru)">■ РФ</span> &nbsp;<span style="color:var(--us)">■ США</span>', '<div class="sides">'+bar('Перебафаны', ru.o, us.o)+bar('Переплата', ru.u, us.u)+'</div>');
  var list = function(L, n, id){
    var first = L.slice(0, n), rest = L.slice(n);
    var r = '<div class="rows">'+first.map(function(u){ return urow(u); }).join('')+'</div>';
    if(rest.length) r += '<details style="margin-top:6px"><summary>Ещё '+rest.length+'</summary><div class="rows">'+rest.map(function(u){ return urow(u); }).join('')+'</div></details>';
    return r;
  };
  h += '<div class="cols2" style="margin-top:14px">'+panel('Самые перебафанные', 'сильнее своей цены — поднять', list(over, 8))+panel('Самая большая переплата', 'слабее своей цены — опустить', list(under, 8))+'</div>';
  h += panel('Арта: дешевле продать, чем зарядить', 'полный боекомплект в % от цены машины',
    '<p class="explain">За пустую машину при продаже возвращают 20% цены. Значит, если зарядка дороже 80% цены, выгоднее продать пустую и взять новую.</p><div class="rows">'+
    broken.map(function(x){ var u = x[0], c = u.comps[x[1]]; return '<a class="row '+sideCls(u.side)+'" href="#'+u.id+(x[1]!==mainc(u)?'~'+x[1]:'')+'"><span class="nm">'+esc(u.name)+(c.cn?' · '+esc(c.cn):'')+'<span class="sub">машина '+price(u, c)+' очков, зарядка '+fmt(c.bk)+' снабжения</span></span><span></span><span class="pr" style="color:var(--r1)">'+Math.round(x[2]*100)+'%</span></a>'; }).join('')+'</div>');
  // главное из разборов
  var bl = B.pages.balance, gi = -1;
  bl.forEach(function(b, i){ if(b.t==='h' && /Главное из разборов/.test(b.x)) gi = i; });
  if(gi>=0) h += panel('Главное из разборов', '<a href="#r">все разборы →</a>', blocks(bl.slice(gi+1)));
  h += panel('Как читать карточку', '', legend());
  app.innerHTML = h;
  app.querySelectorAll('[data-f]').forEach(function(a){ a.onclick = function(){ var f = a.dataset.f; F.kind = f==='slom'?'a':''; F.v = {over:'imba', under:'pere', norm:'norm', slom:'slom'}[f]; F.cat = ''; F.sort = f==='under'?'w':'v'; if(f==='over'||f==='under'){ F.v = ''; F.kind = ''; } store('f', F); }; });
}
function legend(){
  var V = [['Имба', 'сильно сильнее своей цены — бери, пока не подняли'], ['Выгодный', 'сильнее своей цены'], ['Норма', 'цена честная'], ['Дороговат', 'слабее своей цены'], ['Переплата', 'сильно слабее своей цены — лучше не брать'],
           ['Сломано', 'арта: зарядить дороже, чем продать и взять новую'], ['Дорогая зарядка', 'арта: полный боекомплект дороже, чем стоит'], ['Дорогой снаряд', 'арта: в целом норма, но снаряд стоит удешевить'], ['Не считал', 'расчёта нет: зенитки с ПЗРК, инженерная машина, машины без оружия, Уран-9']];
  return '<div class="legend">'+V.map(function(v){ return vpill(v[0])+'<span>'+v[1]+'</span>'; }).join('')+'</div>'+
    '<ul class="sm" style="margin-top:12px"><li><b>Сейчас</b> — цена в моде. <b>Надо</b> — цена по расчёту.</li>'+
    '<li><b>Главное</b> — оценки от 1 до 5: сила сама по себе, один на один, без учёта цены. Серым — то, что не его работа.</li>'+
    '<li><b>Кого бьёт за похожую цену</b> — с кем выигрывает, если врага выставить на те же очки. Нажми на врага — откроется его карточка.</li>'+
    '<li><b>Техника</b> посчитана новым расчётом боёв по базе мода (tools/sim): вердикт — дешевле или дороже похожих машин своего класса, разбор — в «Почему такая цена». Метка <span class="tag db" style="font-size:12px;color:#7fd6bf;border:1px solid #4fb8a0;border-radius:99px;padding:1px 7px">новый расчёт</span> у оценки — она поменялась. Пехота и арта — пока по старому расчёту.</li>'+
    '<li>Все цифры — из базы мода Actual Arrow от 16 декабря, часть проверена в игре. Где цифры считал не до конца — так и написано.</li>'+
    '<li>Метка <span class="tag db" style="font-size:12px;color:#7fd6bf;border:1px solid #4fb8a0;border-radius:99px;padding:1px 7px">по базе мода</span> — пересчитано заново по базе мода. ≈ — оценка по соотношению урона, ≥ — нижняя граница.</li></ul>';
}

/* ---------- разборы ---------- */
var STATIC = {
  done: [
    '**Цены и вердикты техники — новым расчётом боёв по базе мода** (ba/tools/sim). Он проверен на 12 замерах урона в подсказке (±5%), 9 боях пехоты в редакторе и стрельбе автопушек по пехоте. Посчитаны 279 из 290 комплектаций: «Надо» и вердикт, «Кого бьёт», «За сколько убивает», оценки огня, урон в секунду, бои за те же очки и новый раздел «Почему такая цена». Со старым расчётом вердикт совпал у 69% комплектаций, у 99% — в пределах одной ступени. Где поменялся — в карточке значок «Было: …».',
    '**Оружие техники сверено с базой мода у всех 290 комплектаций.** Старый парсер брал оружие со всех башен машины сразу. Исправлено в 51 комплектации: лишние пулемёты на танках (у T-80U был 5 × Корд, по базе 1, у T-80UM — 2; у T-62M и T-72B 1, а не 3; у Абрамсов M2 ×1 и M240 ×2), чужое оружие в базовых комплектациях (Корд у T-90M, M2 у Leopard 2A8, Mk19 у Stryker MGS и M1150, M2 у Booker 50 мм). Урон в секунду, время убийства и оценки огня теперь посчитаны новым расчётом (оценки — по порогам старого).',
    '**Spartan: 30-мм пушки нет.** По базе у Spartan пулемёт Ksp 58B, M2 или GMG, со Spike — ракеты. Rarden — только у Scimitar. Вердикт «Имба» считали с пушкой. Новый расчёт: в боях слабый (5% боёв за те же очки), но за глаза, скорость и дым дешевле похожих разведчиков — «Выгодный», 20 → 25.',
    '**«Щука»:** у базы за 20 оружия нет вообще, КПВТ и ПКТ — только в «Прицел КПВТ», у ЗУ-23 — только зенитка. Базу без оружия не считаю, «Прицел КПВТ» посчитан новым расчётом.',
    '**Живучесть лёгкой техники** теперь считается и от стрелковки: автомат 7,62, пулемёт 7,62, 12,7, КПВТ 14,5 и 30 мм — сколько попаданий в лоб и в борт (255 комплектаций). Старая строка — «Живучесть от танков и ПТУР».',
    '**Машины, которые не берут БМП** (105 комплектаций), больше не сравниваются только с Брэдли и танками: новая оценка «По лёгкой технике» — сколько попаданий нужно по Хамви, БТР-80 и Страйкеру с 400 м. «По БМП» и «По танкам» у них серые: не их работа.',
    '**Ствольные ПТУР** (Инвар, Аркан, Сокол-В, Шиллейла, Булат и др.) показаны строкой под оружием: сколько ракет, урон, пробитие, дальность. В урон в секунду не входят.',
    '**Лазер и радар** выведены значками (лазер — у 17 комплектаций).',
    '**Tigr BRShM «Корд и оптика»:** в базе Корд, лазерный целеуказатель до 3000 м и отличная оптика. Ракет нет — вердикт «ракеты по воздуху» ошибочный.',
    '**Платные комплектации «без изменений»:** T-90M Корд (+5) меняет башенку ПКТ ×2 на Корд, Leopard 2A8 M2 (+10) добавляет M2, Stryker MGS Mk19 (+5) — M2 на Mk19, M1150 Mk19 (+5) — M2 на Mk19. Теперь видно в оружии. BRDM-3 «Башня 82АТ»: оружие то же, что у 80А, разница не в оружии.',
    '**Uran-9 и M985:** не дубли. У Урана два места под оружие (сбоку и сверху), у M985 — три (спереди, в середине, сзади). Подписано в карточках.',
    '**Арта, все снаряды:** у каждой машины таблица всех снарядов из базы — урон, радиус, дальность, снабжение, управляемый или нет. В «Что сносит» второй снаряд по-прежнему не учтён (см. ниже).',
    '**TOS-1 и TOS-2:** ракеты разные. Буратино — 30 × 220 мм, урон 16, до 1500 м; Солнцепёк — 24 ракеты, урон 40, до 2400 м; TOS-2 — 18 ракет, урон 40, до 3300 м. У всех 1500 снабжения за ракету и радиус 280 м.',
    '**T-80U и T-80UM:** пушка та же, разница только в ракете (Инвар-М и Инвар-М1). «Не убьёт» у T-80UM — ошибка старого расчёта.',
    '**TOW-2B у i415 и i343:** ракета одна (пробитие 250, урон 11, 6 ракет, 150 снабжения). Разница 38% и 100% — от отряда: у i415 4 человека, у i343 8 и пулемёты M2 / M240.',
    '**MT-LB «Сани»:** короткий таймер — значение самого мода (у опции −120 с к возрождению), не ошибка расчёта. Миномёты «— вернётся после продажи»: в базе возврат 0.',
    '**MICLIC:** в таблицу группы добавлена строка CATFAE. LAV-M 81 мм: дым 25 × 15 = 375, всего 1125 (было округлено до 380 и 1120).',
    '**ПЗРК и ПТУР:** в таблице «цена за ракету» добавлены урон, пробитие, дальность и снабжение из базы.'
  ],
  recalc: [
    '**Цена и вердикт пехоты.** Пока из старого расчёта. Новый движок пехоту уже считает (бои в редакторе совпали: победитель 23 из 23), но у пехоты в моде цена зависит и от глаз, скорости, спринта и дыма — эти надбавки ещё не посчитаны, поэтому на сайт не ставил.',
    '**«Ответ технике» в цене пехоты.** Пулемёты, АГС и штурмовики получают штраф за то, что не бьют танки (Spetsnaz Alpha ББ −22, SOBR −17, KPV −16), а чистые ПТ-отряды почти ничего не получают (RPG-29 Vampyr +3, Desantniki −6). Уйдёт вместе с новой ценой пехоты.',
    '**ПТУР посчитан дважды** у части отрядов: и в «Ответе технике», и в «Управляемых ракетах» (SSO Дальний бой, VDV Spetsnaz Метис, Gornostrelki, Eesti Scouts, Rangers Javelin, Delta Force Дальний бой). Тоже уйдёт с новой ценой пехоты.',
    '**Цена одной и той же ракеты плавает** между отрядами: Stinger 20 / 19 / 17, Javelin 33 и 22, TOW-2B 43 и 30. Сводка — в разборе «ПЗРК и ПТУР: цена за ракету».',
    '**АГС штрафуются за «1 минуту огня»**, хотя боекомплекта хватает на 10 отрядов (Rangers Mk47, GMG, Mk19, AGS-40, VDV AGS-30). Запас надо считать по отрядам врага, а не по минутам.',
    '**«Лёгкая техника» в расчёте пехоты** смешивает джипы и БТР. У стрелковки проценты по «лёгкой» — это джипы. На сайте это подписано, но в расчёте корзины надо разделить.',
    '**Порог «Вдали» 400–600 м** даёт баллы тем, кто дальше 400 м не стреляет. Винтовки на 700–1300 м и ПТУР на 800–1800 м на своей рабочей дальности не проверены.',
    '**i345 FSB Snaipery (Дальний бой):** в тексте стояло «стреляет до 800 м», а T-5000 бьёт на 1100 м. Бонус за дальность в цене занижен — цену пересчитать.',
    '**Арта, «Что сносит»:** Краснополь, Copperhead, Vulcano, Китолов, PGMM, PERM, Смельчак и HEAT не входят в сумму. Снаряды теперь видны в таблице, но сумму «сколько сносит» считал старый расчёт с разбросом и укрытиями — в новый движок арта ещё не перенесена.',
    '**Техника, «Сколько держит попаданий»:** снаряд танка и ПТУР — из старого расчёта (бои и стрелковка — новые).',
    '**Зенитки с ПЗРК (BTR-MDM, MT-LB, BTR-ZD), M1150 и Уран-9** — без цены: бой по воздуху и разминирование новый расчёт не меряет, у Урана комплектации сайта собраны по одной опции из двух мест под оружие.',
    '**Калькулятор «Сравнить с любым отрядом врага»** со старого сайта сюда не перенесён: движок боя теперь есть (tools/sim), но на сайт он пока не встроен.'
  ]
};
function mslTable(){
  var R = B.msl.slice().sort(function(a, b){ return (a.aa===b.aa?0:a.aa?-1:1) || a.w.localeCompare(b.w) || (b.per||0)-(a.per||0); });
  var h = '<p class="explain">Сколько очков в цене отряда даёт ПЗРК или ПТУР («ПЗРК» и «Управляемые ракеты» в «Почему такая цена»), и сколько это за одну ракету. Одна и та же ракета должна стоить примерно одинаково. Урон, пробитие и снабжение — из базы мода.</p>';
  h += '<div class="tw"><table><thead><tr><th>Отряд</th><th>Ракета</th><th class="n">Пусковых</th><th class="n">Ракет</th><th class="n">Дальность</th><th class="n">Урон</th><th class="n">Пробитие</th><th class="n">Снабжение за ракету</th><th class="n">Очков в цене</th><th class="n">За ракету</th></tr></thead><tbody>';
  var prev = null;
  R.forEach(function(r){
    if(prev!==null && prev!==r.aa) h += '<tr><td colspan="10" style="padding-top:14px"><b>ПТУР</b></td></tr>';
    if(prev===null) h += '<tr><td colspan="10"><b>'+(r.aa?'ПЗРК':'ПТУР')+'</b></td></tr>';
    prev = r.aa;
    h += '<tr><td><a href="#'+r.id+'">'+esc(r.name)+'</a> <span class="side '+sideCls(r.side)+' sm">'+r.side+'</span></td><td>'+esc(r.w)+'</td><td class="n">'+r.n+'</td><td class="n">'+(r.tot==null?'—':r.tot)+'</td><td class="n">'+(r.rng||'—')+' м</td><td class="n">'+(r.db?String(r.db.dmg).replace('.', ','):'—')+'</td><td class="n">'+(r.db?r.db.pen+(r.db.top?' сверху':''):'—')+'</td><td class="n">'+(r.db?r.db.sup:'—')+'</td><td class="n">'+(r.pts==null?'—':r.pts)+'</td><td class="n">'+(r.per==null?'—':String(r.per).replace('.', ','))+'</td></tr>';
  });
  return h+'</tbody></table></div>';
}
function changelog(){
  var by = {}, n = 0;
  U.forEach(function(u){ (u.fix||[]).forEach(function(f){ (by[f[0]] = by[f[0]]||[]).push([u, f[1]]); n++; }); });
  var h = '<p class="explain">Всё, что поменял на сайте по ручному разбору Gemini. Поправлены тексты, подписи, оценки по роли и то, что парсер собрал неправильно, а в разделе «База мода» — оружие и цифры, сверенные с базой мода. Всего '+n+' '+plural(n, 'правка', 'правки', 'правок')+'.</p>';
  Object.keys(by).sort(function(a, b){ return by[b].length-by[a].length; }).forEach(function(k){
    h += '<details><summary>'+esc(k)+' · '+by[k].length+'</summary><div class="fx">'+by[k].map(function(x){ return '<div><a href="#'+x[0].id+'">'+esc(x[0].name)+'</a><span>'+md(x[1])+'</span></div>'; }).join('')+'</div></details>';
  });
  return h;
}
function pageTopics(bl){
  // h3 — группа, h4 — тема (свёрнута)
  var out = '', cur = null, buf = [];
  function flush(){ if(cur!==null){ out += '<details><summary>'+md(cur)+'</summary><div>'+blocks(buf)+'</div></details>'; } else if(buf.length){ out += blocks(buf); } buf = []; }
  bl.forEach(function(b){
    if(b.t==='h' && b.lv<=3){ flush(); cur = null; out += '<h3 class="gh">'+md(b.x)+'</h3>'; }
    else if(b.t==='h'){ flush(); cur = b.x; }
    else buf.push(b);
  });
  flush();
  return out;
}
function razboryPage(open){
  setTab('r');
  var T = [
    ['how', 'Как читать карточку', legend()],
    ['fix', 'Что поменял по отзывам', changelog()],
    ['recalc', 'Проверил по базе мода · новый расчёт · что ещё пересчитать', '<p class="explain">База мода (UserData\\MLDatabaseMod\\actual, та же версия, что у старого сайта: все цены комплектаций совпали). Что по ней проверено и исправлено, а что ещё не пересчитано.</p><h4 style="margin:10px 0 4px">Проверено и исправлено</h4><ul>'+STATIC.done.map(function(x){ return '<li>'+md(x)+'</li>'; }).join('')+'</ul><h4 style="margin:14px 0 4px">Ещё не пересчитано</h4><ul>'+STATIC.recalc.map(function(x){ return '<li>'+md(x)+'</li>'; }).join('')+'</ul>'],
    ['msl', 'ПЗРК и ПТУР: цена за ракету', mslTable()],
    ['main', 'Разборы', pageTopics(B.pages.razbory)],
    ['ov', 'Кто имба, кто переплата: обзоры по типам', pageTopics(B.pages.overview)],
    ['calc', 'Как считаю', pageTopics(B.pages.formulas)],
    ['tests', 'Наши тесты', pageTopics(B.pages.tests)]
  ];
  var h = '<div class="hero"><h1>Разборы</h1><p>Как всё считается, что проверено в игре и что поменял по отзывам. Нажми на тему, чтобы раскрыть.</p></div>';
  T.forEach(function(t){
    h += '<section class="panel rz" id="r-'+t[0]+'"><details'+(open===t[0]||(!open&&t[0]==='how')?' open':'')+'><summary><h3 style="font-size:19px">'+t[1]+'</h3></summary><div style="padding:6px 0 0">'+t[2]+'</div></details></section>';
  });
  app.innerHTML = h;
  if(open){ var el = document.getElementById('r-'+open); if(el) el.scrollIntoView(); }
}

/* ---------- роутер ---------- */
var curCi = 0;
function route(){
  var hsh = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
  var m;
  if(!hsh || hsh==='balance'){ balancePage(); window.scrollTo(0, 0); return; }
  if(hsh==='units'){ unitsPage(null); window.scrollTo(0, 0); return; }
  if(hsh==='r' || hsh.indexOf('r-')===0){ razboryPage(hsh.slice(2)); if(hsh==='r') window.scrollTo(0, 0); return; }
  if((m = /^([iva]\d+)(?:~(\d+))?$/.exec(hsh)) && BYID[m[1]]){
    var u = BYID[m[1]], ci = m[2]!=null ? +m[2] : mainc(u);
    if(ci>=u.comps.length) ci = 0;
    curCi = ci;
    var keepList = document.getElementById('ulist');
    var y = keepList ? keepList.scrollTop : 0;
    unitsPage(u.id, ci);
    var nl = document.getElementById('ulist');
    if(nl){ if(y) nl.scrollTop = y; var sl = nl.querySelector('.sel'); if(sl){ var a = sl.getBoundingClientRect(), b = nl.getBoundingClientRect(); if(a.top<b.top || a.bottom>b.bottom) sl.scrollIntoView({block:'center'}); } }
    if(window.innerWidth<1000) window.scrollTo(0, 0);
    else { var uc = document.getElementById('uc'); if(uc && uc.getBoundingClientRect().top<0) window.scrollTo(0, 0); }
    document.title = u.name+' — Справочник BA';
    return;
  }
  balancePage();
}
window.addEventListener('hashchange', function(){ document.title = 'Справочник BA · Actual Arrow'; route(); });
route();
})();
