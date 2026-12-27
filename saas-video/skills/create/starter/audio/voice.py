"""Expressive voiceover: a built-in Kokoro female voice gives the timbre, Chatterbox acts the line.
usage: voice.py lines.json ref.wav outdir [takes] [only,ids]
Every take is checked by Whisper; takes with wrong words are dropped, then the clearest lively one wins."""
import os,sys,json,re,difflib,time
import numpy as np,soundfile as sf,mlx.core as mx,mlx_whisper
from pathlib import Path
from mlx_audio.tts.utils import load_model
lines=json.load(open(sys.argv[1])); ref=sys.argv[2]; out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
takes=int(sys.argv[4]) if len(sys.argv)>4 else 4; only=sys.argv[5].split(',') if len(sys.argv)>5 else None; SR=24000
m=load_model(os.environ.get("VOICE_MODEL","mlx-community/chatterbox-fp16"))   # set VOICE_MODEL to use a local copy
def norm(s):
    s=re.sub(r"[^a-z ]"," ",s.lower().replace("'","").replace("-","")); return " ".join(s.replace("okay","ok").split())
def move(x):
    o=[]
    for i in range(0,len(x)-960,240):
        w=x[i:i+960]-x[i:i+960].mean()
        if np.sqrt((w*w).mean())<.008: continue
        c=np.fft.irfft(abs(np.fft.rfft(w,2048))**2)[:480]; k=60+np.argmax(c[60:320])
        if c[k]>.45*c[0]: o.append(SR/k)
    if len(o)<8: return 0.
    s=12*np.log2(np.array(o)); return float(np.percentile(s,90)-np.percentile(s,10))
t0=time.time()
for id,text,ex in lines:
    if only and id not in only: continue
    cond=m.prepare_conditionals(ref,SR,ex); n=len(text.split()); got=[]
    for t in range(takes):
        mx.random.seed(1000*t+len(text)+(77 if only else 0))
        a=np.concatenate([np.array(r.audio,dtype=np.float32).reshape(-1) for r in m.generate(text,conds=cond,exaggeration=ex,cfg_weight=.4,lang_code="en",max_new_tokens=int((n*.75+3)*25),verbose=False)])
        loud=np.where(abs(a)>.012)[0]
        if not len(loud): continue
        a=a[max(0,loud[0]-360):loud[-1]+1800]
        h=mlx_whisper.transcribe(mx.array(np.interp(np.arange(0,len(a),1.5),np.arange(len(a)),a).astype(np.float32)),path_or_hf_repo="mlx-community/whisper-large-v3-turbo",language="en",initial_prompt="Acme.")
        sure=float(np.mean([z["avg_logprob"] for z in h["segments"]] or [-9])); r=difflib.SequenceMatcher(None,norm(text),norm(h["text"])).ratio()
        got.append((round(r,2),sure,move(a),a,h["text"].strip())); sf.write(out/f"{id}_t{t}.wav",a,SR)
    best=max(g[0] for g in got); ok=[g for g in got if g[0]>=best-.02]; ok=[g for g in ok if g[1]>=max(x[1] for x in ok)-.15]; ok=[g for g in ok if g[2]<16] or ok; g=max(ok,key=lambda g:g[2])
    a=g[3]; f=240; a[:f]*=np.linspace(0,1,f); a[-1200:]*=np.linspace(1,0,1200); sf.write(out/f"{id}.wav",a,SR)
    print(f"{id:6} {len(a)/SR:.2f}s words {g[0]} clear {g[1]:.2f} pitch moves {g[2]:.1f} st | {g[4]}  (all: {' '.join(f'{x[0]}/{x[2]:.0f}' for x in got)})",flush=True)
print(round(time.time()-t0),'s')
