from PIL import Image, ImageDraw, ImageFont
import sys
W,H,M=1080,1350,120
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def wrap(d,t,f,w):
    L,a=[], ""
    for p in t.split():
        s=(a+" "+p).strip()
        if d.textlength(s,font=f)<=w: a=s
        else: L.append(a); a=p
    L.append(a); return L
def render(texto,out,arroba="@andersonpereiras.s"):
    img=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(img)
    for tam in range(92,55,-4):
        f=ImageFont.truetype(FB,tam); L=wrap(d,texto,f,W-2*M); lh=int(tam*1.18)
        if len(L)*lh<=760: break
    fa=ImageFont.truetype(FR,40)
    total=len(L)*lh+70+50; y=(H-total)//2
    for l in L:
        d.text((W/2,y),l,font=f,fill=(17,17,17),anchor="ma"); y+=lh
    d.text((W/2,y+70),arroba,font=fa,fill=(40,40,40),anchor="ma")
    img.save(out,quality=92)
if __name__=="__main__": render(sys.argv[1],sys.argv[2])
