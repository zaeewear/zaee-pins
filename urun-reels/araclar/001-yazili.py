"""C tasarımı + marka yazısı. python3 y.py -> n/Y1.png (katalog), n/Y2.png (büyük logo). Ad ve alt satır aşağıda."""
from d import *
from PIL import ImageFont,ImageOps
AD,ALT,RENK,SITE='Be Different','Oversize Long Sleeve','Siyah','zaeegiyim.com.tr'; INK=(24,24,25,255); SOFT=(98,97,94,255)
lg=ImageOps.invert(Image.open(N+'logo.png').convert('L')).crop((14,16,987,236))
def logo(B,x,y,w,c=INK):
    m=lg.resize((round(w*Z),round(w*Z*lg.height/lg.width)),Image.LANCZOS); B.paste(Image.new('RGBA',m.size,c),(round(x*Z),round(y*Z)),m); return w*lg.height/lg.width
def F(f,s,wd,wg):
    t=ImageFont.truetype(f'f/{f}.ttf',round(s*Z)); ax=[a['name'] for a in t.get_variation_axes()]
    t.set_variation_by_axes([wd if b'id' in a else wg for a in ax]); return t
def yaz(B,x,y,s,f,c=INK,an='ls'): ImageDraw.Draw(B).text((x*Z,y*Z),s,font=f,fill=c,anchor=an)
def cizgi(B,y,x0=64,x1=1016): ImageDraw.Draw(B).rectangle((x0*Z,y*Z,x1*Z,y*Z+1),fill=(150,148,143,255))
def urun(B,w,cx,t,gap):
    h1=w*I['ar'].height/I['ar'].width; put(B,'ar',cx,t,w=w); put(B,'on',cx,t+h1+gap,w=w); return t+h1+gap+w*I['on'].height/I['on'].width
def Y1(_=0):
    B=bg(222,(3,1,-4),.79,13,9); logo(B,64,226,200)
    yaz(B,1016,271,SITE,F('i',25,100,500),SOFT,'rs')
    e=urun(B,358,257,328,42); put(B,'F2',778,316,h=1108,fig=True)
    yaz(B,60,1512,AD,F('a',66,118,640)); yaz(B,1016,1480,ALT,F('i',27,100,500),INK,'rs'); yaz(B,1016,1514,RENK,F('i',27,100,400),SOFT,'rs'); print(e); return B
def Y2(_=0):
    B=bg(222,(3,1,-4),.79,13,9); logo(B,64,232,952)
    e=urun(B,328,244,496,32); put(B,'F2',794,300,h=1160,fig=True)
    yaz(B,64,1540,AD+' '+ALT,F('i',30,100,600)); yaz(B,1016,1540,SITE,F('i',27,100,400),SOFT,'rs'); print(e); return B
if __name__=='__main__':
    for k,g in(('Y1',Y1),('Y2',Y2)): g().convert('RGB').save(N+k+'.png',compress_level=3)
    s=Image.new('RGB',(1640,1440))
    for i,k in enumerate(('Y1','Y2')): s.paste(Image.open(N+k+'.png').resize((810,1440),3),(i*830,0))
    s.save(N+'y.png')
