# Завтра · пролёт и герои

[Первые 18 секунд](Zavtra-Return-18.mp4) · [Миша в VOODOO, два плана](../voodoo/Zavtra-Misha-Hands.mp4)

Это две отдельные пробы. Старые версии сохранены. 1080 × 1920, 30 кадров/с, стерео, без голоса.

| Интервал | Что изменено |
|---|---|
| 0–1,80 | Вадим A2. В gesture.py у кисти единый контур. Боковой взмах в беге и вытягивание ладони к машине без фазы сжатого кулака. |
| 1,80–9,13 | База Parallax. На последних 34 кадрах движения по проспекту восстановлено приближение к высотке из Finale. |
| 9,13–12,80 | ascent_again.py использует модель и кривую камеры банка из duet/bank.py по образцу finale/tower.py. Отрисовка 2160 × 3840 с уменьшением по площади. Возраст, должность и доход вписаны в окна. Полный путь занимает 110 кадров вместо 130, чтобы сохранить тайминг кабинетов. Имя Макса исчезает до пересечения с возрастом. |
| 12,80–18 | Новые лица в bank_portraits.py, хват пера и свободная кисть в grip.py. Столы заново отрендерены без запасных ручек. Фон и панорама из Bureau. Монтаж повторно использует кадры 420–480 из Bureau и 54–239 из Parallax. Входы 2–8 и 14–16 с проверяются побайтно перед кодированием. |

## Пересборка

Сначала собрать [Bureau](BUREAU.md) и оставить его переменные окружения и промежуточные кадры. Проход банка запускается отдельным процессом для загрузки модулей Duet.

```powershell
$env:REVISION='C:/render/Return'
New-Item $env:REVISION -ItemType Directory -Force
$env:WIDTH=1260
$env:SAMPLES=24
foreach($boss in 0,1){
    & blender -b --factory-startup --python-exit-code 1 --python interior.py -- $env:BUREAU $boss desk
    if($LASTEXITCODE){throw 'desk'}
}
python rain.py run
python ascent_again.py
python bureau.py (384..419) (481..539)
python edit.py
$env:CHECK_LOCKED='1'
python verify.py
```

Без REVISION команды вновь используют версию Bureau. Для возврата к Parallax убрать также BUREAU.

## Миша

Новые кисти в ../voodoo/misha_hands.py. Первый жест с указанием на план клуба и второй жест из предложения доли занимают 87 и 54 кадра. Между ними в минутной версии есть другие сцены. Для отдельной пробы взяты только эти два интервала. Зал, стакан, освещение, рисунок головы и исходные шумы из VOODOO. Для воспроизведения нужны внешние каталоги, описанные в [сборке минуты](../voodoo/minute-info.md).

```powershell
$pp=$env:BUREAU
$v=$env:REVISION
$d="$env:USERPROFILE/Downloads"
python ../voodoo/misha_hands.py C:/render/Voodoo
ffmpeg -v error -y -i "$pp/Misha-Hands.mp4" -i "$d/Zavtra-Voodoo.mp4" -filter_complex "[1:a]asplit=2[a][b];[a]atrim=start=27.733333333:end=30.633333333,asetpts=PTS-STARTPTS,afade=in:d=0.018,afade=out:st=2.87:d=0.03[a1];[b]atrim=start=38.6:end=40.4,asetpts=PTS-STARTPTS,afade=in:d=0.03,afade=out:st=1.77:d=0.03[b1];[a1][b1]concat=n=2:v=0:a=1[s]" -map 0:v -map "[s]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$v/Zavtra-Misha-Hands.mp4"
```
