import json; from arms2 import *; import g
P=json.load(open('out/pal.json'))
for k in ('podl','podb','contg','wgr','knrl','tubebr','brownf','redp','nosebr','bandw','copper','pcb','pcb2','grain','rosin','wred','wblu','wyel','wwht','wgrn','cer','mlt','gold'): P[k]=[*[round(float(q),4) for q in g.CLR[k]],round(float(g.RGH.get(k,.6)),3),round(float(g.MET.get(k,0)),3)]
json.dump(P,open('out/pal.json','w')); print('палитра',len(P))
