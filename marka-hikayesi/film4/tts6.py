import torch,torchaudio as ta
torch.set_num_threads(3)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
L=["Ankara'da gece. Son kepenk iniyor.",
"Bizim hikâye ise makinenin başında başlıyor.",
"İğne iniyor, kumaşa bir isim yazıyor.",
"İki bin yirmi ikiden beri aynı isim.",
"Sonra o isim sokağa çıkıyor.",
"Bir otoparkta. Bir dans salonunda. Hiç tanımadığımız birinin sırtında.",
"Bazen kalabalığız. Bazen tek başımıza.",
"Kimimiz atla, kimimiz arabayla.",
"Sabah olunca kapılar açılıyor. Ulus. Kızılay. Güneşevler.",
"Biz Ankara'dan geliyoruz."]
for s in (1,2,3):
  for i,t in enumerate(L):
    torch.manual_seed(s*100+i)
    w=m.generate(t,language_id="tr",exaggeration=0.45,cfg_weight=0.3,temperature=0.65)
    ta.save(f"ses4/{i}_{s}.wav",w,m.sr);print(i,s,round(w.shape[1]/m.sr,2),flush=True)
