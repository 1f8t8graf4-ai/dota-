# VOODOO · встреча за столом

[Один кадр 1080 × 1920](Voodoo.png) · [405 × 720](phone.png)

В Загрузках лежат Voodoo-Stage.blend и Voodoo.png. Файл Blender содержит геометрию, свет, камеру, предметы, рисунки гостей и Мишу. У объекта `MISHA • controls` в пользовательских свойствах есть `face` (0–3, четыре сменных рисунка) и `lift` (0–1, подъём кисти от плана). Оба параметра можно анимировать. Для проверки выбрать вид из камеры и режим Rendered. Сцена рассчитана на небольшие изменения ракурса. При повороте вокруг стола нужны дополнительные рисунки.

Финальный PNG собран из рендера зала и векторных слоёв в misha.py. Тени пальцев, глубина резкости, свет лампы и цвет в нём доработаны отдельно. Рендер F12 в редактируемой версии отличается. В ней Миша разделён на корпус, лицо и руку в пространстве зала. Гости — плоские фигуры на своих местах в 3D. Все визуальные элементы построены программно, шрифты взяты из Windows.

## Повторная сборка

PowerShell в этой папке, Python 3.12 с numpy, Pillow, skia-python и opencv-python, Blender 4.5.9. Указать путь к blender.exe. Для контрольных рендеров позы задать переменную среды NF_CHECK=1 до запуска stage.py.

```powershell
$dir = "C:/render/Voodoo"
$blender = "C:/render/MaxLab/blender-4.5.9-windows-x64/blender.exe"
New-Item -ItemType Directory -Force $dir | Out-Null
python drawing.py $dir
python floorplan.py $dir
$env:NF_WIDTH = "1080"
$env:NF_SAMPLES = "18"
$env:NF_SAVE = "1"
& $blender --factory-startup -b --python-exit-code 1 --python hall.py -- $dir
$env:NF_PIECES = "1"
python misha.py $dir
& $blender --factory-startup -b "$dir/Voodoo.blend" --python-exit-code 1 --python stage.py -- $dir
```

Переменные окружения LOOK, BLINK, SMILE и WRIST управляют взглядом, веками, улыбкой и углом кисти в градусах в статичной версии. Для изменения поз в Blender редактировать список в actor(), заново собрать misha.py и stage.py. При изменении камеры пересобирать проекцию из нового ракурса не нужно, двигать камеру уже в Voodoo-Stage.blend.
