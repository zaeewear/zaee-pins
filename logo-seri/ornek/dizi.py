# onay listesi: numaralı sayfa. python3 dizi.py ad ... (sıra = numara), BAS=ilk numara
import sys,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/162512435947/scratchpad/n/';F=ImageFont.truetype('../fontlar/anton.ttf',84);b=int(os.environ.get('BAS',1));P=sys.argv[2:];n=-(-len(P)//3)
o=Image.new('RGB',(2000,n*820+20),(235,235,232));d=ImageDraw.Draw(o)
for i,k in enumerate(P):
    a=Image.open(S+k+'.jpg').convert('RGB');a.save(f'../onay/{b+i:02d}-{k}.jpg',quality=93);q=len(P)%3;x=20+i%3*660+((3-q)*330 if q and i>=len(P)-q else 0);y=20+i//3*820;o.paste(a.resize((640,800),1),(x,y));d.rounded_rectangle((x+14,y+14,x+144,y+134),20,fill=(255,214,40));d.text((x+79,y+72),str(b+i),font=F,fill=(15,15,15),anchor='mm')
o.save(sys.argv[1],quality=90)
