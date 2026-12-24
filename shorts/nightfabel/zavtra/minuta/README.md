# Минута · у каждой вещи свой материал

Первая минута «Завтра» на основе Drive, 21.12.2026. Ждёт отзыва Андрея. [Ролик](Zavtra-Minuta.mp4) · [кадры](Zavtra-Minuta-sheet.jpg)

Андрей показал на сумку и кресло в Return и попросил так же сделать остальное: «у каждой купюры, у каждого кресла и прочего свой материал… сделай минуту, сюжет же знаешь». Людей он просил поправить: маленькие кисти, прямые рукава, Макс не сплюснут.

## Что в ролике

| Секунды | Что видно | Откуда |
|---|---|---|
| 0–1,6 | Машина тормозит под дождём, «Ты приехал к Вадиму» | `arrive.py`, новое |
| 1,6–14,4 | Деньги, педаль, сумка, Вадим в зеркале, колесо, проспект, башня | кадры [Return](../parallax/RETURN.md), добавлен только смаз на стыках |
| 14,4–18 | Кабинет Макса, проезд через реку | `maxim.py`, `shots.py` |
| 18–24,4 | Кабинет шефа, папка «Рай миллионеров», договор на 24 млн | `boss.py` |
| 24,4–26,8 | Макет посёлка, огни вилл | `maquette.py` |
| 26,8–39,8 | Миша в VOODOO, вход, диван, эскиз, пустой сейф, деньги на столе | `club.py` |
| 39,8–46,6 | Вадим на кухне, жестянка с накоплениями, вторая половина денег | `home.py` |
| 46,6–50,5 | Доска макета падает, под виллами бочки | `maquette.py` |
| 50,5–60 | Ночь у шефа, подпись, коробка Макса, шеф остался | `boss.py`, `maxim.py` |

Титры взяты из Drive. Новая строка одна — «Ты приехал к Вадиму».

## Как сделано

1. **Вещи и комнаты** — свои сцены в Blender (Cycles, процессор). Материал у каждой вещи отдельный: цвет, рельеф и шероховатость из карт Poly Haven, свои рисунки для денег, договора, чертежа, табличек. Сцена печётся слоями: комната, кресло, стол, вещи, папка. Свет разложен по группам, поэтому лампу, окно и каждую букву неона можно менять без нового рендера.
2. **Камера** — в Python. Слой едет по своей глубине (`comp.py`), цвет переводится той же кривой AgX, что в Blender.
3. **Люди** — плоский рисунок в skia (`people.py`): лица от Вадима A2, ткань с фактурой, тень и отражение на столе. Объёмных людей нет. Вадим с телефоном — рисунок A2 из `ink/friend.py`, пиджаку добавлено сукно.
4. **Город за окном** — живая панорама `parallax/waterfront.py`.
5. **Звук** — `sound.py`: одобренная дорожка Return под её же кадрами, записи BigSoundBank (CC0), шумы из `shorts/sfx*` и синтез. Голоса и музыки нет. −16 LUFS, пик −1,7 dBTP.

## Файлы

| Файл | Что внутри |
|---|---|
| `kit.py`, `props.py`, `props2.py` | материалы, мебель, реквизит |
| `boss.py`, `maxim.py`, `club.py`, `home.py`, `maquette.py` | декорации и ракурсы |
| `docs.py` | договор, чертёж, эскиз, тетрадь, печать, заявление |
| `lut.py`, `comp.py` | кривая цвета, сборка слоёв |
| `people.py` | Макс, Кондратьев, Миша, Вадим с телефоном |
| `shots.py`, `arrive.py` | планы минуты |
| `montage.py` | порядок, склейки, титры, сборка |
| `sound.py` | звук |

## Что учесть дальше

- Вещи на разной глубине клади в разные слои. Лампа в одном слое с пачками рвала край купюр.
- Камера уходит от точки рендера не дальше 10–15 см вбок, вперёд можно больше. Для другого ракурса нужен свой рендер, как `maq-low`.
- Рисунки, которые рассчитаны на обрез кадром, в комнате висят над столом. Корпус и рукава надо вести до столешницы.
- Нижние титры стоят не ниже 1530 точек, под ними подпись TikTok.
- Темп: 26 планов на минуту. Дольше всего держатся Миша и земля под посёлком, по 3,8 с.
- Слабое место — люди почти не двигают руками. Живее всех Вадим.

## Источники

- Карты Poly Haven, CC0: american_walnut_veneer, black_walnut_veneer_02, brown_leather, brown_mud_dry, concrete_floor_02, concrete_wall_008, crepe_satin, dirty_carpet, excavated_soil_wall, fabric_leather_01, floral_jacquard, forest_ground_04, gingham_check, granite_tile_02, herringbone_parquet, knitted_fleece, leafy_grass, long_white_tiles, marble_01, oak_veneer_01, poly_wool_herringbone, quatrefoil_jacquard_fabric, rosewood_veneer_02, rough_linen, smoked_walnut_veneer, velour_velvet, wood_table_001, worn_brick_wall, worn_plaster_wall.
- Модели Poly Haven, CC0: Barrel_01, barrel_03, book_encyclopedia_set_01, bull_head, cement_bag, Chandelier_03, chess_set, flood_lights, horse_statue_01, mantel_clock_01, pocket_watch, potted_plant_04, sofa_02, standing_picture_frame_01, vintage_electric_kettle, vintage_lighter, wicker_basket_01.
- Записи BigSoundBank, CC0: 0164, 0291, 0389, 0574, 0576, 0785, 1290, 1295, 1519, 3027.
- Картинки нейросетей и кадры фильма не использованы.

## Запуск

Нужны Blender 4.5, Python с `numpy`, `opencv-python-headless`, `skia-python`, `scipy`, `numba`, `OpenEXR`, `pillow` и FFmpeg. `NF_ASSETS` — папка с картами (`P/имя-Diffuse.jpg`, `-Rough`, `-nor_gl`), моделями (`M/имя/имя.blend`), записями (`snd/0574.wav`), кадрами и звуком Return (`ret/`). `NF_OUT` — папка рендеров.

```bash
# декорация: размер запаса, файл, bake, ракурс, ширина, лучи, слои, имя
NF_OVER=1.2 blender -b --factory-startup --python boss.py -- bake wide 1296 48
NF_OVER=1.25 blender -b --factory-startup --python club.py -- bake wide 1350 36

python shots.py boss_wide 0.5 2.0        # кадры одного плана
python montage.py plan                   # раскадровка по времени
python montage.py part max,river,boss    # чистые кадры планов
python montage.py final 0-600            # склейки и титры, кадры 0…599
python sound.py
python montage.py encode minuta.wav
```
