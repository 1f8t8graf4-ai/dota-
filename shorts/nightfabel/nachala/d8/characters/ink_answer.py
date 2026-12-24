# Кадры 2D-Вадима ChatGPT (сцена «Ответ» из zavtra/ink/friend.py) — его код без изменений
import os,sys
out=sys.argv[1];os.environ['DUET']=out;os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
ink='/home/user/dota-/shorts/nightfabel/zavtra/ink'
sys.path.insert(0,ink);os.chdir(ink)
import cv2,numpy as np
import friend
for f in [int(a) for a in sys.argv[2:]]:
    im=friend.answer(f)
    im=np.asarray(im)
    print(f,im.shape,im.dtype,flush=True)
    cv2.imwrite(os.path.join(out,'answer_%d.png'%f),im[...,:3])
