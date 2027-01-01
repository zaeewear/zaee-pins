import torch,torchaudio as ta
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu")
for s in range(3):
  torch.manual_seed(70+s);w=m.generate("Kimimiz at sırtında, kimimiz direksiyonda.",language_id="tr",exaggeration=0.45,cfg_weight=0.3,temperature=0.65);ta.save(f"ses4/a_{s}.wav",w,m.sr)
