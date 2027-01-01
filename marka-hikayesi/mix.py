import json,subprocess,numpy as np,librosa,soundfile as sf
R=24000;TP=.92
# satir: [(dosya,t0,t1,altyazi,bosluk)], sahne kesimleri: parca indeksleri ya da (parca, oran)
L=[
([('0_2',0,.85,'2022',.35),('0_2',.85,1.6,'Ankara',1.0)],[1]),
([('1_2',.3,1.68,'ZAEE bu şehirde kuruldu.',.5),('1_2',1.68,3.2,'Trendleri olduğu gibi almadık,',.15),('1_2',3.2,4.85,'kendi süzgecimizden geçirdik.',.8)],[1,2]),
([('2_1',.27,1.42,'Her parça önce kalıpla,',.1),('2_1',1.42,2.62,'sonra kumaşla başlıyor.',.45),('2_1',2.62,4.75,"Türkiye'nin farklı atölyelerinde dikiliyor.",1.0)],[1,2,(2,.55)]),
([('3_3',0,2.5,'Kalıbı, kumaşı, duruşu içimize sinmeyen',0),('3_3',2.5,4.0,'ürün koleksiyona girmiyor.',.8)],[(0,.5),1]),
([('4_2',0,1.72,'Yılda tek koleksiyon bize göre değil.',.35),('4_2',1.72,3.55,'Her sezon iki üç kez yenileniyoruz.',.8)],[1,(1,.5)]),
([('5_1',0,.7,"Ulus'ta,",.45),('5_1',.7,1.55,"Kızılay'da,",.45),('5_1',1.55,3.05,"Güneşevler'de kapımız açık.",.8)],[1,2]),
([('6_2',0,2.66,"Online siparişler de Güneşevler'den çıkıyor.",.35),('6_2',2.66,4.6,'Çoğu 24 saat içinde kargoda.',.8)],[1]),
([('7_1',0,1.07,"Ankara'da başladık.",.5),('7_1',1.07,2.25,'Hikâye devam ediyor.',.9)],[1]),
]
t=1.1;parts=[];subs=[];cuts=[];prev=0
for segs,cs in L:
  st=[]
  for f,a,b,s,g in segs:
    x,_=librosa.load(f'ses/{f}.wav',sr=R);x=x[int(a*R):int(b*R)].copy()
    n=int(.012*R);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    sf.write('t.wav',x,R);subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',f'atempo={TP}','t2.wav']);y,_=sf.read('t2.wav')
    d=len(y)/R;parts.append((t,y));st.append((t,d+g));subs.append([round(t,2),round(t+d+min(g,.25),2),s]);t+=d+g
  c=[prev]
  for k in cs:
    i,o=k if isinstance(k,tuple) else (k,0)
    c.append(round(st[i][0]+st[i][1]*o-(.08 if o==0 else 0),3))
  prev=round(t-.12,3);c.append(prev);cuts.append(c)
total=prev+3.2
v=np.zeros(int(total*R)+R)
for a,y in parts: i=int(a*R);v[i:i+len(y)]+=y
sf.write('vo.wav',v[:int(total*R)],R)
json.dump(dict(total=total,subs=subs,cuts=cuts),open('zaman.json','w'),ensure_ascii=False);print(total,cuts)
fc=(f"[0:a]highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aresample=48000,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];"
f"[1:a]atrim=0:{total},asetpts=N/SR/TB,aresample=48000,loudnorm=I=-22:TP=-3,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.6,afade=t=out:st={total-2.2}:d=2.2[m];"
"[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450[d];[v][d]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-i','muz/145630.mp3','-filter_complex',fc,'-map','[o]','-t',str(total),'mix.wav'],check=True)
