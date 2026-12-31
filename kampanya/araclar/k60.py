from katalog import *
def yildiz():
    i=cv2.imread('u51/src/01.webp');h,w=i.shape[:2];g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)[int(.36*h):int(.56*h),int(.26*w):int(.52*w)]
    g=cv2.resize(g,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(g,(0,0),9);m=(b<95).astype('u1')
    n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+st[1:,4].argmax())*255
    m=Image.fromarray(m.astype('u1'));return m.crop(m.getbbox())
Y=yildiz()
def g(d,im):
    w=1720;y=Y.resize((w,int(w*Y.size[1]/Y.size[0])),Image.LANCZOS);im.paste(255,(140,760),y)
U=lambda s,w=800:F('Unbounded',s,[w])
bas=[('Star Studio',U(150),0,58),('Nakışlı Oversize',U(72,600),0,44),('Tişört',U(72,600),0,60)]
o=dict(baslik=bas,grafik=g,beden='Beden: S, M, L, XL')
if __name__=='__main__':
    n=json.load(open('n60.json'))
    kare(dict(o,foto='60/01',detay='60/00',kirp=(.42,.29,.36),ton=(186,180,196),gton=(166,159,178),**n),'k60s.jpg')
    kare(dict(o,foto='60/08',detay='60/07',kirp=(.42,.29,.36),ton=(158,166,160),gton=(140,149,142),**n),'k60b.jpg')
