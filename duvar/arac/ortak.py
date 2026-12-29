# sahnelerde tekrar eden iki iş: fotoğraf kartı ve üst bant
import json
from gercek import *
J.update(json.load(open('web/J2.json')))
def kart(k,s,i,x,y,w,r,o,b=(0,.01,1,1),col=(226,208,164),kose=False,bias=.3,ww=.024,kv=(.004,.013)):
    W=int(5800*w);e=baski(f'a{k}',foto(s,i,W,int(W*o),b,int(W*.034),bias),x,y,w,r,(R(0,.004),R(0,.004),R(*kv),R(*kv)),.0012,.42);bantla(k,x,y,w,o,r,col,kose,ww);return e
def bantla(k,x,y,w,o,r,col,kose=False,ww=.024):
    a=math.radians(r);h=w*o/2;P=[(q*(w/2-.010),h-.010,-q*45,.056) for q in(-1,1)] if kose else [(R(-.02,.02),h-.002,0,R(.060,.080))]
    for j,(lx,ly,t,l) in enumerate(P):maske(f't{k}{j}',x+lx*math.cos(a)-ly*math.sin(a),y+lx*math.sin(a)+ly*math.cos(a),l,r+t+R(-6,6),w=ww,seed=k*5+j+101,col=col)
