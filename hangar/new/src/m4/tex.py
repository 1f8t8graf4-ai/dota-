from PIL import Image; import os
for i in(0,1):
    a=Image.open(f'out/col{i}.png'); a.save(f'site/col{i}.webp',quality=84,method=4); d=Image.open(f'out/det{i}.png'); d.save(f'site/det{i}.webp',lossless=True,method=3,quality=60); a.resize((2048,2048),Image.LANCZOS).save(f'site/col{i}s.webp',quality=84,method=4); d.resize((2048,2048),Image.LANCZOS).save(f'site/det{i}s.webp',lossless=True,method=3)
    print(i,[round(os.path.getsize(f'site/{n}{i}{s}.webp')/1e6,2) for n in('col','det') for s in('','s')])
