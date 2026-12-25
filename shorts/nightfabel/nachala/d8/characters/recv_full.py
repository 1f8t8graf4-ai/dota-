# Полные кадры 2D-Вадима ChatGPT с одобренным хватом телефона (zavtra/line/receiver.py) — его код без изменений
import os,sys
out=sys.argv[1];os.environ['DUET']=out
line='/home/user/dota-/shorts/nightfabel/zavtra/line'
sys.path.insert(0,line);os.chdir(line)
import cv2,receiver,trial3
trial3.init()
for n in [int(a) for a in sys.argv[2:]]:
    f=receiver.frame(n);cv2.imwrite(os.path.join(out,'recv_%03d.png'%n),f);print(n,f.shape,flush=True)
