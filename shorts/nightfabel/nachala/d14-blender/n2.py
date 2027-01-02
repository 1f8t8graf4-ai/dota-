import sys; sys.path.insert(0,".")
from hi import *
bpy.ops.wm.read_factory_settings(use_empty=True)
P,F=podrobno(); print("тело",len(P),P.min(0),P.max(0)); p,f,u=kusok(P,F,P[:,2]>1.36); np.savez("head.npz",P=p,F=f,u=u); print("голова",len(p),p.min(0),p.max(0))
sk=mat("sk",hexc("c99477"),.5); setka("h",p,f,sk)
w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.3,.3,.35,1); w.node_tree.nodes["Background"].inputs[1].default_value=.4
c=V((0,-.04,1.57)); area("k",c+V((-.9,-1.4,.7)),c,.4,16,(1,.92,.84)); area("r",c+V((.9,.8,.4)),c,.4,14,(.7,.8,1))
for i,d in enumerate(((0,-1.5,0),(-1.1,-1.02,.02))):
    cam(c+V(d),c,105,w=800,h=900); rend(f"n2{'ab'[i]}.png",80,16)
