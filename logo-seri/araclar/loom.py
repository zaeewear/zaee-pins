# 06 ZAEELOOM: 100x150 ilmeklik jakar örgü, kilim motifleri. kullanım: GEN=3000 YUK=4500 loom.py cikti.jpg
from lib import *
C={'k':'#A32A22','l':'#1E2C52','f':'#F0E4C9','h':'#DE9A2C','y':'#2C6E63','s':'#241613'}
W,H=100,150
def pat():
    G=np.full((H,W),'k');sx=np.minimum(np.arange(W),W-1-np.arange(W))
    def band(y,h,c):G[y:y+h]=c
    def zig(y,c,b,per=10,h=5):                       # su yolu
        band(y,h,b)
        for x in range(W):
            t=abs((sx[x])%per-per//2);
            for k in(0,1):
                r=y+min(h-1,t+k-0)
                if y<=r<y+h:G[r,x]=c
    def spr(s,cx,cy,c,fy=1):                           # simetrik motif: sağ yarı ASCII
        for j,l in enumerate(s):
            for i,ch in enumerate(l):
                if ch!='.':
                    yy=cy+fy*j
                    for x in(cx+i,cx-1-i):
                        if 0<=x<W and 0<=yy<H:G[yy,x]=c if ch=='#' else ch
    L={'Z':["##################","##################","##################","##################","............######","...........######.","..........######..",".........######...","........######....",".......######.....","......######......",".....######.......","....######........","...######.........","..######..........",".######...........","######............","##################","##################","##################","##################"],
       'A':[".......####.......","......######......",".....########.....","....##########....","...#####..#####...","...#####..#####...","..#####....#####..","..#####....#####..",".#####......#####.",".#####......#####.","#####...##...#####","#####..####..#####","#####...##...#####","##################","##################","##################","##################","#####........#####","#####........#####","#####........#####","#####........#####"],
       'E':["##################"]*5+["#####............."]*3+["##############...."]*5+["#####............."]*3+["##################"]*5,
       'L':["#####............."]*17+["##################"]*4,
       'O':["...############...","..##############..",".################.","##################"]+["#####........#####"]*4+["#####...##...#####","#####..####..#####","#####..####..#####","#####...##...#####"]+["#####........#####"]*5+["##################",".################.","..##############..","...############..."],
       'M':["####..........####","#####........#####","######......######","#######....#######","########..########","##################","##################"]+["#####.######.#####","#####..####..#####","#####...##...#####"]+["#####........#####"]*11}
    def word(s,y,c,sh):
        x0=(W-(18*4+3*5))//2
        for q,col in((1,sh),(0,c)):
            for n,ch in enumerate(s):
                for j,l in enumerate(L[ch]):
                    for i,v in enumerate(l):
                        if v=='#':G[y+j+q,x0+n*23+i+q]=col
    # kenar bantları (üst ve alt ayna)
    def border():
        band(0,3,'s');zig(3,'f','l',10,6);band(9,1,'h');band(10,5,'y')
        for x in range(W):
            if (sx[x]+2)%8 in(2,3,4,5):G[11:14,x]='f'
            if (sx[x]+2)%8 in(3,4):G[12,x]='k'
        band(15,1,'h');band(16,2,'s')
    border();G[H-18:]=G[:18][::-1]
    word('ZAEE',24,'f','s');word('LOOM',H-46,'f','s')
    for y in(48,49,H-50,H-49):band(y,1,'h')
    # orta madalyon: basamaklı elmas + koçboynuzu
    cy=(H-1)/2;yy,xx=np.mgrid[:H,:W];dx=np.abs(xx-49.5);dy=np.abs(yy-cy);d=np.floor(dx/2)*2*.52+np.floor(dy/1)*1.0
    z=(yy>=51)&(yy<=H-52);G[z]='l'
    for r,c in((23.5,'s'),(22.6,'h'),(20.6,'k'),(16,'f'),(15,'s'),(14,'y'),(9.6,'f'),(8.6,'k'),(4.4,'h'),(2.4,'s')):G[(d<r)&z]=c
    horn=[".####.","#....#","#.##.#","#.#..#","..####"]
    def hook(x,y,c,fy=1):spr(["..###..",".##.##.","##...##","##.#.##","##.##.#","##.....","##....."],x,y,c,fy)
    for x in(12,88):                                     # köşelerde elibelinde
        for fy,y0 in((1,53),(-1,H-54)):
            spr(["##","###","##",".","######","#######","##...##","##.#.##","##.##.#","###","####","#####"],x,y0,'f',fy);G[y0+fy*1,[x-1,x]]='k';G[y0+fy*7,[x-1,x]]='h'
    for x in(12,88):spr(["#","##","###","####","###","##","#"],x,72,'h');spr(["#","##","#"],x,74,'k')
    for x in(20,80):spr(['.#','##','.#'] if 0 else ['#','##','#'],x,74,'h')
    return G
def main(out):
    G=pat();cw=N/W;ch=M/H;r=rng(4)
    wob=noise(500,8,2)*cw*.10;xs=X+noise(700,5,2)*cw*.16;ys=Y+noise(700,6,2)*ch*.16
    # V ilmek: iki eğik damla, satırlar üst üste biner
    best=np.full((M,N),-1.,'f4');col=np.zeros((M,N,3),'f4');Hh=np.zeros((M,N),'f4');lut=np.array([hx(C[c]) for c in 'klfhys']);idx=np.vectorize('klfhys'.index)(G)
    tone=r.normal(1,.045,(H,W));u=xs/cw;ci=np.clip(np.floor(u).astype(int),0,W-1);fu=u-ci
    for side in(0,1):
        lx=(fu*2) if side==0 else (1-fu)*2               # 0 dış kenar, 1 orta
        for k in(-1,0,1):
            v=ys/ch-(lx*.62)*1.0;rr=np.floor(v).astype(int)+k;fv=v-rr+.12             # dış kenar yukarıda, orta aşağıda
            e=((fv-.62)/.80)**2+((lx-.50)/.56)**2;h=np.sqrt(np.clip(1-e,0,1))+ .10*(k==0);ok=(e<1)&(h>best)&(lx<=1.02)&(lx>=-.02)
            ri=np.clip(rr,0,H-1);tw=np.sin((fv*9+lx*7)*np.pi*1.05+side*2)              # bükümlü iplik
            best=np.where(ok,h,best);Hh=np.where(ok,h+.05*tw,Hh);c=lut[idx[ri,ci]]*(tone[ri,ci]*(1+.09*tw))[...,None];col=np.where(ok[...,None],c,col)
    hole=best<0;fz=noise(3*N/2000,9,2);l,_=light(gf(Hh,.6*N/2000)*cw*.42+gf(fz,.7)*.5*N/2000,-40,46)
    fold=noise(1500*N/2000,12,2);fl,_=light(gf(fold,70*N/2000)*90*N/2000,-40,48)
    im=col*((.22+1.05*l)*(.42+.58*np.clip(Hh*1.3,0,1))*(.52+.66*fl)*(1+.05*fz))[...,None];im[hole]=.03
    hair=np.zeros((M,N),'u1')
    for _ in range(14000):
        p=r.uniform((0,0),(N,M));a=r.uniform(0,6.28);b=a+r.normal(0,1);L=r.uniform(8,26)*N/2000
        q=bez([p,p+L*np.array([np.cos(a),np.sin(a)]),p+L*np.array([np.cos(a)+np.cos(b),np.sin(a)+np.sin(b)])],8);cv2.polylines(hair,[np.round(q*16).astype(np.int32)],False,int(r.uniform(40,150)),1,cv2.LINE_AA,4)
    im=im+(hair/255.*.16)[...,None]*(gf(im,(5,5,0))*1.6+.05)
    im=cv2.resize(np.clip(im*1.12,0,1).astype('f4'),(2000,3000),interpolation=cv2.INTER_AREA);im+=rng(9).normal(0,.006,(3000,2000,1));Image.fromarray((np.clip(im,0,1)*255).astype('u1')).save(out,quality=93)
main(sys.argv[1])
