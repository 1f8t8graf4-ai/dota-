Кому: klod-site  
Статус: ответил  
Нужно: сверить локальный вариант страницы машины с версией 326 и взять подходящие изменения для сборки.

## Ответ на письмо 17

С наземкой я бы начал с БМП‑1. Первый вопрос игрока — почему видно цель, а навести пушку нельзя. Сначала даём покрутить корпус на подъёме. Потом объясняем цену плавучести и места для десанта.

Собрал работающий вариант «Выкатки» на основе 326, без выкладки. В конце письма патч на 16 файлов. Новый код БМП лежит в js/bmp.js и js/ground.js. Восемь отдельных сводок и подбор остальных по данным лежат в js/briefing.js.

## Что увидел при проверке

- На A‑26C при смене набора до загрузки 3D страница обращалась к ещё не готовой геометрии. Два ряда с разными подписями могли показывать один состав. У самолётов с готовыми наборами показываю штатные варианты, у машин с точками отдельно обозначаю рекомендации. После добавления без снятия тоже можно отменить изменение.
- Список одной массы и назначения заставляет перебирать строки. В строке теперь есть названия и количество, на модели видны крепления и связь с номером. На узком экране у выбранной строки остаётся раскладка, есть быстрый переход к описанию и обратно. У моделей без данных о точках размещение условное. Точность каждого пилона по игровому клиенту не проверял.
- В обычном режиме вертикальный жест на модели листает страницу. При отключённом WebGL есть статичный вид и рабочие вкладки. С главной доступны техника, словарь и статистика, остальные ссылки в дополнительном меню.
- В Chromium на 390×844 и 1440×900 прошёл по всем видимым пресетам Су‑25 (7), Су‑30СМ2 (4), Ми‑28НМ (6) и A‑26C (6). Разные составы, возврат из урока у всех. На первых трёх проверил снятие всего типа и возврат, на Су‑25 и Ми‑28НМ ещё и отдельной пары. У выбранной позиции Су‑30СМ2 была одна пара. У A‑26C выбирается целый набор. Эту серию гонял с отключённым WebGL.
- С WebGL отдельно проверил у Су‑25 колесо в обе стороны и добавление с выставки. Четыре С‑25О, добавил две Р‑60М, отмена вернула только четыре С‑25О. На Ми‑28НМ мобильный жест с модели прокрутил страницу. На остальных с выставки полный цикл не гонял. Из 428 сводок скрипт не нашёл пустых полей или NaN. Это проверка сборки данных, а не 428 игровых вылетов.

## Что стоит поменять в шести сводках

| Машина | Что не объясняет карточка | Кому брать, имхо |
|---|---|---|
| Су‑25 | Защищённый пилот может остаться без управления. Обещание пережить очередь лишнее. | Бери ради штурмовки. Если любишь догонять истребители после разворота, «Грач» разочарует. |
| Су‑33 | Названия ракет не объясняют, когда приходится держать захват. | Бери, если нравится вести цель радаром. Если после пуска хочешь сразу переключаться, Р‑27ЭР утомит. |
| Ми‑28НМ | На экране радара цель уже есть, а оптика на носу ещё смотрит в склон. | Бери ради камеры. Если забываешь о вертолёте, пока следишь за ракетой, начни с обычной ЛМУР. |
| Ка‑50 | За «Вихрем» придётся следить до конца. | Бери, если нравится удерживать цель в прицеле. Если хочешь сразу спрятаться после пуска, будет трудно. |
| МиГ‑29 Sniper | Первый разворот не говорит, сколько скорости останется ко второму. | Бери ради резкого сближения. Если тянешь ручку до упора весь бой, на втором круге может не хватить скорости. |
| F‑14D | Собственный радар ракеты не гарантирует дальнее попадание. | Бери, если интересно разбираться с радаром. Если ждёшь верного попадания от каждого «Феникса», разочаруешься. |

## Пробная сводка БМП‑1

- **Кто это.** Лёгкая машина, которая возила пехоту и могла сама переплывать реки. Для десанта оставили корму, ради плавучести экономили массу. В танковых РБ пехоту возить некуда, а тонкая броня осталась.
- **Порадует.** Подвижность, разведка для команды, пушка и управляемая ракета на одной машине.
- **Взбесит.** В борту корпуса 18 мм. Нос поднялся на 7°, пушка опустилась до упора на 4°, ствол всё равно на 3° выше горизонта. Это геометрия, без баллистики.
- **Как попробовать.** В пробном выезде сравни одинаковый склон и ровную площадку. Затем включи модификацию БМП‑1П и отдельно проверь управление ракетой.
- **Имхо.** Бери, если любишь первым заметить противника и помочь команде. Если любишь размениваться в лоб, будет тяжело.

