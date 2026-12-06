# Сборка duh10.js из исходников этой папки: python3 shorts/proba/p10/people12/d10src/asm.py
import os
here=os.path.dirname(os.path.abspath(__file__));p=os.path.normpath(os.path.join(here,'..','..','duh10.js'))
r=lambda f:open(os.path.join(here,f),encoding='utf8').read()
s=open(p,encoding='utf8').read();head=s[:s.index('(()=>{')]
s=head+r('d10_math.js')+r('d10_a.js')+r('d10_b.js').replace('__LIMB__',r('d10_limb.js'))+r('d10_c.js').replace('__CITY__',r('d10_city.js')).replace('__FILM__',r('d10_film.js')).replace('__V12__',r('d10_v12.js')+r('d10_v13.js'))
open(p,'w',encoding='utf8').write(s);print('собрано',p)
