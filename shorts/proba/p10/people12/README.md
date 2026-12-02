# Духless · люди — варианты из скиллов (02.12)

Один персонаж — Макс в гриме клоуна по фото со съёмок — в каждом стиле, где скиллы умеют рисовать людей.
Лист для Андрея и Gemini: `Духless_люди_варианты.png` (в git нет, собирается заново из кадров ниже).

## Варианты на листе

1. **Нормальный** — скелет из скилла anime-cel, а лицо и пропорции взрослые: голова 0,84 от аниме, маленькие глаза-миндаль, нос тенью, обычная стрижка (`anime-cel/src/duh2.js`, дизайн `maxr`).
2. **Нормальный · клоун** — то же лицо в гриме (дизайн `maxrc`).
3. **Нормальный · Макс и Юля** — Юля на скелете Хины, длинные тёмные волосы (`yulr`).
4. **Аниме как есть** — тот же скелет с аниме-лицом (`anime-cel/src/duh.js`, дизайн `maxc`).
5. **Силуэт и контровой свет** — персонаж из варианта 2, залит тёмным, по краю — свет (`shotSil` в `duh2.js`).
6. **Журнальная иллюстрация** — claude-drawing `spotillo` (`claude-drawing/spot.py`).
7. **Кисть, постер** — claude-drawing `drybrush`, грим смыт, сигарета (`claude-drawing/dry.py`).
8. **Бумажная кукла** — скилл paper-cutout, своя кукла `MAXP` (`paper-cutout/duh.js`).
9. **Пиксели** — скилл pixel-art, свой спрайт `maxpx` (`pixel-art/duh.js`).

Мелки, маркер-дудлы и акварель из тех же скиллов рисуют только детей, зверят и персонажа-коробку — на листе только их родные образцы.

## «Макс двигается» — ролик 14 с (`anime-cel/src/duh3.js`)

Нормальный Макс (вариант 1):
- входит профилем, останавливается и поворачивается;
- видит купюру, приседает и берёт её — купюра лежит там, где окажется рука;
- встаёт, смотрит на купюру, прячет её в пиджак;
- идёт к креслу и садится — ноги стоят на полу, таз опускается сам;
- откидывается, говорит с жестом, сгибается, локти на коленях.

Позы — ключи по времени (`KEYS`): каждый ключ берёт прошлые значения и меняет только своё. Ходьба — `walkPose` скелета, плавно, без «двоек».

```bash
CHROME_PATH=/opt/pw-browsers/chromium node render.mjs --frames --workers=4
```

```bash
node render.mjs --encode --out=out/move.mp4
```

Сейчас `studio.html` грузит `duh3.js`. Для кадров вариантов 1–5 — убрать `window.NO_DUH2=1` и строку `duh3.js`.

## Что поменяно в движке anime-cel (`anime-cel/`)

- Кадр 1080×1920: `W, H` в `src/kit.js`, холст в `studio.html`, `--window-size` в `render.mjs`.
- `src/cast.js`:
  - `D.headS` — масштаб головы;
  - `D.faceSkin` — цвет лица отдельно от рук и шеи;
  - `D.bow` — бабочка вместо галстука;
  - `D.collarH` — высота воротника рубашки;
  - `D.noBow` — без бантика у кардигана;
  - крючки `D.realEye`, `D.noseFn`, `D.mouthFX`, `D.headFX`.
- Движок MIT (ReelMimic, `LICENSE-ReelMimic.txt`, `anime-cel/LICENSE-render.mjs.txt`).

## Как пересобрать кадры

anime-cel (варианты 1–5):

```bash
cd anime-cel && npm install --no-audit --no-fund
```

```bash
CHROME_PATH=/opt/pw-browsers/chromium node render.mjs --stills=0.5,1.5,2.5,3.5 --out=out/st
```

Кадры: 0.5 — клоун (2), 1.5 — Макс (1), 2.5 — Макс и Юля (3), 3.5 — силуэт (5). Вариант 4 — в `studio.html` убрать `window.NO_DUH1=1` и `duh2.js`.

paper-cutout и pixel-art (варианты 8–9):

- скопировать `template/` скилла из `my-skills/github/reelmimic/.claude/skills/<скилл>/`;
- положить `duh.js` в `src/`;
- в `studio.html` заменить `src/scenes/demo.js` на `src/duh.js`;
- `npm install`, тот же `render.mjs --stills=0.5`;
- кадр 1920×1080, в середине вырезать 608×1080.

claude-drawing (варианты 6–7):

```bash
python3 claude-drawing/spot.py
```

```bash
python3 claude-drawing/dry.py
```

Библиотека — `~/.claude/skills/claude-drawing/lib`, путь прописан в начале скриптов.
