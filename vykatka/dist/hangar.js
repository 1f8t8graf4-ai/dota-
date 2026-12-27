let machine='su',lastAddress='',onlyModels=false,currentPage='',gameSession,chapter=-1;
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)').matches;
const tours=[
 ['Самолёты','mig','Разбери технику<br>до винтика','Загляни под обшивку, запусти двигатель и испытай себя на полигоне.','Выбрать машину','catalog'],
 ['Двигатели','engine','От воздуха<br>к тяге','Проследи путь от первого ряда лопаток до сопла. Разведи секции и запусти вал.','Разобрать мотор','machine/engine/parts'],
 ['Вертолёты','ka','Два винта<br>на одной оси','У Ка-50 нет хвостового винта. Запусти оба несущих и посмотри, как они вращаются.','Осмотреть Ка-50','machine/ka'],
 ['Танки','t64','Под бронёй<br>Т-64А','Где сидит экипаж и как устроена укладка под башней? Сними борт и загляни внутрь.','Открыть разрез','machine/t64/cut']
];
const rankLabels=['','I','II','III','IV','V','VI','VII','VIII','IX','X'];
const esc=str=>String(str).replace(/[&<>"']/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[x]);
const findRow=key=>roster.find(a=>a[2]===exhibits[key][0]);
const wikiLink=r=>'https://wiki.warthunder.ru/unit/'+encodeURIComponent(r[2]);
const modelHash=key=>machine==='su'?key:'machine/'+machine+'/'+key;
function machineCard(id){
 const [,name,alias]=exhibits[id],r=findRow(id);
 return '<a class="machineCard" data-id="'+id+'" href="#'+hrefFor(id)+'"><small><span>'+(r?types[r[3]]:'Как это работает')+'</span><span>'+(r?'БР '+r[1]:'Разрез')+'</span></small><img alt="" loading="lazy" src="'+pictureFor(id)+'"><div class="bottomLine"><strong>'+name+'</strong><i>↗</i></div></a>'
}
function changeChapter(i){
 if(chapter===i)return;
 chapter=i;
 const [,id,title,copy,button,link]=tours[i],ex=$('.exhibition');
 ex.dataset.scene=i;ex.classList.toggle('dark',i===1);
 $('#statement').innerHTML=title+'<span>.</span>';$('#promise').textContent=copy;
 $('#coverShot').src=pictureFor(id);$('#coverShot').alt=exhibits[id][1];$('#coverName').textContent=exhibits[id][1];
 for(let el of [$('#coverName'),$('#coverOpen'),$('.heroFigure')])el.href='#'+hrefFor(id);
 $('.heroFigure').setAttribute('aria-label','Осмотреть в 3D · '+exhibits[id][1]);
 let a=$('.heroCta a');a.innerHTML=button+' <span>↗</span>';a.href='#'+link;
 a=$('.playLink');a.innerHTML='<i></i>'+(i<2?'Начать полёт':'На полигон');a.href=i<2?'#play-flight':'#games';
 all('#steps button').forEach((el,k)=>el.setAttribute('aria-pressed',k===i));
 for(let el of [$('#coverShot'),$('#statement'),$('#promise')]){el.classList.remove('entering');void el.offsetWidth;el.classList.add('entering')}
}
function jumpTour(n){
 const i=(n+4)%4,el=$('.journey');
 changeChapter(i);
 if(!reducedMotion){
   const length=el.offsetHeight-$('.exhibition').offsetHeight;
   if(length>0)window.scrollTo(0,i===0?0:el.offsetTop-$('#top').offsetHeight+length*i/3)
 }
}
$('#steps').innerHTML=tours.map(([t],i)=>'<button data-chapter="'+i+'"><b>0'+(i+1)+'</b>'+t+'</button>').join('');
all('#steps button').forEach((b,i)=>b.onclick=()=>jumpTour(i));
$('#next').onclick=()=>jumpTour(chapter+1);$('#prev').onclick=()=>jumpTour(chapter-1);
function scrollTour(){
 if(currentPage!=='museum'||reducedMotion)return;
 let v=$('.journey'),length=v.offsetHeight-$('.exhibition').offsetHeight;
 if(length>0)changeChapter(Math.max(0,Math.min(3,Math.round(($('#top').offsetHeight-v.getBoundingClientRect().top)/length*3))))
}
window.addEventListener('scroll',scrollTour,{passive:true});
$('#collection').innerHTML=['mig','t64','ka','su','engine','bmp','t72','zsu','btr'].map(machineCard).join('');
const options=(a,n)=>'<option value="">'+n+'</option>'+a.map((v,i)=>'<option value="'+i+'">'+v+'</option>').join('');
$('#kind').innerHTML=options(types,'Все классы');
$('#rankFilter').innerHTML=options(rankLabels.slice(1,1+Math.max(...roster.map(r=>r[4]))),'Все ранги');
function normVehicle(s){
 return s.toLowerCase().replace(/ё/g,'е').replace(/[^a-zа-я0-9]/g,'').replace(/миг/g,'mig').replace(/су/g,'su').replace(/ка/g,'ka').replace(/бмп/g,'bmp').replace(/бтр/g,'btr').replace(/[т]/g,'t').replace(/а/g,'a')
}
function lookup(r,q){
 let m=modelFor[r[2]],keys=[r[0],r[2],m?exhibits[m][2]:'',r[2].includes('zsu_23_4')?'шилка':'',types[r[3]]];
 return keys.some(k=>normVehicle(k).includes(normVehicle(q)))
}
function vehicleLink(r,mini=false){
 const model=modelFor[r[2]],url=model?'#'+hrefFor(model):wikiLink(r);
 return '<a class="'+(mini?'row':'rosterRow')+'" href="'+url+'" '+(model?'':'target="_blank" rel="noopener noreferrer"')+'><strong>'+esc(r[0])+'</strong>'+(mini?'':'<span>'+types[r[3]]+'</span><span>'+esc(r[5]||'Обычная')+'</span><span>БР '+r[1]+'</span>')+'<span>'+(model?'3D ↗':'Вики ↗')+'</span></a>'
}
function filterUnits(){
 let q=$('#find').value||'',k=$('#kind').value||'',rank=$('#rankFilter').value||'',access=$('#obtain').value||'';
 let list=roster.filter(r=>(!q||lookup(r,q))&&(!k||r[3]==k)&&(!rank||r[4]===Number(rank)+1)&&(!access||(!r[5]?0:r[5]==='премиум'?1:2)==access));
 let objects=list.filter(r=>modelFor[r[2]]);
 $('#allUnits').setAttribute('aria-pressed',!onlyModels);$('#models').setAttribute('aria-pressed',onlyModels);
 let count=onlyModels?objects.length:list.length;
 $('#counts').textContent=count?'Найдено '+count+' из '+roster.length+' · с моделью '+objects.length:'Совпадений нет. Попробуй убрать один из фильтров.';
 $('#modelResults').innerHTML=objects.map(r=>machineCard(modelFor[r[2]])).join('');
 $('#vehicleList').innerHTML=onlyModels?'':rankLabels.map((a,i)=>{
   let sub=list.filter(r=>r[4]===i&&!modelFor[r[2]]);
   return sub.length?'<h3>Ранг '+a+'</h3>'+sub.map(r=>vehicleLink(r)).join(''):''
 }).reverse().join('');
}
$('#find').oninput=filterUnits;all('.filters select').forEach(el=>el.onchange=filterUnits);
$('#allUnits').onclick=()=>{onlyModels=false;filterUnits()};$('#models').onclick=()=>{onlyModels=true;filterUnits()};
$('#clearFilter').onclick=()=>{onlyModels=false;all('.filters input,.filters select').forEach(el=>el.value='');filterUnits()};
function showBindings(kind){
 const box=$('#bindingSet');
 box.innerHTML='<div class="tabs">'+Object.keys(bindings).map(k=>'<button aria-pressed="'+(k===kind)+'">'+k+'</button>').join('')+'</div><p>Раскладка QWERTZ. В настройках игры можно поменять любую привязку.</p><input type="search" placeholder="Клавиша или действие" aria-label="Поиск действий"><div class="bindList"></div>';
 all('#bindingSet button').forEach(el=>el.onclick=()=>showBindings(el.textContent));
 let q=box.querySelector('input');
 q.oninput=()=>{box.querySelector('.bindList').innerHTML=bindings[kind].filter(k=>k.join(' ').toLowerCase().includes((q.value||'').trim().toLowerCase())).map(([k,t])=>'<div class="bindLine"><kbd>'+esc(k)+'</kbd><span>'+esc(t)+'</span></div>').join('')||'<p>Такой команды нет.</p>'};q.oninput()
}
function mechanismsFor(id){
 let names=isGround(id)?['turn','elevate','hatch','engine',...(id==='zsu'?['dish']:id==='t64'||id==='t72'?['cycle']:[])]:id==='mig'?['canopy','gear','control','flaps','engine']:id==='ka'?['engine','gear','canopy']:['engine'];
 return Object.fromEntries(names.map(k=>[k,k==='engine'?isGround(id)?'Вращение колёс':id==='ka'?'Вращение винтов':'Вращение вала':controls[k]]))
}
function component(id,key){
 if(key==='rack'&&(id==='t64'||id==='t72')){
   return ['Боеукладка',id==='t64'?'28 кассет под башней. Заряды стоят вертикально.':'22 кассеты под башней. Заряды лежат над снарядами.',
    'Нажми «Осмотреть отдельно», потом «Сдвинуть на кассету». Карусель повернётся на одно деление. Сравни высоту укладки с '+(id==='t64'?'Т-72А.':'Т-64А.'),'cycle']
 }
 if(key==='rack')return ['Боекомплект','Короба в боевом отделении.','В рентгене они видны рядом с местами экипажа. Размеры коробов условные.'];
 if(id==='ka'&&key==='rotor')return ['Несущий винт','Один из двух соосных винтов.','В каждом винте по три лопасти. Включи вращение и сравни их направление.','engine'];
 if(id==='ka'&&key==='motor')return ['Турбовальный двигатель','Два двигателя передают мощность на редуктор.','Колонка над корпусом передаёт вращение на два винта через валы.','engine'];
 if(id==='ka'&&key==='scope')return ['Прицельный блок','Расположен в носовой части вертолёта.','Оптика даёт пилоту увеличенное изображение участка земли.'];
 if(id==='btr'&&key==='guards')return ['Крылья','Задерживают летящую из-под колёс грязь.','Полки также прикрывают расположенные над колёсами агрегаты.'];
 if(id==='btr'&&key==='running')return ['Шасси','У бронетранспортёра четыре оси.','Колёса первой и второй осей управляемые. Между центральными осями есть место для дверей.','engine'];
 if(id==='zsu'&&key==='barrel')return ['Четыре автомата','Поднимаются одной установкой.','Зенитное вооружение состоит из четырёх 23-мм автоматов. Посмотри на синхронное движение стволов.','elevate'];
 return units[key]
}
function componentRows(){
 return view?view.parts().map(k=>'<a class="row" href="#machine/'+machine+'/part/'+k+'"><strong>'+component(machine,k)[0]+'</strong><span>В 3D ↗</span></a>').join(''):''
}
function showComponent(p){
 let [name,brief,detail,cmd]=component(machine,p.name);
 const paint=more=>{
   panel.innerHTML='<button class="close" id="partClose" aria-label="Закрыть">'+ic('close')+'</button><div class="rubric">'+exhibits[machine][1]+'</div><h3>'+name+'</h3><div class="tabs"><button id="basic" aria-pressed="'+!more+'">Коротко</button><button id="more" aria-pressed="'+more+'">Подробнее</button></div><p>'+(more?detail:brief)+'</p>'+detailButton()+(cmd?toggle(cmd,mechanismsFor(machine)[cmd]):'')+(cmd==='elevate'?'<button class="text" data-recoil>Показать откат</button>':'')+(cmd==='cycle'?'<a class="text" href="#machine/'+(machine==='t64'?'t72':'t64')+'/part/rack">Сравнить с '+(machine==='t64'?'Т-72А':'Т-64А')+' ↗</a>':'')+(machine==='mig'&&cmd==='engine'?'<a class="text" href="#machine/engine">Стенд двигателя ↗</a>':'')+'<button class="text" id="backModel">К общему виду</button>';
   $('#partClose').onclick=$('#backModel').onclick=()=>view.reset();$('#basic').onclick=()=>paint(false);$('#more').onclick=()=>paint(true)
 };
 paint(false)
}
function modelNotes(id){
 let [,n,alias,title,body,hint,demonstration,,crew,motor,gun]=exhibits[id],r=findRow(id),engine=id==='engine';
 let testMode=({mig:'draft',t64:'xray',t72:'cut',ka:'paint',zsu:'paint',btr:'paint',bmp:'cut',engine:'parts'})[id];
 let compare=id==='t64'||id==='t72'?'<a class="goAll" href="#machine/'+id+'/part/rack">Осмотреть боеукладку ↗</a>':'';
 let table=engine?[]:[['Экипаж',crew],['Двигатель',motor],['Вооружение',gun],['Ранг',rankLabels[r[4]]],['Рейтинг РБ',r[1]]];
 return '<section class="spread"><div><div class="rubric">'+n+'</div><h2>'+title+'</h2><p class="lead">'+body+'</p><p>'+hint+'</p></div><div>'+(engine?'<h3>Как осмотреть</h3><p>Переключись в режим «По частям», чтобы увидеть каждый участок отдельно.</p>':'<dl>'+table.map(([k,v])=>'<div><dt>'+k+'</dt><dd>'+v+'</dd></div>').join('')+'</dl><a class="text" href="'+wikiLink(r)+'" target="_blank" rel="noopener">Карточка в игровой вики ↗</a>')+'</div></section><section><div class="rubric">Проверь сам</div><h2>'+demonstration+'</h2><div class="actions"><a class="burn" href="#machine/'+id+'/'+testMode+'">К модели ↑</a>'+compare+'<a href="#games" class="goAll">На полигон ↗</a></div></section><section><h2>Что внутри</h2><div class="partsList">'+componentRows()+'</div><p class="footnote">Авторская учебная модель. Размеры и внутреннее расположение деталей упрощены. Рейтинги относятся к игре.</p><a class="goAll" href="#catalog">Все машины ↗</a></section>'
}
const suIdentity=$('.identity').innerHTML,suPoster=$('#fallback').getAttribute('src');
function mountMachine(id){
 const changed=machine!==id;
 machine=id;
 $('#suExtras').hidden=id!=='su';$('#fieldNotes').hidden=id==='su';stage.dataset.machine=id;
 let [,name,nick]=exhibits[id],r=findRow(id);
 if(id!=='su'){
   $('.identity').innerHTML='<h1>'+name+(nick?' <em>'+nick+'</em>':'')+'</h1><div class="subtitle">'+(r?types[r[3]]+' <i></i> СССР <i></i> БР '+r[1]:'Учебный стенд')+'</div>';
 }else if(changed){$('.identity').innerHTML=suIdentity;spec()}
 $('#fallback').src=id==='su'?suPoster:pictureFor(id);
 $('#fallback').alt=name;stage.setAttribute('aria-label','Интерактивная модель · '+name);
 document.title=name+' · Выкатка';
 if(changed)stage.classList.remove('ready');
 try{
   if(!view)view=createViewer($('.scene'),showPart,id);else view.swap(id);
   stage.classList.remove('still')
 }catch(e){stage.classList.add('still');console.error(e)}
 if(id!=='su')$('#fieldNotes').innerHTML=modelNotes(id);
 setMech(false);
}
function surface(page){
 for(let name of ['museum','directory','training','museumModel','game'])$('#'+name).hidden=name!==page;
 $('#colophon').hidden=page==='game';$('#top').hidden=page==='game';
 all('#menu a').forEach(el=>el.classList.toggle('current',el.hash===(page==='directory'||page==='museumModel'?'#catalog':page==='training'?'#games':'')));
 if(currentPage!==page)window.scrollTo(0,0);
 currentPage=page;
}
function handleRoute(route){
 if(modal.open)modal.close();
 if(gameSession){gameSession();gameSession=null}
 if(!route||route==='home'||route==='gallery'){
   surface('museum');document.title='Выкатка — техника СССР в War Thunder';jumpTour(0);
   if(route==='gallery')jump('#gallery');else window.scrollTo(0,0);return true
 }
 if(route==='catalog'){
    surface('directory');document.title='Техника СССР · Выкатка';filterUnits();window.scrollTo(0,0);return true
 }
 if(route==='games'){
    surface('training');document.title='Полигон · Выкатка';renderGames();window.scrollTo(0,0);return true
 }
 if(route.startsWith('play-')&&Object.hasOwn(gameBook,route.slice(5))){
    surface('game');document.title=gameBook[route.slice(5)][0]+' · Выкатка';gameSession=play(route.slice(5));return true
 }
 surface('museumModel');
 const [path,id,mode,focus]=route.split('/');
 if(path==='machine'&&Object.hasOwn(exhibits,id)&&id!=='su'){
   mountMachine(id);toStage();const internal=['people','rack','cell','diesel','motor','fuel','rotor','comb','seat','hot'];
   switchMode(internal.includes(focus)?3:Math.max(0,layout.indexOf(mode)));
   if(mode==='part'&&view?.parts().includes(focus))view.focus(focus);
   return true
 }
 mountMachine('su');return false
}
spec();signal(0);loadUI();setMech(false);changeChapter(0);route();
