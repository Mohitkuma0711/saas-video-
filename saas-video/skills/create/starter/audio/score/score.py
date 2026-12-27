"""Original score for the launch video: D major, 122 BPM, real recorded instruments (GarageBand/Logic library, royalty-free in your own music).
score(bars,total,wake,flip) -> {'music':stereo,'drums':stereo} at 48 kHz. Change TUNE / CH to write a new one."""
import sys,glob; sys.path.insert(0,'audio/score'); from sampler import *
BAR=240/122; S=BAR/16; L=AS+'Logic/Sampler Instruments/'; K=L+'03 Drums & Percussion/04 Drum Kit Designer/Drum Kit Designer '; F=AS+'GarageBand/Instrument Library/Sampler/Sampler Files/'
# chord: bass note, close voicing, tune cell [(16th, note, length)]
CH={'D':(38,(62,66,69),[(0,78,3),(3,81,3),(6,86,6),(12,85,2),(14,81,2)]),
    'A':(33,(61,64,69),[(0,85,3),(3,81,3),(6,76,6),(12,78,2),(14,76,2)]),
    'Bm':(35,(62,66,71),[(0,78,3),(3,81,3),(6,83,6),(12,81,2),(14,78,2)]),
    'G':(31,(62,67,71),[(0,83,3),(3,79,3),(6,74,6),(12,76,2),(14,78,2)]),
    'DF':(30,(62,66,69),[(0,78,6),(6,76,2),(8,74,8)]),
    'As':(33,(62,64,69),[(0,76,8),(8,81,8)])}
HALF={'A':[(0,85,3),(3,81,3),(6,76,2)],'Bm':[(0,78,3),(3,83,5)],'G':[(0,83,3),(3,79,3),(6,78,2)]}   # tune when a chord lasts only half a bar
SONG={'hook':[('D',1),('Bm',.5),('G',.5),('A',.5)],'meet':[('D',1),('A',.5),('Bm',.5),('G',.5)],'list':[('D',1),('Bm',1),('G',.5),('A',.5)],'ask':[('D',1),('A',.5),('Bm',.5),('G',.5)],
 'yes':[('Bm',1),('G',1),('A',.5)],'work':[('D',1),('A',1),('Bm',1),('G',1)],'flow':[('D',1),('A',1),('Bm',1),('G',.5),('A',.5)],'calm':[('G',1),('DF',1),('As',1)],'all':[('D',1),('A',.5),('Bm',.5),('G',.5)],'end':[('G',.5),('A',.5),('Bm',.5),('G',.35),('A',9)]}
