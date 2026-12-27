import json,re,shutil,os
from gece import *
import datetime as DT
exec(open('havuz.py').read().split('c=0')[0])
AT={'013-fume-pembe','013-siyah-bebek-pembesi','056-kamuflaj-gri','063-gumus-gri-kursun','136-bugday-kirmizi'}
p1,p2=liste(); P=[x for x in p1+p2 if f'{x[0]:03d}-{sl(x[1])}-{sl(x[2])}' not in AT]
ana={}
for n,(t,d,g) in T.items(): ana[n]=DT.date(2027 if g<'06' else 2026,int(g[:2]),int(g[3:]))
r=random.Random(5); r.shuffle(P); out=[]; son={}; gun=DT.date(2026,12,28); say=0
def kelime(n): return A[n][0].split()[0]
while P:
    bugun=[]
    for slot in range(8):
        pr=None
        for sert in(2,1,0):
            for x in P:
                n=x[0]
                if any(y[0]==n for y in bugun): continue
                if sert and n in ana and abs((ana[n]-gun).days)<1: continue
                if sert and n in son and (gun-son[n]).days<3: continue
                if sert==2 and bugun and (set(x[1:3])==set(bugun[-1][1:3])): continue
                pr=x;break
            if pr: break
        if not pr: break
        P.remove(pr); bugun.append(pr); son[pr[0]]=gun
        n,a,b,v=pr; ad,met,tag=A[n]
        if v==2 and n in T:
            t=re.split(r'\s*1\. ',T[n][1])[0].strip()
            if len(t)>25: met=t
        tas='taşlı' in ad.lower()
        f=f'{n:03d}-{sl(a)}-{sl(b)}.jpg'
        out.append(dict(gun=str(gun),saat=f'{slot:02d}:45',dosya='gece-sorulari/'+f,baslik=f'{ad}: {a} ya da {b} | ZAEE',aciklama=f'{met} Solda {a}, sağda {b}. #zaee #{tag} #{"streetwear" if tag=="baggyeşofman" else "baggyeşofman"}',alt=f'Yan yana iki eşofman altı: solda {a}, sağda {b}, {ad}',link='https://zaeegiyim.com.tr/'+L[n][0].rstrip('/').split('/')[-1],pano='984247762254046104' if tas else '984247762253762109',durum='bekliyor'))
    gun+=DT.timedelta(1)
Z='/home/user/zaee-pins/gece-sorulari/'; os.makedirs(Z,exist_ok=True)
json.dump(out,open(Z+'sira.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open('gs.json','w'))
print(len(out),out[-1]['gun'],max(len(o['baslik']) for o in out))
for o in out: print(o['gun'][5:],o['saat'],o['baslik'],'|',o['aciklama'])
