"""Две позы ладони для Вадима у стекла (open1, open2): дописывает их в poses.json из ../../podpis15m.

POD=папка_с_poses.json python mkpose.py            — углы суставов в файл поз
POD=… blender -b --python mkpose.py                 — сетки кистей для этих поз
"""
import json, os, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
sys.path[:0]=[R+"/podpis15m", R+"/podpis15"]
try:
    import bpy
except ImportError:
    bpy=None
NEW=dict(open1=dict(thumb=(0,0,0,4,6), index=(-7,-1,3,2), middle=(-1,-2,3,2), ring=(5,-1,3,2), little=(13,0,4,3)),
         open2=dict(thumb=(-4,-6,0,10,12), index=(-11,2,9,6), middle=(-3,0,8,5), ring=(6,2,10,6), little=(17,5,12,8)))
if bpy is None:
    import numpy as np
    from poses import ang, quats, FING
    p=os.environ["POD"]+"/poses.json"; P=json.load(open(p))
    for n,a in NEW.items():
        q=np.asarray(ang(**a)); P["poses"][n]=dict(q=q.tolist()); P["rot"][n]={k:[r.tolist() for r in quats(k,q)] for k in FING}
    json.dump(P,open(p,"w")); print("ok", list(P["poses"]))
else:
    import pose
    pose.SET={n:[(n,1)] for n in NEW}
    pose.dump()
