import torch,torchaudio as ta,sys
torch.set_num_threads(4)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
L=["İki bin yirmi iki. Ankara.",
"Zae bu şehirde kuruldu. Trendleri olduğu gibi almadık, kendi süzgecimizden geçirdik.",
"Her parça önce kalıpla, sonra kumaşla başlıyor. Türkiye'nin farklı atölyelerinde dikiliyor.",
"Kalıbı, kumaşı, duruşu içimize sinmeyen ürün koleksiyona girmiyor.",
"Yılda tek koleksiyon bize göre değil. Her sezon iki üç kez yenileniyoruz.",
"Ulus'ta, Kızılay'da, Güneşevler'de kapımız açık.",
"Online siparişler de Güneşevler'den çıkıyor. Çoğu, yirmi dört saat içinde kargoda.",
"Ankara'da başladık. Hikâye devam ediyor."]
import time
for i,t in [(3,"Kalıbı, kumaşı, duruşu içimize sinmeyen ürün, koleksiyona girmiyor.")]:
  for s in (3,4,5,6):
    torch.manual_seed(s*100+i);a=time.time()
    w=m.generate(t,language_id="tr",exaggeration=0.45,cfg_weight=0.4,temperature=0.7)
    ta.save(f"ses/{i}_{s}.wav",w,m.sr);print(i,s,w.shape[1]/m.sr,round(time.time()-a),flush=True)
