# путь по мини-карте ролика: вершина светлого сектора обзора = место машины. 2 кадра в секунду
import subprocess,numpy as np,sys
F='ролик.mp4'  # путь к своему файлу ролика
p=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',F,'-vf','fps=2,crop=134:134:504:224','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,134,134,3); np.save('vid1/mini.npy',a); print(a.shape)
