import sys,os,torch,torchaudio as ta;sys.path.insert(0,'b1')
from metin import V
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_pretrained(device="cpu");k=int(sys.argv[1])
for s in range(4):
  for i,(n,t) in enumerate(V):
    if i%2!=k or os.path.exists(f"b1/ses/{n}_{s}.wav"):continue
    torch.manual_seed(700+s*13+i);w=m.generate(t,language_id="tr",exaggeration=0.5,cfg_weight=0.35,temperature=0.65);ta.save(f"b1/ses/{n}_{s}.wav",w,m.sr);print(n,s,flush=True)
