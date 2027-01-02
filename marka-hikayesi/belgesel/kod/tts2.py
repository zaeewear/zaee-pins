import torch,torchaudio as ta
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
X=[("c3","Nakış. Taş. Kumaş."),("e3","Kimi arkadaşıyla geliyor. Kimi tek başına."),("e2","Onu, giyen tamamlıyor."),("g2","Gel, bir de bizim sokaktan bak."),("c2","Sonra iğne, devreye giriyor.")]
for s in range(4,7):
  for i,(n,t) in enumerate(X):
    torch.manual_seed(900+s*17+i);w=m.generate(t,language_id="tr",exaggeration=0.5,cfg_weight=0.35,temperature=0.6);ta.save(f"b1/ses/{n}_{s}.wav",w,m.sr);print(n,s,flush=True)
print("TTSBITTI")
