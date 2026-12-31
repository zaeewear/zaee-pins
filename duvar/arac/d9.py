# 8. konsept, ikinci kişi: kamuflaj takım dokuları
import os
s=open('d8.py').read();exec(s[:s.index("# ön: takım föyü")])
T='kamuflaj-desenli-oversize-zip-hoodie-ve-bol-paca-esofman-takimi'
im,d=sayfa(2121,1500,'Kamuflaj takım, gri ve haki','kış 26/27')
for x,i,n in((560,2,'haki'),(1090,0,'gri')):koy(im,T,i,x,330,430);d.text((x,1400),n,font=J(50),fill=(40,40,44),anchor='mm')
el(im,'kapüşon da desenli',1430,420,84,-3);ok(d,[(1540,540),(1420,520),(1190,440)]);el(im,'kısa zip hoodie',1480,740,92,2);el(im,'bol paça',1500,1120,100,-2);ok(d,[(1490,1190),(1390,1200),(1290,1180)])
im.save('tex/n9a.png')
im=Image.new('RGB',(900,1500),(255,255,255));koy(im,T,0,450,60,560);im.save('tex/n9b.png')
im=Image.new('RGB',(1080,1920),(250,250,250));d=ImageDraw.Draw(im);logo(im,390,170,300);koy(im,T,2,540,360,560);d.text((540,1690),'haki takım',font=J(60),fill=(40,40,44),anchor='mm');im.save('tex/n9c.png')
im=Image.new('RGB',(2880,1800),(214,216,214));d=ImageDraw.Draw(im);d.rectangle((0,0,2880,70),fill=(60,62,60));d.text((1440,36),'kamuflaj takım',font=J(34),fill=(225,225,225),anchor='mm');d.rectangle((2380,70,2880,1800),fill=(74,76,74));d.text((2430,150),'Renkler',font=J(44),fill=(235,235,235),anchor='lm')
for i,(c,n) in enumerate((((84,86,66),'Haki'),((88,90,96),'Gri'))):d.rounded_rectangle((2430,220+i*130,2530,320+i*130),12,fill=c,outline=(200,200,200),width=2);d.text((2565,270+i*130),n,font=J(42),fill=(230,230,230),anchor='lm')
d.rectangle((640,130,2320,1740),fill=(255,255,255));koy(im,T,2,1080,200,640);koy(im,T,0,1880,200,640)
logo(im,690,160,220);im.save('tex/n9d.png')
for n,i in(('e',2),('f',0)):
    a=ur(T,i);w,h=a.size;print(a.size);c=a.crop((int(.30*w),int(.60*h),int(.30*w)+int(.17*w),int(.60*h)+int(.17*w)));c.resize((600,600),3).save(f'tex/n9{n}.png')
O=Image.new('RGB',(2600,560),(120,120,120));x=0
for n in 'abcdef':q=Image.open(f'tex/n9{n}.png').convert('RGB');q.thumbnail((620,540));O.paste(q,(x,0));x+=q.width+10
O.save('p2.jpg')
