from PIL import Image, ImageEnhance
P='/tmp/claude-0/s/348437301764/scratchpad/p22/'
C=[('up/2_13.png',300,0,2400),('src/1_9.png',700,0,1728),('up/4_1.png',216,0,1728),
   ('up/3_5.png',250,0,1899),('up/5_14.png',288,0,1728),('up/6_9.png',659,0,1997)]
for i,(f,x,y,w) in enumerate(C,1):
    im=Image.open(P+f).convert('RGB'); h=round(w*1.25)
    im=im.crop((x,y,x+w,y+h)).resize((1080,1350),Image.LANCZOS)
    im=ImageEnhance.Contrast(im).enhance(1.06); im=ImageEnhance.Color(im).enhance(1.12)
    im.save(f'b{i}.jpg',quality=94); print(i,im.size)
