from PIL import Image; import os
R='/home/user/dota-/hangar/new/'; L={348:2.10,355:3.72,356:3.875,363:3.60,366:3.56,186:2.06,439:4.50}
def crop(f,pad=4):
    a=Image.open(f).convert('RGBA'); b=a.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox(); return a.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(a.size[0],b[2]+pad),min(a.size[1],b[3]+pad)))
fit=lambda a,w:a.resize((w,round(a.size[1]*w/a.size[0])),Image.LANCZOS)
for k,l in L.items():
    a=crop(f'ico/{k}-a.png'); b=crop(f'ico/{k}-b.png'); i=crop(f'ico/{k}-i.png',0)
    a.save(R+f'm4/s-{k}.webp',quality=86,method=6); fit(a,min(820,a.size[0])).save(R+f'img/o{k}.webp',quality=84,method=6); b.save(R+f'img/o{k}b.webp',quality=84,method=6)
    i=fit(i,round(l*48)).rotate(-90,expand=True); i.save(R+f'img/i{k}.webp',quality=88,method=6); print(k,a.size,b.size,i.size,os.path.getsize(R+f'img/i{k}.webp'),os.path.getsize(R+f'img/o{k}.webp'))
