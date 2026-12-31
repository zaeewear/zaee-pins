import sys;sys.path.insert(0,'.')
from kt import *
from concurrent.futures import ThreadPoolExecutor
def kesm(s,i,w):
    c=kes(bul(s),i);k=w/c.shape[1];return cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
Z='star-nakisli-premium-oversize-cropped-zipper'
def foy(ad,alt,ust,altr,n,uw,aw):
    W,H=3508,2480;im=np.full((H,W,3),252,'f4');im[520:2300,150:3358]=226
    def sira(L,w,y):
        A=[kesm(s,i,w) for s,i in L];st=w*.90 if len(L)>1 else 0;x=W/2-(st*(len(A)-1)+w)/2
        for j,c in enumerate(A):
            h=c.shape[0];X=int(x+j*st);b=im[y:y+h,X:X+w];m=np.uint8(c.min(2)<243);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));i_=1-m;n_,l_,st_,_=cv2.connectedComponentsWithStats(i_)
            for q in range(1,n_):
                if st_[q,0]>0 and st_[q,1]>0 and st_[q,0]+st_[q,2]<c.shape[1] and st_[q,1]+st_[q,3]<c.shape[0] and st_[q,4]<w*w*.02:m[l_==q]=1
            a=cv2.GaussianBlur(m.astype('f4'),(0,0),1.2)[...,None];im[y:y+h,X:X+w]=b*(1-a)+c*a
    sira(ust,uw,640);sira(altr,aw,1500)
    q=Image.fromarray(np.uint8(im.clip(0,255)));d=ImageDraw.Draw(q);d.line((150,300,3358,300),fill=(20,20,22),width=5);l=lg.resize((620,int(lg.height*620/lg.width)),Image.LANCZOS);bx=Image.new('RGB',(720,120),(252,)*3);q.paste(bx,(W//2-360,240));q.paste(l.convert('RGB').point(lambda v:min(v,252)),(W//2-310,300-l.height//2));d.text((W//2,410),f'{ad}   {alt}',font=fo('Jost.ttf',62,500),fill=(20,20,22),anchor='mm');q.save(f'tex/n6{n}.png');return n
foy('ZIP HOODIE','KIŞ 26/27',[('angel-pullu-oversize-zip',3),('2m-motive-tasli-oversize-zip',3),('yikamali-script',3),('zs-sirt-baskili',0),('zaee-camo-nakisli-oversize-double',2)],[('ghost-nakisli',0),('777-premium',4),('flame-nakisli',4),('dumbbell',0),('dragon-nakisli-ayarlanabilir-paca-baggy',4)],4,620,410)
Image.open('tex/n64.png').convert('RGB').resize((1400,990),3).save('t8.jpg',quality=92)
