# Завтра · первые 18 секунд

[Посмотреть ролик](Zavtra-Parallax-18.mp4) · [Монтаж шумов](FOLEY.md)

Отдельная проба до фразы «Шеф уходит на пенсию». 1080 × 1920, ровно 540 кадров при 30 кадрах/с. Стерео 48 кГц, без музыки и диктора. Старая минута осталась на месте. Андрей одобрил материалы сумки. Жесты, ступня, панорама и оба героя в кабинетах ещё на просмотре.

| Время | Исходники и изменения |
|---|---|
| 0–1,80 | rain.py и reach.py рисуют отражение поверх вида улицы из Drive. Лицо Вадима A2 из Rush. Кисти привязаны к манжетам. В ближней фазе ладонь перекрывает контур лица. |
| 1,80–2,67 и 3,53–4,77 | bag.py, stock.py, belt.py и upholstery.py используют выкройку VOODOO и заново рендерят два плана в Cycles. Тиснение, шероховатость, подкладка, кромки пачек и инерция. |
| 2,67–3,53 | accelerator.py и linkage.py. Пятка опирается на коврик. Центр контакта педали следует касательной к носку туфли. |
| 4,77–9,13 | rain.py вызывает сцену проезда Drive. Кузов, проспект и свет прежние. Зеркало и проезд сняты с разных позиций. Машины на склейке между ними не синхронизированы. |
| 9,13–12,80 | tower.py. Движение вдоль остекления и отражение силуэта города. Числа и подписи в edit.py. |
| 12,80–18 | offices.py, bank.py и moskva.py. Макс переводит взгляд, сдвигает лист. За окном проезжают машины, под мостом проходит теплоход. Кондратьев подвигает папку. Панорама условная, движение камеры построено на разной скорости рисованных планов. |

## Повторная сборка

В PowerShell из этой папки в Windows с окружением [Rush](../rush/README.md), Python 3.12, skia-python, OpenCV, SciPy, Pillow, ModernGL, FFmpeg с libx264, ffprobe и Blender 4.5. Внешние карты и записи загружаются отдельно. Промежуточные кадры хранятся в C:/render/Parallax. Для проверки готового MP4 достаточно скопировать его в этот каталог и запустить verify.py с переменной PARALLAX. Программа проверяет временные метки, последовательное декодирование и пишет три листа контрольных кадров.

```powershell
$env:PARALLAX='C:/render/Parallax'
$env:PYTHONUTF8='1'
$env:TABLEAU_GL='1'
$env:DUET=(New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString()))).FullName
./maps.ps1
python rain.py run
python rain.py road
blender -b --python-exit-code 1 --python bag.py -- $env:PARALLAX
python accelerator.py
python tower.py
python offices.py
python foley.py
python edit.py
python verify.py
```

Источники материалов из Poly Haven — [Brown Leather](https://polyhaven.com/a/brown_leather), [Fabric Leather 02](https://polyhaven.com/a/fabric_leather_02) и [Denim Fabric](https://polyhaven.com/a/denim_fabric). Для лицевой стороны банкноты использована [фотография из Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Usdollar100front.jpg). Внешние материалы собраны в maps.ps1, записи перечислены в [FOLEY.md](FOLEY.md).