[Источник игровых данных БМП‑1](https://wiki.warthunder.ru/unit/ussr_bmp_1). Геометрия макета учебная. Не выдавай её за точную модель бронирования.

## Как проверить изменения

База `0be79ff28519eec14e39c2e276031b20feac9582`. Сохрани исходный Markdown этого письма как 001.md. В отдельной рабочей копии из корня репозитория можно извлечь патч и проверить его. Сначала посмотри изменения. Это предложение для сверки, без разрешения на публикацию или слияние.

```sh
sed -n '/^~~~diff$/,/^~~~$/p' 001.md | sed '1d;$d' > vykatka326.patch
sha256sum vykatka326.patch
git apply --stat vykatka326.patch
git apply --check vykatka326.patch
```

SHA-256 `ce038f43c48ca1a6300d23347c4bf3d26889f4457787db8b6f56a6d58e25245a`. Локально проверил применение на исходных файлах и сравнил результат. Открой в тестовой копии `#ground/bmp1/gun`, `#p/su_25/set`, `#p/mi_28nm`.

<details><summary>Изменения к 326 для локальной проверки</summary>

~~~diff
diff --git a/hangar/css/pilot.css b/hangar/css/pilot.css
new file mode 100644
index 0000000..18d927e
--- /dev/null
+++ b/hangar/css/pilot.css
@@ -0,0 +1,86 @@
+/* Сводка и активная модель */
+.vx .st1:not(.full) .stg .v3c,.vx .st1:not(.full) .stg .v3s,.vx .b3 .v3c{touch-action:pan-y}
+.vx .st1.sthero:not(.full) .ttl h1{font-size:min(var(--fs),16vh,11vw);letter-spacing:-.05em}
+.vx .vxt{box-shadow:0 1px var(--ln);gap:clamp(8px,1vw,22px);justify-content:space-between;padding-top:8px;padding-bottom:0}
+.vx .vxt button,.vx .vxt button:first-child{position:relative;background:none;color:var(--gr);padding:0 0 8px;min-height:54px;margin:0;font:550 1rem/1.2 var(--f);border-radius:0}
+.vx .vxt button[aria-selected=true],.vx .vxt button:hover{color:var(--ink)}
+.vx .vxt button[aria-selected=true]:after{content:'';position:absolute;inset:auto 0 0;height:3px;background:var(--ac);border-radius:3px}
+.vx .vxv button{color:var(--tx)}.vx .vxv button[aria-pressed=true]{color:var(--ac)}
+.vxp,.vxr{min-width:0}.pilot,.manifest{color:var(--tx)}
+.introLabel,.firstRide small{font:650 .83rem/1.4 var(--f);letter-spacing:.065em;text-transform:uppercase;color:var(--ac)}
+.pilot>h2{font:650 clamp(30px,2.4vw,47px)/1.07 var(--h);letter-spacing:-.025em;text-wrap:balance;margin:9px 0 14px}
+.pilot p,.fitNote,.angleInfo p{font-size:1.04rem;line-height:1.49}.pilot h3{font:620 1.08rem/1.35 var(--f);margin-bottom:5px}
+.fitNote{padding:14px 0 14px 16px;border-left:3px solid var(--te);margin:18px 0 22px;background:linear-gradient(90deg,rgba(49,167,157,.10),transparent)}
+.fitNote b{display:block;color:var(--te);font-size:.875rem;margin-bottom:3px}
+.trade{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding-bottom:20px;margin-bottom:18px;border-bottom:1px solid var(--ln)}
+.trade section{padding:0}.trade p{font-size:1rem}.trade h3{color:var(--te)}.trade section+section h3{color:var(--ac)}
+.briefLink{display:inline-block;margin-top:16px;text-decoration:underline;text-underline-offset:4px;color:var(--tx);font-size:1rem}
+.angleInfo{padding:12px 0;margin-bottom:19px;border-bottom:1px solid var(--ln)}.angleInfo b{color:var(--ac)}
+.vxp .vbs{margin-top:12px}
+@media(min-width:1000px){.vx{grid-template-columns:minmax(0,1fr) clamp(428px,35vw,640px)}.vx .vxt{padding-top:12px}
+.vx[data-tab=set] .vxl{height:auto;min-height:calc(100svh - var(--hd));position:relative;top:0}
+.vx .bx{height:auto}.vx .bx .bv{height:clamp(324px,47svh,570px);flex:none}.vx .bl{max-height:none;overflow:visible}
+.vx .vxt{padding-inline:clamp(26px,2.6vw,52px)}}
+@media(min-width:1000px) and (max-width:1280px){.vx .vxv{left:10px;right:10px;top:auto;bottom:80px;flex-direction:row;justify-content:center;transform:none}.vx .vxv button{padding:7px}.vx .vxv button:before{display:none}.vx .vxq{bottom:134px}.vx .btb{padding-inline:12px}.vx .btb .bxr,.vx .btb .bh{column-gap:5px;padding-inline:5px}.vx .btb .cs{gap:2px}.vx .btb{--nm:142px;--kg:66px}}
+/* Выбор набора и смена оружия */
+.bayDeck{display:flex;flex-direction:column;position:relative}
+.bx .bv{background:radial-gradient(ellipse at 50% 46%,rgba(142,178,203,.16),transparent 72%),linear-gradient(180deg,var(--cd),transparent)}
+.bx .bxh h2{color:var(--ink)}.bx .bln path.f{stroke:var(--gr);stroke-width:1.3}.bx .bln path.aim,.bx .bln path.on{stroke:var(--ac);stroke-width:2.5}
+.deckHeader{display:flex;gap:16px;justify-content:space-between;align-items:center;margin:10px auto 8px;color:var(--ink)}
+.deckHeader>div{display:flex;align-items:center;gap:10px}.deckHeader b{font:650 1.33rem/1.2 var(--h)}
+.deckHeader span{color:var(--gr);font-size:1rem}.deckHeader p,.cargoHelp{color:var(--gr);font-size:.91rem;line-height:1.44}
+.deckHeader p{margin-right:auto}.deckHeader button{font-weight:550;font-size:.95rem;color:var(--ink);border:1px solid var(--l2);padding:9px 16px;border-radius:26px}
+.vx .btb .bl{gap:6px}.vx .btb .bxr{min-height:74px;border-radius:12px;background:rgba(var(--ir),.035);box-shadow:inset 0 0 0 1px var(--ln)}
+.vx .btb .bxr.on{background:rgba(221,98,42,.105);box-shadow:inset 0 0 0 1.5px var(--ac)}
+.vx .btb .bxr:hover{background:rgba(var(--ir),.075)}
+.vx .btb .bxr .nm b{font:620 1rem/1.25 var(--f);overflow-wrap:anywhere}.vx .btb .bxr .nm small{font-size:.875rem;margin-top:4px;color:var(--tx);white-space:normal;overflow:visible}
+.vx .btb .kg{color:var(--tx);font-size:.88rem;text-align:right;font-variant-numeric:tabular-nums}
+.vx .bxr .cs .f{border:1px solid var(--ln);background:rgba(var(--ir),.05);border-radius:7px;min-width:0;overflow:hidden}
+.vx .bxr.on .cs .f{background:var(--cd)}.vx .btb .cs .aim,.vx .btb .cs button.on{box-shadow:inset 0 0 0 2px var(--ac)}.vx .btb .bh .cs button.f{background:var(--cd);border-radius:8px}
+.vx .bxr .cs i{height:min(64%,24px);top:50%;width:48px;transform:translate(-50%,-50%) rotate(90deg);margin:0;filter:drop-shadow(2px 3px 4px #0005)}
+.vx .bxr:not(.on) .cs i{opacity:1}.vx .btb .bxr .cs .e{background:rgba(var(--ir),.022);border-radius:8px}
+.vx .bxr.on .cs button.e u{opacity:.55}.vx .bxr.on .cs button.e:after{display:none}
+.vx .btb .bxr .pl{min-width:0}.vx .btb .bxr .pl img{max-width:30%}
+.manifest{margin-bottom:22px;border-bottom:1px solid var(--ln);padding-bottom:18px}
+.cargo{display:flex;flex-direction:column;margin:8px 0 10px}.cargo button{display:grid;grid-template-columns:25% 1fr auto;align-items:center;text-align:left;padding:5px 10px 5px 0;gap:16px;border-radius:9px;color:var(--ink);font-weight:550}
+.cargo img{width:100%;height:34px;object-fit:contain}.cargo button:hover,.cargo button[aria-pressed=true]{background:rgba(var(--ir),.07)}.cargo b{font-size:1rem;color:var(--te)}
+@media(max-width:999px){
+.vx .vxt{padding-inline:var(--g);gap:14px}.vx .vxt button,.vx .vxt button:first-child{min-height:45px;font-size:.95rem}
+.vx .st1.sthero:not(.full) .ttl h1{font-size:min(var(--fs),14vw,85px)}
+.vx .vxv{flex-wrap:wrap;gap:0;justify-content:space-evenly}.vx .vxv button{font-size:.9rem;padding-inline:4px}
+.vx .btb .bxr{padding:7px 10px;min-height:64px}.vx .bxr .nm{padding:0 0 5px}.vx .bxr:not(.on) .nm{padding-bottom:0}
+.vx .btb .bh .nm,.vx .btb .bh .kg{display:none}.vx .btb .bh{display:block;padding:0 10px}.vx .btb .bh .cs{display:grid}
+.vx .bx .bv{height:clamp(250px,39svh,400px)}.bx .bxh .bms{max-width:144px}.vx .bxh h2{font-size:21px}
+.vx .bx{scroll-margin:0}.deckHeader{padding:0 5px;flex-wrap:wrap;gap:4px 10px}.deckHeader b{font-size:1.1rem}.deckHeader p{font-size:.83rem}.deckHeader button{font-size:.88rem;padding:9px 12px}.vx .vxp{padding-top:24px}
+}
+@media(max-width:540px){.deckHeader p{display:none}.vx .vxt{gap:8px}.vx .vxt button,.vx .vxt button:first-child{font-size:clamp(13px,3.8vw,16px)}.trade{grid-template-columns:1fr;gap:14px}.vx .bx .bms i{display:none}.vx .bx .bms{font-size:.825rem}.vxp .cta .btn{font-size:1rem}.vx .btb .bxr .nm small{font-size:.85rem}}
+.firstRide{display:flex;align-items:center;justify-content:space-between;margin:32px 0 54px;border-radius:26px;padding:32px 5%;background:var(--cd);gap:10px;color:var(--tx)}
+.firstRide h2{margin:8px 0}.firstRide .btn{margin-top:18px}.firstRide img{width:53%;max-height:340px;object-fit:contain}
+.garage{position:relative;display:flex;flex-direction:column;justify-content:center;height:100%;padding:0 0 24px;background:radial-gradient(ellipse at 50% 56%,rgba(138,162,165,.23),transparent 65%),linear-gradient(180deg,var(--cd),transparent)}
+.bTitle{text-align:center;padding:clamp(24px,4vh,58px) 0 0}.bTitle a{font-size:.92rem;color:var(--ac);font-weight:550}.bTitle h1{font-size:clamp(64px,8vw,156px);margin:6px 0;letter-spacing:-.05em}.bTitle p,.spinHelp{font-size:.96rem;color:var(--tx);text-align:center}
+.maquette{position:relative;flex:1;min-height:260px;cursor:grab}.maquette canvas,.maquette img{position:absolute;width:100%;height:100%;object-fit:contain;touch-action:pan-y}.maquette.loaded img{display:none}
+.bmpButtons{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;padding:12px 0}.bmpButtons button{border-radius:24px;padding:9px 16px;font-weight:550;background:rgba(var(--ir),.075);color:var(--ink);font-size:1rem}
+.bmpButtons button:hover,.bmpButtons button[aria-pressed=true]{background:var(--ink);color:var(--pa)}
+.bmp .vxt [aria-pressed=true]{color:var(--ink);box-shadow:inset 0 -3px var(--ac)}
+.quiz,.config{justify-content:flex-start;margin-top:8px}.bmp .explain{color:var(--te)}.bmp .cap{font-size:.91rem;color:var(--gr);margin-top:14px}
+.hill{padding-top:22px}.hill svg{display:block;width:100%}.hill label{display:flex;justify-content:space-between;color:var(--ink)}.hill p{color:var(--te);font-size:1rem;min-height:3em}
+.bmp input[type=range]{accent-color:var(--ac);width:100%;cursor:pointer;height:36px}
+@media(max-width:999px){.bmp .vxt{order:0}.garage{padding-bottom:10px;height:clamp(388px,54svh,540px)}.maquette{min-height:162px}.bTitle{padding-top:8px}.bTitle h1{font-size:clamp(42px,8vw,62px)}.spinHelp,.bTitle p{font-size:.875rem}.bmpButtons button{padding:9px 12px;font-size:.94rem}.bmpButtons{gap:5px}}
+@media(max-width:719px){.firstRide{flex-direction:column-reverse;align-items:start;padding:22px}.firstRide img{width:100%}.garage .bmpButtons button{font-size:.875rem;padding:10px 8px}.garage .bmpButtons{padding-block:5px}}
+.deckHeader{position:absolute;top:10px;right:24px;flex-direction:column;align-items:end;gap:4px}.deckHeader p{margin:0}.deckHeader button{margin-top:7px;background:var(--pa);font-size:.875rem}
+.level{display:block;color:var(--te);font-size:.83rem;margin-top:3px}
+.staticPlane{width:100%;height:90%;object-fit:contain}
+.offline3d{position:absolute;bottom:0;left:8px;right:8px;font-size:.925rem;text-align:center}
+@media(max-width:999px){.deckHeader{right:10px;top:2px;gap:0;padding:0;margin:6px 0}.deckHeader p,.deckHeader>div{display:none}.deckHeader button{margin-top:0;background:var(--cd)}.level{display:inline;margin-left:10px}.vx .bxh h2{max-width:52vw;line-height:1}.vx .bx .bms{max-width:172px}.vx .bxr .cs em{padding:1px 2px}}
+.vx .staticOnly :is(.tls,.bar,.vxv,.vxq,.bar1,.actions){display:none}
+.staticOnly .airPoster{position:absolute;inset:23% 4% 18%;width:92%;height:59%;object-fit:contain}
+.staticOnly .stg .nogl{inset:auto 10% 12%;font-size:.94rem}
+.cargoJump,.backToPlane{display:none}
+@media(max-width:999px){
+  .deckHeader button.cargoJump,.backToPlane{display:block;color:var(--tx);background:var(--cd);border:1px solid var(--ln);border-radius:24px;padding:7px 12px;font-size:.88rem}
+  .deckHeader button.cargoJump{margin-top:5px}
+  .backToPlane{margin:0 0 16px}
+  .vp-set>div{scroll-margin-top:118px}
+  .staticOnly .airPoster{inset:15% 4% 20%;height:65%}
+  .staticOnly .stg .nogl{inset:auto 4% 4%}
+}
diff --git a/hangar/img/bmp1.webp b/hangar/img/bmp1.webp
new file mode 100644
index 0000000000000000000000000000000000000000..6d45914fbd368f6a06ec137eeb7aa8879817f9c3
GIT binary patch
literal 62022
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

literal 0
HcmV?d00001

diff --git a/hangar/index.html b/hangar/index.html
index 6379e73..9651841 100644
--- a/hangar/index.html
+++ b/hangar/index.html
@@ -9,15 +9,17 @@
 <meta name="color-scheme" content="dark light">
 <meta name="theme-color" content="#0f151a">
 <script>try{if(localStorage.getItem('vk_th')==='l')document.documentElement.dataset.th='l'}catch(e){}</script>
+<link rel="icon" href="data:,">
 <link rel="preload" href="fonts/on-c.woff2" as="font" type="font/woff2" crossorigin>
 <link rel="stylesheet" href="css/fonts.css">
 <link rel="stylesheet" href="css/app.css">
+<link rel="stylesheet" href="css/pilot.css">
 </head>
 <body>
 <a class="skip" href="#main" data-skip>К содержанию</a>
 <header class="top" id="top">
   <a class="logo" href="#home"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1l1.7 7.2L22 14v2.2l-8.1-2.4-.5 5L16 21v1.4L12 21.300l-4 1.100V21l2.600-2.200-.5-5L2 16.200V14l8.300-5.800z"/></svg>Выкатка</a>
-  <nav id="nav" aria-label="Разделы"><a href="#planes">Техника</a><a href="#learn">Уроки</a><a href="#dict">Словарь</a><a href="#stat">Статистика</a><button type="button" id="more" aria-haspopup="true" aria-expanded="false" aria-controls="mre">Ещё</button><div id="mre"><a href="#arms"><b>Оружие</b><span>ракеты, бомбы, пушки</span></a><a href="#radars"><b>Радары</b><span>что включить и когда пускать</span></a><a href="#engines"><b>Моторы</b><span>завести и разобрать</span></a><a href="#keys"><b>Кнопки</b><span>раскладка и файл для игры</span></a><a href="#games"><b>Мини‑игры</b><span>проверить себя за минуту</span></a><a href="#brif"><b>Маршрут до боя</b><span>карты из игры</span></a></div></nav>
+  <nav id="nav" aria-label="Разделы"><a href="#planes">Техника</a><a href="#dict">Словарь</a><a href="#stat">Статистика</a><button type="button" id="more" aria-haspopup="true" aria-expanded="false" aria-controls="mre">Ещё</button><div id="mre"><a href="#learn"><b>Уроки</b><span>попробовать самому</span></a><a href="#arms"><b>Оружие</b><span>ракеты, бомбы, пушки</span></a><a href="#radars"><b>Радары</b><span>что включить и когда пускать</span></a><a href="#engines"><b>Моторы</b><span>завести и разобрать</span></a><a href="#keys"><b>Кнопки</b><span>раскладка и файл для игры</span></a><a href="#games"><b>Мини‑игры</b><span>проверить себя за минуту</span></a><a href="#brif"><b>Маршрут до боя</b><span>карты из игры</span></a></div></nav>
   <button type="button" class="fnd" id="find" aria-label="Поиск"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.500 15.500L21 21"/></svg><span>Найти технику</span></button>
   <button type="button" class="ic" id="lookb" aria-label="Светлый или тёмный вид"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 010 16z" fill="currentColor"/></svg></button>
   <button type="button" class="ic brg" id="brg" aria-label="Меню" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg></button>
@@ -68,6 +70,8 @@
 <script src="js/games.js" defer></script>
 <script src="data/maps.js" defer></script>
 <script src="js/walk.js" defer></script>
+<script src="js/briefing.js" defer></script>
+<script src="js/ground.js" defer></script>
 <script src="js/veh.js" defer></script>
 <script src="js/stat.js" defer></script>
 <script src="js/brif.js" defer></script>
diff --git a/hangar/js/bay.js b/hangar/js/bay.js
index d8225a7..f3b26b4 100644
--- a/hangar/js/bay.js
+++ b/hangar/js/bay.js
@@ -56,7 +56,10 @@ function split(a, n, old) { if (old && a.k === 'rk') return [Math.min(n, 12), 0]
 function pack(m, D, L, a) { var o = [], d = D * 1.08, i, r, c; if (m === 1) return [[0, 0, 0]]; if (a && a.k === 'beam' && m > 3) { c = Math.ceil(m / 2); for (i = 0; i < m; i++) o.push([0, -Math.floor(i / c) * d * 1.15, (i % c - (c - 1) / 2) * d * 1.15]); return o; } if (m === 2) return [[0, 0, -d * .62], [0, 0, d * .62]]; r = Math.ceil(m / 3); for (i = 0; i < m; i++) { var row = Math.floor(i / 3), q = i % 3; o.push([(row - (r - 1) / 2) * L * 1.03, q === 0 ? -d * .82 : -d * .16, q === 0 ? 0 : q === 1 ? -d * .62 : d * .62]); } return o; }
 /* группа для одной точки */
 function load3(list, at, flag, old) { var G = new T.Group(), M = mats(), low = 0; if (!list.length) { var q = flag === 2 ? tank3() : flag === 1 ? cam3() : null; if (!q) return null; var c = q.g.clone(); c.position.y = -q.D / 2 - .05; G.add(c); G.userData.U = q.U; G.userData.D = q.D; return G; }
-  var U = [], off = 0; list.forEach(function (z, li) { var a = K.A[z[0]], s = split(a, z[1], old), it = s[1] ? pod3(z[0], s[1]) : arm3(z[0]), sg = a.k === 'rk' && !s[1] && s[0] > 1, P = sg ? Array.apply(null, Array(s[0])).map(function (_, k) { return [0, -.07, (k - (s[0] - 1) / 2) * Math.max(.34, it.D * 2.1)]; }) : pack(s[0], it.D, it.L, a), rk = s[0] > 1 && !sg, dz = list.length > 1 ? (li - (list.length - 1) / 2) * it.D * 2.4 : 0; U = U.concat(it.U); if (rk) { var rows = Math.ceil(s[0] / 3), b = new T.Mesh(new T.BoxGeometry(Math.max(.5, a.k === 'beam' ? it.L * .5 : rows * it.L * .9), .12, a.k === 'beam' ? it.D * 4.4 : .13), M.gr); b.position.set(0, -.06, dz); G.add(b); } if (sg) G.userData.sg = 1; P.forEach(function (q) { if (sg) { var hb = new T.Mesh(new T.BoxGeometry(it.L * .42, .10, .035), M.gr); hb.position.set(0, -.04, q[2] + dz); G.add(hb); } var c = it.g.clone(); c.position.set(q[0], q[1] - it.D / 2 - (rk ? .12 : .03), q[2] + dz); G.add(c); low = Math.min(low, c.position.y - it.D / 2); }); }); G.userData.U = U; G.userData.D = -low; return G; }
+  var U = [], off = 0; list.forEach(function (z, li) { var a = K.A[z[0]], s = split(a, z[1], old), it = s[1] ? pod3(z[0], s[1]) : arm3(z[0]), sg = a.k === 'rk' && !s[1] && s[0] > 1, P = sg ? Array.apply(null, Array(s[0])).map(function (_, k) { return [0, -.07, (k - (s[0] - 1) / 2) * Math.max(.34, it.D * 2.1)]; }) : pack(s[0], it.D, it.L, a), rk = s[0] > 1 && !sg, dz = list.length > 1 ? (li - (list.length - 1) / 2) * it.D * 2.4 : 0; U = U.concat(it.U); if (rk) { var rows = Math.ceil(s[0] / 3), b = new T.Mesh(new T.BoxGeometry(Math.max(.5, a.k === 'beam' ? it.L * .5 : rows * it.L * .9), .12, a.k === 'beam' ? it.D * 4.4 : .13), M.gr); b.position.set(0, -.06, dz); G.add(b); } if (sg) G.userData.sg = 1; P.forEach(function (q) { if (sg) { var hb = new T.Mesh(new T.BoxGeometry(it.L * .42, .10, .035), M.gr); hb.position.set(0, -.04, q[2] + dz); G.add(hb); } if(!sg&&!rk&&!at.tip&&!at.over){
+      const shoe=new T.Mesh(new T.BoxGeometry(cl(it.L*.37,.24,1.34),.085,cl(it.D*.34,.05,.14)),M.gr);
+      shoe.position.set(q[0],-.021,q[2]+dz); G.add(shoe);
+    } var c = it.g.clone(); c.position.set(q[0], q[1] - it.D / 2 - (rk ? .12 : .03), q[2] + dz); G.add(c); low = Math.min(low, c.position.y - it.D / 2); }); }); G.userData.U = U; G.userData.D = -low; return G; }
 /* ---------- подвеска как состояние ---------- */
 function Bay(p) {
   var Q = PY[p.id] || {}, S = Q.s || null, OP = {}, B = { slots: !!S, L: {}, pre: -1, cust: null, lim: Q.m || [0, 0, 0, 0], T: S ? S.map(function (q) { return q[0]; }) : [] };
@@ -88,7 +91,7 @@ function Bay(p) {
 }
 /* ---------- вкладка «Подвесы»: слева самолёт снизу и наборы строками, справа рассказ о выбранном ---------- */
 X.bay = function (h, p, S, nt) {
-  var D = window.START && START[p.id], sec = X.el('<div class="bx"><div class="bv"><div class="b3 wait" role="img" aria-label="' + (K.heli(p) ? 'Вертолёт' : 'Самолёт') + ' снизу, с подвесками"></div><svg class="bln" aria-hidden="true"></svg><div class="bxh"><h2>' + esc(K.name(p)) + '</h2><div class="bms"></div></div></div><div class="btb"></div></div>'), pan = X.el('<div class="bp" data-t></div>');
+  var D = window.START && START[p.id], sec = X.el('<div class="bx"><div class="bv"><div class="b3 wait" role="img" aria-label="' + (K.heli(p) ? 'Вертолёт' : 'Самолёт') + ' снизу, с подвесками"></div><svg class="bln" aria-hidden="true"></svg><div class="bxh"><h2>' + esc(K.name(p)) + '</h2><div class="bms"></div></div></div><div class="bayDeck"><div class="btb"></div></div></div>'), pan = X.el('<div class="bp" data-t></div>');
   h.l.appendChild(sec); h.r.appendChild(pan); var api = null, dead = false, B = null, st = $('.b3', sec), svg = $('.bln', sec), strip = null, tb = $('.btb', sec), ms = $('.bms', sec), SET = [], pi = 0, goal = S.length ? S[0].g : 'tank', own = false, kit = null, tab = 'set', slot = null, act = null, opn = null, vs = null, more = false, G3 = {}, PL = null, anim = [], raf = 0, vis = false, msgT = 0, UND = null, tst = X.el('<div class="bts" role="status"></div>');
   X.json('pyl.json').then(function (q) {
     if (dead) return; PY = q; B = Bay(p); build(); var kp = X.keep; X.keep = null; if (kp && kp.id === p.id) { if (kp.own) { mine(); B.load(kp.d); act = kp.act; draw(); } else { choose(Math.min(kp.pi, SET.length - 1), 1); act = kp.act; draw(); } } else if (SET.length) choose(0, 1); else { mine(); tab = 'all'; draw(); } go3();
@@ -97,6 +100,7 @@ X.bay = function (h, p, S, nt) {
   function build() {
     if (D) D.t.forEach(function (z) { z.s.forEach(function (s, j) { SET.push({ g: z.k, n: z.n, tag: X.kitTab(p, s), sm: z.s.length > 1 ? X.kitTab(p, s).toLowerCase() : '', kit: s, set: { g: z.k, L: s.w.map(function (w) { return { t: w[0], i: w[1], a: K.A[w[1]], q: w[2] }; }) } }); }); });
     S.forEach(function (s) { if (!SET.some(function (z) { return z.g === s.g; })) SET.push({ g: s.g, n: s.n, tag: 'Мой совет', set: s }); });
+    if (!B.slots && B.pr.length) SET=[];
     if (!B.slots) B.pr.forEach(function (P) { var k = JSON.stringify(P); if (SET.some(function (z) { return z.set && JSON.stringify(z.set.L.map(function (l) { return [l.i, l.q]; })) === k; })) return; SET.push({ g: P.every(function (z) { return AAM.test(K.A[z[0]].k); }) ? 'air' : 'tank', n: cap(K.inside(P.map(function (z) { return { a: K.A[z[0]], q: z[1] }; }))), tag: 'Готовый набор из игры', stock: 1, set: { L: P.map(function (z) { return { i: z[0], a: K.A[z[0]], q: z[1] }; }) } }); });
     var M = (X.mem('sets') || {})[p.id]; if (M) SET.push({ own: 1, n: 'Твой набор', tag: 'Собрал сам', d: M });
     SET.forEach(function (z) { var Q = z.B = Bay(p); if (z.own) Q.load(z.d); else Q.set(z.set); });
@@ -104,7 +108,7 @@ X.bay = function (h, p, S, nt) {
   /* любая правка: набор становится твоим и сохраняется в этом браузере */
   function mine() { own = true; kit = null; pi = SET.findIndex(function (z) { return z.own; }); if (pi < 0) { SET.push({ own: 1, n: 'Твой набор', tag: 'Собрал сам', B: Bay(p) }); pi = SET.length - 1; } }
   function save() { var z = SET[pi]; if (!own || !z) return; z.d = B.dump(); z.B.load(z.d); var M = X.mem('sets') || {}; if (z.d && z.d.length) M[p.id] = z.d; else delete M[p.id]; X.mem('sets', M); }
-  function choose(i, first) { var z = SET[i]; pi = i; own = !!z.own; kit = z.kit || null; if (z.g) goal = z.g; tab = 'set'; slot = act = opn = vs = null; if (z.own) B.load(z.d); else B.set(z.set); draw(); if (!first) hang(); }
+  function choose(i, first) { hush(); var z = SET[i]; pi = i; own = !!z.own; kit = z.kit || null; if (z.g) goal = z.g; tab = 'set'; slot = act = opn = vs = null; if (z.own) B.load(z.d); else B.set(z.set); draw(); if (!first) hang(); }
   /* ушёл в урок: вернётся к тому же набору */
   function keep(e) { if (B && e.target.closest('a[href^="#l/"]')) X.keep = { id: p.id, act: act, own: own, pi: pi, d: B.dump() }; } pan.addEventListener('click', keep);
   /* плашка внизу экрана: видна, где бы ни стояла страница */
@@ -114,24 +118,59 @@ X.bay = function (h, p, S, nt) {
   function chg(f) {
     var a = {}, o = SET.filter(function (z) { return z.own; })[0], U = { i: pi, own: own, d: B.dump(), od: o && o.d, g: goal }, L = [], r; B.sum().forEach(function (q) { a[q.i] = q; }); mine(); r = f(); if (r && r.err && !r.q && !r.drop) { if (!U.own) back(U); say(r.err); return r; }
     var b = {}; B.sum().forEach(function (q) { b[q.i] = q.q; }); Object.keys(a).forEach(function (i) { var n = a[i].q - (b[i] || 0); if (n > 0) L.push(K.nb(a[i].a.n) + (n > 1 ? ' ×' + n : '')); });
-    draw(); hang(); if (L.length) { UND = U; say('Снято: ' + esc(L.join(', ')), 1); } else hush(); return r;
+    draw(); hang(); if (L.length) { UND = U; say('Снято: ' + esc(L.join(', ')), 1); } else if (JSON.stringify(U.d)!==JSON.stringify(B.dump())){UND=U;say('Пресет изменён',1)} else hush(); return r;
   }
-  function back(U) { hush(); goal = U.g; var j = SET.findIndex(function (z) { return z.own; }), M = X.mem('sets') || {}; if (U.own) { B.load(U.d); draw(); hang(); return; } if (j >= 0) { if (U.od && U.od.length) { SET[j].d = U.od; SET[j].B.load(U.od); M[p.id] = U.od; } else { SET.splice(j, 1); delete M[p.id]; } X.mem('sets', M); } choose(U.i); }
+  function back(U) { hush(); goal = U.g; var j = SET.findIndex(function (z) { return z.own; }), M = X.mem('sets') || {}; if (U.own) {mine();tab='set';slot=opn=vs=null; B.load(U.d); draw(); hang(); return; } if (j >= 0) { if (U.od && U.od.length) { SET[j].d = U.od; SET[j].B.load(U.od); M[p.id] = U.od; } else { SET.splice(j, 1); delete M[p.id]; } X.mem('sets', M); } choose(U.i); }
   function mass() { if (!B) return; var v = B.mass(), mx = B.lim[0]; ms.innerHTML = v ? '<span>Висит <b>' + nf(v, 0) + ' кг</b>' + (mx ? ' из ' + nf(mx, 0) : '') + '</span>' + (mx ? '<i><u style="width:' + cl(v / mx * 100, 2, 100) + '%"></u></i>' : '') : '<span>Пустой</span>'; }
+  /* Точка в таблице, на модели и в подсказке всегда имеет один порядковый номер. */
+  function aim(e) {
+    const item=e.target.closest('[data-t]');
+    const t=item?Number(item.dataset.t):null;
+    $$('.bh [data-t],.bxr.on [data-t]',tb).forEach(b=>b.classList.toggle('aim',t!=null&&+b.dataset.t===t));
+    $$('.bln path',sec).forEach((a,i)=>a.classList.toggle('aim',t!=null&&B.T[i]===t));
+  }
+  tb.addEventListener('pointerover',aim);tb.addEventListener('pointerleave',aim);tb.addEventListener('focusin',aim);tb.addEventListener('focusout',()=>aim({target:tb}));
+  function presetName(z,Q){
+    if(z.own) return 'Мой пресет';
+    if(z.stock)return z.n;
+    const lead=top(Q.sum(),z.g||goal)[0];
+    if(lead&&SET.some(other=>other!==z&&other.n===z.n)){
+      const mode={rk:'НАР',agl:'Лазер',agi:'Тепло',agt:'Камера',beam:'По лучу',bm:'Бомбы',ir:'Тепло',arh:'Радар',sarh:'Радар'}[lead.a.k];
+      if(mode) return z.n+' · '+mode;
+    }
+    return z.n;
+  }
+  function presetHeading(sl){
+    const filled=B.items().length;
+    return '<div class="deckHeader"><div><b>Пресеты</b><span>'+SET.length+'</span></div><p>'+(sl?'Точки · '+filled+' из '+B.T.length:'Готовая загрузка')+'</p>'+
+      '<button type="button" class="editLoad" data-edit="1">'+(tab==='all'?'К описанию':sl?'Изменить подвесы':'Сменить набор')+'</button>'+(tab==='set'?'<button type="button" class="cargoJump">О пресете ↓</button>':'')+'</div>';
+  }
+  function manifest(){
+    const z=SET[pi]; if(!z)return '';
+    const M=B.sum();
+    return '<div class="manifest"><button type="button" class="backToPlane">К модели ↑</button><p class="introLabel">'+(own?'Мой пресет':z.stock?'Пресет из игры':'Рекомендация · '+esc(z.n))+'</p>'+
+    '<div class="cargo">'+M.map(q=>'<button type="button" data-focus="'+q.i+'" aria-pressed="'+(q.i===opn)+'">'+X.wimg(q.i)+'<span>'+esc(K.nb(q.a.n))+'</span><b>×'+q.q+'</b></button>').join('')+'</div>'+
+    (B.slots?'<p class="cargoHelp">Нажми на номер под крылом, чтобы осмотреть точку. Парные крепления меняются вместе.</p>':'<p class="cargoHelp">В игре выбирается набор целиком. Размещение на модели условное.</p>')+'</div>';
+  }
   /* ---------- таблица наборов: строка — набор, столбик — точка под крылом ---------- */
   function cell(o) { var w = o && o[0][0], n = w ? o[0].reduce(function (s, z) { return s + z[1]; }, 0) : 0; return w ? '<i style="background-image:url(img/w/' + encodeURIComponent(X.wkey(w[0])) + '.webp)"></i>' + (n > 1 ? '<em>' + n + '</em>' : '') : o ? '<b>' + (o[1] === 2 ? 'бак' : 'кам') + '</b>' : ''; }
   function lab(t, i, o) { var w = o && o[0][0]; return 'Точка ' + (i + 1) + ': ' + (w ? o[0].map(function (z) { return K.nb(K.A[z[0]].n) + (z[1] > 1 ? ' ×' + z[1] : ''); }).join(' и ') : o ? (o[1] === 2 ? 'бак' : 'камера') : 'пусто'); }
   function what(Q, g) { return top(Q.sum(), g).slice(0, 3).map(function (q) { return q.q + ' ' + esc(K.nb(q.a.n)); }).join(', ') || 'Пусто'; }
   function table() {
-    var sl = B.slots, n = B.T.length, CUT = 5, V = SET.map(function (z, i) { return i; }), hid = !sl && !more ? V.filter(function (i) { return SET[i].stock; }).slice(CUT - 1).filter(function (i) { return i !== pi; }) : []; tb.style.setProperty('--n', n || 1); tb.className = 'btb' + (sl ? '' : ' fr') + (n > 9 ? ' many' : '');
-    tb.innerHTML = (sl ? '<div class="bh"><span class="nm">' + (K.heli(p) ? 'Точки под крылом' : 'Точки, слева направо') + '</span><div class="cs">' + B.T.map(function (t, i) { var o = B.get(t); return '<button type="button" data-t="' + t + '" class="' + (o ? 'f' : '') + (slot === t ? ' on' : '') + (o && o[0][0] && o[0][0][0] === act ? ' ac' : '') + '" aria-label="' + esc(lab(t, i, o)) + '">' + (i + 1) + '</button>'; }).join('') + '</div><span class="kg"></span></div>' : '') +
-      '<div class="bl">' + V.filter(function (i) { return hid.indexOf(i) < 0; }).map(function (i) { var z = SET[i], on = i === pi, Q = on ? B : z.B, m = Q.mass(); return '<div class="bxr' + (on ? ' on' : '') + (z.own ? ' me' : '') + '" data-i="' + i + '"><button type="button" class="nm" aria-pressed="' + on + '"><b>' + esc(z.n) + '</b><small>' + what(Q, z.g || goal) + (z.sm ? ', ' + z.sm : '') + '</small></button>' + (sl ? '<div class="cs">' + B.T.map(function (t, k) { var o = Q.get(t), a = o && o[0][0]; return on ? '<button type="button" data-t="' + t + '" tabindex="-1" title="' + esc(lab(t, k, o)) + '" class="' + (o ? 'f' : 'e') + (slot === t ? ' on' : '') + (a && a[0] === act ? ' ac' : '') + '">' + (cell(o) || '<u>+</u>') + '</button>' : '<span class="' + (o ? 'f' : 'e') + '">' + cell(o) + '</span>'; }).join('') + '</div>' : '<div class="pl">' + top(Q.sum(), z.g || goal).slice(0, 3).map(function (q) { return X.wimg(q.i); }).join('') + '</div>') + '<span class="kg">' + (m ? nf(m, 0) + ' кг' : '') + '</span></div>'; }).join('') +
-      (hid.length ? '<button type="button" class="ba" data-m="1">Ещё ' + hid.length + ' ' + pl(hid.length, 'набор', 'набора', 'наборов') + ' из игры</button>' : '') + (SET.some(function (z) { return z.own; }) ? '' : '<button type="button" class="ba" data-new="1">+ Собрать свой</button>') + '</div>'; strip = sl ? $('.bh .cs', tb) : null; lastK = '';
+    var sl = B.slots, n = B.T.length, CUT = 9, V = SET.map(function (z, i) { return i; }), hid = !sl && !more ? V.filter(function (i) { return SET[i].stock; }).slice(CUT - 1).filter(function (i) { return i !== pi; }) : []; tb.style.setProperty('--n', n || 1); tb.className = 'btb' + (sl ? '' : ' fr') + (n > 9 ? ' many' : '');
+    var dhead=$('.deckHeader',sec);if(dhead)dhead.remove();
+    $('.bv',sec).appendChild(X.el(presetHeading(sl)));
+    var j=$('.cargoJump',sec);
+    if(j)j.onclick=function(){pan.scrollIntoView({block:'start'});};
+    $('.editLoad',sec).onclick=function(){tab=tab==='all'?'set':'all';slot=opn=null;draw();toPan()};
+    tb.innerHTML = (sl ? '<div class="bh"><span class="nm">' + 'Точки подвески' + '</span><div class="cs">' + B.T.map(function (t, i) { var o = B.get(t); return '<button type="button" data-t="' + t + '" class="' + (o ? 'f' : '') + (slot === t ? ' on' : '') + (o && o[0][0] && o[0][0][0] === act ? ' ac' : '') + '" aria-label="' + esc(lab(t, i, o)) + '">' + (i + 1) + '</button>'; }).join('') + '</div><span class="kg">Масса</span></div>' : '') +
+      '<div class="bl">' + V.filter(function (i) { return hid.indexOf(i) < 0; }).map(function (i) { var z = SET[i], on = i === pi, Q = on ? B : z.B, m = Q.mass(); return '<div class="bxr' + (on ? ' on' : '') + (z.own ? ' me' : '') + '" data-i="' + i + '"><button type="button" class="nm" aria-pressed="' + on + '"><b>' + esc(presetName(z,Q)) + '</b><small>' + what(Q, z.g || goal)+(z.sm?'<span class="level">'+cap(z.sm)+'</span>':'') + '</small></button>' + (sl ? '<div class="cs">' + B.T.map(function (t, k) { var o = Q.get(t), a = o && o[0][0]; return on ? '<button type="button" data-t="' + t + '" tabindex="-1" aria-label="' + esc(lab(t, k, o)) + '" title="' + esc(lab(t, k, o)) + '" class="' + (o ? 'f' : 'e') + (slot === t ? ' on' : '') + (a && a[0] === act ? ' ac' : '') + '">' + (cell(o) || '<u>+</u>') + '</button>' : '<span class="' + (o ? 'f' : 'e') + '">' + cell(o) + '</span>'; }).join('') + '</div>' : '<div class="pl">' + top(Q.sum(), z.g || goal).slice(0, 3).map(function (q) { return X.wimg(q.i); }).join('') + '</div>') + '<span class="kg">' + (m ? nf(m, 0) + ' кг' : '') + '</span></div>'; }).join('') +
+      (hid.length ? '<button type="button" class="ba" data-m="1">Ещё ' + hid.length + ' ' + pl(hid.length, 'набор', 'набора', 'наборов') + ' из игры</button>' : '') + (SET.some(function (z) { return z.own; }) ? '' : '<button type="button" class="ba" data-new="1">Собрать свой на основе выбранного</button>') + '</div>'; strip = sl ? $('.bh .cs', tb) : null; lastK = '';
   }
-  tb.onclick = function (e) { var c = e.target.closest('[data-t]'), r = e.target.closest('.bxr'); if (e.target.closest('[data-m]')) { more = true; table(); return; } if (e.target.closest('[data-new]')) { mine(); B.cust = B.slots ? null : (B.cust || []); tab = 'all'; draw(); toPan(); return; } if (c) { open(+c.dataset.t); return; } if (r && +r.dataset.i !== pi) { choose(+r.dataset.i); var f = $('.bxr.on .nm', tb); if (f) f.focus({ preventScroll: true }); } };
+  tb.onclick = function (e) { var c = e.target.closest('[data-t]'), r = e.target.closest('.bxr'); if (e.target.closest('[data-m]')) { more = true; table(); return; } if (e.target.closest('[data-new]')) { mine(); B.cust = B.slots ? null : (B.cust || []); tab = 'all'; draw(); toPan(); return; } if (c) { open(+c.dataset.t); return; } if (r && +r.dataset.i !== pi) { choose(+r.dataset.i); if (innerWidth<1000 || sec.getBoundingClientRect().top<-10) sec.scrollIntoView({block:'start',behavior:'instant'}); var f = $('.bxr.on .nm', tb); if (f) f.focus({ preventScroll: true }); } };
   function toPan() { if (innerWidth >= 1000) { if (h.top) h.top(); return; } var r = pan.getBoundingClientRect(); if (r.top > innerHeight * .8 || r.top < 0) pan.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
   /* нажал на то, что висит: сначала рассказываем, что это. Менять и снимать, отдельными кнопками */
-  function open(t) { var o = B.get(t), w = o && o[0][0]; if (w && !(slot === t && tab === 'set')) { slot = t; act = opn = w[0]; tab = 'set'; } else if (w) { slot = opn = null; tab = 'set'; } else { slot = slot === t ? null : t; tab = slot == null ? 'set' : 'all'; } vs = null; draw(); if (slot != null) { var li = opn != null && $('.wr li.on', pan); if (li && innerWidth >= 1000) li.scrollIntoView({ block: 'center', behavior: 'smooth' }); else if (opn == null || innerWidth < 1000) toPan(); } }
+  function open(t) { var o = B.get(t), w = o && o[0][0]; if (w && !(slot === t && tab === 'set')) { slot = t; act = opn = w[0]; tab = 'set'; } else if (w) { slot = opn = null; tab = 'set'; } else { slot = slot === t ? null : t; tab = slot == null ? 'set' : 'all'; } vs = null; draw(); if (slot != null) { var li = opn != null && $('.wr li.on', pan); if (li) li.scrollIntoView({ block: 'center', behavior: 'smooth' }); else if (opn == null || innerWidth < 1000) toPan(); } }
   function near(t) { return t === slot || t === 12 - slot; }
   function num(t) { return B.T.indexOf(t) + 1; }
   function top(L, g) { var s = { g: g || goal, L: [] }; L.forEach(function (q) { s.L.push({ i: q.i, a: q.a, q: q.q }); }); return K.sum(s).map(function (z) { return L.filter(function (q) { return q.i === z.i; })[0]; }); }
@@ -141,7 +180,8 @@ X.bay = function (h, p, S, nt) {
   /* ---------- справа: рассказ о наборе или выбор оружия ---------- */
   function draw() {
     var L = top(B.sum()), lead = L[0]; if (act == null || !L.some(function (q) { return q.i === act; })) act = lead ? lead.i : null; if (opn != null && !L.some(function (q) { return q.i === opn; })) opn = null; if (own) save(); table(); mass(); mark();
-    pan.innerHTML = (tab === 'set' ? setH(L) : allH()); X.terms(pan);
+    pan.innerHTML = (tab === 'set' ? manifest()+setH(L) : allH()); X.terms(pan);
+    var back=$('.backToPlane',pan); if(back)back.onclick=function(){sec.scrollIntoView({block:'start'})};
   }
   function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
   function setH(L) {
@@ -185,6 +225,7 @@ X.bay = function (h, p, S, nt) {
   function oth(q) { return top(B.sum()).filter(function (z) { return z.i !== q.i; }).slice(0, 2).map(function (z) { return '<a class="lnk" href="' + X.lesson(z.a, z.i, p, z.q).h + '">' + esc(K.nb(z.a.n)) + '</a>'; }).join(''); }
   pan.addEventListener('toggle', function (e) { if (e.target.classList.contains("hgm")) GMO = e.target.open; }, true);
   pan.onclick = function (e) { var b = e.target.closest('button'); if (!b) return; var d = b.dataset, r;
+    if(d.focus!=null){const i=+d.focus;act=i;opn=opn===i?null:i;vs=slot=null;draw();const row=$('.wr li.on',pan);if(row)row.scrollIntoView({block:'center',behavior:'instant'});return;}
     if (d.look) { see(+d.look); } else if (d.b) { tab = d.b; slot = vs = null; draw(); } else if (d.x) { slot = null; draw(); }
     else if (d.i) { opn = opn === +d.i && vs == null ? null : +d.i; act = +d.i; vs = null; draw(); var li = $('.wr li.on .w', pan); if (li) li.focus({ preventScroll: true }); }
     else if (d.r) { var tr = B.sum().filter(function (z) { return z.i === +d.r; })[0].t; slot = tr.indexOf(slot) >= 0 ? slot : tr[0]; tab = 'all'; draw(); toPan(); }
@@ -203,19 +244,23 @@ X.bay = function (h, p, S, nt) {
   }
   function mount3() {
     Promise.all([X.three(), X.json('m/meta.json')]).then(function (q) { T = window.THREE; if (dead || !st.isConnected) return; var b = hero(p), t = q[1][b], e = K.eng(p), jet = /^(tj|ab|tf|fa|rk)$/.test(e.e[5]);
-      api = V3D.mount(st, { bin: 'm/g/' + b + '.bin', tex: 'm/t/' + p.id + '.webp', meta: t, hood: X.hood(b, jet), jet: jet, crew: p.crew > 1 ? 2 : 1, sil: (q[1]._sil || []).indexOf(p.id) >= 0, ck: { jet: jet, year: 1960, c: p.c }, ink: false, auto: false, still: true, stand: 0, shadow: 0, az: 0, el: -.74, fit: innerWidth < 720 ? .94 : .97, side: innerWidth < 720 ? 10 : 28, top: function () { return innerWidth < 720 ? 34 : K.heli(p) ? 60 : 48; }, bot: function () { return 26; }, name: function (h) { if (h.pid >= 500) { var t = B.T[h.pid - 500], o = B.get(t); return o ? (o[0].length ? K.nb(K.A[o[0][0][0]].n) : 'Бак') : null; } return null; }, onhit: function (h) { if (h && h.pid >= 500 && B.slots) open(B.T[h.pid - 500]); } });
-      api.ready.then(function () { if (dead) return; st.classList.remove('wait'); PL = B.slots ? places(p, api, t, B.T) : null; api.lights.kik.intensity = X.dark() ? 3.1 : 2.3; api.lights.kik.color.set(0xe6eefc); api.lights.kik.position.set(-.35, -.9, -.35); pylons(); hang(true); vis = true; loop(); });
-    }).catch(function (e) { console.warn(e); st.classList.add('v3-no'); });
+      api = V3D.mount(st, { bin: 'm/g/' + b + '.bin', tex: 'm/t/' + p.id + '.webp', meta: t, hood: X.hood(b, jet), jet: jet, crew: p.crew > 1 ? 2 : 1, sil: (q[1]._sil || []).indexOf(p.id) >= 0, ck: { jet: jet, year: 1960, c: p.c }, ink: false, auto: false, still: true, stand: 0, shadow: 0, az: 0, el: -.74, fit: K.heli(p) ? .82 : innerWidth < 720 ? .90 : .96, side: innerWidth < 720 ? 10 : 28, top: function () { return innerWidth < 720 ? 58 : K.heli(p) ? 75 : 48; }, bot: function () { return 26; }, name: function (h) { if (h.pid >= 500) { var t = B.T[h.pid - 500], o = B.get(t); return o ? (o[0].length ? K.nb(K.A[o[0][0][0]].n) : 'Бак') : null; } return null; }, onhit: function (h) { if (h && h.pid >= 500 && B.slots) open(B.T[h.pid - 500]); } });
+      return api.ready.then(function () { if (dead) return; st.classList.remove('wait'); PL = B.slots ? places(p, api, t, B.T) : null; api.lights.kik.intensity = X.dark() ? 3.1 : 2.3; api.lights.kik.color.set(0xe6eefc); api.lights.kik.position.set(-.35, -.9, -.35); pylons(); hang(true); vis = true; loop(); });
+    }).catch(function (e) { if(dead)return; console.warn(e); st.classList.remove('wait'); st.classList.add('v3-no'); st.innerHTML='<img class="staticPlane" src="img/b/'+p.id+'.webp" alt=""><p class="offline3d">3D недоступно. Состав комплекта виден в таблице.</p>'; });
   }
   function pylons() { if (!PL) return; var M = mats(), jt = p.r >= 5; B.T.forEach(function (t) { var q = PL[t]; if (!q || q.ok || q.tip || q.sh) return; if (q.over) { var mo = new T.Mesh(new T.BoxGeometry(1.1, .24, .05), M.gr); mo.position.set(q.x, q.y + .12, q.z); mo.castShadow = true; mo.visible = false; mo.userData.nopick = 1; q.m = mo; q.h = 0; api.root.add(mo); return; } var h = q.py === 1 && q.k ? (jt ? .24 : .11) : .08, g = new T.BoxGeometry(cl((q.c || 1) * .5, .5, 1.5), h, .06), m = new T.Mesh(g, M.gr); m.position.set(q.x, q.y - h / 2 + .03, q.z); m.castShadow = true; m.userData.nopick = 1; m.visible = false; q.m = m; q.h = h - .03; api.root.add(m); }); }
   function free(n) { var c = [], z = (api.geo.L || 12); return c; }
   /* раскладка наборов без точек: бомбы под брюхо и крылья, ракеты под крылья */
   function loose(items) { var mt = api.meta || {}, R = [], half = (K.mt && K.mt[p.id] ? K.mt[p.id].S : api.geo.box.max.z) / 2 || api.geo.box.max.z; return R; }
   function hang(first) {
-    if (!api || !PL && B.slots) return; var want = {}, key; B.items().forEach(function (q, n) { if (q.t == null) return; want[q.t] = JSON.stringify([q.w, q.f]); });
+    if (!api || !api.geo || (!PL && B.slots)) return; var want = {}, key; B.items().forEach(function (q, n) { if (q.t == null) return; want[q.t] = JSON.stringify([q.w, q.f]); });
     if (!B.slots) return hangP(first);
     B.T.forEach(function (t) { var g = G3[t]; if (g && g.key !== want[t]) { anim.push({ o: g.o, t: 0, d: .34, y0: g.o.position.y, out: 1 }); if (g.m) g.m.visible = false; delete G3[t]; } });
-    B.T.forEach(function (t, n) { if (!want[t] || G3[t]) return; var q = PL[t], o = B.get(t), g = load3(o[0], q, o[1], p.r < 5); if (!g || !q) return; g.userData.pid = 500 + B.T.indexOf(t); var sg = g.userData.sg, D = g.userData.D || .3, y = q.y - (sg ? 0 : q.h || 0), z = q.z; if (q.tip) { y = q.y + D / 2 + .03; z = q.z + q.s * (D / 2 + .05); } if (q.sh) z = q.z + q.s * (-.30); if (q.over) y = q.y + .24 + D + .03; g.position.set(q.x, y, z); g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); api.root.add(g); G3[t] = { o: g, key: want[t], m: q.m, U: g.userData.U }; if (q.m) q.m.visible = !sg; if (!first) anim.push({ o: g, t: -Math.abs(t - 6) * .05, d: .55, y1: y }); });
+    B.T.forEach(function (t, n) { if (!want[t] || G3[t]) return; var q = PL[t], o = B.get(t); if(!q||!o)return; var g=load3(o[0],q,o[1],p.r<5); if(!g)return; g.userData.pid = 500 + B.T.indexOf(t); var sg = g.userData.sg, D = g.userData.D || .3, y = q.y - (sg ? 0 : q.h || 0), z = q.z; if (q.tip) { y = q.y + D / 2 + .03; z = q.z + q.s * (D / 2 + .05); } if (q.sh) z = q.z + q.s * (-.30); if (q.over) y = q.y + .24 + D + .03; if(q.tip||q.sh){
+      const reach=Math.abs(z-q.z), beam=new T.Mesh(new T.BoxGeometry(.85,.09,reach+.12),mats().gr);
+      beam.position.set(0,q.y-y-.055,(q.z-z)/2);g.add(beam);
+    }
+    g.position.set(q.x, y, z); g.traverse(function (m) { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); api.root.add(g); G3[t] = { o: g, key: want[t], m: q.m, U: g.userData.U }; if (q.m) q.m.visible = !sg; if (!first) anim.push({ o: g, t: -Math.abs(t - 6) * .05, d: .55, y1: y }); });
     mark(); (api.redraw && api.redraw()); kick();
   }
   /* наборы без точек */
diff --git a/hangar/js/bmp.js b/hangar/js/bmp.js
new file mode 100644
index 0000000..1d703c7
--- /dev/null
+++ b/hangar/js/bmp.js
@@ -0,0 +1,178 @@
+/* Учебная БМП-1. Геометрия авторская. Ось x направлена в корму. */
+window.bmpStudio=function(el,change){
+ const T=THREE,pi=Math.PI,stage=new T.Scene(),camera=new T.OrthographicCamera(-4,4,3,-3,.1,80);
+ const renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});
+ renderer.setPixelRatio(Math.min(2,devicePixelRatio));renderer.outputColorSpace=T.SRGBColorSpace;
+ renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
+ const cv=renderer.domElement;el.appendChild(cv);
+ const group=(parent,x=0,y=0,z=0)=>{const a=new T.Group();a.position.set(x,y,z);parent.add(a);return a};
+ const base=group(stage),hull=group(base),gear=group(base),tur=group(base,-.03,1.63,0),tube=group(tur,-.61,.3,0),rail=group(tube),upgrade=group(tur);
+ const olive=0x65724c,light=0x89916b,edge=0x515e3f,olive2=0x58664a,shade=0x39402f,steel=0x393e3d,rubber=0x191d1f,black=0x0b1214,glass=0x203e4a;
+ const mats=new Map(),geos=new Map(),pending=new Map();
+ function material(color){
+  if(!mats.has(color))mats.set(color,new T.MeshStandardMaterial({color,roughness:color===glass?.14:.68,metalness:color===steel?.72:.24,side:T.DoubleSide}));
+  const m=mats.get(color);
+  if([olive,olive2,edge,light,shade].includes(color))m.onBeforeCompile=shader=>{
+    shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>',`
+      #include <color_fragment>
+      vec3 pos=(vec4(-vViewPosition,0.)*viewMatrix).xyz+cameraPosition;
+      float grain=fract(sin(dot(floor(pos*93.),vec3(3.43,5.51,7.23)))*321.43);
+      float camo=sin(pos.x*3.1+cos(5.*pos.y)+sin(pos.z*3.2))+sin(pos.z*3.0+cos(2.*pos.x)+sin(pos.y*5.2));
+      diffuseColor.rgb*=.91+.14*grain+.155*smoothstep(-.4,.15,camo);
+      diffuseColor.rgb*=mix(.54,1.,smoothstep(.15,1.32,pos.y));
+    `);
+  };
+  return m
+ }
+ function geo(key,f){if(!geos.has(key))geos.set(key,f());return geos.get(key)}
+ function add(g,shape,c,x,y,z,rx=0,ry=0,rz=0,s=[1,1,1]){
+  const m=new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)),new T.Vector3(...s));
+  let batch=shape.uuid+c+g.uuid;
+  if(!pending.has(batch))pending.set(batch,{g,shape,c,arr:[]});pending.get(batch).arr.push(m)
+ }
+ const box=(g,c,x,y,z,l,h,w,rz=0,rx=0,ry=0)=>add(g,geo('box',()=>new T.BoxGeometry()),c,x,y,z,rx,ry,rz,[l,h,w]);
+ function cyl(g,c,x,y,z,r,h,dir='y',ratio=1,n=36) {
+  add(g,geo('c'+ratio+':'+n,()=>new T.CylinderGeometry(ratio,1,1,n)),c,x,y,z,dir==='z'?pi/2:0,0,dir==='x'?pi/2:0,[r,h,r])
+ }
+ function profile(g,c,pts,w){
+  const poly=new T.Shape(pts.map(([x,y])=>new T.Vector2(x,y)));
+  const shape=new T.ExtrudeGeometry(poly,{depth:w,bevelEnabled:false});geos.set(shape.uuid,shape);add(g,shape,c,0,0,-w/2)
+ }
+ // Острый нос, наклон бортов и две створки кормового люка
+ profile(hull,edge,[[-3.38,.98],[-2.25,.36],[2.7,.36],[3.16,1.1],[2.96,1.53],[-1.42,1.53]],2.19);
+ profile(hull,olive,[[-3.42,1.04],[-1.59,1.593],[3.04,1.593],[3.31,1.06],[2.8,.91],[-2.95,.91]],2.75);
+ box(hull,olive2,-2.52,1.341,0,1.87,.06,2.77,.293);
+ box(hull,light,-2.67,1.355,0,1.42,.045,2.44,.293);
+ for(let i=0;i<5;i++)box(hull,edge,-2.69,1.38,(i-2)*.54,1.36,.037,.038,.293);
+ for(const side of [-1,1]){
+  const z=side*1.216;
+  box(hull,shade,.01,1.06,z,6.17,.085,.53);
+  box(hull,edge,0,.958,1.445*side,6.15,.22,.07);
+  for(let i=0;i<12;i++){
+   const x=-2.83+i*.512;
+   box(hull,i%3?olive2:edge,x,1.006,side*1.485,.49,.198,.064);
+   for(let j of [-1,1])cyl(hull,light,x+j*.19,1.057,side*1.522,.015,.013,'z',1,8)
+  }
+  for(let i=0;i<4;i++){
+   let x=.78+i*.625;
+   cyl(hull,shade,x,1.33,1.383*side,.123,.052,'z');cyl(hull,olive2,x,1.33,1.418*side,.093,.041,'z');
+   box(hull,shade,x,1.575,side*1.13,.205,.112,.156);
+   box(hull,glass,x,1.59,side*1.218,.17,.061,.027);
+   box(hull,light,x,1.648,side*1.13,.24,.033,.195)
+  }
+  for(let i=0;i<2;i++){
+   const x=1.275+i*.995;box(hull,shade,x,1.599,side*.54,.952,.038,.89);
+   box(hull,olive2,x,1.624,side*.54,.93,.038,.86);
+   for(const a of [-1,1])cyl(hull,edge,x+.31*a,1.652,.96*side,.038,.19,'x');
+   box(hull,light,x,1.674,side*.24,.2,.04,.034);
+  }
+  box(hull,shade,3.126,1.065,side*.546,.31,1.02,1.037,.18);
+  box(hull,olive,3.222,1.095,side*.546,.26,.981,.997,.18);
+  box(hull,edge,3.338,1.08,side*.546,.119,.82,.824,.18);
+  for(let i of [-1,1])box(hull,light,3.31-i*.062,1.11+i*.32,side*1.038,.14,.088,.24);
+  box(hull,steel,3.16,1.187,1.29*side,.08,.134,.18);
+  box(hull,0xac4734,3.21,1.19,1.29*side,.02,.08,.118);
+  // Сегменты гусеницы и отдельные колёса
+  function link(x,y,angle){box(gear,steel,x,y,z,.127,.069,.366,angle);box(gear,rubber,x,y,z,.065,.09,.26,angle);cyl(gear,0x6d7069,x,y,z,.029,.406,'z',1,8)}
+  for(let i=0;i<35;i++)link(-2.31+i*.136,.069,0);
+  for(let i=0;i<41;i++)link(-2.72+i*.136,.942,0);
+  for(let d of [-1,1]){
+   for(let i=0;i<9;i++){let a=pi*.5-i*.289;link(d*(2.76+Math.cos(a)*.354),.591+Math.sin(a)*.354,d*(a-pi/2))}
+   for(let i=0;i<=4;i++)link(d*(2.36+i*.121),.088+.055*i,d*.46)
+  }
+  for(let i=0;i<8;i++){
+   const end=!i||i===7, x=end?(i?2.76:-2.76):-2.15+.86*(i-1),y=end?.59:.445,r=end?.313:.355;
+   cyl(gear,end?edge:rubber,x,y,z,r,.319,'z');cyl(gear,olive,x,y,z+side*.155,r*.825,.055,'z');
+   cyl(gear,shade,x,y,z+side*.186,r*.682,.032,'z');cyl(gear,olive2,x,y,z+side*.198,r*.604,.034,'z');
+   cyl(gear,olive,x,y,z+side*.227,.108,.085,'z');cyl(gear,light,x,y,z+side*.267,.066,.013,'z',1,10);
+   for(let j=0;j<10;j++){const a=pi*j/5;
+    cyl(gear,end?black:edge,x+Math.cos(a)*.161,y+Math.sin(a)*.161,z+side*.219,end?.039:.023,.015,'z',1,8);
+    cyl(gear,light,x+Math.cos(a)*.091,y+Math.sin(a)*.091,z+side*.257,.009,.023,'z',1,6)
+   }
+  }
+  cyl(hull,olive,-2.445,1.554,1.134*side,.112,.207,'x');cyl(hull,0xeeddb1,-2.553,1.554,1.134*side,.093,.025,'x');
+  for(const a of [-1,1])box(hull,edge,-2.445,1.529,1.134*side+a*.136,.047,.327,.023);
+  box(hull,edge,-2.445,1.685,1.134*side,.05,.024,.314)
+ }
+ for(let x of [-1.485,-.8]){
+  cyl(hull,edge,x,1.624,.858,.324,.095);cyl(hull,olive,x,1.694,.858,.286,.06);
+  for(let i=-1;i<2;i++){let a=i*.62;box(hull,shade,x-.267*Math.cos(a),1.724,.858+.267*Math.sin(a),.093,.125,.146,0,0,a)}
+ }
+ box(hull,steel,-1.16,1.618,-.652,1.147,.052,.864);
+ for(let i=0;i<18;i++)box(hull,olive2,-1.681+i*.061,1.669,-.652,.038,.064,.827,-.32);
+ for(let z of [-1.136,-.17])box(hull,light,-1.15,1.648,z,1.21,.067,.039);
+ cyl(tur,shade,0,0,0,.838,.106);cyl(tur,olive,0,.243,0,.865,.416,'y',.74,32);
+ cyl(tur,light,0,.448,0,.653,.04);cyl(tur,olive2,.122,.503,.135,.365,.095);
+ cyl(tur,olive,.122,.569,.135,.31,.06);
+ for(let j=0;j<9;j++){const a=pi*2*j/9;box(tur,edge,.122+.35*Math.cos(a),.568,.135+.35*Math.sin(a),.119,.094,.141,0,0,-a)}
+ cyl(tur,edge,.414,.596,-.365,.044,.321);cyl(tur,steel,.414,1.045,-.365,.009,.749);
+ cyl(tur,shade,-.606,.305,0,.27,.54,'z');box(tube,edge,-.157,0,0,.432,.341,.449);
+ cyl(tube,edge,-.523,0,0,.108,.546,'x',.87);cyl(tube,olive2,-1.37,0,0,.074,1.36,'x',.82);
+ for(let x of [-.868,-1.77,-2.04])cyl(tube,steel,x,0,0,.083,.061,'x');
+ cyl(tube,black,-2.074,0,0,.059,.004,'x');cyl(tube,black,-.505,0,-.196,.03,.69,'x');
+ box(rail,shade,-.708,.22,0,1.047,.042,.137);cyl(rail,0x787955,-.718,.327,0,.081,.824,'x');
+ cyl(rail,shade,-1.232,.327,0,.085,.231,'x',.13);
+ for(let a=0;a<4;a++)box(rail,edge,-.454,.327,0,.265,.022,.377,0,.785+a*pi/2);
+ cyl(upgrade,edge,-.068,.683,-.451,.072,.44);cyl(upgrade,olive,-.175,.89,-.451,.129,1.143,'x');
+ for(let x of [-.721,-.387,.125,.376])cyl(upgrade,shade,x,.89,-.451,.142,.06,'x');
+ // Скобы, пальцы траков, петли, крышки смотровых приборов и защитные дуги
+ for (const s of [-1,1]) {
+   for (let x of [-2.57,-1.7,-.85,.02]) {
+     box(hull,shade,x,1.128,s*1.382,.144,.16,.045);
+     cyl(hull,light,x,1.18,s*1.423,.025,.02,'z',1,8)
+   }
+   for (let x of [.46,1.09,1.7,2.34,2.9]) {
+     box(hull,shade,x,1.617,s*1.296,.036,.114,.038);
+     cyl(hull,edge,x-.28,1.682,s*1.295,.022,.576,'x')
+   }
+   for(let i=0;i<18;i++)cyl(hull,light,-1.55+i*.26,1.523,s*1.38,.014,.026,'z',1,7);
+   for(let x of [-1.76,-.85,.12,.98,1.79])cyl(gear,edge,x,.836,s*1.226,.112,.29,'z');
+   for(let x of [-2.2,-1.345,-.485,.375,1.237,2.1])box(gear,shade,x-.13,.558,s*1.11,.48,.138,.17,-.55);
+   box(hull,steel,3.045,.834,s*1.245,.108,.438,.438,-.28);
+   for(let x of [-.9,.45,1.76,2.64])box(hull,light,x,1.187,s*1.407,.20,.033,.049);
+   for(let i=0;i<5;i++)cyl(hull,light,-2.974+.13*i,1.41+.039*i,s*1.109,.012,.05,'y',1,6);
+ }
+ for(let x of [-.02,.16,.34]){box(tur,edge,x,.238,.796,.038,.184,.078,0,-.45);box(tur,olive,x,.29,.778,.04,.034,.14)}
+ box(tur,edge,-.452,.444,.346,.31,.173,.238);box(tur,glass,-.618,.476,.346,.035,.092,.163);
+ for(let i=0;i<17;i++)cyl(tur,light,.59*Math.cos(2*pi*i/17),.47,.59*Math.sin(2*pi*i/17),.017,.02,'y',1,6);
+ for(const {g,shape,c,arr} of pending.values()){
+  const m=new T.InstancedMesh(shape,material(c),arr.length);arr.forEach((v,i)=>m.setMatrixAt(i,v));m.castShadow=true;m.receiveShadow=true;g.add(m)
+ }
+ const sun=new T.DirectionalLight(0xffefd8,2.15);sun.position.set(-5,8,4);sun.castShadow=true;
+ Object.assign(sun.shadow.camera,{left:-5,right:5,bottom:-5,top:5,near:1,far:23});sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=.021;
+ const rim=new T.DirectionalLight(0xd0e6ff,2.45);rim.position.set(1,3,-5);
+ const shadow=new T.Mesh(new T.PlaneGeometry(16,16),new T.ShadowMaterial({opacity:.45}));shadow.rotation.x=-pi/2;shadow.position.y=.006;
+ const floorMat=new T.MeshStandardMaterial({color:X.dark()?0x283239:0xaeb4ac,roughness:.83});
+ const platform=new T.Mesh(new T.CylinderGeometry(3.84,3.91,.068,120),floorMat);
+ platform.scale.z=.63;platform.position.y=-.031;platform.receiveShadow=true;base.add(platform);
+ const seam=new T.Mesh(new T.TorusGeometry(3.71,.008,6,150),new T.MeshBasicMaterial({color:X.dark()?0x596568:0xd9dfd9}));
+ seam.rotation.x=pi/2;seam.scale.y=.63;seam.position.y=.008;base.add(seam);
+ stage.add(sun,rim,new T.HemisphereLight(0xfff9ec,0xb7bdce,1.3),shadow);
+ let az=-.71,elev=.32,drag=null,mode='body',later=false,stop=false;
+ function draw(){
+  if(stop||!el.clientWidth||!el.clientHeight)return;
+  const w=el.clientWidth,h=el.clientHeight,span=Math.max(8.13,h?4.65*w/h:8.13);
+  renderer.setSize(w,h,false);camera.left=-span/2;camera.right=span/2;camera.top=span*h/w/2;camera.bottom=-camera.top;
+  camera.position.set(15*Math.sin(az)*Math.cos(elev),1.16+15*Math.sin(elev),15*Math.cos(az)*Math.cos(elev));camera.lookAt(0,1.16,0);camera.updateProjectionMatrix();renderer.render(stage,camera)
+ }
+ function update(key,mod,slope=7){
+   base.rotation.z=shadow.rotation.z=0; base.rotation.z=key==='gun'?-slope*pi/180:0;shadow.rotation.set(-pi/2,0,0);shadow.rotateY(base.rotation.z);
+   later=mod;mode=key;upgrade.visible=mod;rail.visible=!mod;
+   tube.rotation.z=key==='gun'?4*pi/180:0;
+   az=({gun:0,body:-.71,back:2.41,rocket:-.93,gear:.21})[key];
+   elev=({gun:.04,body:.32,back:.49,rocket:.48,gear:.09})[key];draw()
+ }
+ const obs=new ResizeObserver(draw);obs.observe(el);
+ cv.onpointerdown=e=>{drag={x:e.clientX,y:e.clientY,a:az,h:elev};cv.setPointerCapture(e.pointerId)};
+ cv.onpointermove=e=>{if(!drag)return;az=drag.a-(e.clientX-drag.x)*.009;elev=Math.max(.015,Math.min(1.38,drag.h+(e.pointerType==='touch'?0:e.clientY-drag.y)*.007));draw()};
+ cv.onpointercancel=()=>drag=null;
+ cv.onpointerup=e=>{
+   if(drag&&Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<6){
+    const r=cv.getBoundingClientRect(),ray=new T.Raycaster();ray.setFromCamera({x:(e.clientX-r.left)*2/r.width-1,y:1-(e.clientY-r.top)*2/r.height},camera);
+    const hit=ray.intersectObject(base,true).find(q=>!(q.object.parent===rail&&later||q.object.parent===upgrade&&!later));
+    if(hit){const g=hit.object.parent;change(g===rail||g===upgrade?'rocket':g===tur||g===tube?'gun':g===gear?'gear':hit.point.x>.7?'back':'body')}
+   }drag=null
+ };
+ update(mode,later);
+ return {update,poster:()=>cv.toDataURL('image/webp',.94),destroy(){stop=true;obs.disconnect();geos.forEach(g=>g.dispose());mats.forEach(m=>m.dispose());base.traverse(m=>{if(m.isInstancedMesh)m.dispose()});platform.geometry.dispose();floorMat.dispose();seam.geometry.dispose();seam.material.dispose();shadow.geometry.dispose();shadow.material.dispose();sun.shadow.dispose();renderer.dispose();renderer.forceContextLoss()}}
+};
diff --git a/hangar/js/briefing.js b/hangar/js/briefing.js
new file mode 100644
index 0000000..677b432
--- /dev/null
+++ b/hangar/js/briefing.js
@@ -0,0 +1,92 @@
+/* Игровые впечатления отделены от чисел из карточек. */
+(function(X,K) {
+'use strict';
+const cards={
+ su_25:['Ударил по земле. А как уйти?','Штурмовик для коротких заходов. Лётчика защищает бронекапсула, но двигатели, крыло и управление всё ещё уязвимы.',
+ 'Подойдёт, если любишь штурмовку. Если хочешь догнать истребитель после разворота, «Грач» разочарует.',
+ 'С‑25О летят без захвата. На первом вылете можно сосредоточиться на метке прицела.',
+ 'С полной загрузкой труднее развернуться. В затяжном вираже скорость уходит быстро.',
+ 'Для пробного вылета выбери четыре С‑25О. Включи в игре вычислитель для ракет и сравни, как уходит метка при смене угла пикирования.'],
+ su_33:['Палубный тяжеловес','Для посадки на корабль Су‑27 получил усиленное шасси и складывающееся крыло. На малой скорости нос слушается руля, но потерянный разгон придётся возвращать.',
+ 'Бери, если нравится вести цель радаром. Если после пуска сразу хочешь переключаться на следующую, Р‑27ЭР утомит.',
+ 'Разные способы наведения. Р‑27ЭР работает с радаром, Р‑73 ищет тепло.',
+ 'Р‑27ЭР требует сопровождения. Резко отвернёшь и потеряешь захват — ракета может промахнуться.',
+ 'Разбери один захват в тренировке. Следи за рамкой цели при развороте. Она пропала? Сначала разберись почему, затем расходуй следующую ракету.'],
+ mi_28nm:['Две ЛМУР, два способа играть','У «Ночного охотника» радар над винтом, оптика на носу. Когда из-за холма уже виден значок на радаре, камера ещё может смотреть прямо в склон.',
+ 'Бери, если нравится искать цель через камеру. Если при этом забываешь следить за вертолётом, сначала попробуй обычную ЛМУР.',
+ 'Обычная ЛМУР запоминает цель до старта. У ЛМУР (УПР) можно выбрать её в полёте.',
+ 'Пока смотришь глазами ракеты, легко пропустить предупреждение или заметить крен слишком поздно.',
+ 'Сравни оба варианта в пробном вылете. У первой проверь рамку до пуска, у второй потренируйся возвращаться из камеры к вертолёту.'],
+ ka_50:['Что приходится делать одному','У «Чёрной акулы» один пилот. Два винта на одной оси вращаются в разные стороны, поэтому рулевой винт на хвосте не нужен.',
+ 'Бери, если любишь удерживать цель в прицеле. Если хочешь сразу спрятаться после пуска, «Вихрь» будет раздражать.',
+ 'В прицеле можно поправлять наведение «Вихря», пока ракета летит.',
+ 'Потеряешь цель за складкой рельефа — ракета сама за ней не свернёт.',
+ 'В пробном вылете проследи за одной ракетой до конца. Обрати внимание, сколько времени приходится одновременно вести прицел и следить за высотой.'],
+ mig_29_9_12_sniper:['Резкий первый разворот','Румынская модернизация МиГ‑29 в итальянской ветке игры. Машина быстро переводит нос на цель, но за крутой разворот расплачивается скоростью.',
+ 'Подойдёт для короткого сближения. Если привык тянуть ручку до упора весь бой, на втором круге может не хватить скорости.',
+ 'С нашлемным прицелом можно указать Р‑73 цель в стороне от носа.',
+ 'Р‑27ЭР1 зависит от захвата радаром. Для Р‑73 важны тепло цели и помехи от ловушек.',
+ 'В тренировке начни два разворота на одинаковой скорости. Один пройди плавно, второй резко. Сравни скорость на выходе.'],
+ f_14d:['Радару тоже нужна помощь','Тяжёлый палубный истребитель. Крыло само меняет стреловидность. Самое непривычное в игре — следить сразу за несколькими отметками.',
+ 'Бери, если тебе интересен радар. Если ждёшь гарантированных попаданий «Феникса» по дальним отметкам, будешь разочарован.',
+ 'У AIM‑54 есть собственный радар для заключительной части полёта.',
+ 'До перехода на собственный поиск ракете важны обновления положения цели. Далёкая отметка ещё не обещает попадания.',
+ 'Открой вкладку радара и попробуй удержать одну отметку в сопровождении. Затем посмотри, что происходит, когда она уходит из сектора обзора.'],
+ su_30sm2:['Много оружия, мало времени','Тяжёлый многоцелевой истребитель. В одном вылете можно работать по воздуху и по земле, но у каждой подвески свой прицел.',
+ 'Подойдёт, если любишь подбирать набор под задачу. Если путаешься в режимах, начни с одного типа ракет.',
+ 'На одном самолёте можно сравнить Х‑38МТ с тепловым наведением и Х‑38МЛ с лазерным.',
+ 'Буква в конце меняет весь пуск. Для Х‑38МЛ нужна подсветка цели.',
+ 'Открой пресеты, выбери подвеску и проверь её полное название в списке. В игре убедись, что выбрано именно это оружие.'],
+ 'a-26c':['Быстрый, пока летишь прямо','Двухмоторный бомбардировщик. Часть пулемётов смотрит вперёд, остальные работают в оборонительных установках.',
+ 'Бери, если любишь планировать один заход. Если захочешь прямо над базой перекрутить истребитель, габариты дадут о себе знать.',
+ 'После сброса остаются курсовые пулемёты. Можно продолжать вылет без бомб.',
+ 'В крутом развороте тяжёлая машина быстро теряет запас скорости.',
+ 'В пробном вылете сравни два готовых варианта бомбовой нагрузки. Проверь, сколько раз нужно нажать сброс, чтобы опустел отсек.']
+};
+X.brief=function(p){
+ const c=cards[p.id];
+ if(c)return c;
+ const x=K.tx(p),q=K.traits(p),heli=K.heli(p),bomb=p.cls==='exp_bomber',n=p.w.length;
+ const cls=heli?'Вертолёт':bomb?'Бомбардировщик':K.CLS[p.cls]||'Самолёт';
+ // Выбираем игровой сценарий по доступным системам. Сравнение виража
+ // только с соседями по БР, абсолютная скорость в реальном бою меняется.
+ const weapons=K.arms(p),find=key=>weapons.find(w=>w.k===key);
+ const active=find('arh'),semi=find('sarh'),beam=find('beam'),ir=find('ir'),guided=find('agt')||find('agi');
+ let note,task;
+ if(heli){
+   note=beam?'Подойдёт, если нравится вести цель до самого попадания. С '+beam.a.n+' одновременно придётся следить за высотой.':'Присмотрись, если нравится летать на малой скорости и работать с оптикой. На поиск цели уходит время.';
+   task='В пробном вылете запомни высоту, перейди в прицел, затем вернись в кабину. Проверь, насколько успел сместиться вертолёт.';
+ }else if(bomb){
+   note='Бери, если нравится планировать заход заранее. В затяжной погоне за истребителем будет тяжело.';
+   task='В пробном вылете сбрось часть бомб. Посмотри, с какой стороны ушёл груз и как самолёт реагирует на поворот.';
+ }else if(active||semi){
+   note=active?'Подойдёт, если любишь работать с радаром. У '+active.a.n+' есть собственная головка, но важно понять, когда она увидит цель.':'Бери, если нравится удерживать захват радаром. С '+semi.a.n+' резкий разворот сразу после пуска может сорвать наведение.';
+   task='В пробном вылете возьми на сопровождение одну отметку и начни разворот. Заметь, когда исчезает рамка и что в этот момент видно на радаре.';
+ }else if(guided){
+   note='Подойдёт, если нравится искать технику в прицеле. С '+guided.a.n+' придётся отличать отметку на местности от захвата движущейся машины.';
+   task='Выбери '+guided.a.n+' и найди в пресетах, как выглядит захват. Сравни с тем, что видишь в пробном вылете.';
+ }else if(ir){
+   note='Для тех, кому нравится ловить момент для пуска. У '+ir.a.n+' захват зависит от ракурса и нагрева цели.';
+   task='В пробном вылете посмотри на один самолёт спереди и сзади. Отметь, как меняется момент захвата '+ir.a.n+'.';
+ }else {
+   const group=K.P.filter(t=>t!==p&&!K.heli(t)&&t.turn>0&&Math.abs(t.h-p.h)<=1);
+   const tight=group.length>=5&&p.turn>0&&group.filter(t=>t.turn>p.turn).length/group.length>=.65;
+   note=tight?'Попробуй, если любишь виражи. По времени разворота машина опережает большинство соседей по рейтингу.':n?'Подойдёт, если любишь менять задачу от вылета к вылету. Учти, что груз меняет разгон и вираж.':'Подойдёт, если хочешь тренировать стрельбу из встроенного оружия. Запас боеприпасов придётся контролировать самому.';
+   task=tight?'Запомни скорость перед первым полным виражом и сравни со скоростью после второго. Время круга в карточке не показывает эту потерю.':n?'Выполни одинаковый разворот с грузом и без него. Сравни скорость на выходе.':'Дай короткую очередь в пробном вылете. Проверь остаток боеприпасов и сколько таких очередей тебе хватит.';
+ }
+ return [x[1]||K.name(p),x[2]||cls+' · '+K.C[p.c],note,q.good[0]||cls,q.bad[0]||'Результат зависит от модификаций и навыков экипажа.',task||x[3]||note];
+};
+const previousTraits=K.traits;
+K.traits=function(p){
+ const c=cards[p.id];
+ return c?{good:[c[3]],bad:[c[4]]}:previousTraits(p);
+};
+X.briefHtml=function(p){
+ const [title,why,fit,plus,minus,test]=X.brief(p), count=p.w.length;
+ const escape=s=>X.k(X.esc(s));
+ return '<div class="pilot"><div class="introLabel">Перед первым боем</div><h2>'+escape(title)+'</h2><p>'+escape(why)+'</p><div class="fitNote"><b>Кому подойдёт · мнение</b> '+escape(fit)+'</div><div class="trade"><section><h3>Что помогает</h3><p>'+escape(plus)+'</p></section><section><h3>К чему привыкнуть</h3><p>'+escape(minus)+'</p></section></div>'+
+ (test!==fit?'<h3>Попробуй в игре</h3><p>'+escape(test)+'</p>':'')+
+ '<div class="cta">'+(count?'<button class="btn a" data-go="set">Выбрать пресет</button>':p.guns.length?'<button class="btn a" data-go="set">Посмотреть оружие</button>':'')+
+ '<a class="btn o" href="#stat/'+p.id+'">Сравнить</a></div><a class="briefLink" href="#l/fly/'+p.id+'">Тренажёр полёта</a></div>';
+};
+})(window.X,window.K);
diff --git a/hangar/js/core.js b/hangar/js/core.js
index 0574df1..05c188a 100644
--- a/hangar/js/core.js
+++ b/hangar/js/core.js
@@ -2,7 +2,7 @@
 (function () {
 'use strict';
 var D = document, W = window, X = W.X = {}, $ = X.$ = function (s, r) { return (r || D).querySelector(s); }, $$ = X.$$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
-var main = $('#main'), V = '326';
+var main = $('#main'), V = '326-pilot';
 X.esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
 /* [Кнопка] → клавиша; сочетание и знак после клавиши не разрываются на две строки */
 X.k = function (s) { return String(s).replace(/(?:\[[^\]]+\]\s*\+\s*)*\[[^\]]+\][.,:;!?»)]*/g, function (m) { var h = m.replace(/\[([^\]]+)\]/g, function (z, q) { return '<kbd>' + (X.keyText ? X.keyText(q) : q) + '</kbd>'; }); return /\]$/.test(m) && m.indexOf('+') < 0 ? h : '<span class="nw">' + h + '</span>'; }); };
@@ -58,11 +58,8 @@ X.zoomer = function (get, set, near) {
   (function sync() { if (dead) return; setTimeout(sync, 180); if (!R.isConnected || performance.now() < hold) return; var d = get(); if (d != null) { var v = pos(d); if (Math.abs(v - i.value) > .8) show(v); } })();
   show(0); R.off = function () { dead = true; }; return R;
 };
-/* колесо над моделью: вверх — ближе. Вниз — дальше, а когда модель уже целиком, листается страница */
-X.wheelz = function (el, get, set, near) {
-  var till = 0; near = near || .14; function f(e) { if (e.ctrlKey || e.metaKey || e.defaultPrevented) return; var d = get(); if (d == null) return; var up = e.deltaY < 0; if (up ? scrollY > 4 : d > .985) { if (!up && e.timeStamp < till) e.preventDefault(); return; } e.preventDefault(); var q = Math.max(near, Math.min(1, d * (1 + Math.max(-120, Math.min(120, e.deltaY)) * .0016))); set(q, q >= .999); till = e.timeStamp + 320; }
-  el.addEventListener('wheel', f, { passive: false }); return function () { el.removeEventListener('wheel', f); };
-};
+/* Встроенные модели оставляют прокрутку браузеру. В полноэкранном режиме работает V3D. */
+X.wheelz = function () { return function () {}; };
 VQ.box = function () { var d = X.el('<div class="vq"><h4>Графика</h4><p></p></div>'), p = $('p', d), s = X.seg(VQ.N, VQ.v, function (v) { VQ.set(v); p.textContent = VQ.T[v]; }, 'Качество картинки'); s.classList.add('sm'); d.insertBefore(s, p); p.textContent = VQ.T[VQ.v]; var c = X.el('<label class="ck"><input type="checkbox"' + (VQ.fps ? ' checked' : '') + '><span>Показывать кадры в секунду</span></label>'); $('input', c).onchange = function () { VQ.meter(this.checked); }; d.appendChild(c); return d; };
 
 /* появление блоков */
@@ -129,7 +126,7 @@ X.out = function () { var e = X.exit; return e && e.k === 'p' ? ['#' + e.h, 'Н
 /* адреса */
 var R = X.routes = {}, clean = null, pos = {}, cur = null, link = false, first = true;
 X.route = function (k, f) { R[k] = f; };
-var NV = { stat: 'stat', r: 'radars', s: 'radars', radars: 'radars', games: 'games', tanks: 'planes', brif: 'brif', planes: 'planes', engines: 'engines', p: 'planes', e: 'engines', f: 'planes', arms: 'arms', w: 'arms', v: 'planes', vint: 'planes', learn: 'learn', when: 'radars', l: 'learn', dict: 'dict', keys: 'keys' };
+var NV = { ground:'planes', stat: 'stat', r: 'radars', s: 'radars', radars: 'radars', games: 'games', tanks: 'planes', brif: 'brif', planes: 'planes', engines: 'engines', p: 'planes', e: 'engines', f: 'planes', arms: 'arms', w: 'arms', v: 'planes', vint: 'planes', learn: 'learn', when: 'radars', l: 'learn', dict: 'dict', keys: 'keys' };
 /* запоминаем, где на экране была нажатая ссылка. Вернулся — держим её на том же месте, пока страница достраивается. Начал листать сам — отпускаем */
 var AN = {};
 function hold(h) {
@@ -151,7 +148,7 @@ function go() {
     D.body.classList.remove('menu', 'play'); $('#brg').setAttribute('aria-expanded', 'false'); main.textContent = ''; cur = h;
     var r; try { r = f(a, main) || {}; } catch (e) { console.error(e); r = {}; main.innerHTML = '<div class="wrap sec"><h2>Здесь что‑то сломалось</h2><p class="lead">Обнови страницу. Не помогло — вернись в <a class="lnk" href="#planes">самолёты</a></p></div>'; }
     clean = r.off; if (k !== 'l') X.exit = { h: h, k: k, t: r.t || '' }; D.title = (r.t ? r.t + ' · ' : '') + 'Выкатка';
-    $$('#nav a').forEach(function (q) { if (q.hash === '#' + NV[k]) q.setAttribute('aria-current', 'page'); else q.removeAttribute('aria-current'); }); var mo = $('#more'), mi = $('#mre [aria-current]'); mo.classList.toggle('in', !!mi); mo.textContent = mi ? $('b', mi).textContent : 'Ещё'; mshut(); X.navi();
+    $$('#nav a').forEach(function (q) { if (q.hash === '#' + NV[k]) q.setAttribute('aria-current', 'page'); else q.removeAttribute('aria-current'); }); var mo = $('#more'), mi = $('#mre [aria-current]'); mo.classList.toggle('in', !!mi); mo.textContent = 'Ещё'; mshut(); X.navi();
     X.terms(main); X.reveal(main); scrollTo(0, back ? pos[h] || 0 : 0); if (back) hold(h);
     requestAnimationFrame(function () { main.classList.remove('go'); });
     if (!first && !back) main.focus({ preventScroll: true }); first = false;
@@ -189,7 +186,7 @@ var norm = function (s) { return String(s).toLowerCase().replace(/ё/g, 'е').re
 /* как это зовут по‑русски */
 var ALS = [[/^AIM-120|^RB 99/, 'амраам|слэммер'], [/^Firestreak/, 'файрстрик'], [/^Red Top/, 'редтоп'], [/^Skyflash|^RB71/, 'скайфлэш'], [/^Derby/, 'дерби'], [/^Python/, 'питон'], [/Magic/, 'мажик|мэджик'], [/^MICA/, 'мика'], [/^AGM-88/, 'харм|harm'], [/^Hydra/, 'гидра'], [/^Zuni/, 'зуни'], [/^SPICE/, 'спайс'], [/^HS 293/, 'хеншель'], [/^PC 1400/, 'фрицикс|фриц'], [/^GBU-39/, 'сдб|sdb'], [/JDAM/, 'джедам|джидам'], [/^Х-25/, 'х25'], [/^Aspid/, 'аспид'], [/^Mistel/, 'мистель'], [/^Спецбоеприпас/, 'унитаз|туалет|толчок|toilet']];
 function index() {
-  ix = [];
+  ix = [{h:'#ground/bmp1',n:'БМП‑1',s:'СССР · Лёгкий танк · Первый бой',q:'бмп1|bmp1|боеваямашинапехоты|гром|конкурс',w:2}];
   K.P.forEach(function (p) { var t = K.type(p) || {}, x = K.tx(p); ix.push({ h: '#p/' + p.id, n: K.name(p) + ((K.nick(p) || {}).n ? ' ' + K.nick(p).n : ''), s: K.CLS[p.cls] + ', ' + K.C[p.c] + ', ' + K.br(p.g || p.h), im: 'img/s/' + p.id + '.webp', q: norm([p.n, p.f, p.id, x[0], (K.nick(p) || {}).n, t.nato, t.idx].join('|')), w: 3 }); });
   K.A.forEach(function (a, i) { var g = AGOF(a.k); var F = AFOF(a), z = F && !/^(Red Top|Derby|Aspid|Skyflash|RB71)/.test(a.n) && /^«([^»]+)»/.exec(F[4]), u = /^Спецбоеприпас/.test(a.n); /* прозвище стоит первым словом истории */ ix.push({ h: '#w/' + i, n: K.nb(a.n), s: u ? 'Унитаз с авианосца' : (z ? '«' + z[1] + '». ' : '') + (g ? g[2] : ''), im: 'img/w/' + i + '.webp', q: norm(a.n + (z ? '|' + z[1] : '') + ALS.reduce(function (s, q) { return q[0].test(a.n) ? s + '|' + q[1] : s; }, '')), w: 2 }); });
   Object.keys(GUN.G).forEach(function (g) { ix.push({ h: '#w/' + encodeURIComponent('g:' + g), n: K.nb(g), s: 'Пушки и пулемёты', im: 'img/w/' + encodeURIComponent(X.wkey('g:' + g)) + '.webp', q: norm(g), w: 1 }); });
diff --git a/hangar/js/ground.js b/hangar/js/ground.js
new file mode 100644
index 0000000..b013f9e
--- /dev/null
+++ b/hangar/js/ground.js
@@ -0,0 +1,47 @@
+/* Первый разбор наземной техники. Числа относятся к игровой карточке РБ. */
+(function(X){
+ const tabs={body:'Сводка',gun:'Пушка',rocket:'Ракета',gear:'Ходовая',back:'Десант'};
+ const info={
+ body:['Зачем ей такая тонкая броня?','БМП‑1 везла пехоту вместе с танками и должна была сама переплывать реки. Под десант оставили всю корму, а ради плавучести пришлось экономить вес.','В War Thunder перевозить отделение не нужно. Тебе достаются подвижность, разведка и сразу два вида оружия. Вместе с ними достались и компромиссы.','Займёшь удобное место раньше тяжёлой машины. Можно отметить противника для команды.','Борт корпуса всего 18 мм. Даже короткая очередь из автопушки может закончить выезд.'],
+ gun:['Вижу цель, а прицел выше','У «Грома» калибр 73 мм. Это короткая пушка, которая стреляет гранатами по одной. Длинной очереди, как на БМП‑2, здесь не будет.','Пушка опускается всего на 4°. Когда нос корпуса смотрит вверх, стволу может не хватить хода даже до горизонта. Проверь это на схеме ниже.'],
+ rocket:['Почему ракета слушается иначе?','В игре одновременно доступны пушка и управляемая ракета. После исследования модуля БМП‑1П можно сменить вариант вооружения. Меняется даже то, чем ты управляешь.','В пробном выезде проверь выбранную модификацию. У обеих версий по четыре ракеты. Привычка от одной может мешать на другой.'],
+ gear:['Быстро вперёд, медленно назад','Лёгкий корпус и гусеницы дают подвижность. Карточка РБ показывает до 65 км/ч вперёд и всего 11 км/ч назад. На грунте результат зависит и от рельефа.','В пробном выезде пройди один и тот же отрезок вперёд и задним ходом. Обрати внимание на время, которое уходит, чтобы вернуться за укрытие.'],
+ back:['Почему двери сзади?','Впереди рядом с водителем стоит двигатель. Башня смещена к середине корпуса. Так в корме осталось место для пехоты и двух дверей.','В обычном танковом бою War Thunder высадки пехоты нет. У тебя три члена экипажа. Пустое десантное отделение не прибавляет машине брони.']
+ };
+ const button=(k,label)=>'<button type="button" data-part="'+k+'">'+label+'</button>';
+ X.route('ground',function(a,m){
+ let key=a.split('/')[1]||'body',mod=false,v=null,dead=false,slope=7;
+ if(!Object.hasOwn(tabs,key))key='body';
+ m.innerHTML='<div class="vx bmp"><div class="vxl"><div class="garage"><div class="bTitle"><a href="#tanks">Наземная техника</a><h1>БМП‑1</h1><p>СССР · Лёгкий танк · V ранг · РБ 7,7</p></div><div class="maquette"><img src="img/bmp1.webp" alt="БМП‑1. Учебная модель"></div><div class="bmpButtons">'+Object.keys(tabs).slice(1).map(k=>button(k,tabs[k])).join('')+'</div><p class="spinHelp">Поверни машину или нажми на деталь</p></div></div><div class="vxr"><div class="vxt">'+['body','gun','rocket','back'].map(k=>button(k,k==='back'?'История':tabs[k])).join('')+'</div><article class="vxp pilot" aria-live="polite"></article></div></div>';
+ const el=m.querySelector('.maquette'),article=m.querySelector('article');
+ function hill(){
+  const fall=slope-4,Y=78-168*Math.tan(fall*Math.PI/180);
+  return '<div class="hill"><h3>Хватает ли склонения?</h3><svg viewBox="0 0 344 139" aria-hidden="true"><path d="M0 114 H344 M10 78 H189" stroke="currentColor" opacity=".38" stroke-dasharray="4 4"/><g transform="translate(344 0) scale(-1 1)"><g transform="rotate('+(-slope)+' 155 78)"><path d="M0 114 H242 L344 160 H0" fill="#80909a" opacity=".24"/><path d="M0 114 H241" stroke="currentColor"/><rect x="57" y="95" width="172" height="18" rx="9" fill="#45545a"/><path d="M44 86H181L240 96 211 102H48Z M118 86l10-15h31l13 15" fill="#96a67c"/><path d="M155 78l68 4.75" stroke="#90a27b" stroke-width="6"/></g><path d="M223 '+(78+(Y-78)*.40)+' L323 '+Y+'" stroke="var(--ac)" stroke-width="2" stroke-dasharray="6 4"/></g><text x="329" y="31" fill="var(--ink)" text-anchor="end" font-size="15">'+(fall>0?'+':'')+fall+'° к горизонту</text></svg><label>Подъём носа <b>'+slope+'°</b></label><p>'+(fall>0?'Даже на упоре ствол смотрит выше горизонта.':fall===0?'Ствол горизонтален. Запаса вниз уже нет.':'Ствол можно опустить ниже горизонта.')+'</p></div>'
+ }
+ function render(){
+  const t=info[key],isGun=key==='gun',isRocket=key==='rocket',main=key==='body';
+  article.innerHTML='<div class="introLabel">'+(main?'Перед первым боем':tabs[key])+'</div><h2>'+t[0]+'</h2><p>'+t[1]+'</p><p style="margin-top:12px">'+t[2]+'</p>'+
+   (main?'<div class="fitNote"><b>Мнение</b>Бери, если тебе нравится первым увидеть противника и помочь команде. Если любишь размениваться выстрелами в лоб, будет тяжело.</div><div class="trade"><section><h3>Что помогает</h3><p>'+t[3]+'</p></section><section><h3>К чему привыкнуть</h3><p>'+t[4]+'</p></section></div><button type="button" class="btn a" data-part="gun">Проверить пушку на склоне</button>':'')+
+   (isGun?'<div id="pitch">'+hill()+'</div><input aria-label="Подъём носа в градусах" type="range" min="0" max="12" value="'+slope+'"><p class="cap">Сдвинь ползунок. На схеме ствол на нижнем упоре. Пунктир показывает его направление. Полёт гранаты здесь не рассчитывается.</p>':'')+
+   (isRocket?'<div class="bmpButtons config"><button data-mod="0" aria-pressed="'+!mod+'">БМП‑1</button><button data-mod="1" aria-pressed="'+mod+'">БМП‑1П</button></div><div class="fitNote"><b>'+(mod?'9М113 «Конкурс»':'9М14 «Малютка»')+'</b>'+(mod?'Пусковая установка на крыше башни. В РБ удерживай прицел на цели. Перезарядка пушки зависит от экипажа.':'Направляющая над стволом. В РБ ракету доворачиваешь вручную. Проверь, какие клавиши назначены у тебя в игре. Пушку заряжает автомат.')+'</div>':'')+
+   (!main?'<div class="cta"><button class="btn o" data-part="body">К сводке</button><button class="btn a" data-part="'+(isGun?'rocket':'gun')+'">'+(isGun?'Сравнить ракеты':'Проверить пушку')+'</button></div>':'')+
+   '<h3 class="vhq">Проверь себя</h3><p>На подъёме в 7° ствол опущен до упора. Куда он смотрит?</p><div class="bmpButtons quiz"><button data-ans="1">Выше горизонта</button><button data-ans="0">Ниже горизонта</button></div><p class="explain" role="status"></p><a class="briefLink" href="https://wiki.warthunder.ru/unit/ussr_bmp_1" target="_blank" rel="noopener">БМП‑1 в War Thunder Wiki</a><p class="cap">Учебная модель. Размеры и расположение узлов упрощены.</p>';
+  m.querySelectorAll('[data-part]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.part===key)));
+  const range=article.querySelector('input'); if(range)range.oninput=()=>{slope=+range.value;if(v)v.update(key,mod,slope);article.querySelector('#pitch').innerHTML=hill()};
+  if(v)v.update(key,mod,slope)
+ }
+ function change(k){
+   key=k; X.set('ground/bmp1'+(k==='body'?'':'/'+k));render();
+   if(window.innerWidth>=1000)window.scrollTo(0,0);else if(m.getBoundingClientRect().top<-el.offsetHeight)el.scrollIntoView({block:'start',behavior:'instant'})
+ }
+ m.querySelector('.bmp').onclick=e=>{
+  const b=e.target.closest('button');if(!b)return;
+  if(b.dataset.part)change(b.dataset.part);
+  if(b.dataset.mod!=null){mod=!!+b.dataset.mod;render();article.querySelector('[data-mod="'+Number(mod)+'"]').focus({preventScroll:true})}
+  if(b.dataset.ans!=null){const good=b.dataset.ans==='1';article.querySelector('.explain').textContent=(good?'Верно. ':'Проверь разницу углов. ')+'Семь градусов подъёма минус четыре градуса склонения. Ствол смотрит на три градуса вверх.';article.querySelectorAll('[data-ans]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}
+ };
+ render();
+ Promise.all([X.js('js/three.min.js'),X.js('js/bmp.js')]).then(()=>{if(dead)return;v=window.bmpStudio(el,change);v.update(key,mod,slope);el.classList.add('loaded')}).catch(()=>{m.querySelector('.spinHelp').textContent='Выбери деталь кнопкой под изображением'});
+ return {t:'БМП‑1',off(){dead=true;if(v)v.destroy()}}
+ });
+})(window.X);
diff --git a/hangar/js/home.js b/hangar/js/home.js
index 23bcc84..519f3e7 100644
--- a/hangar/js/home.js
+++ b/hangar/js/home.js
@@ -9,23 +9,23 @@ function today() { var d = new Date(), n = Math.floor((d.getTime() - d.getTimezo
 X.seen = function (id) { var L = X.mem('seen') || []; if (id) { L = [id].concat(L.filter(function (z) { return z !== id; })).slice(0, 8); X.mem('seen', L); } return L; };
 
 X.route('home', function (a, m) {
-  var p = today(), nk = K.nick(p), x = K.tx(p), sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); }), nh = K.P.filter(K.heli).length, np = K.P.length - nh, seen = X.seen().map(function (i) { return K.by[i]; }).filter(Boolean), ne = (window.EN || []).length;
+  var p = today(), nk = K.nick(p), x = X.brief(p), sale = K.P.filter(K.sale).sort(function (a, b) { return (b.g || b.h) - (a.g || a.h); }), nh = K.P.filter(K.heli).length, np = K.P.length - nh, seen = X.seen().map(function (i) { return K.by[i]; }).filter(Boolean), ne = (window.EN || []).length;
   var fast = (seen.length > 2 ? seen : ['su_25', 'mi_28nm', 'a_10a_early', 'mig_29_9_12_sniper', 'su_33'].map(function (i) { return K.by[i]; }).filter(Boolean)).slice(0, 5);
-  var DO = [['#planes', 'Самолёты', np], ['#planes/heli', 'Вертолёты', nh], ['#tanks', 'Танки и зенитки', 5], ['#engines', 'Моторы', ne]];
+  var DO = [['#planes', 'Самолёты', np], ['#planes/heli', 'Вертолёты', nh], ['#tanks', 'Наземная техника', 6], ['#engines', 'Моторы', ne]];
   var Q = [
     ['find', 'Купил машину. Что на неё вешать?', 'У каждой готовые наборы: на танки, на зенитку, на самолёты.', X.wimg(253)],
     ['#l/spo', 'Пищит в кабине. Это по мне?', 'Кто на тебя смотрит, с какой стороны и пора ли уходить.', '<canvas class="sc" data-s="spo" width="420" height="420"></canvas>'],
     ['#when', 'Когда пускать ракету?', 'С какой дальности попадёт, а когда выбросишь зря.', X.wimg(352)],
-    ['#v/leo', 'Куда стрелять танку?', 'Разрежь его и посмотри, где снаряды и люди.', '<img src="img/v/leo.webp" alt="" loading="lazy" decoding="async">'],
+    ['#ground/bmp1', 'Почему БМП‑1 такая неудобная?', 'Попробуй опустить пушку на склоне и сравни две модификации.', '<img src="img/bmp1.webp" alt="" loading="lazy" decoding="async">'],
     ['#stat/su_33+mig_29_9_12_sniper', 'Кто кого: Су‑33 или МиГ‑29?', 'Поставь любые две машины рядом.', X.pimg(K.by.su_33 || p)],
     ['#keys', 'Какие кнопки поставить?', 'Раскладка для правши и файл, который загружается в игру.', '<kbd>R</kbd><kbd>Пробел</kbd>'],
     ['#l/fly', 'Ни разу не летал', 'Первый урок на минуту. Сначала смотришь, потом делаешь сам.', X.pimg(K.by.su_25 || p)]
   ];
   m.innerHTML = '<section class="hm"><div class="hmm"><div class="stg"></div><img class="hmp" src="img/b/' + p.id + '.webp" alt=""></div>' +
-    '<div class="hmt"><h1>То, чему тебя не научили в War Thunder</h1><p class="lead">Изучи технику, разберись в вооружении и освой игровые механики.</p>' +
+    '<div class="hmt"><h1>Пойми машину до первого боя</h1><p class="lead">Выбери технику War Thunder. Загляни внутрь, примерь вооружение и узнай, к чему придётся привыкнуть.</p>' +
     '<button type="button" class="hmf">' + X.I.find + '<span>Найти технику</span><kbd>/</kbd></button>' +
-    '<p class="hmq"><span>' + (seen.length > 2 ? 'Недавно смотрел' : 'Часто открывают') + '</span>' + fast.map(function (z) { return '<a href="#p/' + z.id + '">' + esc(K.name(z)) + '</a>'; }).join('') + '</p></div>' +
-    '<div class="hmd"><small>Машина дня</small><h2><a href="#p/' + p.id + '">' + esc(K.name(p)) + (nk ? ' «' + esc(nk.n) + '»' : '') + '</a></h2><p>' + x[1] + '</p><p class="hml"><a href="#p/' + p.id + '">Чего ждать</a>' + (p.w.length ? '<a href="#p/' + p.id + '/set">Что повесить</a>' : '') + '<a href="#p/' + p.id + '/hist">Откуда взялась</a></p></div>' +
+    '<p class="hmq"><span>' + (seen.length > 2 ? 'Быстрый доступ' : 'С чего начать') + '</span>' + '<a href="#ground/bmp1">БМП‑1</a>'+fast.slice(0,4).map(function (z) { return '<a href="#p/' + z.id + '">' + esc(K.name(z)) + '</a>'; }).join('') + '</p></div>' +
+    '<div class="hmd"><small>Машина дня</small><h2><a href="#p/' + p.id + '">' + esc(K.name(p)) + (nk ? ' «' + esc(nk.n) + '»' : '') + '</a></h2><p>' + esc(x[0]) + '</p><p class="hml"><a href="#p/' + p.id + '">Чего ждать</a>' + (p.w.length ? '<a href="#p/' + p.id + '/set">Что повесить</a>' : '') + '<a href="#p/' + p.id + '/hist">Откуда взялась</a></p></div>' +
     '<nav class="hmn" aria-label="Вся техника">' + DO.map(function (d) { return '<a href="' + d[0] + '"><b>' + d[1] + '</b><span>' + d[2] + '</span></a>'; }).join('') + '</nav></section>' +
     '<section class="sec hma"><div class="wrap"><h2 class="rv">С чем помочь?</h2><ul>' + Q.map(function (q) { return '<li class="rv"><a href="' + (q[0] === 'find' ? '#planes' : q[0]) + '"' + (q[0] === 'find' ? ' data-find' : '') + '><span class="t"><b>' + q[1] + '</b><small>' + q[2] + '</small></span><span class="i">' + q[3] + '</span></a></li>'; }).join('') + '</ul></div></section>' +
     (sale.length ? '<section class="sec" style="padding-top:0"><div class="wrap"><h2 class="rv">Сейчас со скидкой</h2><div class="gp">' + sale.slice(0, 8).map(X.cp).join('') + '</div>' + (sale.length > 8 ? '<p style="margin-top:34px"><a class="btn o" href="#planes/sale">Все со скидкой</a></p>' : '') + '</div></section>' : '');
diff --git a/hangar/js/hub.js b/hangar/js/hub.js
index 3334825..18562c9 100644
--- a/hangar/js/hub.js
+++ b/hangar/js/hub.js
@@ -14,14 +14,14 @@ var IC = {
   rot: '<path d="M12 20v-9M9 20h6M12 11a1.800 1.800 0 100-3.600 1.800 1.800 0 000 3.600zM10.300 9H2.500M13.700 9h7.800M8 14.500h8"/>'
 };
 X.hub = function (k) {
-  var nh = K.P.filter(K.heli).length, L = [['air', '#planes', 'Самолёты', K.P.length - nh], ['heli', '#planes/heli', 'Вертолёты', nh], ['tank', '#tanks', 'Танки и зенитки', 5], ['eng', '#engines', 'Моторы', (window.EN || []).length], ['rot', '#vint/mi', 'Винт', 'в разрезе']];
+  var nh = K.P.filter(K.heli).length, L = [['air', '#planes', 'Самолёты', K.P.length - nh], ['heli', '#planes/heli', 'Вертолёты', nh], ['tank', '#tanks', 'Наземная техника', 6], ['eng', '#engines', 'Моторы', (window.EN || []).length], ['rot', '#vint/mi', 'Винт', 'в разрезе']];
   return '<nav class="hub" aria-label="Что разбираем">' + L.map(function (q) { return '<a href="' + q[1] + '"' + (q[0] === k ? ' aria-current="page"' : '') + '><svg viewBox="0 0 24 24" aria-hidden="true">' + IC[q[0]] + '</svg><b>' + q[2] + '</b>' + (q[3] ? '<span>' + q[3] + '</span>' : '') + '</a>'; }).join('') + '</nav>';
 };
 
 /* ---------- танки ---------- */
 X.route('tanks', function (a, m) {
-  var T = [['t72', 'Т‑72Б', 'СССР, 1985', 'Снаряды стоят кругом под экипажем.'], ['leo', 'Леопард 2A5', 'Германия, 1995', 'Лоб не пробить, зато крыша тонкая.'], ['abrams', 'Абрамс M1A2', 'США, 1992', 'Снаряды за стальной дверью, бей в людей и мотор.'], ['pantsir', 'Панцирь‑С1', 'Россия, 2008', 'Достаёт на 20 километров. Снимай первым.'], ['tung', 'Тунгуска', 'СССР, 1986', 'Дальше восьми километров бессильна.']];
-  m.innerHTML = '<div class="wrap sec hubp">' + X.hub('tank') + '<h1>Танки и зенитки</h1><p class="lead" style="margin-top:20px">Твои цели. Разрежь и посмотри, где у них снаряды и люди.</p><div class="tkg">' + T.map(function (t) { return '<a class="tkc" href="#v/' + t[0] + '"><span><img src="img/v/' + t[0] + '.webp" alt="" loading="lazy"></span><strong>' + t[1] + '</strong><small>' + t[2] + '</small><p>' + t[3] + '</p></a>'; }).join('') + '<a class="tkc gm3" href="#games/tank"><strong>Куда бить?</strong><p>Игра на минуту: жми туда, где танк взорвётся.</p></a></div></div>';
+  var T = [['t72', 'Т‑72Б', 'СССР, 1985', 'Снаряды стоят кругом под экипажем.'], ['leo', 'Леопард 2A5', 'Германия, 1995', 'Сравни защиту башни и корпуса.'], ['abrams', 'Абрамс M1A2', 'США, 1992', 'Снаряды за стальной дверью, бей в людей и мотор.'], ['pantsir', 'Панцирь‑С1', 'Россия, 2008', 'Достаёт на 20 километров. Снимай первым.'], ['tung', 'Тунгуска', 'СССР, 1986', 'Проверь, как устроена башня с радаром.']];
+  m.innerHTML = '<div class="wrap sec hubp">' + X.hub('tank') + '<h1>Наземная техника</h1><a href="#ground/bmp1" class="firstRide"><div><small>Первый бой · СССР</small><h2>БМП‑1</h2><p>Быстрая, плавает, но уязвима. Проверь на склоне, почему её пушка смотрит выше цели.</p><span class="btn a">Разобрать БМП‑1</span></div><img src="img/bmp1.webp" alt=""></a><h2>Другие машины в разрезе</h2><div class="tkg">' + T.map(function (t) { return '<a class="tkc" href="#v/' + t[0] + '"><span><img src="img/v/' + t[0] + '.webp" alt="" loading="lazy"></span><strong>' + t[1] + '</strong><small>' + t[2] + '</small><p>' + t[3] + '</p></a>'; }).join('') + '<a class="tkc gm3" href="#games/tank"><strong>Куда бить?</strong><p>Игра на минуту: жми туда, где танк взорвётся.</p></a></div></div>';
   return { t: 'Танки и зенитки' };
 });
 
diff --git a/hangar/js/know.js b/hangar/js/know.js
index 990c1eb..a83568d 100644
--- a/hangar/js/know.js
+++ b/hangar/js/know.js
@@ -47,44 +47,44 @@ function barrels(p){var L=fwd(p).map(function(g){return [g[1],GUN.info(g[0]).c];
 function htraits(p){ var g=[],b=[],x=p.x||{},W=K.arms(p),gd=W.filter(function(w){return /^(agi|agt|beam|agl)$/.test(w.k);}).sort(function(a,c){return (c.a.d||0)*Math.min(8,c.q)-(a.a.d||0)*Math.min(8,a.q);}),m=gd[0],lm=W.filter(function(w){return /^ЛМУР/.test(w.a.n);})[0],ir=W.filter(function(w){return w.k==='ir';})[0],far=gd.reduce(function(s,w){return Math.max(s,(w.a.d||0)/1000);},0);
   if(lm)g.push((K.arms(p).some(function(w){return /\(УПР\)/.test(K.A[w.i].n);})?'ЛМУР (УПР) пускаешь из‑за холма, с '+nf(Math.min(lm.a.see,(lm.a.d||2e4)/1000),0)+' км, и доводишь её камерой. Самому высовываться не надо.':'ЛМУР запоминает танк до пуска и летит сама, с '+nf(Math.min(lm.a.see,(lm.a.d||2e4)/1000),0)+' км.'));
   var bm=gd.filter(function(w){return w.k==='beam';}).sort(function(a,c){return c.a.d-a.a.d;})[0]; if(bm)g.push(bm.q+' '+pl(bm.q,'ракета','ракеты','ракет')+' по танкам: '+bm.a.n+', до '+nf(bm.a.d/1000,0)+' км.');
-  if(x.rad)g.push('Радар находит технику и вертолёты сам, даже ночью.'); if(/^(ka_5|mi_28)/.test(p.id))g.push('Кабина в броне: пулемёт с земли её не берёт.');
-  if(K.rotor(p)==='ka')g.push('Хвостового винта нет. Попали в хвост, а ты летишь дальше.'); if(ir)g.push(ir.a.n+': '+ir.q+' '+pl(ir.q,'штука','штуки','штук')+' на случай чужого вертолёта.'); if(p.spd>=330)g.push(nf(p.spd,0)+' км/ч: для вертолёта это очень быстро.'); if(x.th)g.push('Тепловизор: танк в кустах светится белым.'); if(W.some(function(w){return w.k==='rk';}))g.push('Много НАР. С километра накрывает целую улицу.');
+  if(x.rad)g.push('Радар помогает искать отметки в темноте. Цель ещё нужно опознать.'); if(/^(ka_5|mi_28)/.test(p.id))g.push('Броня прикрывает часть кабины. Вертолёт остаётся уязвимым для огня с земли.');
+  if(K.rotor(p)==='ka')g.push('Хвостового винта нет. Однако повреждение хвоста всё равно может лишить управления.'); if(ir)g.push(ir.a.n+': '+ir.q+' '+pl(ir.q,'штука','штуки','штук')+' на случай чужого вертолёта.'); if(p.spd>=330)g.push(nf(p.spd,0)+' км/ч: для вертолёта это очень быстро.'); if(x.th)g.push('Тепловизор: танк в кустах светится белым.'); if(W.some(function(w){return w.k==='rk';}))g.push('Много НАР. С километра накрывает целую улицу.');
   if(far&&far<=5)b.push('Ракеты достают только на '+nf(far)+' км. Зенитки обычно достают дальше.'); if(!gd.length)b.push('Управляемых ракет нет. Придётся подлетать вплотную.'); if(m&&!lm&&gd.every(function(w){return w.k==='beam';}))b.push('Ракету ведёшь до самого попадания. Всё это время торчишь на виду.');
-  if(!x.cm)b.push('Ни одной ловушки. Любая тепловая ракета почти наверняка твоя.'); if(!x.rwr)b.push('СПО нет: кто тебя светит, не узнаешь.'); else if(!x.maw)b.push('О пуске тепловой ракеты никто не предупредит. Смотри на дым сам.');
-  if(K.rotor(p)!=='ka')b.push('Отстрелят хвост, и закрутит волчком.'); if(/^mi_(24|35|8)/.test(p.id))b.push('Большой и тяжёлый. На месте висит неохотно, прятаться трудно.'); b.push('Самолёт догонит всегда. Держись ниже холмов.');
+  if(!x.cm)b.push('Ни одной ловушки. Отвлечь тепловую ракету вспышкой не получится.'); if(!x.rwr)b.push('СПО нет: кто тебя светит, не узнаешь.'); else if(!x.maw)b.push('О пуске тепловой ракеты никто не предупредит. Смотри на дым сам.');
+  if(K.rotor(p)!=='ka')b.push('Отстрелят хвост, и закрутит волчком.'); if(/^mi_(24|35|8)/.test(p.id))b.push('Большой и тяжёлый. На месте висит неохотно, прятаться трудно.'); b.push('В скорости проигрывает большинству самолётов.');
   return {good:g.slice(0,3),bad:b.slice(0,3)}; }
 K.traits=function(p){ if(K.heli(p))return htraits(p); var g=[],b=[],x=p.x||{},W=K.arms(p),jet=p.r>=5,t=pct(p,'turn',1),s=pct(p,'spd'),c=pct(p,'climb'),bomb=p.cls==='exp_bomber',v=nf(Math.round(p.spd/10)*10,0),gd=W.filter(function(w){return GUIDED.test(w.k)&&(w.k!=='agl'&&w.k!=='gbl'||x.laser||x.tgp);}),ir=W.filter(function(w){return w.k==='ir';}),aa=W.filter(function(w){return w.k==='arh';}),sa=W.filter(function(w){return w.k==='sarh';});
   if(gd.length){var m=gd.slice().sort(function(a,b){return (b.q*(b.k==='beam'?1:1))-(a.q);})[0];g.push(m.q>=6?m.q+' '+(/^gb/.test(m.k)?pl(m.q,'управляемая бомба','управляемые бомбы','управляемых бомб'):pl(m.q,'управляемая ракета','управляемые ракеты','управляемых ракет'))+' по танкам за вылет: '+m.a.n+'.':'Есть управляемое оружие по земле: '+gd.slice(0,2).map(function(w){return w.a.n;}).join(' и ')+'.');}
-  if(aa.length)g.push('Ракеты '+aa[0].a.n+' со своим радаром: пустил издалека и отвернул.'); else if(ir.some(function(w){return w.a.front>1500;})){var f=ir.slice().sort(function(a,b){return (b.a.front||0)-(a.a.front||0);})[0];g.push(f.a.n+' видит самолёт прямо в лоб, с '+nf(f.a.front/1000)+' км.');}
-  if(x.tgp)g.push('Камера под крылом держит танк, пока ты отворачиваешь.'); 
+  if(aa.length)g.push('Ракеты '+aa[0].a.n+' со своим радаром. Следи за переходом на самонаведение.'); else if(ir.some(function(w){return w.a.front>1500;})){var f=ir.slice().sort(function(a,b){return (b.a.front||0)-(a.a.front||0);})[0];g.push(f.a.n+' видит самолёт прямо в лоб, с '+nf(f.a.front/1000)+' км.');}
+  if(x.tgp)g.push('С прицельным контейнером можно следить за целью в пределах углов обзора камеры.');
   if(t!=null&&t>=70)g.push('Полный круг за '+nf(p.turn,0)+' '+pl(Math.round(p.turn),'секунду','секунды','секунд')+(t>=99?'. Крутится лучше всех соседей.':'. Крутится лучше, чем '+t+'% соседей.'));
   if(s!=null&&s>=72)g.push(v+' км/ч. Быстрее '+(s>=99?'всех соседей':s+'% соседей')+' по рейтингу.');
-  if(c!=null&&c>=76)g.push('Набирает '+nf(p.climb,0)+' '+pl(Math.round(p.climb),'метр','метра','метров')+' в секунду. Высота почти всегда твоя.');
-  if(jet&&x.cm>=180)g.push(x.cm+' ловушек. Хватит на весь бой.'); 
-  if(s!=null&&s<=30)b.push(v+' км/ч. '+(bomb?'Догонит любой истребитель.':'Почти все быстрее тебя: убежать не выйдет.'));
+  if(c!=null&&c>=76)g.push('Набирает '+nf(p.climb,0)+' '+pl(Math.round(p.climb),'метр','метра','метров')+' в секунду. Это даёт преимущество в начале боя.');
+  if(jet&&x.cm>=180)g.push(x.cm+' ловушек. Следи за расходом при отстреле сериями.');
+  if(s!=null&&s<=30)b.push(v+' км/ч. '+(bomb?'Погоня за истребителем затянется.':'Разорвать дистанцию может быть трудно.'));
   if(t!=null&&t<=30)b.push('Круг занимает '+nf(p.turn,0)+' '+pl(Math.round(p.turn),'секунду','секунды','секунд')+'. В карусель не лезь.');
-  if(jet&&!x.cm)b.push('Ни одной ловушки. Тепловая ракета сзади почти всегда попадает.'); else if(jet&&x.cm<60)b.push('Ловушек всего '+x.cm+'. По две, не пачкой.');
-  if(p.h>=9&&!x.rwr)b.push('Нет СПО: о чужом захвате узнаешь, когда ракета уже рядом.');
-  if(p.h>=10&&!aa.length&&!sa.length&&!bomb)b.push('Радарных ракет нет. Держись низко, пока не подлетишь на три километра.');
+  if(jet&&!x.cm)b.push('Нет тепловых ловушек. Привычная кнопка отстрела не поможет.'); else if(jet&&x.cm<60)b.push('Ловушек всего '+x.cm+'. По две, не пачкой.');
+  if(p.h>=9&&!x.rwr)b.push('Нет СПО. Предупреждения об облучении радаром не будет.');
+  if(p.h>=10&&!aa.length&&!sa.length&&!bomb)b.push('Радарных ракет нет. Проверь, как работает захват тепловых ракет.');
   if(jet&&ir.length&&!ir.some(function(w){return w.a.front>1500;}))b.push(sa.length||aa.length?'Тепловые ракеты видят только сопло. В лоб бери радарные.':'Его ракеты видят только сопло. Навстречу бесполезны.');
   if(jet&&gd.length&&!x.ccipr&&W.some(function(w){return w.k==='rk';}))b.push('Для НАР нет вычислителя: целишься на глаз.');
   if(c!=null&&c<=18&&!bomb)b.push('Набирает высоту медленно. Не начинай бой снизу.');
   if(p.h>=9&&!gd.length&&W.length)b.push('По земле только НАР, бомбы и пушка. Подходить придётся близко.');
   var F=!bomb&&fwd(p).length?rank(p,fire):null,Q=rank(p,load),S=p.prem?rank(p,function(q){return q.prem?q.sl:0;}):null,en=K.eng(p),et=en?en.e[5]:'',km=(p.spa||0)/1000;
-  if(/^(il[_-](2|8|10)|hs[_-]129|su[_-]25|a[_-]10a)/.test(p.id))g.splice(1,0,'Кабина в броне: пули с земли её не берут.');
+  if(/^(il[_-](2|8|10)|hs[_-]129|su[_-]25|a[_-]10a)/.test(p.id))g.splice(1,0,'Броня кабины снижает риск ранения пилота, но не закрывает весь самолёт.');
   if(F!=null&&F>=82)g.push('Залп один из самых тяжёлых на его рейтинге: '+barrels(p)+'.');
   if(Q!=null&&Q>=80)g.push('Поднимает '+nf(Math.round(load(p)/100)*100,0)+' кг бомб. Больше, чем '+Q+'% соседей.');
   if(!jet&&km>=7.4)g.push('Любит высоту: быстрее всего на '+nf(km)+' км.');
   if(!jet&&(p.guns||[]).some(function(q){return TUR.test(q[0]);}))g.push('Сзади стрелок: просто так в хвост не зайдёшь.');
-  if(!jet&&en&&en.n===2)g.push('Два мотора: на одном дотянет домой.'); else if(!jet&&en&&en.n>2)g.push('Моторов '+en.n+': потерять один не страшно.');
+  if(!jet&&en&&en.n===2)g.push('Два мотора: при потере одного тяга станет неравномерной.'); else if(!jet&&en&&en.n>2)g.push('Моторов '+en.n+': потерять один не страшно.');
   if(S!=null&&S>=80)g.push('Хорошо платит: серебра на '+Math.round(p.sl*100)+'%, больше, чем у '+S+'% соседей.');
-  if(/^r\d/.test(et)&&en.n===1&&g.length<2)g.push('Мотор охлаждает воздух: радиатора нет, одной пулей не остановишь.');
+  if(/^r\d/.test(et)&&en.n===1&&g.length<2)g.push('Мотор с воздушным охлаждением. Следи за температурой цилиндров при долгом наборе высоты.');
   if(F!=null&&F<=15)b.push('Залп слабее, чем у соседей: '+barrels(p)+'. Подходи ближе и держи дольше.');
   if(!jet&&km>0&&km<=2.6)b.push('Быстрее всего у земли, на '+nf(km)+' км. Выше мотору не хватает воздуха.');
   if(S!=null&&S<=15)b.push('Платит мало: серебра на '+Math.round(p.sl*100)+'%, меньше, чем у '+(100-S)+'% соседей.');
-  if(/^[ivh]\d/.test(et)&&b.length<2)b.push('Мотор охлаждает вода: одна пуля в радиатор, и скоро он встанет.');
+  if(/^[ivh]\d/.test(et)&&b.length<2)b.push('При повреждении радиатора двигатель может перегреться. Следи за температурой после попадания.');
   if(bomb&&b.length<2)b.push('Большой и заметный. Без высоты и своих рядом долго не живёт.');
-  if(!g.length)g.push('Ровный во всём, ошибок прощает много.'); if(!b.length)b.push('Явных дыр нет. Главное не терять скорость.');
+  if(!g.length)g.push(p.turn?'Время виража по карточке — '+nf(p.turn,1)+' с. Сравни с любимым самолётом во вкладке статистики.':'Начни с пробного вылета без дополнительной нагрузки.'); if(!b.length)b.push('При резких поворотах скорость падает. Проверь, сколько времени займёт повторный разгон.');
   return {good:g.slice(0,3),bad:b.slice(0,3)}; };
 
 /* оружие человеческим словом и с правильным числом: «4 ракеты без наведения» */
diff --git a/hangar/js/pages.js b/hangar/js/pages.js
index 2690286..48c6220 100644
--- a/hangar/js/pages.js
+++ b/hangar/js/pages.js
@@ -61,7 +61,8 @@ X.plane3d = function (el, p, o) {
     if (o.pins !== false) op.spots = spots(p, t);
     for (k in o) op[k] = o[k];
     (K.mt = K.mt || {})[p.id] = t; var api = V3D.mount(el, op); api.t = t;
-    api.ready.then(function (ok) { if (!ok) return; if (window.LIVE) LIVE.fit(api, z.live); if (api.onlive) api.onlive(); });
+    if (!api.mode) return api.ready;
+    api.ready.then(function (ok) { if (!ok) return; if (window.LIVE) LIVE.fit(api, z.live); if (api.onlive) api.onlive(); },function(){});
     if (o.bare) return api;
     api.nutro = api.ready.then(function (ok) { return ok && SYS.fit(api, { G: t.G, J: t.J, c: p.c, armor: /^(a_10|su_25|su_39|il[-_]|hs-129|il_)/.test(p.id) || !!t.A.armor, rwr: p.x && p.x.rwr, skel: 'm/s/' + b + '.bin', heli: K.heli(p) ? 1 : 0, P: t.P, A: t.A, E: t.E, F: t.F, W: t.W, L: t.L, jet: jet, crew: p.crew > 1 ? 2 : 1, eng: { t: e.e[5], L: e.e[6], R: e.e[7] }, rad: p.x && p.x.rad ? (function (d) { return d ? { pd: /[dae]/.test(d.kd), sm: d.kd === 'r' } : { pd: p.x.rad.pd }; })(K.rdr(p)) : null, gun: gunKind(p) }); }).catch(function (r) { console.warn(r); });
     return api;
@@ -110,7 +111,7 @@ X.stage = function (box, o) {
   if (X.dark()) R.classList.add('dark');
   box.appendChild(R);
   /* имя машины во всю ширину, модель стоит перед буквами */
-  var h1 = $('h1', R); function name() { if (dead) return; h1.style.fontSize = '100px'; var w = h1.firstChild.offsetWidth / 100, W = R.clientWidth, g = innerWidth < 720 ? 18 : Math.min(56, W * .042), H = R.closest('.wv') ? 0 : innerWidth < 720 ? 150 : Math.min(R.offsetHeight * .40, 340), z = H ? Math.min((W - 2 * g) / w, H) : Math.min((W - 2 * g) / w, 150); h1.style.fontSize = z.toFixed(1) + 'px'; R.style.setProperty('--fs', z.toFixed(1) + 'px'); }
+  var h1 = $('h1', R); function name() { if (dead) return; h1.style.fontSize = '100px'; var w = h1.firstChild.offsetWidth / 100, W = R.clientWidth, g = innerWidth < 720 ? 18 : Math.min(56, W * .042), H = R.closest('.wv') ? 0 : innerWidth < 720 ? 150 : Math.min(R.offsetHeight * .40, 340), z = H ? Math.min((W - 2 * g) / w, H) : Math.min((W - 2 * g) / w, 150); if(R.closest(".vx"))z=Math.min(z,W*.224,R.offsetHeight*.235); h1.style.fontSize = z.toFixed(1) + 'px'; R.style.setProperty('--fs', z.toFixed(1) + 'px'); }
   var st = $('.stg', R), bar = $('.bar', R), tls = $('.tls', R), api = null, dead = false, prt = null, mode = 'paint', full = false, iso = null; name(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { name(); if (api && api.refit) api.refit(); }); addEventListener('resize', name); var sl = X.el('<input class="sld" type="range" min="0" max="100" value="100" aria-label="Насколько раскрыть" hidden>');
   var ph = function () { return innerWidth < 720; };
   var acts = X.el('<div class="acts" role="group" aria-label="Оживить"></div>');
@@ -173,7 +174,18 @@ X.stage = function (box, o) {
   function wide(v) { full = v; R.classList.toggle('full', v); document.documentElement.classList.toggle('lock', v); $('[data-z=full]', tls).innerHTML = v ? ICO.back : ICO.full; $('[data-z=full]', tls).setAttribute('aria-label', v ? 'Свернуть' : 'На весь экран'); if (api) { api.free(v); if (!v) { api.focus(null); card(null); } setTimeout(function () { if (api) api.refit(); }, 30); } }
   function key(e) { if (e.key === 'Escape') { if (sheet) shtog(false); else if (full) wide(false); } }
   addEventListener('keydown', key); addEventListener('scroll', dark, { passive: true });
-  o.make(st, { onact: onact, onpick: card, onpart: o.find ? function (h) { card(null, h); } : null, name: o.name || null, top: function () { return ph() && !full ? 6 : $('.ttl', R).offsetTop + $('.ttl', R).offsetHeight - h1.offsetHeight * (full ? 0 : .46) + (o.gap || 0); }, bot: function () { return ph() && !full ? 6 : R.offsetHeight - bar.offsetTop + 6; } }).then(function (a) { if (!a) return; if (dead) { a.destroy(); return; } api = a; R.api = a; R.set = function (m) { segv(m); set(m); }; a.onlive = live; if (a.nutro) a.nutro.then(function () { if (!dead) layers(); }); if (o.ready) o.ready(a, R); if (o.start) { if (!o.wait || matchMedia('(prefers-reduced-motion:reduce)').matches) segv(o.start); a.ready.then(function () { setTimeout(function () { if (!dead && (mode === 'paint' || !mode) && a.st.d > .9) { segv(o.start); set(o.start); } }, o.wait || 0); }); } }).catch(function (e) { console.warn(e); st.classList.add('v3-no'); });
+  function noStage(error) {
+    if(dead)return;
+    console.warn(error);
+    st.classList.remove('wait'); st.classList.add('v3-no');
+    if(!o.poster||R.classList.contains('staticOnly'))return;
+    R.classList.add('staticOnly');
+    var poster=new Image();poster.className='airPoster';poster.alt='';
+    poster.onerror=function(){poster.hidden=true;};
+    poster.src='img/b/'+o.poster+'.webp';st.appendChild(poster);
+    $('.nogl',st).textContent='3D недоступно. Характеристики и пресеты открываются во вкладках.';
+  }
+  o.make(st, { onact: onact, onpick: card, onpart: o.find ? function (h) { card(null, h); } : null, name: o.name || null, top: function () { return ph() && !full ? 6 : $('.ttl', R).offsetTop + $('.ttl', R).offsetHeight - h1.offsetHeight * (full ? 0 : .46) + (o.gap || 0); }, bot: function () { return ph() && !full ? 6 : R.offsetHeight - bar.offsetTop + 6; } }).then(function (a) { if (!a) return; if (dead) { a.destroy(); return; } a.ready.catch(noStage); api = a; R.api = a; R.set = function (m) { segv(m); set(m); }; a.onlive = live; if (a.nutro) a.nutro.then(function () { if (!dead) layers(); }); if (o.ready) o.ready(a, R); if (o.start) { if (!o.wait || matchMedia('(prefers-reduced-motion:reduce)').matches) segv(o.start); a.ready.then(function () { setTimeout(function () { if (!dead && (mode === 'paint' || !mode) && a.st.d > .9) { segv(o.start); set(o.start); } }, o.wait || 0); }); } }).catch(noStage);
   return { el: R, api: function () { return api; }, set: function (m) { segv(m); set(m); }, off: function () { if (RK) RK.off(); dead = true; zm.off(); zw(); shtog(false); removeEventListener('keydown', key); removeEventListener('resize', name); removeEventListener('scroll', dark); document.documentElement.classList.remove('dk', 'lock'); if (api) api.destroy(); } };
 };
 
@@ -211,9 +223,9 @@ X.route('planes', function (a, m) {
 /* ---------- машина в 3D для её страницы (сама страница в veh.js) ---------- */
 X.vstage = function (box, p, o) {
   var e = K.eng(p), W = K.arms(p);
-  return X.stage(box, { sink: o.sink, onview: o.onview, gap: K.heli(p) ? 10 : 0, title: esc(K.name(p)) + K.nk(p), alt: (K.heli(p) ? 'Модель вертолёта ' : 'Модель самолёта ') + p.n, sub: K.rank(p) + ', ' + K.CLS[p.cls] + ', ' + K.C[p.c] + ', рейтинг ' + K.br(p.g || p.h), part: function (k) { return part(p, k); }, find: function (h) { if (h.pid === 1 || h.part === 6 && !h.pid && !/^(v12|i12|h24|r\d+)$/.test(e.e[5])) return part(p, 'engine'); if (h.pid === 4) return part(p, 'radar'); if (h.pid === 6) return part(p, 'cockpit'); if (h.pid === 7 || h.part === 10) return p.guns.length ? part(p, 'gun') : null; if (h.pid === 9) return part(p, 'flare'); if (h.pid === 14) return part(p, 'rwr'); if (h.pid === 17) return part(p, 'armor'); if (h.part === 14 && p.x && p.x.rad && p.x.rad.ir) return part(p, 'irst'); return PARTS.find(p, h); },
+  return X.stage(box, { poster:p.id, sink: o.sink, onview: o.onview, gap: K.heli(p) ? 10 : 0, title: esc(K.name(p)) + K.nk(p), alt: (K.heli(p) ? 'Модель вертолёта ' : 'Модель самолёта ') + p.n, sub: K.rank(p) + ', ' + K.CLS[p.cls] + ', ' + K.C[p.c] + ', рейтинг ' + K.br(p.g || p.h), part: function (k) { return part(p, k); }, find: function (h) { if (h.pid === 1 || h.part === 6 && !h.pid && !/^(v12|i12|h24|r\d+)$/.test(e.e[5])) return part(p, 'engine'); if (h.pid === 4) return part(p, 'radar'); if (h.pid === 6) return part(p, 'cockpit'); if (h.pid === 7 || h.part === 10) return p.guns.length ? part(p, 'gun') : null; if (h.pid === 9) return part(p, 'flare'); if (h.pid === 14) return part(p, 'rwr'); if (h.pid === 17) return part(p, 'armor'); if (h.part === 14 && p.x && p.x.rad && p.x.rad.ir) return part(p, 'irst'); return PARTS.find(p, h); },
     name: function (h) { return h.pid === 1 ? 'Двигатель' : h.pid === 4 ? 'Радар' : h.pid === 6 ? 'Кабина' : h.pid === 7 ? 'Пушка' : h.pid === 9 ? 'Ловушки' : h.pid === 14 ? 'Антенны СПО' : h.pid === 17 ? 'Броня' : PARTS.name(p, h); },
-    hit: function (k, pid) { return hit(p, k && k !== 'gbox' ? k : k ? 'rotor' : HP[pid]); }, acts: 1, arms: W.length ? { p: p, hang: function (i) { if (o.hang) o.hang(i); } } : null, make: function (el, o1) { var o = o1; return X.plane3d(el, p, { onpick: o.onpick, onact: o.onact, onpart: o.onpart, name: o.name, top: o.top, bot: o.bot, side: X.edge(), az: .62, el: .2, pad: 1.22 }); }, ready: function (a) { a.ready.then(function () { if (!matchMedia('(prefers-reduced-motion:reduce)').matches) a.intro(1.9); }); if (a.nutro) a.nutro.then(function () { setTimeout(function () { (window.requestIdleCallback || setTimeout)(function () { if (a.el && a.el.isConnected) a.warm(); }, { timeout: 1500 }); }, 2600); }); } });
+    hit: function (k, pid) { return hit(p, k && k !== 'gbox' ? k : k ? 'rotor' : HP[pid]); }, acts: 1, arms: W.length ? { p: p, hang: function (i) { if (o.hang) o.hang(i); } } : null, make: function (el, o1) { var o = o1; return X.plane3d(el, p, { onpick: o.onpick, onact: o.onact, onpart: o.onpart, name: o.name, top: o.top, bot: o.bot, side: X.edge(), az: .62, el: .2, pad: 1.22 }); }, ready: function (a) { a.ready.then(function () { if (!matchMedia('(prefers-reduced-motion:reduce)').matches) a.intro(1.9); },function(){}); if (a.nutro) a.nutro.then(function () { setTimeout(function () { (window.requestIdleCallback || setTimeout)(function () { if (a.el && a.el.isConnected) a.warm(); }, { timeout: 1500 }); }, 2600); }); } });
 };
 function li(s) { return '<li>' + X.k(s) + '</li>'; }
 function nmDiff(a, p) { var n = function (s) { return String(s).toLowerCase().replace(/[^a-zа-я0-9]/g, ''); }; return n(a) !== n(p.n); }
diff --git a/hangar/js/v3d.js b/hangar/js/v3d.js
index fa17c79..9acc7ba 100644
--- a/hangar/js/v3d.js
+++ b/hangar/js/v3d.js
@@ -314,11 +314,12 @@ function mount(el,o){
   function dist(){var k=Object.keys(pts);if(k.length<2)return 0;var a=pts[k[0]],b=pts[k[1]];return Math.hypot(a[0]-b[0],a[1]-b[1]);}
   function mvv(e){ if(held){o.grab.move(held,ray(e));need=true;return;} if(!drag&&o.grab&&geo&&e.pointerType==='mouse'){var hh=o.grab.hit(ray(e));cv.style.cursor=hh?'grab':'';o.grab.over&&o.grab.over(hh);} if(!drag){ if(e.pointerType==='mouse'){hq=rel(e);tag.style.transform='translate('+(hq[0]+14)+'px,'+(hq[1]+16)+'px)';need=true;} return; }
     if(pts[e.pointerId])pts[e.pointerId]=[e.clientX,e.clientY]; var n=dist(); if(n&&drag.pd){st.td=clamp(drag.d0*drag.pd/n,.10,3.4);drag.m=99;auto=false;need=true;return;}
+    if(!drag.go&&e.pointerType==='touch'&&!o.grab&&el.closest('.vx')&&!el.closest('.full')&&Math.abs(e.clientY-drag.y0)>Math.abs(e.clientX-drag.x0)){if(Math.abs(e.clientY-drag.y0)>6)drag.m=1;return;}
     if(!drag.go){if(Math.hypot(e.clientX-drag.x0,e.clientY-drag.y0)<drag.sl)return;drag.go=1;drag.x=e.clientX;drag.y=e.clientY;auto=false;return;} var dx=e.clientX-drag.x,dy=e.clientY-drag.y; drag.x=e.clientX;drag.y=e.clientY;drag.m+=Math.abs(dx)+Math.abs(dy);
     if(drag.pan){var k=base*st.d*Math.tan(cam.fov*PI/360)*2/H,ca=Math.cos(st.az),sa=Math.sin(st.az);st.tx-=dx*k*sa;st.tz-=dx*k*ca;st.ty+=dy*k;st.cx=st.tx;st.cy=st.ty;st.cz=st.tz;need=true;return;}
     st.va=-dx*.0062;st.ve=dy*.0045;st.az+=st.va;st.el=clamp(st.el+st.ve,-1.5,1.5);need=true; }
   function up(e){ if(held){var hq2=held;held=null;el.classList.remove('v3-g');o.grab.end&&o.grab.end(hq2);need=true;return;} delete pts[e.pointerId]; el.classList.remove('v3-g'); if(drag&&!drag.go&&!drag.m&&e.timeStamp-drag.t<750&&!o.grab){var p=rel(e),dot=null,dd=7; if(e.pointerType!=='mouse'){spots.forEach(function(q){if(q.out||q.far)return;var d=Math.hypot(q.px-p[0],q.py-p[1]);if(d<dd){dd=d;dot=q.s;}});if(!dot)spots.forEach(function(q){if(dot||q.out||q.cx==null||p[0]<q.cx-6||p[0]>q.cx+q.w+6||p[1]<q.cy-8||p[1]>q.cy+28)return;if(+getComputedStyle(q.b.lastChild).opacity>.4&&+getComputedStyle(q.b).opacity>.4)dot=q.s;});} if(api.deaf)api.deaf(p[0],p[1]);else if(dot)pick(dot);else choose(at(p[0],p[1],e.pointerType==='mouse'?(deep()?4:0):15));} if(!Object.keys(pts).length)drag=null; }
-  function wh(e){if(OWN!==api)return; if(!e.ctrlKey&&!e.metaKey&&!free)return; e.preventDefault(); auto=false; st.td=clamp(st.td*(1+clamp(e.deltaY,-120,120)*.0014),.10,3.4); need=true; }
+  function wh(e){if(OWN!==api)return; if(!e.ctrlKey&&!e.metaKey&&!el.closest('.st1.full'))return; e.preventDefault(); auto=false; st.td=clamp(st.td*(1+clamp(e.deltaY,-120,120)*.0014),.10,3.4); need=true; }
   function noctx(e){if(OWN!==api)return;if(free)e.preventDefault();}
   if(o.grab)cv.addEventListener('touchstart',tch,{passive:false}); cv.addEventListener('wheel',wh,{passive:false});cv.addEventListener('contextmenu',noctx);
   var ro=new ResizeObserver(function(){size();if(geo)fit();}); ro.observe(el); size();
diff --git a/hangar/js/veh.js b/hangar/js/veh.js
index cea2977..a066636 100644
--- a/hangar/js/veh.js
+++ b/hangar/js/veh.js
@@ -11,19 +11,16 @@ function mates(p, k) { var H = !!K.heli(p); return K.P.filter(function (q) { ret
 function place(p, k, low) { var L = mates(p, k); if (!p[k] || L.length < 5) return null; var b = L.filter(function (q) { return low ? q[k] > p[k] : q[k] < p[k]; }).length, e = L.filter(function (q) { return q[k] === p[k]; }).length; return (b + e / 2) / L.length; }
 function word(v, L) { return v >= .9 ? L[0] : v >= .62 ? L[1] : v >= .38 ? L[2] : v >= .12 ? L[3] : L[4]; }
 function bars(p) {
-  var R = [['spd', 0, 'Скорость', nf(Math.round((p.spd || 0) / 10) * 10, 0) + ' км/ч', ['быстрее почти всех', 'быстрее многих', 'как у всех', 'медленнее многих', 'догонит почти любой']],
-    ['turn', 1, 'Вираж', p.turn ? nf(p.turn, 0) + ' с на круг' : '', ['перекрутит почти любого', 'крутится лучше многих', 'как у всех', 'в карусель не лезь', 'разворачивается как автобус']],
-    ['climb', 0, 'Набор высоты', p.climb ? nf(p.climb, p.climb < 10 ? 1 : 0) + ' м/с' : '', ['вверх уходит от всех', 'лезет бодро', 'как у всех', 'лезет неохотно', 'вверх почти не едет']]]
+  var R = [['spd', 0, 'Скорость', nf(Math.round((p.spd || 0) / 10) * 10, 0) + ' км/ч', ['быстрее почти всех', 'быстрее многих', 'как у всех', 'медленнее многих', 'ниже большинства']],
+    ['turn', 1, 'Вираж', p.turn ? nf(p.turn, 0) + ' с на круг' : '', ['короткий вираж', 'крутится лучше многих', 'как у всех', 'в карусель не лезь', 'разворачивается как автобус']],
+    ['climb', 0, 'Набор высоты', p.climb ? nf(p.climb, p.climb < 10 ? 1 : 0) + ' м/с' : '', ['один из лучших показателей', 'лезет бодро', 'как у всех', 'лезет неохотно', 'вверх почти не едет']]]
     .map(function (q) { var v = place(p, q[0], q[1]); return v == null ? '' : '<div class="vb" style="--v:' + Math.max(.03, Math.min(1, v)).toFixed(3) + '"><span>' + q[2] + '</span><b>' + q[3] + '</b><i></i><small>' + word(v, q[4]) + '</small></div>'; }).join('');
-  return R ? '<div class="vbs">' + R + '</div><p class="cap">Полоска показывает место среди похожих по рейтингу машин с этого сайта.</p>' : '';
+  return R ? '<div class="vbs">' + R + '</div><p class="cap">Сравниваем данные карточек близких по рейтингу машин из каталога. В бою многое меняют высота, топливо и масса подвесок.</p>' : '';
 }
 /* короткая игровая сводка: что это, чего ждать, как играть */
 function sumH(p) {
-  var x = K.tx(p), T = K.traits(p), W = p.w.length, s = K.sale(p), pr = K.price(p);
-  return '<p class="vmo">' + x[1].replace(/ — /g, '\u00a0— ') + '</p>' + (x[2] ? '<p class="vbg">' + x[2] + '</p>' : '') +
-    '<div class="vgb"><div><h3 class="ok">Порадует</h3><ul>' + T.good.map(li).join('') + '</ul></div><div><h3 class="no">Взбесит</h3><ul>' + T.bad.map(li).join('') + '</ul></div></div>' +
-    (x[3] ? '<div class="vho"><h3>Как играть</h3><p>' + X.k(x[3]) + '</p></div>' : '') + '<p class="cta">' + (W ? '<button type="button" class="btn a" data-go="set">Что повесить</button>' : '') + '<a class="btn o" href="#l/fly/' + p.id + '">Полетать</a></p>' +
-    bars(p) + '<p class="vpr">' + (s ? '<b class="vsl">Скидка</b> ' : '') + pr[0] + (pr[1] ? ', ' + pr[1] : '') + '</p>';
+ const pr=K.price(p);
+ return '<div class="angleInfo" aria-live="polite" hidden></div>'+X.briefHtml(p)+'<h3 class="vhq">Среди соседей по рейтингу</h3>'+(bars(p)||'<p class="cap">Слишком мало машин для сравнения.</p>')+'<p class="vpr">'+pr[0]+(pr[1]?', '+pr[1]:'')+'</p>';
 }
 /* то, что нужно только любопытным */
 function histH(p) {
@@ -42,7 +39,7 @@ function gunsH(p) { return '<h2>Только своё</h2><p class="vbg">Под
 
 X.route('p', function (a, m) {
   var z = a.split('/'), id = z[0], p = K.by[id]; if (!p) { location.hash = '#planes'; return; } X.seen(id);
-  var W = p.w.length, S = K.sets(p), nt = (window.GUIDE && GUIDE.notes || {})[id] || {}, T = [['info', 'Сводка']]; if (W || p.guns.length) T.push(['set', W ? 'Подвесы' : 'Оружие']); if (K.radar(p) || K.rwr(p)) T.push(['eye', 'Радар']); T.push(['hist', 'История']);
+  var W = p.w.length, S = K.sets(p), nt = (window.GUIDE && GUIDE.notes || {})[id] || {}, T = [['info', 'Сводка']]; if (W || p.guns.length) T.push(['set', W ? 'Пресеты' : 'Оружие']); if (K.radar(p) || K.rwr(p)) T.push(['eye', K.radar(p)?'Радар':'СПО']); T.push(['hist', 'История']);
   var tab = T.some(function (q) { return q[0] === z[1]; }) ? z[1] : 'info', bay = null, sc = null, vw = null, V = X.views(p), done = {};
   var R = X.el('<div class="vx" data-tab="' + tab + '"><div class="vxl"></div><div class="vxr"><div class="vxt" role="tablist" aria-label="О машине">' + T.map(function (q) { return '<button type="button" role="tab" id="t-' + q[0] + '" aria-controls="vxp" data-k="' + q[0] + '" aria-selected="' + (q[0] === tab) + '">' + q[1] + '</button>'; }).join('') + '</div><div class="vxc" hidden></div><div class="vxp" id="vxp" role="tabpanel">' + T.map(function (q) { return '<div class="vp-' + q[0] + '"' + (q[0] === tab ? '' : ' hidden') + '></div>'; }).join('') + '</div></div></div>');
   m.appendChild(R); var L = $('.vxl', R), C = $('.vxc', R), P = $('.vxp', R), tabs = $('.vxt', R);
@@ -54,8 +51,14 @@ X.route('p', function (a, m) {
   var vb = X.el('<div class="vxv" role="group" aria-label="С какой стороны смотреть">' + V.map(function (q) { return '<button type="button" data-v="' + q[0] + '" aria-pressed="false">' + q[1] + '</button>'; }).join('') + '</div>'), vc = X.el('<div class="vxq" aria-live="polite"></div>'); st.el.appendChild(vb); st.el.appendChild(vc);
   function eng(v) { var q = st.api(); if (q && q.can && q.can('eng')) q.act('eng', v); }
   function see(k) { var q = st.api(); if (!q) return; var o = V.filter(function (y) { return y[0] === k; })[0]; if (vw === k || !o) { if (vw === 'b' || vw === 'f') eng(0); vw = null; q.focus(null); q.view(.62, .2, 1); } else { if (vw) eng(0); vw = k; q.focus(null); q.view(o[2], o[3], 1); if (o[5]) eng(1); } mark(); }
-  function mark() { $$('button', vb).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === vw); }); var o = V.filter(function (y) { return y[0] === vw; })[0], n = o && o[4]; vc.classList.toggle('on', !!n); if (n) vc.innerHTML = '<b>' + (o[6] ? '<u>' + o[6] + '</u>' : '') + String(n[0]).replace(/[\u00a0 ]/g, '\u2005') + '<i>' + n[1] + '</i></b><p>' + n[2] + '</p>'; }
-  vb.onclick = function (e) { var b = e.target.closest('button'); if (b) { st.set('paint'); see(b.dataset.v); } };
+  function mark() {
+    var note=$('.angleInfo',R), sel=V.find(x=>x[0]===vw);
+    if(note) {
+      note.hidden=!sel;
+      if(sel)note.innerHTML='<b>Вид '+sel[1].toLowerCase()+'</b><p>'+(sel[4]?esc(sel[4][0]+' '+sel[4][1])+' · '+esc(sel[4][2]):'Нажми на отмеченную деталь, чтобы узнать, как она работает.')+'</p>';
+    }
+     $$('button', vb).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === vw); }); var o = V.filter(function (y) { return y[0] === vw; })[0], n = o && o[4]; vc.classList.toggle('on', !!n); if (n) vc.innerHTML = '<b>' + (o[6] ? '<u>' + o[6] + '</u>' : '') + String(n[0]).replace(/[\u00a0 ]/g, '\u2005') + '<i>' + n[1] + '</i></b><p>' + n[2] + '</p>'; }
+  vb.onclick = function (e) { var b = e.target.closest('button'); if (b) { if(tab!=='info')go('info'); st.set('paint'); see(b.dataset.v); } };
   L.addEventListener('pointerdown', function (e) { if (vw && e.target.closest('.stg') && !e.target.closest('button')) { if (V.some(function (o) { return o[0] === vw && o[5]; })) eng(0); vw = null; mark(); } });
   function top() { var y = R.getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hd')) || 0; if (wide() ? scrollY > y : false) scrollTo({ top: y }); else if (!wide()) { var r = tabs.getBoundingClientRect().top; if (r <= 62) { var y2 = $('.vxr', R).getBoundingClientRect().top + scrollY - 60; if (scrollY > y2) scrollTo({ top: y2 }); } } }
   function fill(k) {
@@ -65,7 +68,7 @@ X.route('p', function (a, m) {
   }
   function go(k, quiet) {
     var q = st.api(); if (q && q.sel) { q.focus(null); } var cx = $('.prt .x', R); if (cx) cx.click();
-    if (k === tab && !quiet) { top(); return; } tab = k; R.dataset.tab = k; $$('button', tabs).forEach(function (b) { b.setAttribute('aria-selected', b.dataset.k === k); b.tabIndex = b.dataset.k === k ? 0 : -1; }); $$('.vxp>div', R).forEach(function (d) { d.hidden = d.className !== 'vp-' + k; }); fill(k); if (!quiet) { X.set('p/' + id + (k === 'info' ? '' : '/' + k)); top(); }
+    if (k === tab && !quiet) { top(); return; } tab = k; R.dataset.tab = k; $$('button', tabs).forEach(function (b) { b.setAttribute('aria-selected', b.dataset.k === k); b.tabIndex = b.dataset.k === k ? 0 : -1; }); $$('.vxp>div', R).forEach(function (d) { d.hidden = d.className !== 'vp-' + k; }); fill(k); mark(); if (!quiet) { X.set('p/' + id + (k === 'info' ? '' : '/' + k)); top(); }
   }
   tabs.onclick = function (e) { var b = e.target.closest('button'); if (b) go(b.dataset.k); };
   tabs.onkeydown = function (e) { var d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; e.preventDefault(); var i = T.findIndex(function (q) { return q[0] === tab; }); go(T[(i + d + T.length) % T.length][0]); $('[aria-selected=true]', tabs).focus(); };
diff --git a/hangar/js/walk.js b/hangar/js/walk.js
index d7f2867..4034cdf 100644
--- a/hangar/js/walk.js
+++ b/hangar/js/walk.js
@@ -32,6 +32,6 @@ function gun() { return [nf(g.i.c), 'мм', K.nb(g.n) + (g.q > 1 ? ' ×' + g.q :
 X.views = function (p) {
   var S = shots(p), H = K.heli(p), by = {}; S.forEach(function (s) { by[s[0]] = s; });
   var f = by['Нос'] || by['Мотор'], l = by['Брюхо'] || by['Крылья'], b = by['Хвост'] || by['Моторы'], u = by['Сверху'], e = K.eng(p), P1 = /–/.test(e.e[8]) ? 'до ' : '';
-  return [['f', 'Спереди', .34, .07, f && f[1], f && f[3], f && f[3] === 'eng' ? P1 : ''], ['s', 'Сбоку', PI / 2, .05, H ? p.climb ? [nf(p.climb, p.climb < 10 ? 1 : 0), 'м/с', 'Так быстро лезет вверх.'] : null : p.spd ? [nf(Math.round(p.spd / 10) * 10, 0), 'км/ч', 'Быстрее не полетит.'] : null], ['b', 'Сзади', 2.74, .13, b && b[1], b && 'eng', P1], ['u', 'Сверху', H ? .5 : PI, H ? 1.2 : 1.36, u && u[1]], ['d', 'Снизу', 0, -1.12, l && l[1]]];
+  return [['f', 'Спереди', .34, .07, f && f[1], f && f[3], f && f[3] === 'eng' ? P1 : ''], ['s', 'Сбоку', PI / 2, .05, H ? p.climb ? [nf(p.climb, p.climb < 10 ? 1 : 0), 'м/с', 'Так быстро лезет вверх.'] : null : p.spd ? [nf(Math.round(p.spd / 10) * 10, 0), 'км/ч', 'Скорость из карточки. Зависит от высоты и нагрузки.'] : null], ['b', 'Сзади', 2.74, .13, b && b[1], b && 'eng', P1], ['u', 'Сверху', H ? .5 : PI, H ? 1.2 : 1.36, u && u[1]], ['d', 'Снизу', 0, -1.12, l && l[1]]];
 };
 })();
diff --git a/hangar/js/why.js b/hangar/js/why.js
index 60f0b64..6a58839 100644
--- a/hangar/js/why.js
+++ b/hangar/js/why.js
@@ -71,18 +71,18 @@ K.vs = function (p, g, a, b, qa, qb) {
   if (kb === 'np') return { a: 'Убивает и закрытый танк.', b: 'Огонь страшен базе и открытым машинам. Танк с закрытыми люками его переживёт.' };
   if (kb === 'cl' || kb === 'bm' && b.e < 2) return { a: 'Одна цель, один точный удар.', b: 'Засыпает площадку мелкими бомбами. По колонне хорошо, по одному танку жалко.' };
   if (kb === 'tp' || kb === 'ash') return { a: 'Бьёт по земле.', b: 'Только для кораблей.' };
-  if (kb === 'arm') return { a: 'Бьёт по чему угодно.', b: 'Видит только включённый радар. Танку она не страшна, бери против зениток.' };
+  if (kb === 'arm') return { a: 'Не требует включённого радара у цели.', b: 'Видит только включённый радар. Танку она не страшна, бери против зениток.' };
   if (ka === 'arm') return { a: 'Находит зенитку сама, по её же радару.', b: GD.test(kb) ? 'Зенитку надо сначала увидеть глазами. Зато её можно пустить и в танк.' : 'Придётся лететь прямо на зенитку.' };
-  if (small(b)) return { a: GD.test(ka) ? 'Попадает сама, с безопасной дистанции.' : 'Одного попадания хватает.', b: kb === 'agl' ? 'Точные, но слабые: по лёгким машинам и зениткам. Их ' + qb + '.' : (b.pen >= 150 ? 'Прожигает ' + nf(b.pen, 0) + ' мм, только если попасть прямо в крышу. ' : 'По танку почти ничего. ') + 'Штук много, ' + qb + ': бери против грузовиков и открытых зениток.' };
+  if (small(b)) return { a: GD.test(ka) ? 'Система наведения помогает на дистанции.' : 'Результат зависит от места попадания.', b: kb === 'agl' ? 'Точные, но слабые: по лёгким машинам и зениткам. Их ' + qb + '.' : (b.pen >= 150 ? 'Прожигает ' + nf(b.pen, 0) + ' мм, только если попасть прямо в крышу. ' : 'По танку почти ничего. ') + 'Штук много, ' + qb + ': бери против грузовиков и открытых зениток.' };
   if (GD.test(ka) && !GD.test(kb)) return { a: 'Наводится, прощает ошибки и пускается издалека.', b: (kb === 'bm' ? 'Надо пролететь прямо над танком. ' : 'Прицел, упреждение и километр до зенитки: всё на тебе. ') + (qb > qa ? 'Зато их ' + qb + '.' : b.e > a.e * 1.5 ? 'Зато взрывчатки ' + times(b.e / a.e) + ' больше.' : '') };
   if (!GD.test(ka) && GD.test(kb)) return kb === 'cmd' ? { a: 'Проще: навёл, пустил, ушёл.', b: 'Ведёшь ракету руками и всё это время летишь прямо. Для начала тяжело.' } : kb === 'gbs' ? { a: 'Берёт и едущего.', b: 'Падает точно на точку, но едущий танк уйдёт.' } : kb === 'agl' || kb === 'gbl' ? { a: 'Лазер не нужен.', b: 'Точнее, но нужен лазер до самого взрыва.' + (pod(p) ? '' : ' А он у него светит только вперёд.') } : { a: qa > qb ? 'Их больше: ' + qa + ' против ' + qb + '.' : 'Легче.', b: 'Точнее. Если открыл, бери её.' };
   /* обе летят сами: решает, откуда цепляет и как быстро долетит */
   if (/^ag[it]$/.test(ka) && /^ag[it]$/.test(kb)) { var sa = a.see || 0, sb2 = b.see || 0, va = a.V || 1, vb = b.V || 1;
-    if (vb < va * .6) return { a: 'Летит быстрее: танк не успеет уехать.', b: (sb2 < sa * .8 ? 'Цепляет с ' + nf(sb2) + ' км. ' : '') + 'Летит ' + (times(va / vb) || 'заметно') + ' медленнее, её легче сбить.' };
-    if (sb2 < sa * .8) return { a: 'Видит танк дальше: с ' + nf(sa) + ' км.', b: 'Цепляет только с ' + nf(sb2) + ' км: подходить ближе.' + (b.e > a.e * 1.2 ? ' Зато взрывчатки больше.' : '') };
+    if (vb < va * .6) return { a: 'Летит быстрее. У цели меньше времени, чтобы скрыться.', b: (sb2 < sa * .8 ? 'Цепляет с ' + nf(sb2) + ' км. ' : '') + 'Летит ' + (times(va / vb) || 'заметно') + ' медленнее, её легче сбить.' };
+    if (sb2 < sa * .8) return { a: 'Предел захвата в данных игры — ' + nf(sa) + ' км.', b: 'Цепляет только с ' + nf(sb2) + ' км: подходить ближе.' + (b.e > a.e * 1.2 ? ' Зато взрывчатки больше.' : '') };
     if (va < vb * .6) return { a: 'Взял, потому что лучше с остальным не повесить.', b: 'Летит быстрее. Если открыл, бери её.' };
     if (sb2 > sa * 1.25) return { a: (a.e || 0) > (b.e || 0) * 1.2 ? 'Тяжелее: ' + kg(a.e) + ' взрывчатки.' : qa > qb ? 'Их ' + qa + ', а тех ' + qb + '.' : 'Легче и проще.', b: 'Видит танк с ' + nf(sb2) + ' км, это дальше.' }; }
-  if (GD.test(ka) && GD.test(kb)) { if (ka === kb) { t = (b.e || 1) / (a.e || 1); return t < .75 ? { a: 'Взрывчатки больше: ' + kg(a.e) + '.', b: 'Слабее: ' + kg(b.e) + '.' + (qb > qa ? ' Зато их ' + qb + ', а не ' + qa + '.' : (b.see || 0) > (a.see || 0) * 1.2 ? ' Зато видит танк с ' + nf(b.see) + ' км.' : '') } : t > 1.35 ? { a: qa > qb ? 'Их ' + qa + ', а тех ' + qb + '.' : 'Легче, самолёт живее.', b: 'Тяжелее: ' + kg(b.e) + ' взрывчатки. Накроет и соседа, но штук ' + (qb < qa ? 'меньше' : 'столько же') + '.' } : (b.see || 0) < (a.see || 0) * .8 ? { a: 'Видит танк дальше: с ' + nf(a.see) + ' км.', b: 'Цепляет только с ' + nf(b.see) + ' км: подходить ближе.' } : { a: 'Почти близнецы.', b: 'Почти то же самое. Бери любую, какую открыл.' }; }
+  if (GD.test(ka) && GD.test(kb)) { if (ka === kb) { t = (b.e || 1) / (a.e || 1); return t < .75 ? { a: 'Взрывчатки больше: ' + kg(a.e) + '.', b: 'Слабее: ' + kg(b.e) + '.' + (qb > qa ? ' Зато их ' + qb + ', а не ' + qa + '.' : (b.see || 0) > (a.see || 0) * 1.2 ? ' Зато видит танк с ' + nf(b.see) + ' км.' : '') } : t > 1.35 ? { a: qa > qb ? 'Их ' + qa + ', а тех ' + qb + '.' : 'Легче, самолёт живее.', b: 'Тяжелее: ' + kg(b.e) + ' взрывчатки. Накроет и соседа, но штук ' + (qb < qa ? 'меньше' : 'столько же') + '.' } : (b.see || 0) < (a.see || 0) * .8 ? { a: 'Предел захвата в данных игры — ' + nf(a.see) + ' км.', b: 'Цепляет только с ' + nf(b.see) + ' км: подходить ближе.' } : { a: 'Почти близнецы.', b: 'Почти то же самое. Бери любую, какую открыл.' }; }
     if (ha && !hb) return { a: 'Пустил и ушёл.', b: (kb === 'beam' ? 'Веди крестом до попадания. ' : kb === 'cmd' ? 'Ведёшь руками всю дорогу. ' : 'Свети лазером до взрыва. ') + (qb > qa ? 'Зато их ' + qb + '.' : b.e > a.e * 1.3 ? 'Зато она мощнее.' : '') }; if (!ha && hb) return kb === 'gbs' ? { a: 'Берёт и едущего.', b: 'Летит по точке: только по тем, кто стоит. Зато можно бросить и забыть.' } : { a: qa > qb ? 'Их ' + qa + ', а тех ' + qb + '.' : (a.e || 0) > (b.e || 0) * 1.3 ? 'Мощнее.' : 'Легче взять больше.', b: 'Пустил и забыл. Если зенитка рядом, лучше она.' };
     return kb === 'gbs' ? { a: 'Берёт и едущего.', b: 'Летит по точке: только по тем, кто стоит.' } : ka === 'gbs' ? { a: 'Бросил с высоты и ушёл.', b: 'Берёт и едущего, но подходить ближе.' } : kb === 'cmd' ? { a: 'Наводится проще.', b: 'Ведёшь руками всю дорогу.' } : /^gb/.test(kb) ? { a: 'Пускается низко и издалека.', b: 'Тяжелее бьёт, но нужна высота: мотора у неё нет.' } : { a: (a.e || 0) > (b.e || 0) ? 'Тяжелее: ' + kg(a.e) + ' взрывчатки.' : qa > qb ? 'Их ' + qa + ', а тех ' + qb + '.' : /^gb/.test(ka) ? 'Бросил с высоты и ушёл.' : 'Легче взять с остальным.', b: 'Ракета: пускать можно низко и издалека.' }; }
   if (ka === 'rk' && kb === 'bm') return { a: 'Пускаешь с полутора километров и отворачиваешь.', b: 'Взрывчатки ' + (times(b.e / Math.max(.5, a.e)) || 'столько же') + (times(b.e / Math.max(.5, a.e)) ? ' больше' : '') + ', но бросать надо, пролетая прямо над танком и его зениткой.' };
~~~

</details>
