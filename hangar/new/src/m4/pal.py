import json; from g import *; import g
import ext,struct_,cab,eng,sys_,x25,pil3,arms
g.CLR.update(radome=(.25,.27,.24),lampglass=(.05,.01,.01)); g.CLR.update(white=(.52,.52,.505),white2=(.56,.56,.545),railp=(.40,.42,.43)); g.RGH.update(lampglass=.05,radome=.55)
json.dump({k:[*[round(float(q),4) for q in g.CLR[k]],round(float(g.RGH.get(k,.6)),3),round(float(g.MET.get(k,0)),3)] for k in g.CLR},open('out/pal.json','w'))
