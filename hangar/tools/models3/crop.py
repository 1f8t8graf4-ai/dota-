import sys; from PIL import Image
O='/home/user/dota-/hangar/new/img/'
for a in sys.argv[1:]:
    n,w=a.split(':'); im=Image.open(f'/tmp/claude-0/s/453823779606/scratchpad/shots/P_{n}.png'); b=im.getchannel('A').point(lambda v:255 if v>14 else 0).getbbox(); im=im.crop((max(0,b[0]-10),max(0,b[1]-10),min(im.width,b[2]+10),min(im.height,b[3]+10))); w=int(w); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if im.width>w else im; im.save(f'{O}{n}.webp',quality=86,method=6); print(n,im.size)
