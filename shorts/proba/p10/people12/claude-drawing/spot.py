import sys; sys.path.insert(0, '/root/.claude/skills/claude-drawing/lib')
import numpy as np
from spotillo import SpotIllustration
s = SpotIllustration(1080, 1920, seed=3, keep_stages=False); s.finish(); s.paper()
u = 200; X, Y = 500, 1700
def sack():
    hx, hy = 640, 1130
    s.shape(s.blob(hx + 40, hy + 120, 150, 170, rough=.05), 'paper_shade' if False else '#efe6cf')
    s.shape(s.blob(hx + 40, hy - 40, 50, 40, rough=.08), '#e2d6b8')
    s.line([(hx - 10, hy - 10), (hx + 40, hy + 5), (hx + 90, hy - 10)], 7, 'line')
r = s.person(X, Y, u, facing=1, pose='stand', outfit=dict(top='navy', bottom='navy_deep', hair_style='short', hair='red', shoes='black', sole='black', laces=False, turn=0.75),
             rel=dict(elbow_n=(0.55, -3.3), wrist_n=(0.95, -3.6), elbow_f=(0.45, -3.3), wrist_f=(0.85, -3.7)),
             hooks={'arm_near': sack})
H = r['head']
top, nape, eye, mouth, chin = H['top'], H['nape'], H['eye'], H['mouth'], H['chin']
# красные кудри: у затылка и над ухом
for i, (dx, dy, rr) in enumerate([(-20, 10, 62), (-55, 55, 58), (-10, 80, 50), (-70, 0, 52), (-40, -30, 46), (5, 40, 40)]):
    s.shape(s.blob(nape[0] + dx, nape[1] - 70 + dy, rr, rr * 1.1, rough=.12, seed=10 + i), 'red')
# лысая белая шапочка поверх макушки
s.shape(s.blob(top[0] + 25, top[1] + 55, 98, 70, rough=.04, seed=21), 'white')
# лицо уже белое (бумага) — грим: полосы через глаз и красные губы
s.line([(eye[0], eye[1] - 62), (eye[0] + 2, eye[1] - 16)], 7, 'black')
s.line([(eye[0] + 2, eye[1] + 16), (eye[0] - 2, eye[1] + 60)], 7, 'black')
s.shape(s.blob(mouth[0] - 6, mouth[1] + 2, 30, 11, rough=.1, seed=31), 'red')
# бабочка
nx, ny = H['neck_top'][0] + 30, H['neck_top'][1] + 48
s.shape([(nx, ny), (nx - 34, ny - 18), (nx - 34, ny + 18)], 'red'); s.shape([(nx, ny), (nx + 34, ny - 18), (nx + 34, ny + 18)], 'red'); s.dot(nx, ny, 9, 'red_deep')
s.save('spot.jpg')
