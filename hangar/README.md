# Выкатка — сайт про самолёты War Thunder

Все прем-самолёты и 6 ранг СССР, 388 штук: кто он, чем бьёт, как на нём выжить. Без сборщиков: открыть `index.html` через любой веб-сервер.

- `index.html`, `css/main.css`, `js/app.js` — страницы, поиск, словарь по нажатию, окно тренажёра. Адреса: `#hangar`, `#ussr`, `#poligon`, `#threats`, `#cockpit`, `#slovar`, `#keys`, `#p-<самолёт>`, `#w.<самолёт>.<оружие>`, `#t.<тренажёр>.<самолёт>`.
- `js/facts.js` — что вешать, почему, и факты именно про эту ракету. Всё считается из `planes.json` и `arms.json`.
- Тренажёр: `js/sim.js` (движок), `js/sims.js` (по видам оружия и уход от ракет), `js/craft.js` (3D-модели самолётов и подвесок кодом), `js/xray.js` (рентген попадания), `js/world.js` (земля и небо), `css/sim.css`. Сначала летит автопилот, потом управление у игрока.
- `js/radar.js` — живой экран радара, `js/sams.js` — зенитки и их диапазоны.
- Тексты: `data/t1.js` и `data/t2.js` (прозвище, девиз, кто он, как летать), `data/gloss.js` (словарь, виды оружия, угрозы), `data/guide.js` (личные заметки), `data/keys.js` (раскладка для правши).
- `planes.json`, `arms.json` — числа из файлов игры (github.com/gszabi99/War-Thunder-Datamine) и цены на 25.12.2026.
- `img/s`, `img/b` — самолёты © Gaijin; `img/arms` — подвески, нарисованы нашим 3D; `img/bg` — стоянки, Blender (`tools/apron.py`); `img/clip` — ролики сняты с тренажёра (`tools/film.js`, `tools/film-encode.sh`).

Проверки (сервер `python3 -m http.server 8140` в этой папке): `node tools/test-ui.js pc|ph`, `test-all-planes.js` (388 страниц), `test-all-arms.js` (автопилот попадает каждым оружием), `test-widths.js`.

Копия для просмотра — https://claude.ai/artifact/RxMxkBC2HEMZCAUnqff2tH, собирается `tools/dist.py`.

Файл кнопок `.blk` сделан из личного файла и в открытый репозиторий не кладётся.
