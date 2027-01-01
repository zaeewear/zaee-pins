import sys,time,numpy as np,cv2; from ip import *
S=sys.argv[1]; t=time.time(); M=doku(S+'/doku.npz'); print('doku',time.time()-t)
im=np.full((1100,1700,3),.045,'f4')
def d(P,r,**k):
    Q,s=yol(P,max(1.5,r*.12)); t=time.time(); ip(im,Q,r,s/r,M,**k); print(r,time.time()-t)
d(catmull([(-300,700),(300,420),(900,420),(1500,60)]),200); d(catmull([(100,900),(300,800),(500,950),(700,850),(820,930)]),34); d(catmull([(900,900),(1100,800),(1300,950),(1600,850)]),15)
d(yuvarla([(950,600),(1150,600),(960,760),(1200,760),(1280,600),(1360,760),(1600,760)],14),20,renk=(.80,.05,.10)); im[950:]=.9; d(catmull([(100,1040),(600,1000),(1100,1050),(1600,1010)]),24,renk=(.05,.05,.055),ks=.12,golge=.4)
cv2.imwrite(S+'/ip.png',(np.clip(im,0,1)**(1/1.0)*255).astype('u1'))
