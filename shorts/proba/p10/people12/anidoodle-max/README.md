# Макс на скелете anidoodle (08.12)

Андрей: «можно ли сделать этого типа на анидудле с не кривым телом и ебалом, оставив его суставы».

Что взято из anidoodle (`my-skills/github/anidoodle/skills/anidoodle/engine`, Apache-2.0):
скелет, пределы суставов, равновесие, хват пальцев, позы Тео, решатель шага (`walk.ts`).

Что своё:
- `character/render/flat.ts` — рисовка: каждая часть тела растеризуется, размывается и снова режется по порогу — бугры «сосисок» сливаются в один гладкий силуэт; плоская заливка, полоса тени, тонкий контур цветом самой части, без карандаша и бумаги;
- `characters/max/` — Макс: пиджак без «водолазки» (`jacket`), рубашка с воротником, галстук, лацканы с вырезом, пуговица, карманы (`shirtFront` — точки лежат на поверхности пиджака и поворачиваются вместе с ним), своя голова (`MAX_HEAD`), уши меньше;
- `maxFlat.ts` — лист (поворот, вес, рука вверх, стул, кружка, лицо), `maxWalk.ts` — шаг 6 с сбоку и в 3/4.

Запуск (движок не в git — копия из my-skills):
```
cp -r my-skills/github/anidoodle/skills/anidoodle/engine <папка> && cd <папка> && npm install --omit=optional
cp -r <этот каталог>/src/* src/
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers node tools/still.mjs maxFlat --frame 0 --out out/max.png --scale 0.5
PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers node tools/render.mjs maxWalk --scale 1 --workers 4 --out out/maxwalk.mp4
```
Шаг длиннее 0,6 м движок не пускает (бедро за пределом -20°).
