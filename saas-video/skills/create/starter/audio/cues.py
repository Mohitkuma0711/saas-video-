"""Turns spoken-word times into on-screen cues -> cues.js + audio/place.json"""
import json,re
T=json.load(open('timing.json'));W=json.load(open('audio/words.json'));BAR=240/T['bpm'];S={k:v*BAR for k,v in T['bars'].items()}
def w(id,pat,d,nth=0):
    m=[t for x,t in W[id]['words'] if re.search(pat,x,re.I)]; return m[nth] if len(m)>nth else d
P={'hook1':0.03,'hook2':T['cue']['start'],'meet':S['meet']+.15,'list':S['list']+.15,'ask':S['ask']+.1,'yes':S['yes']+.15,'work':S['work']+.1,'flow':S['flow']+.1,'calm':S['calm']+.25,'all':S['all']+.15,'end1':S['end']+.2}
P['end2']=P['end1']+W['end1']['dur']+.12; flip=P['end2']+W['end2']['dur']+.35-S['end']; flip=max(flip,4.3); P['cta']=S['end']+flip+.25
o=lambda id,k:P[id]-S[k]
S3=[o('list','list')+w('list',p,d) for p,d in(('fast',1.6),('simple',2.1),('calm',2.7))]
S6=[max(.15,o('work','work')+w('work',r'connect',0.1)),o('work','work')+w('work','plan',1.3),o('work','work')+w('work','launch',2.4),o('work','work')+w('work',r'^and',3.6)]
S7=[o('flow','flow')+w('flow',p,d)+.05 for p,d in(('plans',1.9),('builds',2.6),('checks',3.2),('puts',3.9))]
T['cue'].update(wake=round(o('calm','calm')+w('calm','calm',1.5),2),click=round(o('yes','yes')+w('yes','ok',2.2)+.12,2),flip=round(flip,2))
S10=[P['end1']-S['end'],P['end2']-S['end']]
r=lambda a:[round(x,2) for x in a]
json.dump(T,open('timing.json','w')); json.dump(P,open('audio/place.json','w'))
open('cues.js','w').write(f"S3={r(S3)};S6={r(S6)};S7={r(S7)};S10={r(S10)};\n")
print(open('cues.js').read(),T['cue'])
ks=list(S); L=list(S.values())+[T['total']]
for id,t in P.items():
    k=next(i for i in range(len(L)-1) if L[i]<=t<L[i+1]); print(f"{id:6} {t:6.2f} -> {t+W[id]['dur']:6.2f}  scene {ks[k]} ends {L[k+1]:.2f}  spare {L[k+1]-t-W[id]['dur']:.2f}")
