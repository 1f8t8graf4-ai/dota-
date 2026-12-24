# «Подпись» v2 — с нуля (24.12)

Текст — сюжет 2 из `../d6/podpis/syuzhety-24-12.md` (`tekst.txt` здесь), голос-черновик Piper, время слов — `slova.py`.

## Люди — способом ChatGPT (Blender)

Андрей: «как в чат гпт один в один этот способ повтори и покажи персонажа… шефа из NightFabel».
Шеф ChatGPT собран в Blender кодом: `../shef/Boss-Scripts` (голова, костюм, кисти, стол, свет — Python, рендер Cycles).

Запуск у нас (Linux, без Blender на машине):

```bash
curl -sL -o b.tar.xz https://download.blender.org/release/Blender4.3/blender-4.3.2-linux-x64.tar.xz && tar -xf b.tar.xz
export PATH=$PWD/blender-4.3.2-linux-x64:$PATH
cp -r ../shef/Boss-Scripts boss && cd boss && mkdir -p ../shared
S=4 ./go A 1080 full '115p,89'      # A — шеф ChatGPT как есть
patch face.py < boss-obr.patch       # очки и тёмные волосы с проседью, как на образце
OBR=1 S=4 ./go A 1080 obr '115p,89'
```

Кадр 1080×1920 — 4–8 с на 4 ядрах. `shef-blender-obrazec.jpg`: слева шеф A ChatGPT, посередине он же с очками и тёмными волосами, справа за столом.

Ранние пробы людей 2D на головах «Драйва 2» (`lyudi.py`, `kisti.py`, листы `lyudi-list-v3…v5.jpg`) Андрей отклонил.
