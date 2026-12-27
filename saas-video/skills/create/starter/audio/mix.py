"""mix.py vo_dir -> audio/mix_full.wav, mix_no_music.wav (voice + effects), 48 kHz stereo"""
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'audio'); from score.score import score,SR
from scipy.signal import butter,sosfilt,sosfiltfilt
T=json.load(open('timing.json'));P=json.load(open('audio/place.json'));BAR=240/T['bpm'];B=T['bars'];S={k:v*BAR for k,v in B.items()};C=T['cue'];n=int(T['total']*SR);d=sys.argv[1]
exec(open('cues.js').read().replace(';','\n'))
def load(f,ss=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
t=np.arange(n)/SR
def curve(pts): return np.interp(t,*zip(*pts))
# voice: clean lows, add presence, gentle compression, equal loudness per line
vo=np.zeros((n,2)); dry=np.zeros(n)
for id,at in P.items():
    a,sr=sf.read(f'{d}/{id}.wav'); a=np.interp(np.arange(0,len(a),sr/SR),np.arange(len(a)),a); a=sosfiltfilt(butter(2,85,'high',fs=SR,output='sos'),a); a=a+.28*sosfilt(butter(2,[2600,7000],'band',fs=SR,output='sos'),a)
    e=np.sqrt(sosfilt(butter(1,12,'low',fs=SR,output='sos'),a*a).clip(1e-9)); th=np.percentile(e,70); a=a*np.minimum(1,(th/np.maximum(e,1e-6))**.45); v=a[abs(a)>.01]; a=a*.135/np.sqrt((v*v).mean()); a=np.tanh(a*1.1)/1.1
    i=int(at*SR); k=min(len(a),n-i); dry[i:i+k]+=a[:k]
vo+=dry[:,None]
rng=np.random.default_rng(3); L=int(.5*SR); ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/SR/.11)[:,None]; ir/=np.sqrt((ir**2).sum(0)); N=n+L
vo+=.055*np.fft.irfft(np.fft.rfft(dry,N)[:,None]*np.fft.rfft(ir,N,axis=0),N,axis=0)[:n]
sp=sosfiltfilt(butter(1,3,'low',fs=SR,output='sos'),(abs(dry)>.012).astype(float)).clip(0,1); sp=np.minimum(1,sp*1.6)
# the score: music (piano, guitar, strings, horns, bass) and drums as separate parts, both written to the scene bars
sc=score(B,T['total'],C['wake'],C['flip']); fade=curve([(0,1),(T['total']-.8,1),(T['total'],0)])[:,None]; bed=sc['drums'][:n]*fade; mel=sc['music'][:n]*fade; ref=lambda x:np.sqrt((x**2).mean()); bed*=.10/ref(bed); mel*=.10/ref(mel)
fx=np.zeros((n,2))
def hit(f,at,v,cut=None):
    a=load(f'audio/sfx/{f}.mp3'); 
    if cut: a=a[:int(cut*SR)]; a[-2000:]*=np.linspace(1,0,2000)[:,None]
    i=max(0,int(at*SR)); k=min(len(a),n-i); fx[i:i+k]+=v*a[:k]
bt=BAR/4
hit('bass-hit-short',0,.5);hit('bass-hit-short',bt-.12,.35);hit('marker-pen-line',bt*1.9,.35,.35);hit('impact-deep-whoosh',C['start']-.02,.42,2.2);hit('swoosh-quick',C['start']-.15,.4)
for i,k in enumerate(['meet','list','ask','yes','work','flow','all','end']): hit(['whoosh-fast','air-woosh-quick','sweep-fast-small'][i%3],S[k]-.2,.33,1.1)
for i in range(6): hit('water-bubble',S['meet']+.3+i*bt*.5,.55-.05*i); hit('paper-slide',S['list']+.2+i*bt*.5,.2,.4); hit('water-bubble',S['end']+.1+i*bt*.5,.5-.04*i)
for x in S3: hit('switch-tap',S['list']+x,.3)
hit('water-bubble',S['ask']+1.0,.6);hit('water-bubble',S['ask']+1+bt*2,.6);hit('water-bubble',S['ask']+1+bt*2.6,.6)
hit('switch-click-quick',S['yes']+C['click'],.75);hit('shimmer-sparkle-sweep',S['yes']+C['click']+.08,.16,1.6)
hit('heartbeat-single',S['work']+S6[0]+.62,.5)
for x in S6[1:3]: hit('water-bubble',S['work']+x,.6)
for x in S7: hit('switch-tap',S['flow']+x,.4)
hit('shimmer-sparkle-sweep',S['flow']+S7[3]+.3,.16,1.6);hit('impact-deep-whoosh',S['all']-.05,.34,2);hit('bass-hit-short',S['end']+S10[1],.45);hit('impact-deep-whoosh',S['end']+C['flip'],.4,2.5);hit('shimmer-sparkle-sweep',S['end']+C['flip']+.15,.26)
# rising noise sweep back into the drop
i0,i1=int((S['all']-1.6)*SR),int(S['all']*SR); m=i1-i0; nz=rng.standard_normal((m,2)); sw=sosfilt(butter(2,[700,6000],'band',fs=SR,output='sos'),nz,axis=0); fx[i0:i1]+=sw*(np.linspace(0,1,m)**2.4)[:,None]*.10
duck=(1-.62*sp)[:,None]; dm=(1-.55*sp)[:,None]
full_mix=vo+bed*.62*duck+mel*.72*dm+fx*.42*(1-.25*sp)[:,None]; nomus=vo+fx*.42
r=lambda x,m:20*np.log10(np.sqrt((x[m]**2).mean())+1e-9); talk=sp>.8; print('voice',round(r(vo,talk),1),'dB | under voice: beat',round(r(bed*.62*duck,talk),1),'music',round(r(mel*.72*dm,talk),1),'| between lines: beat',round(r(bed*.62*duck,sp<.1),1),'music',round(r(mel*.72*dm,sp<.1),1))
for nm,x in(('full',full_mix),('no_music',nomus)): 
    sf.write(f'/tmp/_{nm}.wav' if 0 else f'tmp/{nm}.wav',x/max(1,abs(x).max()*1.02),SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'tmp/{nm}.wav','-af','alimiter=limit=0.8:level=disabled,loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-c:a','pcm_s16le',f'audio/mix_{nm}.wav'],check=True)
