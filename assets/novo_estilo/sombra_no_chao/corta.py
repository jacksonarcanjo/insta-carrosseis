import sys
from rembg import new_session,remove
from PIL import Image
s=new_session('isnet-anime')
for k in sys.argv[1].split():
    m=Image.open(f'o/{k}.img');m=(Image.alpha_composite(Image.new('RGBA',m.size,'white'),m.convert('RGBA')) if m.mode in('RGBA','P','LA') else m).convert('RGB')
    if max(m.size)>1800:m.thumbnail((1800,1800),3)
    w=Image.new('RGB',(m.width+80,m.height+80),m.getpixel((2,2)));w.paste(m,(40,40))
    a=remove(w,session=s,only_mask=True).crop((40,40,40+m.width,40+m.height)).convert('L');m.putalpha(a);b=a.point(lambda v:255 if v>60 else 0).getbbox();m.crop(b).save(f'cut/{k}.png')
