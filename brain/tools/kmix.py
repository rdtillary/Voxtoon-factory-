# python3 kmix.py NAME : voice /tmp/g/NAME.wav + timeline /tmp/g/NAME.tl.json -> /tmp/g/NAME.mix.wav
import sys,json,numpy as np,soundfile as sf,os,subprocess
A='/home/user/voxtoon-factory-/audio';sys.path.insert(0,A)
from instruments import m2f,pluck,musicbox,vibes,pad,brush,glock
SR=48000
def _c(f):                    # the same notes come back in every reel: each is made once and kept
    import hashlib
    k_=[0]
    def g(*a,**k):
        r=k.pop('r',None);k_[0]=(k_[0]+1)%3;h=hashlib.md5(repr((f.__name__,np.round(np.atleast_1d(a[0]) if a else 0,2).tolist(),a[1:],sorted(k.items()),k_[0])).encode()).hexdigest();p=f'/tmp/g/cache/{h}.npy'
        if os.path.exists(p):return np.load(p)
        x=f(*a,**k,r=np.random.default_rng(k_[0]+7));os.makedirs('/tmp/g/cache',exist_ok=True);np.save(p+f'.{os.getpid()}.npy',x);os.replace(p+f'.{os.getpid()}.npy',p);return x
    return g
pluck,brush,pad,glock=map(_c,(pluck,brush,pad,glock))
NM=sys.argv[1];TL=json.load(open(f'/tmp/g/{NM}.tl.json'))
from scipy.signal import butter,sosfilt,fftconvolve
vo,_=sf.read(f'/tmp/g/{NM}.wav');N=len(vo);mu=np.zeros((N,2));fx=np.zeros((N,2));R=np.random.default_rng(5)
def st(x):x=np.asarray(x);x=x if x.ndim==2 else np.stack([x,x],1);return x if x.shape[1]==2 else x.T
def put(b,x,t,g=1,p=0):
    x=st(x)*g*np.array([1-max(p,0),1+min(p,0)]);i=int(t*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]
def S(n,v=1):
    x,sr=sf.read(f'{A}/masters/{n}_{v:02d}.wav');assert sr==SR,(n,sr);x=st(x);return x/np.abs(x).max()
def filt(x,k,f):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x,axis=0)
# --- bed: light curious plucks, 100 bpm, chords Am F C G; brighter in the right-entry and CTA parts
B=.6;CH=[(57,[69,72,76]),(53,[69,72,77]),(48,[67,72,76]),(55,[67,71,74])];PAT=[0,1,2,1,2,1,0,2]
T1=[x for x in TL['TI']];END=TL['CTA'];m5=TL['MARK'][-1];BR=next((x[0] for x in T1 if x[0]>m5+.5),END)
SEC=[(0,BR,'q'),(BR,999,'b')]
kind=lambda t:next(k for a,b,k in SEC if a<=t<b)
r=np.random.default_rng(2);t=0;i=0
while t<N/SR-1.2:
    k=kind(t);bar=int(t/(4*B))%4;root,ch=CH[bar];s=i%8
    if k!='x':
        v=.42+.12*(s%4==0)
        put(mu,pluck(m2f(ch[PAT[s]]),vel=v,r=r,dur=.55,bright=.45),t,.30,(-.25 if s%2 else .25))
        if s in(0,4):put(mu,pluck(m2f(root-12),vel=.7,r=r,dur=.9,bright=.2),t,.55)
        if s in(2,6):put(mu,brush(vel=.4,r=r,dur=.2),t,.13)
        if k=='b' and s in(0,3,6):put(mu,glock(m2f(ch[(s//3)%3]+12),vel=.4,r=r,dur=1.2),t,.12,.2)
        if s==0:put(mu,pad([m2f(n-12) for n in ch],4*B,vel=.4,r=r),t,.16)
    i+=1;t=i*B/2
put(mu,glock(m2f(84),vel=.5,r=r,dur=1.8),N/SR-2.2,.2)
# --- sound effects
def scrape(d,v=1):
    n=int(d*SR);tt=np.arange(n)/SR;stick=np.abs(np.sin(np.cumsum(2*np.pi*(58+16*np.sin(tt*9)+R.normal(0,1,n).cumsum()*.02)/SR)))**6
    x=R.normal(0,1,n)*stick;y=sum(g*sosfilt(butter(2,[f*.93,f*1.07],'band',fs=SR,output='sos'),x) for f,g in((640,1),(1180,.8),(2250,.55),(3400,.3)))
    e=np.minimum(1,tt/.03)*np.minimum(1,(d-tt)/.06);y*=e;return y/np.abs(y).max()*v
def knock():
    n=int(.16*SR);tt=np.arange(n)/SR;x=sum(g*np.sin(2*np.pi*f*tt)*np.exp(-tt/d) for f,g,d in((185,1,.035),(330,.7,.022),(720,.35,.010)))+R.normal(0,.35,n)*np.exp(-tt/.004);return x/np.abs(x).max()
def slam(t,g=1):put(fx,S('table_slam'),t,.55*g);put(fx,S('low_boom'),t,.22*g);put(fx,S('whoosh_short'),t-.12,.22*g)
def click():
    n=int(.05*SR);tt=np.arange(n)/SR;return (np.sin(2*np.pi*1900*tt)*np.exp(-tt/.006)+R.normal(0,.5,n)*np.exp(-tt/.003))*.7
def steps(a,b,d,g=.16):
    k=1;u=a
    while u<b:put(fx,S('step',k%6+1),u,g,(-.15 if k%2 else .15));k+=1;u+=d
slam(.06,.8)
for m in TL['MARK']:put(fx,S('stamp',2),m,.24)
for x in T1[1:]:put(fx,S('ding') if x[1].startswith('v ') else S('whoosh_short',2),x[0]-(0 if x[1].startswith('v ') else .1),.13)
for i,s in enumerate(TL['S'][1:]):put(fx,S('whoosh_short',1+i%2),s[0]-.1,.045)          # a breath of air on every cut
for s in TL['S']:                                     # sounds of what happens in the scene
    k=s[3] if len(s)>3 else 0;t0=s[0]
    if k=='slam':slam(t0+(.62 if s[1]-s[0]>.9 else .2),.9)
    elif k=='knock':
        for d in(.093,.32,.49):put(fx,knock(),t0+.25+d,.5)
    elif k=='scrape':put(fx,scrape(min(.9,s[1]-s[0]-.1)),t0+.2,.2)
    elif k=='thunk':put(fx,S('thunk'),t0+.9,.25)
put(fx,S('puff'),TL['box']-.05,.25)
for k in range(3):put(fx,click(),TL['type']+k*.13,.4)
put(fx,S('ding',2),TL['type']+.62,.3)
# --- room, ducking, levels
v2=st(vo);e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=1-.42*np.clip(e/.06,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:,None]
ir=np.random.default_rng(1).normal(0,1,(int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/SR/.075)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in(0,1)],1);fx=fx+.18*wet
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.004]**2).mean())
mu*=.13*10**(-15/20)/rms(mu)*1/np.mean(duck);mix=v2+mu*duck+fx*.62;f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
print('music/voice dB',20*np.log10(rms(mu*duck)/rms(v2)));sf.write('/tmp/g/'+NM+'.raw.wav',mix*.7,SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i /tmp/g/'+NM+'.raw.wav -af "loudnorm=I=-14:TP=-1.3:LRA=9,aresample=48000" -c:a pcm_s24le /tmp/g/'+NM+'.mix.wav && ffmpeg -hide_banner -i /tmp/g/'+NM+'.mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"',shell=True)
