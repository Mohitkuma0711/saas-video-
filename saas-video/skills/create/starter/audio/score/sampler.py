"""Plays GarageBand/Logic sampled instruments (.exs + recordings) with numpy. inst(path).note(midi,vel,dur) -> stereo 48 kHz"""
import struct,os,subprocess,glob,numpy as np
SR=48000; AS='/Library/Application Support/'
_idx={}
def find(n):
    if not _idx:
        for r in (AS+'Logic/EXS Factory Samples',AS+'GarageBand/Instrument Library/Sampler/Sampler Files'):
            for d,_,fs in os.walk(r):
                for f in fs: _idx.setdefault(f,os.path.join(d,f))
    return _idx.get(n)
def seg(path,a,b,sr):   # frames a..b of a recording at 48 kHz
    x=subprocess.run(['ffmpeg','-v','error','-ss',f'{a/sr:.6f}','-t',f'{(b-a)/sr:.6f}','-i',path,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(x,np.float32).reshape(-1,2).astype(float)
class inst:
    def __init__(s,path):
        d=open(path,'rb').read(); p=0; s.z=[];s.g=[];s.s=[];s.c={};s.rr={}
        while p+84<=len(d):
            t=d[p+3]&15; n=struct.unpack_from('<I',d,p+4)[0]; b=d[p:p+84+n]; name=b[20:84].split(b'\0')[0].decode('latin1')
            if t==1: s.z.append(dict(name=name,opt=b[84],root=b[85],fine=struct.unpack_from('b',b,86)[0],vol=struct.unpack_from('b',b,88)[0],lo=b[90],hi=b[91],vl=b[93],vh=b[94],a=struct.unpack_from('<I',b,96)[0],e=struct.unpack_from('<I',b,100)[0],grp=struct.unpack_from('<i',b,172)[0],smp=struct.unpack_from('<i',b,176)[0]))
            elif t==2: s.g.append(dict(name=name,vol=struct.unpack_from('b',b,84)[0]))
            elif t==3: s.s.append(dict(name=name,sr=struct.unpack_from('<I',b,92)[0],len=struct.unpack_from('<I',b,88)[0],file=b[420:676].split(b'\0')[0].decode('latin1') if len(b)>430 else ''))
            p+=84+n
    def pick(s,m,v,grp=None):
        c=[z for z in s.z if z['lo']<=m<=z['hi'] and z['vl']<=v<=z['vh'] and (grp is None or grp in s.g[z['grp']]['name'])]
        if not c: return None
        k=(m,v//16); s.rr[k]=s.rr.get(k,-1)+1; return c[s.rr[k]%len(c)]
    def note(s,m,v,dur,rel=.18,grp=None):
        z=s.pick(m,v,grp)
        if not z: raise ValueError(f'no recording for note {m} vel {v}')
        q=s.s[z['smp']]; key=(z['smp'],z['a'],z['e'])
        if key not in s.c:
            f=find(q['file']) or find(q['name']); s.c[key]=seg(f,z['a'],min(z['e'],z['a']+q['sr']*9),q['sr'])
        x=s.c[key]; r=2**((m-z['root']+z['fine']/100)/12) if not z['opt']&2 else 1
        N=int(min((dur+rel*4)*SR,len(x)/r-2)); i=np.arange(N)*r; j=i.astype(int); f=(i-j)[:,None]; y=x[j]*(1-f)+x[j+1]*f
        t=np.arange(N)/SR; return y*(np.where(t<dur,1,np.exp(-(t-dur)/rel))*np.minimum(1,(N-1-np.arange(N))/480))[:,None]*10**(z['vol']/20)*(v/127)**1.1
def pitch(x):
    x=x.mean(1)[int(.2*SR):int(.8*SR)]; c=np.fft.irfft(abs(np.fft.rfft(x*np.hanning(len(x)),2**17))**2); lo,hi=SR//1500,SR//35; k=lo+c[lo:hi].argmax(); return 69+12*np.log2(SR/k/440)
class raw:      # recordings without a readable map: the pitch of each file is measured
    def __init__(s,files):
        s.n=[]
        for f in files: x=seg(f,0,SR*9,SR); s.n.append((pitch(x),x/abs(x).max()))
    def note(s,m,v,dur,rel=.18,att=0):
        p,x=min(s.n,key=lambda q:abs(q[0]-m)); r=2**((m-p)/12); N=int(min((dur+rel*4)*SR,len(x)/r-2)); i=np.arange(N)*r; j=i.astype(int); f=(i-j)[:,None]; t=np.arange(N)/SR
        return (x[j]*(1-f)+x[j+1]*f)*(np.where(t<dur,1,np.exp(-(t-dur)/rel))*np.minimum(1,(N-1-np.arange(N))/480)*(np.minimum(1,t/att) if att else 1))[:,None]*(v/127)**1.1
