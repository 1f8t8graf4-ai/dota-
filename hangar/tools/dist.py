"""Сборка копии для артефакта: самолёты листами (меньше файлов), остальное как в hangar/. Запуск: python3 tools/dist.py <куда> <папка со старыми листами>"""
import os, shutil, sys
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; O, OLD = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
os.makedirs(O + 'img', exist_ok=True)
for d in ('css', 'js', 'data', 'img/arms', 'img/bg', 'img/clip', 'img/ui'):
    shutil.rmtree(O + d, ignore_errors=True); shutil.copytree(S + d, O + d)
for f in ('planes.json', 'arms.json', 'img/none.svg', 'img/gun.svg', 'img/ground.webp'): shutil.copy(S + f, O + f)
for f in os.listdir(OLD + 'img'):
    if f[0] in 'sb' and f.endswith('.webp'): shutil.copy(OLD + 'img/' + f, O + 'img/' + f)
for f in ('pack.js', 'sheets.json'): shutil.copy(OLD + f, O + f)
h = open(S + 'index.html', encoding='utf-8').read(); m = '<script src="data/t1.js"></script>'; assert m in h
open(O + 'index.html', 'w', encoding='utf-8').write(h.replace(m, '<script src="pack.js"></script>\n' + m, 1))
L = [os.path.join(r, f) for r, _, x in os.walk(O) for f in x]; print(len(L), 'файлов', sum(map(os.path.getsize, L)) // 1024, 'КБ')
