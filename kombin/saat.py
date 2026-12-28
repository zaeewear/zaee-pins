"""python3 saat.py <list_schedules ciktisi.json> <baslangic saati 2026-12-28T13> <adet> [no,no,...]
Her saate bir kombin: saat basina en yakin, diger pinlerden en az 7 dk uzak dakika. sira.json'a yazar, planlanacaklari basar."""
import json,sys,os,datetime as D
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'sira.json');J=json.load(open(f));TR=D.timezone(D.timedelta(hours=3))
B=[D.datetime.fromisoformat(x['run_at'].replace('Z','+00:00')) for x in json.load(open(sys.argv[1]))['items']]
t=D.datetime.fromisoformat(sys.argv[2]+':00:00').replace(tzinfo=TR);n=int(sys.argv[3])
sec=[int(a) for a in sys.argv[4].split(',')] if len(sys.argv)>4 else [o['no'] for o in J if o['durum']=='bekliyor'][:n]
for i,no in enumerate(sec[:n]):
    s=t+D.timedelta(hours=i);b=lambda m:min([abs((s+D.timedelta(minutes=m)-x).total_seconds())/60 for x in B] or [99])
    m=next((m for m in range(0,50) if b(m)>=7),None)
    if m is None:m=max(range(50),key=b)
    o=next(o for o in J if o['no']==no);o['tarih']=(s+D.timedelta(minutes=m)).isoformat();o['durum']='planlaniyor'
    print(json.dumps({k:o[k] for k in('tarih','baslik','aciklama','alt_metin','link','dosya')},ensure_ascii=False))
json.dump(J,open(f,'w'),ensure_ascii=False,indent=1)
