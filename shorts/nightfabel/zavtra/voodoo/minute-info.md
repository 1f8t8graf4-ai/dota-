# «Завтра» • первая минута VOODOO

[Версия для телефона](Zavtra-Voodoo-phone.mp4) · [Кадр Миши и исходная сцена](README.md)

Мастер Zavtra-Voodoo.mp4 находится в Загрузках. Время 60 с, частота 30 кадров/с, звук стерео без голоса. Для стола Миши используется новая поза обеих кистей. Проба статична в PNG, в видео движение рисуется заново через misha.py. План, зал, стекло, сумка и крупные планы на столе созданы для этой версии. Телефон и чернила получают координаты по проекции вершин из сцены Blender.

| Секунды | Сборка |
| --- | --- |
| 0–9,13 | Зеркало, педаль, колесо и проспект из Drive. Оба плана сумки пересобраны. Камера вблизи денег и одиннадцать положений сумки с инерцией пачек в Cycles. Купюры с авторской иллюстрацией. |
| 9,13–19,30 | Фасад, Макс и Кондратьев из Finale. |
| 19,30–27,27 | Пролёт Optic, договор с анимацией подписи и печати, участок и вход из Finale. |
| 27,27–41,80 | Новый бар, жест, стакан, план, повторный разговор с Мишей и набор номера. Между 31,37 и 36,27 с сохранена визуализация будущего клуба из Finale. |
| 41,80–49,57 | Вадим на телефоне из Optic, завершение вызова, взносы и общий план доли. |
| 49,57–60 | Полигон из Finale. Проект, подпись, возврат к директору из Finale и новое заявление. |

Общие планы и реквизит собраны из собственного материала проекта. Отдельные вставки используют движение по готовому рендеру. Шумовая дорожка из rush/sound.py дополнена звоном стекла и ударами. Чужих кадров или аудио нет.

## Сборка

Сначала собрать зал и рисунки по [инструкции](README.md). Понадобятся также SciPy, ffmpeg и ffprobe. Далее в той же папке с переменными $dir и $blender выполнить команды ниже. Для быстрого пересмотра можно запускать только minute.py и verify.py.

```powershell
$env:DUET = Join-Path $env:TEMP "nfCutB"
New-Item -ItemType Directory -Force $env:DUET | Out-Null
if (!(Test-Path "$env:DUET/rushfx.wav")) {python ../rush/sound.py}
python notes.py $dir
& $blender --factory-startup -b --python-exit-code 1 --python luggage.py -- $dir
& $blender --factory-startup -b --python-exit-code 1 --python kick.py -- $dir
$env:NFS = '7'
$env:NFW = '990'
Remove-Item Env:CLUB -ErrorAction SilentlyContinue
& $blender --factory-startup -b "$dir/Voodoo.blend" --python-exit-code 1 --python inserts.py -- $dir
$env:CLUB = '1'
$env:NFW = '900'
& $blender --factory-startup -b "$dir/Voodoo.blend" --python-exit-code 1 --python inserts.py -- $dir
python minute.py $dir
python verify.py "$dir/Zavtra-Voodoo.mp4"
ffmpeg -v error -y -i "$dir/Zavtra-Voodoo.mp4" -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 20 -threads 8 -c:a copy -movflags +faststart Zavtra-Voodoo-phone.mp4
```

## Отдельная версия телефона Receiver12

[Два плана в монтаже](Receiver12-cut.mp4) · [Сравнение на 46-й секунде](Receiver12-AB.png)

Копия минутного мастера в Загрузках называется Zavtra-Receiver12.mp4. Сцена Вадима и исходный монтаж сохранены. Заменены кадры 1212–1253 и 1366–1394 при 30 кадрах/с. В первом плане камера приближается при наборе номера, во втором виден результат звонка. Длительность разговора на экране округлена до четырёх секунд.

Запускать из каталога voodoo после сборки исходной минуты. Требуется Blender 4.5, для ускорения используется OptiX при наличии. Рендер 900 × 1600, титры и итоговая сборка 1080 × 1920. Интерфейс рисуется в receiver_ui.py и работает в материале ЖК-дисплея под стеклом. Для полной пересборки через minute.py после рендера можно выставить NF_RECEIVER12=1.

```powershell
$o = Join-Path $dir receiver12
python receiver_ui.py $o
$env:NFW = '900'
$env:NFS = '8'
$frames = 0..70
& $blender -b --factory-startup "$dir/Voodoo.blend" --python-exit-code 1 --python receiver12.py -- $o @frames
python receiver_edit.py $dir
```
