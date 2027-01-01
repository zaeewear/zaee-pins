import torch,torchaudio as ta,sys
torch.set_num_threads(4)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
L=["Bir marka nasıl başlar? Bizimki Ankara'da başladı. Yıl, iki bin yirmi iki.",
"Kalabalığa benzemek kolaydı. Biz kendi çizgimizi çizmek istedik.",
"Bol kesimler. Nakışlar, taşlar. Sırtında konuşan tasarımlar.",
"Her parça önce fikir, sonra kalıp, sonra kumaş. İçimize sinmiyorsa, çıkmıyor. Bu kadar basit.",
"Sonra sokağa çıkıyor. Kahve içerken, gece arabada, arkadaşının yanında.",
"Asıl hikâye de orada başlıyor. Çünkü onu artık sen yazıyorsun.",
"Bugün Ankara'da üç mağazayız. Ulus, Kızılay, Güneşevler. Uzaktaysan da, bir tık ötendeyiz.",
"Biz Zae'yiz. Ve daha yeni başlıyoruz."]
for k,(t) in enumerate(["We were born in this city. We never took trends as they came. We ran them through our own filter.","Zay was founded in this city. We never took trends as they came. We ran them through our own filter."]):
  torch.manual_seed(7+k);w=m.generate(t,language_id="en",exaggeration=0.5,cfg_weight=0.4,temperature=0.7);ta.save(f"sesen/1_{k+5}.wav",w,m.sr);print('en',k,flush=True)
for s in (1,2,3):
  for i,t in enumerate(L):
    torch.manual_seed(s*100+i)
    w=m.generate(t,language_id="tr",exaggeration=0.55,cfg_weight=0.35,temperature=0.7)
    ta.save(f"ses2/{i}_{s}.wav",w,m.sr);print(i,s,w.shape[1]/m.sr,flush=True)
