# Gercek cekim duzeni: urune dokunulmaz, yalniz kirpilir (yuz yok)
from pin import *
import cv2,os
import subprocess
def foto(i):
    p=f'{B}gercek/{i}.webp'
    if not os.path.exists(p): subprocess.run(['curl','-sf','-m','40','-o',p,f'https://cdn.myikas.com/images/4887cc85-9c1f-4bd9-af8a-241434f6bd09/{i}/image_2560.webp'],check=True)
    return p
def kare(i,x,y,w,h,kx,ky,kh):
    """kx: yatay merkez, ky: ust, kh: yukseklik (oran)"""
    f=foto(i); H,W=cv2.imread(f).shape[:2]; s=h/(kh*H)
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;border-radius:22px;box-shadow:0 18px 40px rgba(20,14,10,.16)"><img src="file://{f}" style="position:absolute;width:{W*s:.0f}px;left:{w/2-kx*W*s:.0f}px;top:{-ky*H*s:.0f}px"></div>'
def acid():
    ink='#17130f'; R=L[3][1]['renk']; o=''; w,h,y=326,800,486
    for j,(k,kx,ky) in enumerate((('Siyah Eskitme',.505,.145),('Fırtına Gri',.505,.145),('Ateş',.53,.145))):
        x=27+j*(w+24); o+=kare(R[k]['img'][0],x,y,w,h,kx,ky,.85)
        o+=f'<div style="position:absolute;left:{x}px;width:{w}px;top:{y+h+26}px;text-align:center;font:600 31px Inter;letter-spacing:-.4px;color:{ink}">{j+1}. {k}</div>'
    return sayfa('','gri',logo(ink,96)+baslik('En iyi eskitme|hangisi?','Acid Wash NMT Nakışlı Oversize Eşofman Altı',ink,166,92)+o+alt(ink,'Numaranı yorumlara yaz'),1620)
if __name__=='__main__': ciz([(B+'gercek/acid-wash-nmt.jpg',acid(),1620)])
