"""Word times for the chosen takes -> audio/words.json"""
import os,sys,json
import numpy as np,soundfile as sf,mlx.core as mx,mlx_whisper
d=sys.argv[1]; o={}
for id,*_ in json.load(open('audio/lines.json')):
    a,sr=sf.read(f'{d}/{id}.wav',dtype='float32'); x=np.concatenate([a,np.zeros(sr//2,np.float32)])
    h=mlx_whisper.transcribe(mx.array(np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32)),path_or_hf_repo="mlx-community/whisper-large-v3-turbo",language="en",word_timestamps=True,initial_prompt="Acme.")
    o[id]={"dur":round(len(a)/sr,3),"words":[[w["word"].strip(),round(float(w["start"]),2)] for s in h["segments"] for w in s["words"]]}
json.dump(o,open('audio/words.json','w'),indent=0)
for k,v in o.items(): print(k,v["dur"],' '.join(f"{w}@{t}" for w,t in v["words"]))
