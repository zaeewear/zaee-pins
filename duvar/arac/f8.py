exec(open('f5.py').read().split("yap(*{")[0].replace("from figur import *","import yama5\nfrom figur import *",1))
kesim=yama5.kesim
g=lambda p:[k for k in J if k.startswith(p)][0]
O=dict(o=(293,311),k=.48)
import inspect
C_=dict(s=g('studio-stripe'),i=105,P=((380,-215),(620,-215),(628,60),(655,120),(600,190),(500,225),(400,190),(345,120),(372,60)),p=g('creation-premium'),pi=0,siy=False,**O)
Z_=dict(s=g('star-kislik-oversize'),i=102,P=((380,-215),(620,-215),(628,60),(655,120),(600,190),(500,225),(400,190),(345,120),(372,60)),p=g('ghost-nakisli'),pi=6,siy=False,**O)
_by,_bs=Figur.boyun,Figur.bas_
BY=dict(c=([(790,440),(910,440),(913,540),(930,585),(895,625),(850,640),(805,625),(770,585),(787,540)],360),z=([(790,440),(910,440),(915,560),(938,615),(900,655),(850,670),(800,655),(762,615),(785,560)],370))[sys.argv[1]]
Figur.boyun=lambda z,P:_by(z,BY[0])
Figur.bas_=lambda z,cx,ey,*a,**k:_bs(z,850,BY[1])
yap(*{'c':(C_,'f8c',31),'z':(Z_,'f8z',34)}[sys.argv[1]])