def score(B,total,wake,flip):
    n=int((total+3)*SR); bus={k:np.zeros((n,2)) for k in('piano','lead','gtr','str','horn','bass','bell','drums')}; rng=np.random.default_rng(5)
    P=inst(L+'01 Acoustic Pianos/Steinway Grand Piano 2.exs'); G=inst(L+'08 Guitars/Vintage Strat.exs'); AG=inst(L+'08 Guitars/Acoustic Guitar.exs'); H=inst(L+'09 Orchestral/02 Brass/French Horns Legato.exs')
    ST=raw(sorted(glob.glob(F+'String Ensemble/*f7a*.wav')+glob.glob(F+'String Ensemble/*n7a*.wav')+glob.glob(F+'String Ensemble/*f9b*.wav')+glob.glob(F+'String Ensemble/*f2a*.wav'))); BA=raw(sorted(glob.glob(F+'Fingerstyle Electric Bass/IBFIL*X05.aif')))
    CL=[inst(K+f'Claps/Stereo/AP v{i} Claps.exs') for i in(1,2)]; SH=inst(K+'Shaker/Stereo/AP v1 Shaker.exs'); TA=inst(K+'Tambourine/Stereo/AP v1 Tambourine.exs'); KI=inst(K+'Kick/Stereo/SoCal Kit/SoCal Kit Kick.exs'); SN=inst(K+'Snare/Stereo/SoCal Kit/SoCal Kit Snare.exs')
    pg=lambda m:'Single' if m<29 else 'Double' if m<41 else 'Triple' if m<92 else 'No Dampers'
    def put(b,x,t,g=1,pan=0,hum=.004):
        i=int(max(0,t+rng.uniform(-hum,hum))*SR); 
        if i<n: k=min(len(x),n-i); bus[b][i:i+k]+=g*x[:k]*np.array([min(1,1-pan),min(1,1+pan)])
    def piano(b,m,v,t,d,g=1,pan=0):
        x=P.note(m,int(v),d,.22,grp=pg(m)); put(b,x,t,g,pan)
    fl=B['end']*BAR+flip; flb=fl/BAR; order=['hook','meet','list','ask','yes','work','flow','calm','all','end']; w=B['calm']*BAR+wake
    ev=[]   # (scene, start bar, end bar, chord)
    for q,s in enumerate(order):
        b=B[s]; e=flb if s=='end' else B[order[q+1]]
        for c,d in SONG[s]:
            if b<e-1e-6: ev.append((s,b,min(e,b+d),c)); b+=d
    big=('work','flow','all','end'); lift=('meet','all','end')
    for s,b0,b1,c in ev:
        r,v,cell=CH[c]; t0=b0*BAR; d=(b1-b0)*BAR; steps=int(round((b1-b0)*16)); inb=b0-B[s]; cell=HALF.get(c,cell) if b1-b0<.9 else cell
        if s=='hook' and inb<1:      # two big hits, then air
            for st in(0,4): [piano('piano',m,118,t0+st*S,1.0,.9) for m in(r,r+12,*v)]; put('bass',BA.note(r,110,.5),t0+st*S,.7)
            continue
        if s=='calm':                 # near silence, one chime, then the lift back in
            if t0<w-.2: [put('str',ST.note(m,58,w-t0-.35,.3,.5),t0,.55) for m in(r+12,*v)]; [piano('piano',m,48,t0+i*4*S,1.4,.8) for i,m in enumerate((v[0],v[2],v[1]+12)) if t0+i*4*S<w-.3]
            else:
                a=max(t0,w+.9); 
                if t0+d-a>.3: [put('str',ST.note(m,64 if c=='DF' else 88,t0+d-a,.2,.4),a,.6) for m in(r+12,*v)]
                for i,(st,m,l) in enumerate(cell):
                    if t0+st*S>w+.8: piano('lead',m,66+10*(c=='As'),t0+st*S,l*S,.9)
            continue
        # piano pulse: chords on eighths, accents on the 3-3-2 pattern of the tune
        for st in range(0,steps,2):
            ac=st%16 in(0,6,12); [piano('piano',m,(78 if ac else 54)+rng.uniform(-5,5)+(8 if s in big else 0),t0+st*S,1.7*S,.62,(-.15,0,.15)[i]) for i,m in enumerate(v)]
        piano('piano',r+12,84,t0,d*.95,.8)
        # bass: held in the calm scenes, driving in the big ones
        if s in big or s=='list': [put('bass',BA.note(r+(12 if st%8==6 else 0),92 if st%8==0 else 74,1.6*S,.05),t0+st*S,.8) for st in range(0,steps,2)]
        else: put('bass',BA.note(r,90,d*.9,.1),t0,.8)
        if s in('list','work','flow','all','end'):  # palm-muted guitar, sixteenths
            for st in range(steps):
                if st%4!=1: put('gtr',G.note((r+12,v[0],r+19,v[0],v[1],v[0],r+19,v[2])[st%8],int(rng.uniform(62,74)+(20 if st%4==0 else 0)),1.1*S,.05,'Mute_GB'),t0+st*S,.7,.38 if st%2 else -.38)
        if s in('ask','yes','flow'): [put('gtr',AG.note((v[0],v[1],v[2],v[1]+12)[(st//2)%4],int(rng.uniform(64,80)),3*S,.2,'GB_Main'),t0+st*S,.8,.3*(-1)**(st//2)) for st in range(0,steps,2)]
        if s in('meet','yes','all','end') or (s in('work','flow') and inb>=2): [put('str',ST.note(m,92 if s in lift else 72,d,.15,.12),t0,.5,(-.25,0,.25,.1)[i%4]) for i,m in enumerate((r+12,v[0],v[1],v[2],v[0]+12))]
        if s in('all','end'): [put('horn',H.note(m,96,min(d,1.4),.15,'sus_f'),t0,.55,.15) for m in(v[0],v[2])]
        # the tune
        g={'hook':.75,'meet':1,'list':.55,'ask':.6,'yes':.6,'work':.9,'flow':.7,'all':1.1,'end':1.1}[s]
        if s in('list','ask') and inb<1: pass
        else:
            for st,m,l in cell:
                if st<steps:
                    piano('lead',m,96*g**.5,t0+st*S,l*S*1.05,g)
                    if s in lift or s=='work': piano('lead',m-12,84*g**.5,t0+st*S,l*S*1.05,g*.6)
                    if s in lift: put('str',ST.note(m,84,l*S,.1,.04),t0+st*S,.42,-.1)
                    f=440*2**((m-69)/12)*2; t=np.arange(int(1.1*SR))/SR; put('bell',(np.sin(2*np.pi*f*t+1.1*np.exp(-t/.04)*np.sin(2*np.pi*f*3*t))*np.exp(-t/.22)*np.minimum(1,t/.002))[:,None]*np.ones(2),t0+st*S,.10*g,.25)
    for i,m in enumerate((81,86,90)):        # chime on the wake word
        f=440*2**((m-69)/12); t=np.arange(3*SR)/SR; put('bell',(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/q) for r,a,q in((1,1,1.1),(2,.5,.7),(3.01,.2,.4))))[:,None]*np.ones(2),w+i*.09,.42,(-.4,0,.4)[i],0)
    # final chord lands with the logo, then a soft echo of the tune
    for m in(26,38,45,50,54,57,62,66,69,74): piano('piano',m,112,fl,4.2,.8)
    [put('str',ST.note(m,100,min(4,total-fl),.4,.03),fl,.5) for m in(38,50,57,62,66,74)]; [put('horn',H.note(m,104,1.25,.3,'sus_f'),fl,.5) for m in(50,57,62)]; put('bass',BA.note(38,112,2.6,.3),fl,.9)
    for st,m,l in((8,78,3),(11,81,3),(14,86,10)): piano('lead',m,74,fl+st*S,l*S,.9)
    # drums
    def kick(t,v=112,g=1): put('drums',KI.note(36,v,.4),t,.8*g,0,0); x=np.arange(int(.24*SR))/SR; put('drums',(np.sin(2*np.pi*(50*x+4.2*(1-np.exp(-x*32))))*np.exp(-x*15))[:,None]*np.ones(2),t,.55*g,0,0)
    def clap(t,v=100,g=1): [put('drums',c.note(39,v,.3),t,.6*g,p,.003) for c,p in zip(CL,(-.25,.25))]
    for t in(0,4*S): kick(t); clap(t,90,.8)
    for s in order:
        if s=='calm': continue
        a=int(round(B[s]*16)); z=int(round((flb if s=='end' else B[order[order.index(s)+1]])*16)); 
        if s=='hook': a+=16
        for i in range(a,z):
            t=i*S; q=i-int(round(B[s]*16)); soft=s in('meet','ask','yes')
            if i%4==0 and not(s=='yes' and q>=32): kick(t,104 if soft else 116,.75 if soft else 1)
            if i%8==4 and s!='yes': clap(t,84 if soft else 104,.6 if soft else 1)
            if s!='hook' : put('drums',SH.note(70,int((82 if i%4==2 else 58)+rng.uniform(-6,6)),.1),t,.42,.3)
            if s in big and i%4==2: put('drums',TA.note(54,88,.2),t,.32,-.3)
        if z-a>8 and s in('list','yes','flow','end'): [put('drums',SN.note(38,int(60+9*k),.15),(z-4+k)*S,.35,0,.002) for k in range(4)]   # small fill into the next scene
    a=B['all']*16; [put('drums',SN.note(38,int(34+5*k),.12),(a-16+k)*S,.38,0,.002) for k in range(16)]   # roll out of the quiet
    kick(fl,122,1.1); clap(fl,118,1.1)
    # pump the held parts gently with the kick, balance, small hall
    lv={'piano':(.50,.22),'lead':(.78,.30),'gtr':(1.7,.12),'str':(.80,.34),'horn':(1.25,.36),'bass':(.72,0),'bell':(.55,.35),'drums':(1,.05)}
    Lr=int(2*SR); ir=rng.standard_normal((Lr,2))*np.exp(-np.arange(Lr)/SR/.42)[:,None]; ir[:int(.016*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); N=n+Lr; send=sum(bus[k]*lv[k][0]*lv[k][1] for k in lv)
    from scipy.signal import butter,sosfilt
    wet=np.fft.irfft(np.fft.rfft(sosfilt(butter(1,[220,6500],'band',fs=SR,output='sos'),send,axis=0),N,axis=0)*np.fft.rfft(ir,N,axis=0),N,axis=0)[:n]; e=int(total*SR)
    print('stems',{k:round(float(20*np.log10(np.sqrt((bus[k][:e]**2).mean())*lv[k][0]+1e-9)),1) for k in lv})
    return {'music':(sum(bus[k]*lv[k][0] for k in lv if k!='drums')+wet)[:e],'drums':bus['drums'][:e],'_bus':{k:bus[k]*lv[k][0] for k in lv}}
if __name__=='__main__':
    import json,soundfile as sf
    T=json.load(open('timing.json')); o=score(T['bars'],T['total'],T['cue']['wake'],T['cue']['flip'])
    for k,x in list(o.items())[:2]: sf.write(f'tmp/score_{k}.wav',x,SR,subtype='FLOAT')
