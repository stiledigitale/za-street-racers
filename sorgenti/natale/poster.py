from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat-Italic[wght].ttf'
def font(sz):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([900]); return f
cov=Image.open('cover_xmas_v.png').convert('RGB'); cov=cov.resize((1080,round(cov.height*1080/cov.width)),Image.LANCZOS)
def band(img, y0, h, lines):
    d=ImageDraw.Draw(img)
    d.rectangle((0,y0,1080,y0+h),fill=(200,24,40)); d.rectangle((0,y0,1080,y0+7),fill=(255,255,255)); d.rectangle((0,y0+h-7,1080,y0+h),fill=(255,255,255))
    tot=sum(l[1] for l in lines)+(len(lines)-1)*12; y=y0+(h-tot)/2-4
    for txt,sz,col in lines:
        f=font(sz); w=d.textlength(txt,font=f)
        if w>1010: f=font(int(sz*1010/w)); w=d.textlength(txt,font=f)
        d.text(((1080-w)/2,y),txt,font=f,fill=col,stroke_width=max(3,sz//14),stroke_fill=(20,17,28)); y+=sz+12
from PIL import ImageFilter
sc=Image.open('cover_xmas_v.png').convert('RGB'); k=1225/1380; sc=sc.resize((round(941*1080/941*k),round(sc.height*1080/941*k)),Image.LANCZOS)
p=cov.crop((0,0,1080,1350)).filter(ImageFilter.GaussianBlur(18)); p.paste(sc.crop((0,0,sc.width,1215)),((1080-sc.width)//2,0)); band(p,1215,135,[("BUON NATALE E BUONE FESTE!",54,(255,255,255)),("SFIDA I TUOI AMICI · GIOCA ANCHE TU!",32,(255,214,63))]); p.save('share_xmas.jpg',quality=88)
s=cov.crop((0,0,1080,1920)).copy(); band(s,1320,400,[("BUON NATALE",104,(255,255,255)),("E BUONE FESTE!",78,(255,255,255)),("SFIDA I TUOI AMICI · GIOCA ANCHE TU!",42,(255,214,63))]); s.save('share_xmas_storie.jpg',quality=88)
a=Image.open('share_xmas.jpg').resize((432,540));b=Image.open('share_xmas_storie.jpg').resize((304,540)); c=Image.new('RGB',(746,540),'white'); c.paste(a,(0,0)); c.paste(b,(442,0)); c.save('/tmp/posters.jpg')
