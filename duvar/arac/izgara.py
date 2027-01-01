# izgara.py çıktı sütun slug[:i] ...  ürün fotoğrafı tablosu
import sys
from multiprocessing.pool import ThreadPool
from PIL import Image,ImageDraw
import json
A=sys.argv[:];sys.argv=sys.argv[:1]
import os,io,subprocess
os.makedirs('kucuk',exist_ok=True)
def al(s,i):
    f=f'kucuk/{s[:90]}-{i}.jpg'
    if not os.path.exists(f):Image.open(io.BytesIO(subprocess.run(['curl','-sL','--max-time','40',f'https://cdn.myikas.com/images/{J[s][i]}/image_540.webp'],capture_output=True).stdout)).convert('RGB').save(f)
    return Image.open(f)
J=json.load(open('web/J2.json'));o=A[1];c=int(A[2]);L=[]
for a in A[3:]:
    s,_,i=a.partition(':');k=s if s in J else next((q for q in J if q.startswith(s)),None)
    if not k:print('yok',s);continue
    L+=[(k,int(x)) for x in (i.split(',') if i else ['0'])] if i!='*' else [(k,x) for x in range(len(J[k]))]
def g(t):
    try:im=al(*t).convert('RGB');im.thumbnail((300,400));return im
    except Exception as e:return Image.new('RGB',(300,400),(255,0,0))
W=220;H=300;I=ThreadPool(8).map(g,L);O=Image.new('RGB',(c*W,-(-len(L)//c)*H),'white');d=ImageDraw.Draw(O)
for n,(im,t) in enumerate(zip(I,L)):
    im.thumbnail((W-4,H-24));x,y=n%c*W,n//c*H;O.paste(im,(x,y));d.text((x+2,y+H-22),t[0][:34]+' %d'%t[1],fill='black')
O.save(o,quality=88);print(O.size)
