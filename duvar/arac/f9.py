exec(open('f5.py').read().split("yap(*{")[0].replace("from figur import *","import yama5\nfrom figur import *",1))
kesim=yama5.kesim
g=lambda p:[k for k in J if k.startswith(p)][0]
O=dict(o=(293,311),k=.48)
import inspect
M_=dict(s=g('grafik-desenli-oversize-triko'),i=100,P=((380,-215),(620,-215),(628,60),(655,120),(600,190),(500,225),(400,190),(345,120),(372,60)),p=g('777-premium'),pi=4,siy=False,**O)
N_=dict(s=g('ince-kumas-zaee'),i=100,P=((380,-215),(620,-215),(628,60),(655,120),(600,190),(500,225),(400,190),(345,120),(372,60)),p=g('kislik-nmt-tasli'),pi=3,siy=False,**O)
_by,_bs=Figur.boyun,Figur.bas_
BY=dict(m=([(786,400),(914,400),(918,500),(926,520),(890,545),(850,552),(810,545),(774,520),(782,500)],345),n=([(790,440),(910,440),(915,560),(938,615),(900,655),(850,670),(800,655),(762,615),(785,560)],370))[sys.argv[1]]
Figur.boyun=lambda z,P:_by(z,BY[0])
Figur.bas_=lambda z,cx,ey,*a,**k:_bs(z,850,BY[1])
yap(*{'m':(M_,'f9m',41),'n':(N_,'f9n',44)}[sys.argv[1]])
