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

## Кабинет шефа и люди: 3D, рисунок и микс (24.12, вечер)

Андрей: «у нас есть сюжет и есть локи, можешь сделать с нуля»; «ты же можешь делать микс из 2D и 3D… попробуй сделать Макса и шефа в 2D параллельно… людей на минимум, но эмоции нужны… пробуй все варианты».
Всё это — **черновая проба**, чтобы выбрать путь. Не чистовой рендер.

- `mp/kabinet.py` — кабинет шефа с нуля, по нашему сюжету. Банк «Мегаполис», Москва-Сити на закате (свои башни, без копий настоящих), стол с зелёным сукном, лампа банкира, договор, макет «Рай миллионеров», кожаное кресло. Свет и материалы — `mp/toonlib.py` (тот же мультяшный свет, что у людей).
- `mp/chel.py` — человек на MPFB (MakeHuman для Blender): Макс и шеф, лицо, эмоции, костюм, очки. Андрей: «не наш стиль», оставлен для сравнения.
- `lyudi2d.py` — люди рисунком, как Вадим из «Драйва 2»: Макс с чертами Козловского, шеф из `../d7/lica.py`, 6 эмоций и профиль. Лист — `lyudi2d-list.jpg`.
- `mix/` — микс: кабинет из Blender слоями (фон и стол отдельно), люди рисунком между ними, руки — поверх стола.
  - `mix.py` — кадры;
  - `klip.py` — 4 с, шеф говорит «Одобришь, и моё кресло твоё» (без голоса, слова по слогам);
  - `list.py` — лист `kabinet-varianty.jpg`.

Запуск (рендеры ложатся в текущую папку, в git их не кладём):

```bash
blender -b --command extension install-file -r user_default -e mpfb.zip   # MPFB 2.0.18, один раз
export RIMD=".25,.95,.3" RIMC=ffa25a HY=1.42 HZ=-.5 W=1080 S=8
SHOT=mid P=kab1080_bg blender -b --python mp/kabinet.py          # фон: пустое кресло
SHOT=mid FG=1 P=kab1080_fg blender -b --python mp/kabinet.py     # только стол, прозрачный
SHOT=mid CH=shef EMO=calm P=kab1080_shef3d blender -b --python mp/kabinet.py   # 3D-шеф в кресле
SHOT=wide P=kabw_bg …   # то же для общего плана (SHOT=wide)
KAB=$PWD python mix/mix.py && KAB=$PWD python mix/klip.py && KAB=$PWD python mix/list.py
```

Кадр 1080×1920 в Blender — около минуты на 4 ядрах, ролик 4 с микса — 40 с.
