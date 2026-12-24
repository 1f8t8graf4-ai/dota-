# крупный план рук для проверки
hc=camera('Руки',(.02,-1.42,1.18),(.02,-.55,.80),48,0)
if os.getenv('HC'):
 scene.render.resolution_x=int(os.getenv('W','540'));scene.render.resolution_y=scene.render.resolution_x*16//9
 scene.cycles.samples=int(os.getenv('S','2'))
 for n in os.getenv('HC').split(','):
  scene.frame_set(int(n));render(hc,'hand'+n)
 import sys;sys.exit(0)
