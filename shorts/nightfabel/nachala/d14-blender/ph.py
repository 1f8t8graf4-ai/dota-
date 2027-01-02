# качает модель Poly Haven (CC0) в glTF: python ph.py имя размер
import json,os,sys,subprocess
H=["curl","-s","-m","60","-A","Mozilla/5.0"]
def g(u,f):
    os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f): subprocess.run(H+["-o",f,u],check=True)
for n in sys.argv[2:]:
    r=sys.argv[1]; d=json.loads(subprocess.run(H+[f"https://api.polyhaven.com/files/{n}"],capture_output=True).stdout)
    if "gltf" in d:
        k=d["gltf"].get(r) or d["gltf"][min(d["gltf"])]; q=k["gltf"]; g(q["url"],f"{n}/{n}.gltf")
        for p,i in q["include"].items(): g(i["url"],f"{n}/{p}")
    elif "hdri" in d: g(d["hdri"][r]["exr"]["url"],f"{n}.exr")
    else:
        for m in ("Diffuse","nor_gl","Rough","arm"):
            if m in d: g(d[m][r]["jpg"]["url"],f"{n}/{m}.jpg")
    print(n,"ok")
