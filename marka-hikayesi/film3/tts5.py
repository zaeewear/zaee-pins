import torch,torchaudio as ta
torch.set_num_threads(4)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
L=["How does a brand begin? Ours began in Ankara. In twenty twenty-two.",
"Blending in was easy. We wanted to draw our own line.",
"Wide cuts. Embroidery. Rhinestones. Designs that speak from the back.",
"Every piece starts as an idea. Then the pattern. Then the fabric.",
"If it doesn't feel right, it never reaches the store. Simple as that.",
"Then it hits the street. Over coffee. In the car at night. Next to a friend.",
"That's where the real story starts. Because now, you are the one writing it.",
"Today, we have three stores in Ankara. Ulus, Kızılay, Güneşevler. Far away? We're one click away.",
"And we're only getting started."]
for s in (1,2):
  for i,t in enumerate(L):
    torch.manual_seed(s*100+i)
    w=m.generate(t,language_id="en",exaggeration=0.55,cfg_weight=0.35,temperature=0.7)
    ta.save(f"ses3/{i}_{s}.wav",w,m.sr);print(i,s,round(w.shape[1]/m.sr,2),flush=True)
