import sys,glob,os,numpy as np,cv2
from PIL import Image,ImageOps
import pro as P
G=dict(wb=0,con=.12,cl=.15,vig=.04,mix=.6,inw=1000,save=False)
def ekran(k,y0,y1,x0=0,x1=1320,klon=()):
  a=np.asarray(Image.open(glob.glob(P.U+k+'*')[0]).convert('RGB')).copy()
  for X0,Y0,X1,Y1,dy in klon:
    s=a[Y0+dy:Y1+dy,X0:X1].copy();m=np.full(s.shape[:2],255,np.uint8);m[[0,-1]]=0;m[:,[0,-1]]=0
    a=cv2.seamlessClone(s,a,m,((X0+X1)//2,(Y0+Y1)//2),cv2.NORMAL_CLONE)
  c=a[y0:y1,x0:x1].copy();p=f'tmp_{k}.png';Image.fromarray(c).save(p);return p,(0,0,c.shape[1],c.shape[0])
D={'01-kamuflaj':('5781',(0,0,1125,2000)),'03-with-zaee-kol':('3996',(0,560,1500,2000)),'06-ham-paca':('8aa2',(0,0,1700,1500)),
'09-zemin-kombin':('6a3c',(0,0,1500,2000)),'10-kot-masasi':('ab06',(0,190,1500,2000)),'11-mavi-nakis':('a2ce',(0,330,1125,2000)),
'22-vnm-flame':lambda:ekran('aca7',420,2520,12,1308),'23-vitrin-script':lambda:ekran('16a1',200,2520,12,1308),'28-zaee-studio-duvar':lambda:ekran('eafc',200,2520,12,1308),
'31-track-star':lambda:ekran('7734',200,2520,12,1308,((795,1000,1296,1228,-235),)),
'32-dark-ronin':lambda:ekran('a2ba',200,2520,12,1308,((28,2240,572,2348,112),(775,2220,1296,2342,126)))}
for n,(k,v) in enumerate(D.items()):
  if n%2!=int(sys.argv[1]) or os.path.exists(f'tam/{k}.jpg'):continue
  s,b=v() if callable(v) else v
  P.pro(s,b,k,**G).save(f'tam/{k}.jpg',quality=93,subsampling=0)
