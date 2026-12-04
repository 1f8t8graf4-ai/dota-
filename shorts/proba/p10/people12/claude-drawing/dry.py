import sys; sys.path.insert(0, '/root/.claude/skills/claude-drawing/lib')
from drybrush import DryBrushBlocks
d = DryBrushBlocks(1080, 1920, seed=5, keep_stages=False)
d.paper()
d.backdrop((70, 240, 1010, 1500), 'deep')
d.slab(d.rect(120, 1300, 980, 1420), 'tealblue', angle=0, dry=.5)                      # полоса света паркинга
H = d.head(560, 760, 330, 400, turn=0.25, light=-1, skin='bone', lit='white', shade='ash', warm='blush', ear='coral', hair='brown', hair_shade='umber')
(ex1, ey1), (ex2, ey2) = H['eyes']; mx, my = H['mouth']
# грим наполовину смыт: тёмные подтёки через глаза, размазанный красный рот
for ex, ey in ((ex1, ey1), (ex2, ey2)):
    d.stroke([(ex, ey - 85), (ex + 3, ey - 40)], 12, 'ink', dry=.5)
    d.stroke([(ex + 2, ey + 22), (ex - 6, ey + 70), (ex - 12, ey + 115)], 13, 'ink', dry=.6)
d.stroke([(mx - 70, my - 8), (mx - 20, my - 4), (mx + 30, my - 10), (mx + 80, my + 6)], 26, 'vermilion', dry=.55)
d.stroke([(mx - 40, my + 22), (mx + 40, my + 20)], 16, 'tomato', dry=.6)
# сигарета в углу рта и тлеющий кончик
d.stroke([(mx + 40, my + 4), (mx + 190, my + 34)], 15, 'white', dry=.15, taper=(0, 0))
d.stroke([(mx + 182, my + 32), (mx + 198, my + 35)], 15, 'vermilion', dry=.1, taper=(0, 0))
d.jacket((560, 1040), (200, 1180, 920, 1170), 1920, lit='navy', shade='deep', shirt='cream')
d.accent(900, 1560, 54)
d.printed(); d.save('dry.jpg')
from PIL import Image; Image.open('dry.jpg').resize((540, 960)).save('drys.jpg')
