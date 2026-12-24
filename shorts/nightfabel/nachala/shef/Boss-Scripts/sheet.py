from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
w=504;h=w*16//9;space=10;hh=88
bg='#101820';white='#f6f5f1';gold='#e7b779'
bold=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',37)
small=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf' if Path('/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf').exists() else '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',32)
def header(img,key,name,x):
 d=ImageDraw.Draw(img)
 d.text((x+22,hh//2-2),key,font=bold,fill=gold,anchor='lm')
 d.line((x+71,hh//2-17,x+71,hh//2+17),fill='#667681',width=2)
 d.text((x+94,hh//2-1),name,fill=white,font=small,anchor='lm')
sheet=Image.new('RGB',(w*3+2*space,hh+h+space+w),bg)
for i,(k,label) in enumerate(zip('ABC',('Объём','Графика','Стилизация'))):
 x=i*(w+space)
 header(sheet,k,label,x)
 full=Image.open('still'+k+'89.png').convert('RGB')
 portrait=Image.open('still'+k+'115p.png').convert('RGB')
 sheet.paste(full.resize((w,h),Image.Resampling.LANCZOS),(x,hh))
 sheet.paste(portrait.crop((0,314,1080,1394)).resize((w,w),Image.Resampling.LANCZOS),(x,hh+h+space))
sheet.save('../shared/Boss-ABC.jpg',quality=96,subsampling=0,optimize=True)
sheet.resize((766,749),Image.Resampling.LANCZOS).save('sheet-test.jpg',quality=92)
