from pathlib import Path
import zipfile,io,re,os,statistics
from PIL import Image
folder=Path('../shared')
def packimgs():
 with zipfile.ZipFile(folder/'Boss-9-PNG.zip','w',compression=zipfile.ZIP_STORED) as z:
  for k in 'ABC':
   for i,typ in (('42','turn'),('89','folder'),('115p','portrait')):
    f=Path(f'still{k}{i}.png')
    im=Image.open(f).convert('RGB')
    assert im.size==(1080,1920)
    b=io.BytesIO()
    im.save(b,format='PNG',compress_level=5)
    z.writestr(f'{k}/{k}-{typ}-{i}.png',b.getvalue())
def stats():
 v=[]
 for k in 'ABC':
  log=Path('hd'+k+'.log').read_text()
  assert len(re.findall(r"^Saved:",log,re.M))==120
  v.append(float(re.search('WALL ([0-9.]+)',log)[1]))
 return v
def docs():
 a,b,c=stats()
 base=statistics.median([a,b,c])
 msg=f"""NightFabel     /     Духless     /     Шеф
Три пробы одного плана. Blender 4.3.2, 1080 × 1920, 30 кадров в секунду, 4 секунды, без звука.

A   Объём. Седина, тяжёлые веки, мягкий боковой свет.
B   Графика. Выраженные плоскости лица, очки, контрастный костюм.
C   Стилизация. Упрощённые формы, чистые цветовые пятна, минимум мелких линий.

Для просмотра достаточно MP4. Эти файлы нужны, если хочется самому посмотреть сцену или передать её аниматору. Внутри каждого .blend уже есть анимация, камеры, материалы и обе текстуры. Дополнения и внешние скрипты не нужны.

Как открыть
Распакуй архив. В Blender выбери «Файл» → «Открыть» и нужный Boss-*.blend. Обычная версия из Steam подойдёт. В рабочем окне свет упрощён. Чтобы увидеть кадр с итоговыми материалами, нажми F12 или выбери «Рендер» → «Рендер изображения». Если Steam делает снимок экрана по F12, пользуйся меню.

Камера «Кабинет» снимает весь план. Вторая камера «Портрет» использована только для отдельных крупных планов. Анимация идёт с 1-го по 120-й кадр. Пробел запускает просмотр. В файле сохранён ракурс на середине жеста.
  01    шеф смотрит в сторону
  42    поворачивается к собеседнику
  67    кисть ложится на дело
  68–99    рука подаёт папку примерно на 19 см
  100–120  пальцы отпускают папку, шеф поднимает взгляд

Как сделано
Фигура, костюм, стол, кресло, окно, папка, чашка, лампа и ручка смоделированы в 3D. У разных шефов меняются головы, черты лица, тона кожи, костюмы и материалы. Плечи и предплечья выставлены по положению кистей. Четыре пальца ведущей руки сгибаются с разной задержкой. Поза большого пальца и второй кисти зафиксирована относительно запястья. Это анимация под один конкретный жест. Город заранее отрендерен в Blender и помещён за окном как дальний план. При больших проездах камеры потребуется вернуть объёмную геометрию города.

В роликах использованы Cycles, один сэмпл и сглаживание краёв каждого отдельного кадра при экспорте. Нет смешивания кадров, интерполяции видео или дорисовки нейросетью. В .blend для рендера оставлено три сэмпла, в отдельных PNG — четыре. Вид мелких линий поэтому немного отличается.
У каждого варианта свой путь для кадров в подпапке frames. Чтобы не занимать место на ноутбуке, целую последовательность можно не рендерить.

Замеры
В облаке на двух ядрах CPU, без видеокарты, расчёт 120 кадров с сохранением PNG занял округлённо {round(a)} с для A, {round(b)} с для B, {round(c)} с для C. При той же сложности и настройках по медиане получается около {round(base/8)} минут на 30 секунд и {round(base/2)} минут на две минуты. Время подготовки сцены, сведения звука и экспорта MP4 в эти цифры не входит. Время на RTX 3070 Laptop не измерялось.
"""
 Path('Читать.txt').write_text(msg,encoding='utf-8-sig')
def archives():
 docs()
 with zipfile.ZipFile(folder/'Boss-Blender.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  z.write('Читать.txt');z.write('scenes.txt','Сцены фильма.txt')
  for k in 'ABC':z.write('Boss-'+k+'.blend')
 with zipfile.ZipFile(folder/'Boss-Scripts.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for f in ('base visual face suit desk room gesture flex motion shading shoot city skyline build master validate compare sheet prepare'.split()):z.write(f+'.py')
  for f in ('loan.png softCity.png morning.jpg smooth.cpp go masters encode.sh scenes.txt Читать.txt BUILD.md'.split()):z.write(f)
  for i in range(6):z.write('glass%d.png'%i)
for act in os.sys.argv[1:]:
 if act=='stills':packimgs()
 if act=='sources':archives()
