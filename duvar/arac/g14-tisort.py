from gercek import *
random.seed(154)
duvar('painted_concrete',2.0,(.1,.3),.7,1.0,1.,kab=.4)
B=(0,.03,1,.97)
L=[('tasli-kanat-oversize-premium-tisort',2),('cherry-tasli-oversize-tisort',3),('zaee-be-different-oversize-tisort',0),('hrs-sanatsal-sarmasik-premium-tisort',0),('angel-dust-oversize-tisort',0),('2m-motive-tasli-oversize-t-shirt',5),('vnm-premium-tasli-oversize-tisort',2),('dark-thorn-baskili-oversize-tisort',4)]
for k in range(9):
    c,r=k%3,k//3;x=(c-1)*.302+R(-.004,.004);y=(1-r)*.388+R(-.004,.004);a=R(-1.1,1.1);w=.284;h=w*1.28
    if k<8:im=foto(*L[k],1700,2176,B,55)
    else:
        im=Image.new('RGB',(1700,2176),(232,196,52));d=ImageDraw.Draw(im);W=(22,22,22);f=F('Anton_400Regular.ttf',690);d.text((850,500),'TİŞ',font=f,fill=W,anchor='mm');d.text((850,1410),'ÖRT',font=f,fill=W,anchor='mm');l=logob(620);im.paste(W,(130,1930),l);d.text((1570,2000),'sekiz parça',font=F('SpaceMono_700Bold.ttf',84),fill=W,anchor='rm')
    baski('bas' if k==8 else f'a{k}',im,x,y,w,a,(R(0,.003),R(0,.003),R(.003,.011),R(.003,.011)),.0012,.42);ra=math.radians(a)
    for q in(-1,1):
        lx,ly=q*(w/2-.010),h/2-.010;maske(f't{k}{q}',x+lx*math.cos(ra)-ly*math.sin(ra),y+lx*math.sin(ra)+ly*math.cos(ra),R(.048,.058),a-q*45+R(-6,6),w=.021,seed=k*5+q+61,col=(240,238,232))
area((-1.8,.8,1.0),(.05,0,0),.8,1.3,42,(1,.96,.90),False)
isik('studio_small_09',.45,1.0)
cek((.05,-.05,2.05),(.0,.0,0),35.5,roll=.4,exp=float(os.environ.get('EX','0')),f=5.6)
