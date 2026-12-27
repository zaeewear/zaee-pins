from ust import *
import shutil
Z_='/home/user/zaee-pins/gece-sorulari/ust-giyim/'; os.makedirs(Z_,exist_ok=True)
PN={'zip':'984247762253757338','hoodie':'984247762253757338','kazak':'984247762253771720','ceket':'984247762253771720','taş':'984247762254046104'}
o=[]
for p in P:
    f=ad_(p); shutil.copy(B+'ust/out/'+f,Z_+f); g='triko' if p[9]==K else 'streetwear'
    o.append(dict(dosya='gece-sorulari/ust-giyim/'+f,baslik=f'{p[6]}: {p[1]} ya da {p[3]} | ZAEE',aciklama=f'{p[7]} Üstte {p[1]}, altta {p[3]}. #zaee #{p[8]} #{g}',alt=f'İki ürün: üstte {p[1]}, altta {p[3]}, {p[6]}',link='https://zaeegiyim.com.tr/'+S(p[0]),pano=PN[p[9]],durum='onay bekliyor'))
json.dump(o,open(Z_+'liste.json','w'),ensure_ascii=False,indent=1); print(len(o),max(len(x['baslik']) for x in o),len({x['dosya'] for x in o}))
open(B+'lk.txt','w').write('\n'.join(sorted({x['link'] for x in o})))
