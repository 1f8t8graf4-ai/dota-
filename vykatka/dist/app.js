const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],fmt=x=>x.toLocaleString('ru-RU',{maximumFractionDigits:1}),kg=x=>fmt(x)+' кг';
const stage=$('.stage'),panel=$('#part'),drawer=$('#mechanisms'),modal=$('#modal'),inside=$('#inside');
const modes=all('.modes button'),mech={engine:'Двигатели',gear:'Убрать шасси',flaps:'Закрылки',brake:'Воздушный тормоз',canopy:'Открыть фонарь',control:'Рули и элероны'};
const layout=['paint','draft','cut','xray','parts'];
let view,preset=0,kit=[...sets[0][1]],slot=4,modified=false,system='',lesson=-1,step=0,timer,demo=false,returnAddress='',currentMode=0;
function jump(el){$(el).scrollIntoView({block:'start'})}
function go(address){
 if(location.hash==='#'+address)route();else location.hash=address
}
const scrolled=()=>stage.getBoundingClientRect().top<=0&&stage.getBoundingClientRect().bottom>=innerHeight*.68;
function toStage(){
 if(modal.open)modal.close();
 if(!document.fullscreenElement&&!stage.classList.contains('enlarged'))window.scrollTo(0,0)
}
function displayMode(n){
 currentMode=n;system='';
 modes.forEach((b,i)=>b.setAttribute('aria-pressed',i===n));
 let extra=$('#extra');extra.hidden=n<2;
 extra.innerHTML=n===3?Object.entries({all:'Все',...systems}).filter(([id])=>id==='all'||(!view||view.systems().includes(id))).map(([key,title])=>'<button data-system="'+key+'" aria-pressed="'+(key==='all')+'">'+(key==='all'?'':'<i style="background:#'+colors[key].toString(16)+'"></i>')+title+'</button>').join(''):n>1?'<label for="slider">'+(n===2?'Глубина выреза':'Разнести детали')+'</label><input id="slider" type="range" min="0" max="100" value="52">':'';
 if($('#slider'))$('#slider').oninput=e=>view?.range(e.target.value/100);
 extra.onclick=e=>{let b=e.target.closest('button');if(!b)return;system=b.dataset.system==='all'?'':b.dataset.system;extra.querySelectorAll('button').forEach(o=>o.setAttribute('aria-pressed',o===b));view?.system(system)};
 setMech(false)
}
function switchMode(n){displayMode(n);view?.changeMode(n)}
function setMech(open){
 drawer.hidden=!open;$('#mechBtn').setAttribute('aria-expanded',open);
 drawer.innerHTML=Object.entries(machine==='su'?mech:mechanismsFor(machine)).map(([id,title])=>toggle(id,title)).join('')+(isGround(machine)?'<button class="text" data-recoil>Показать откат</button>':'')+'<button class="text" data-go="detail-list">Все детали</button>'
}
function toggle(id,title){return '<button class="toggle" aria-pressed="'+!!view?.targets[id]+'" data-mech="'+id+'">'+title+'<i></i></button>'}
function detailButton(){
 const on=!!view?.isSeparate();
 return '<button class="text" data-solo aria-pressed="'+on+'">'+(on?'Показать в сборе':'Осмотреть отдельно')+'</button>'
}
function showPart(p,isolate=false){
 panel.hidden=!p;stage.classList.toggle('inspect',!!p);if(!p)return;
 setMech(false);
 if(machine!=='su')return showComponent(p);
 let {store,slot:i,system}=p.userData,weapon=store!==undefined;
 let [name,brief,detail,cmd]=weapon?[shorts[store],descriptions[store],AIR.stores[store][0]+'. Масса на одной точке — '+kg(AIR.stores[store][1])+'. Подходит для мест '+AIR.stores[store][2].join(', ')+'.']:guide[p.name];
 let tab=more=>{
 panel.innerHTML='<button class="close" id="partClose" aria-label="Вернуться к самолёту">'+ic('close')+'</button><div class="rubric">'+(isolate?'Отдельный осмотр':systems[system]||'Планер')+'</div><h3>'+name+'</h3><div class="tabs"><button id="basic" aria-pressed="'+!more+'">Коротко</button><button id="more" aria-pressed="'+more+'">Подробнее</button></div><p>'+(more?detail:brief)+'</p>'+
 (!weapon&&!isolate?detailButton():'')+
 (cmd?toggle(cmd,mech[cmd]):'')+
 (more&&!weapon?'<p>Самолёт Т-8 разработало <button class="text" data-go="sukhoi">ОКБ Сухого</button>. Первый полёт состоялся в 1975 году.</p>':'')+
 (cmd==='engine'&&p.name!=='engine'?'<button class="text" data-engine>Внутрь двигателя</button>':'')+
 (weapon&&!isolate?'<button class="text" data-view="'+store+'">Рассмотреть отдельно</button>':'')+
 (isolate?'<button class="text" data-go="arsenal">Другие подвесы</button>'+(store===20?'':'<button class="text" data-train="'+forStore(store)+'" data-payload="'+store+'">Попробовать</button>'):i!==undefined?'<button class="text" data-edit="'+i+'">Выбрать подвеску</button>':'')+
 '<button class="text" id="backModel">Весь самолёт</button>';
 $('#partClose').onclick=$('#backModel').onclick=()=>view.reset();$('#basic').onclick=()=>tab(false);$('#more').onclick=()=>tab(true);panel.scrollTop=0};
 tab(false)
}
function spec(){
 $('#rank').textContent=RATING.rank;$('#br').textContent='БР '+RATING.air.replace('.',',');
 const data={'Код НАТО':'Frogfoot','Проект':'Т-8','Разработчик':'<button class="text" data-go="sukhoi">ОКБ Сухого</button>','Первый полёт':'1975 год','Двигатели':'<button data-engine class="text">2 × Р-95Ш</button>','Размах крыла':AIR.span.replace('.',',')+' м','Скорость на 1 000 м':AIR.speed+' км/ч','Цена покупки':AIR.price+' сер. львов','БР в наземных боях':RATING.ground.replace('.',',')};
 $('#specs').innerHTML=Object.entries(data).map(([k,v])=>'<div><dt>'+k+'</dt><dd>'+v+'</dd></div>').join('');
 $('#pro').innerHTML='У тебя '+AIR.cm+' зарядов для <button data-term="Ловушки">ловушек и фольги</button>. Можно защититься несколько раз за вылет.';
 $('#familyList').innerHTML=[['Су-25К','Экспортная версия','su_25k'],['Су-25Т','Противотанковый вариант','su_25t'],['Су-39','Развитие Су-25Т','su_25tm'],['Су-25СМ3','Модернизированный штурмовик','su_25sm3']].map(([n,d,id])=>'<a class="row" href="https://wiki.warthunder.ru/unit/'+id+'" target="_blank" rel="noopener"><strong>'+n+'</strong><span>'+d+' · Вики</span></a>').join('');
}
function objectImage(id){
 return id<0?'':('<span class="object" style="background-position:0 '+(100*id/22)+'%" aria-hidden="true"></span>')
}
function symbol(id){return '<span class="little">'+(id<0?'–':objectImage(id))+'</span>'}
const forStore=i=>i<0||i===20?5:i<2?1:i<9?2:i<17?3:i===21?4:0;
// The user should see related options before the rest of the compatible stores.
function alternatives(id,slot){
 const fallback=[19,22,17,18,3,4,11,10,16];
 const similar=[[1],[0],[3,4,5],[4,2,5],[3,5,6],[4,6,8],[7,8,5],[6,8,5],[7,6,5],
   [10,11,12],[11,9,12],[10,13,16],[13,10,11],[11,12,16],[15,11,9],[14,11,9],[11,13,10],
   [19,22,18],[19,17,22],[22,17,18],[],[],[19,17,18]];
 return [...new Set([...(similar[id]||[]),...fallback,...shorts.keys()])]
   .filter(i=>i!==id&&AIR.stores[i][2].includes(slot+1)).concat(id<0?[]:[-1])
}
function loadUI(){
 $('#presets').innerHTML=sets.map(([n],i)=>'<button data-preset="'+i+'" aria-pressed="'+(i===preset)+'">'+n+'</button>').join('');
 $('#recLabel').textContent=modified?'Твоя сборка · исходный совет':'Рекомендуем для начала';
 $('#why').textContent=sets[preset][2];
 let w=weights(kit);
 $('#weight').innerHTML=kg(w.sum)+' из '+kg(AIR.limit)+'<meter min="0" max="'+AIR.limit+'" value="'+w.sum+'"></meter><small>Осталось по массе '+kg(AIR.limit-w.sum)+' · до '+kg(AIR.side)+' на крыло</small>';
 $('#slots').innerHTML=kit.map((id,i)=>'<button aria-label="Место '+(i+1)+', '+(shorts[id]||'пусто')+'" aria-pressed="'+(slot===i)+'" data-slot="'+i+'" title="'+(shorts[id]||'Пусто')+'">'+symbol(id)+(i+1)+'</button>').join('');
 let id=kit[slot],opts=alternatives(id,slot);
 let action=$('[data-practice-load]');
 action.hidden=id<0||id===20;
 action.textContent=action.hidden?'':'Попробовать · '+shorts[id];
 $('#weight small').textContent='Левое крыло '+kg(w.l)+' · правое '+kg(w.r)+' · максимум '+kg(AIR.side)+' на каждое. В запасе '+kg(AIR.limit-w.sum)+'.';
 $('#configure').innerHTML=(id<0?'':'<button aria-label="Осмотреть '+shorts[id]+'" class="chosen" data-view="'+id+'">'+objectImage(id)+'</button>')+'<h3>Место '+(slot+1)+' · '+(shorts[id]||'Свободно')+(id<0?'':' · '+kg(AIR.stores[id][1]))+'</h3><div class="choose"><div><p>'+(descriptions[id]||'Пустое место экономит массу. Выбери подвеску из списка рядом.')+'</p>'+(id<0?'':'<button class="text" data-view="'+id+'">Рассмотреть в 3D</button>')+'</div><div><label for="alternative">С чем сравнить</label><select aria-label="С чем сравнить" id="alternative">'+opts.map(x=>'<option value="'+x+'">'+(shorts[x]||'Оставить пустым')+' · '+kg(AIR.stores[x]?.[1]||0)+'</option>').join('')+'</select><div id="diff"></div></div></div>';
 if(forStore(id)===0){
    const peer=id===22?19:22;
    const points=AIR.stores[peer][2];
    if(!points.includes(slot+1)){
       $('#configure').insertAdjacentHTML('beforeend','<div class="pairing"><b>Почему здесь нет '+shorts[peer]+'?</b><p>'+shorts[peer]+' подходит только для мест '+points.join(', ')+'. '+(id===22?'Она легче на '+kg(AIR.stores[22][1]-AIR.stores[19][1])+'. Обеим нужна подсветка до попадания.':'У неё тяжелее боевая часть. Обеим нужна подсветка до попадания.')+'</p><button class="text" data-view="'+peer+'">Осмотреть '+shorts[peer]+'</button></div>')
    }
 }
 if(opts.length>=3){
    $('#configure').insertAdjacentHTML('beforeend','<section class="alternatives"><h3>Ещё для места '+(slot+1)+'</h3><div>'+opts.filter(i=>i>=0).slice(0,3).map(i=>'<article>'+objectImage(i)+'<h4>'+shorts[i]+'</h4><small>'+kg(AIR.stores[i][1])+' · '+AIR.stores[i][2].length+' мест</small><p>'+descriptions[i]+'</p><div class="actions"><button class="text" data-versus="'+i+'">Сравнить</button><button class="text" data-view="'+i+'">В 3D</button></div></article>').join('')+'</div></section>')
 }
 const compare=()=>{
    let x=Number($('#alternative').value||opts[0]),next=[...kit];next[slot]=x;
    let newW=weights(next),delta=newW.sum-w.sum;
    $('#diff').innerHTML=objectImage(x)+'<p><b>'+(Math.abs(delta)<.01?'Масса та же':(delta>0?'Тяжелее':'Легче')+' на '+kg(Math.abs(delta)))+'.</b> '+(descriptions[x]||'Сними подвеску с этого места.')+'</p><div class="actions"><button id="fit" class="secondary" '+(newW.error?'disabled':'')+'>Заменить</button>'+(x>=0?'<button class="text" data-view="'+x+'">Осмотреть</button>':'')+'</div><p role="status">'+newW.error+'</p>';
    $('#fit').onclick=()=>{kit=next;modified=true;view?.stores(kit);loadUI()}
 };
 $('#alternative').onchange=compare;compare()
}
function signal(i){
 $('#signals').innerHTML=['Поиск','Захват','Тишина'].map((l,n)=>'<button data-signal="'+n+'" aria-pressed="'+(i===n)+'">'+l+'</button>').join('');
 $('.dial').className='dial '+['','lock','silent'][i];
 $('#readout').textContent=['Справа впереди работает радар. Луч время от времени проходит через тебя.','Радар следит за тобой. Уходи за рельеф, если он рядом. Захват сам по себе не подтверждает пуск.','Сигнала нет. Всё равно осмотрись. Тепловой ракете радар не нужен.'][i]
}
function keyPanel(i,auto,payload=-1){
 clearTimeout(timer);demo=auto;lesson=i;step=0;
 let [name,seq,help,done]=tasks[i],tips=[...help];
 const tag=payload<0?'':' data-payload="'+payload+'"';
 if(payload>=0){
    name=shorts[payload];
    if([0,1,3].includes(i))tips[0]='Выбери «'+name+'» в списке оружия.';
    if(i===1)done=name+' наводится сама. Осмотрись и проверь хвост.';
    if(payload===0)tips[1]='Зайди сзади и захвати горячий двигатель в круге.';
    if(i===2||i===4)tips[0]='С выбранной подвеской «'+name+'» включи расчёт попадания.';
 }
 inside.innerHTML='<div class="rubric">Тренировка кнопок · Су-25</div><h2>'+name+'</h2><div class="tabs"><button data-demo="'+i+'"'+tag+' aria-pressed="'+auto+'">Показ</button><button data-train="'+i+'"'+tag+' aria-pressed="'+!auto+'">Моя очередь</button></div><div id="practice" aria-live="polite"></div><div class="keys"></div><button class="text" data-go="lessons">Все упражнения</button>';
 const options=auto?seq:[...new Set(['Мышь 4','R','2',...seq,'Пробел'])];
 $('.keys').innerHTML=options.map(k=>'<button data-press="'+k+'">'+k+'</button>').join('');
 function tick(){
    if(!modal.open)return;
    const finished=step===seq.length;
    $('#practice').textContent=finished?(auto?'Теперь попробуй сам. ': 'Готово. ')+done:tips[step];
    all('[data-press]').forEach(k=>k.classList.toggle('nextKey',auto&&seq[step]===k.dataset.press));
    if(finished){if(!auto)try{localStorage.setItem('vykatka-'+i,'ok')}catch{};lesson=-1;return}
    if(auto)timer=setTimeout(()=>{step++;tick()},1500)
 }
 press=k=>{if(auto||lesson===-1)return;if(k===seq[step]){step++;tick()}else $('#practice').textContent='Нажато '+k+'. Сейчас нужна кнопка «'+seq[step]+'». '+tips[step]};
 tick()
}
let press=()=>{};
const modalPages={
 'detail-list':'Все узлы Су-25',sukhoi:'ОКБ Сухого',arsenal:'Все подвесы Су-25',armory:'Вооружение',glossary:'Словарь',lessons:'Уроки на Су-25',keys:'Твоя раскладка',sources:'Откуда данные',help:'Управление моделью',search:'Поиск по Выкатке'
};
const rows=(items,prop)=>items.map(([a,b,c])=>'<button class="row" data-'+prop+'="'+c+'"><strong>'+a+'</strong><span>'+b+'</span></button>').join('');
function openPage(id){
 clearTimeout(timer);lesson=-1;
 if(!modal.open)modal.showModal();
 let body='',title=modalPages[id]||id;
 if(id==='armory'){
   body='<p>Выбери машину, чтобы рассмотреть её оружие. Для Су-25 можно собрать свой комплект подвесов.</p><div class="armLinks">'+
     ['su','mig','ka','t64','t72','bmp','btr','zsu'].map(k=>{
       let link=k==='su'?'weapons':'machine/'+k+'/part/'+(isGround(k)?'barrel':'gun');
       return '<a href="#'+link+'"><img alt="" src="'+pictureFor(k)+'"><span><strong>'+exhibits[k][1]+'</strong>'+(k==='su'?'23 подвеса · 10 точек крепления':exhibits[k][10])+'</span><b>↗</b></a>'
     }).join('')+'</div><a class="text" href="#arsenal">Смотреть все подвесы Су-25 ↗</a>'
 }
 if(id==='help')body='<p>Тяни за модель, чтобы её повернуть. Нажми на узел, чтобы увидеть описание, или дважды нажми для увеличения. Вернуться можно круглой кнопкой сброса.</p><p>Зажми Ctrl и крути колесо. На телефоне разведи два пальца. Чтобы пролистать страницу, веди по тексту или свободному краю.</p><div class="actions"><button data-go="detail-list" class="primary">Выбрать деталь</button><button class="text" data-go="armory">К оружию</button></div>';
 if(id==='detail-list')body=rows(Object.entries(guide).map(([k,v])=>[v[0],'Показать',k]),'part');
 if(id==='glossary')body=rows(Object.keys(glossary).sort((a,b)=>a.localeCompare(b,'ru')).map(k=>[k,'Объяснение',k]),'term');
 if(Object.hasOwn(glossary,id))body='<p class="lead">'+glossary[id]+'</p><div class="actions"><button class="text" data-go="glossary">Весь словарь</button><button class="text" data-go="lessons">Упражнения</button></div>';
 if(id==='lessons')body='<p>Короткие упражнения на порядок кнопок. Посмотри показ или нажимай сам на клавиатуре и экране.</p>'+rows(tasks.map(([t],i)=>{let ok;try{ok=localStorage.getItem('vykatka-'+i)}catch{}return [t,ok?'Пройдено':'Нужные кнопки',i]}),'demo');
 if(id==='arsenal')body='<p>Выбери предмет для осмотра отдельно от самолёта. Масса указана для одной точки.</p>'+shorts.map((t,i)=>'<button data-view="'+i+'" class="row inventory">'+objectImage(i)+'<strong>'+t+'</strong><span>'+kg(AIR.stores[i][1])+'</span></button>').join('');
 if(id==='sukhoi')body='<p>В этом конструкторском бюро разработали проект Т-8, будущий Су-25. Среди других самолётов бюро есть истребитель Су-27 и фронтовой бомбардировщик Су-24.</p><div class="actions"><a href="https://wiki.warthunder.com/unit/su_27" target="_blank" rel="noopener">Су-27 в вики</a><button class="text" data-go="family">Другие «Грачи»</button></div>';
 if(id==='sources')body='<p>В каталоге 428 машин СССР из декабрьского списка для реалистичных боёв. Восемь машин и двигатель можно рассмотреть в 3D. Мини-игры используют собственную аркадную физику. Список клавиш взят из профиля QWERTZ.</p><h3>Су-25</h3><p>Снимок вики '+RATING.version+' от '+RATING.day.split('-').reverse().join('.')+'. Рейтинги указаны для реалистичных боёв. Цена без скидок, скорость с улучшениями. Баки сравниваются без топлива.</p><p>Имена, места и масса подвесов взяты из <a href="https://wiki.warthunder.ru/unit/su_25" target="_blank">русской вики</a>. <a href="https://wiki.warthunder.com/unit/su_25" target="_blank">Карточка Су-25</a> и <a href="'+AIR.source+'" target="_blank">файлы игры</a> дают ограничения, приборы и боезапас.</p><p>Геометрия создана с нуля по открытым видам и фотографиям. Форма узлов и анимация упрощены. Наборы для боя и описание управления — советы для игры.</p>';
 if(id==='search')body='<input type="search" id="query" placeholder="Например, двигатель или бомба" aria-label="Запрос"><div id="results"></div>';
 if(id==='keys'){body='<div id="bindingSet"></div>'}
 if(machine!=='su'&&id==='detail-list'){title='Узлы · '+exhibits[machine][1];body=componentRows()}
 if(id==='search')title='Поиск по Выкатке';
 inside.innerHTML='<h2>'+title+'</h2>'+body;modal.scrollTop=0;
 if(id==='keys')showBindings(isGround(machine)?machine==='zsu'?'Зенитка':'Танк':machine==='ka'?'Вертолёт':'Самолёт');
 if(id==='search'){
    let q=$('#query'),norm=s=>s.toLowerCase().replace(/[\s-]/g,'').replace(/х/g,'x');
    const data=[['Су-25 Грач','Самолёт','su-25','go'],...Object.entries(guide).map(([k,v])=>[v[0],'Узел',k,'part',v[1]]),...shorts.map((n,i)=>[n,'Подвеска',i,'view',AIR.stores[i][0]]),...Object.keys(glossary).map(k=>[k,'Словарь',k,'term']),...Object.entries(modalPages).map(([k,v])=>[v,'Раздел',k,'go'])];
    q.placeholder='Шилка, Т-64, СПО или бомба';
    data.push(['Полигон','Мини-игры','games','go'],['Техника СССР','Каталог','catalog','go'],['Двигатель','3D','machine/engine','go']);
    q.oninput=()=>{
      let v=q.value.trim(),out=v?roster.filter(r=>lookup(r,v)).sort((a,b)=>+!!modelFor[b[2]]- +!!modelFor[a[2]]).slice(0,12).map(r=>modelFor[r[2]]?rows([[r[0],'3D',hrefFor(modelFor[r[2]])]],'go'):vehicleLink(r,true)).join(''):'';
      $('#results').innerHTML=out+data.filter(a=>norm(a[0]+(a[4]||'')).includes(norm(v))).map(a=>rows([a],a[3])).join('')||'<p>Совпадений нет. Попробуй другое название.</p>'
    };q.oninput();q.focus()
 }
}
function route(){
 let id;try{id=decodeURIComponent(location.hash.slice(1))}catch{id='su-25'}
 $('#menu').classList.remove('open');$('#menuBtn').setAttribute('aria-expanded',false);
 let directLesson=/^lesson-[0-5]$/.test(id);
 if(directLesson||Object.hasOwn(modalPages,id)||Object.hasOwn(glossary,id)){
    if(!currentPage||currentPage==='game'){
      const back=directLesson?'games':'home';
      handleRoute(back);lastAddress='#'+back;
    }
    if(!modal.open)returnAddress=lastAddress||'#home';
    openPage(directLesson?'lessons':id);
    if(directLesson)keyPanel(Number(id.slice(-1)),true);
    return
 }
 lastAddress=location.href||location.hash;
 if(handleRoute(id))return;
 if(modal.open)modal.close();
 if(!id||id==='su-25'){toStage();switchMode(0);return}
 if(layout.includes(id)){toStage();switchMode(layout.indexOf(id));return}
 if(['about','weapons','sensors','threats','family'].includes(id)){jump('#'+id);return}
 if(/^item-(\d|1\d|2[0-2])$/.test(id)){toStage();displayMode(0);view?.exhibit(+id.slice(5));return}
 if(id.startsWith('unit-')&&Object.hasOwn(guide,id.slice(5))){
    let key=id.slice(5);toStage();switchMode(['fuel','lines','avionics','engine','rotor','spo','seat'].includes(key)?3:0);view?.focus(key)
 }
}
function closeModal(){
 if(modal.open)modal.close();
 history.replaceState(null,'',returnAddress||location.pathname);
}
function command(e){
 let b=e.target.closest('button,a');if(!b)return;
 let d=b.dataset;
 if(b.tagName==='A'&&b.getAttribute('href')?.startsWith('#')){
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    e.preventDefault();if(!modal.open)returnAddress=location.href;
    go(b.hash.slice(1));return
 }
 if('practiceLoad' in d){
    returnAddress=location.href;
    let id=kit[slot];if(id<0||id===20)return;
    openPage('lessons');keyPanel(forStore(id),true,id);return
 }
 if(d.go||d.term){if(!modal.open)returnAddress=location.href;go(d.go||d.term);return}
 if('solo' in d&&view){
   const on=view.separate();b.setAttribute('aria-pressed',String(on));
   b.textContent=on?'Показать в сборе':'Осмотреть отдельно';return
 }
 if(d.mech&&view){
   const on=view.toggle(d.mech);all('[data-mech="'+d.mech+'"]').forEach(x=>x.setAttribute('aria-pressed',on));return
 }
 if(d.modeJump){go(modelHash(layout[+d.modeJump]));return}
 if('recoil' in d){view?.fire();return}
 if('engine' in d){go('unit-engine');return}
 if(d.part){go('unit-'+d.part);return}
 if('versus' in d){
    const select=$('#alternative');select.value=d.versus;select.onchange();
    select.scrollIntoView({block:'center',behavior:'smooth'});select.focus({preventScroll:true});return
 }
 if('view' in d){go('item-'+d.view);return}
 if('edit' in d){slot=+d.edit;view?.reset();loadUI();go('weapons');return}
 if('signal' in d)signal(+d.signal);
 if('slot' in d){slot=+d.slot;loadUI()}
 if('preset' in d){preset=+d.preset;kit=[...sets[preset][1]];slot=[4,2,0,4][preset];modified=false;loadUI();view?.stores(kit)}
 if('showLoad' in d){go('paint');return}
 if('demo' in d)keyPanel(+d.demo,true,Number(d.payload??-1));
 if('train' in d){if(!modal.open){returnAddress=location.href;openPage('lessons')}keyPanel(+d.train,false,Number(d.payload??-1))}
 if(d.press)press(d.press);
 if(modes.includes(b))go(modelHash(layout[modes.indexOf(b)]));
 switch(b.id){
 case 'search':returnAddress=location.href;go('search');break;
 case 'menuBtn':b.setAttribute('aria-expanded',$('#menu').classList.toggle('open'));break;
 case 'mechBtn':setMech(drawer.hidden);break;
 case 'how':returnAddress=location.href;go('help');break;
 case 'full':
   if(document.fullscreenElement)document.exitFullscreen();
   else if(stage.requestFullscreen)stage.requestFullscreen().catch(()=>stage.classList.toggle('enlarged'));
   else stage.classList.toggle('enlarged');break;
 case 'home':view?.reset();break;
 case 'plus':view?.zoom(1.3);break;
 case 'minus':view?.zoom(1/1.3);break;
 case 'labels':b.setAttribute('aria-pressed',view?.labels());break;
 case 'under':view?.under();break;
 case 'dismiss':closeModal();break
 }
}
document.addEventListener('click',e=>{
 if(!drawer.hidden&&!e.target.closest('#mechanisms,#mechBtn'))setMech(false);
 if(e.target===modal){closeModal();return}
 command(e)
});
modal.oncancel=e=>{e.preventDefault();closeModal()};
modal.onclose=()=>{clearTimeout(timer);lesson=-1};
document.addEventListener('keydown',e=>{
 if(!$('#game').hidden)return;
 if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT'||e.metaKey||(e.ctrlKey&&e.key!=='Control'))return;
 if(e.key==='Escape'&&!modal.open){setMech(false);stage.classList.remove('enlarged');view?.reset();return}
 if(e.key==='/'&&!modal.open){e.preventDefault();$('#search').click();return}
 if(modal.open&&lesson>=0&&!demo&&!e.repeat){
    const val=({Space:'Пробел',ControlLeft:'Ctrl',ControlRight:'Ctrl'})[e.code]||(/^Key[A-Z]$/.test(e.code)?e.code.slice(3):e.key.toUpperCase());
    if(Object.hasOwn(keys,val)){e.preventDefault();press(val)}
 }
});
document.addEventListener('mousedown',e=>{
 if(modal.open&&lesson>=0&&!demo&&(e.button>0||e.target.closest('#practice'))){
   e.preventDefault();press(e.altKey&&e.button===1?'Alt + Колесо':({0:'ЛКМ',3:'Мышь 4',4:'Мышь 5'})[e.button])
 }
});
window.addEventListener('hashchange',route);
window.addEventListener('resize',()=>{if(innerWidth>750)$('#menu').classList.remove('open')});
