"""python3 ses.py             : sıradaki 3 kullanılmamış sesi yazar (son kullanılan türden farklı olan önce)
python3 ses.py <audio_id> <Reels no> : yayından SONRA kullanıldı diye işaretler; ikinci kez kullanımı reddeder"""
import csv,sys,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sesler.csv'); R=list(csv.DictReader(open(p)))
if len(sys.argv)==3:
    a=[r for r in R if r['audio_id']==sys.argv[1]]
    if not a: sys.exit('listede yok')
    if a[0]['kullanildi']: sys.exit('ZATEN KULLANILDI: '+a[0]['kullanildi'])
    a[0]['kullanildi']=sys.argv[2]
    with open(p,'w',newline='') as f: w=csv.DictWriter(f,R[0].keys()); w.writeheader(); w.writerows(R)
    print('işaretlendi')
else:
    k=[r for r in R if r['kullanildi']]; son=max(k,key=lambda r:r['kullanildi'])['tur'] if k else ''
    b=[r for r in R if not r['kullanildi']]; b.sort(key=lambda r:r['tur']==son); print(len(b),'ses kaldı')
    for r in b[:3]: print(r['audio_id'],'|',r['sarki'],'|',r['sanatci'],'|',r['tur'])
