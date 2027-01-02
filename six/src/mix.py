# mix.py NAME : voice + music + effects -> web/NAME.mix.wav
import sys,json,subprocess,os,numpy as np,soundfile as sf
A='/tmp/w/me/audio';sys.path.insert(0,A);from instruments import m2f,pluck,pad,brush,glock
from scipy.signal import butter,sosfilt
SR=48000;name=sys.argv[1];J=json.load(open(f'/tmp/k/web/jobs/{name}.json'));vo,_=sf.read(f'/tmp/k/web/{name}.wav');N=len(vo);mu=np.zeros((N,2));fx=np.zeros((N,2));r=np.random.default_rng(len(name)*7+ord(name[-1]))
def st(x):x=np.asarray(x);x=x if x.ndim==2 else np.stack([x,x],1);return x if x.shape[1]==2 else x.T
def put(b,x,t,g=1,p=0):
    x=st(x)*g*np.array([1-max(p,0),1+min(p,0)]);i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]
def S(n,v=1):x,_=sf.read(f'{A}/masters/{n}_{v:02d}.wav');x=st(x);return x/np.abs(x).max()
MC={}
def M(f,*a,**k):
    h=(f.__name__,str(a),str(sorted(k.items())))
    if h not in MC:MC[h]=f(*a,r=np.random.default_rng(3),**k)
    return MC[h]
# music: a driving pluck beat, 112 bpm; four chord sets so the reels do not all sound alike
SETS=[[(57,[69,72,76]),(53,[69,72,77]),(48,[67,72,76]),(55,[67,71,74])],[(52,[67,71,76]),(48,[67,72,76]),(55,[67,71,74]),(50,[66,69,74])],[(50,[65,69,74]),(46,[65,70,74]),(53,[65,69,72]),(48,[67,72,76])],[(59,[66,71,74]),(55,[67,71,74]),(50,[66,69,74]),(57,[69,73,76])]]
CH=SETS[sum(map(ord,name))%4];B=60/112;PAT=[0,1,2,1,0,2,1,2];holds=[(s['a']+s['hold'][0],s['a']+s['hold'][1]) for s in J['scenes'] if 'hold' in s]
def kick():
    n=int(.18*SR);tt=np.arange(n)/SR;return np.sin(2*np.pi*(48*tt+70*.03*(1-np.exp(-tt/.03))))*np.exp(-tt/.07)
i=0;t=0
while t<N/SR-1.1:
    b=int(t/(4*B))%4;root,ch=CH[b];s=i%8;hold=any(a<=t<e for a,e in holds)
    if not hold:
        put(mu,M(pluck,m2f(ch[PAT[s]]),vel=.5 if s%4==0 else .4,dur=.5,bright=.5),t,.30,-.25 if s%2 else .25)
        if s in(0,3,4,6):put(mu,M(pluck,m2f(root-12),vel=.7,dur=.6,bright=.25),t,.5)
        if s%4==0:put(mu,kick(),t,.55)
        if s%2==0 and s%4:put(mu,M(brush,vel=.5,dur=.2),t,.2)
        if s==0:put(mu,M(pad,[m2f(n-12) for n in ch],4*B,vel=.4),t,.14)
    i+=1;t=i*B/2
def slam(t,g=1):put(fx,S('table_slam'),t,.5*g);put(fx,S('low_boom'),t,.25*g)
def tk():
    n=int(.05*SR);tt=np.arange(n)/SR;return (np.sin(2*np.pi*1900*tt)*np.exp(-tt/.006)+r.normal(0,.4,n)*np.exp(-tt/.003))*.7
slam(.04,.9)
for j,s in enumerate(J['scenes']):
    a=s['a'];at=s['at'];k=s['k'];o=s['o']
    if j:put(fx,S('whoosh_short',1+j%2),a-.16,.16)
    if k=='hook':put(fx,S('stamp',2),a+max(.5,at[min(1,len(at)-1)]-.04)+.08,.34)
    if k=='big':slam(a+.08,.7);put(fx,S('stamp',2),a+max(.6,at[1] if len(at)>1 else .6),.3)
    if k in('list','bars','dates','sol'):
        for q in at[:len(o['r'])]:put(fx,S('pop' if os.path.exists(f'{A}/masters/pop_01.wav') else 'thunk'),a+max(.05,q-.04),.26)
    if k=='phone':
        for q in at[-len(o['b']):]:put(fx,S('stamp',2),a+max(.45,q-.04),.24)
    if k=='vs':put(fx,S('thunk'),a+.1,.25);put(fx,S('thunk'),a+(at[1] if len(at)>1 else .6),.25)
    if k=='quiz':
        h0,h1=s['hold']
        for q in range(int((h1-1-h0)*2)):put(fx,tk(),a+h0+q*.5,.45 if q%2==0 else .25)
        put(fx,S('ding',2),a+h1-1,.5)
    if k=='cta':
        c=a+(at[-2] if len(at)>1 else 0);[put(fx,tk(),c+.2+i*.12,.4) for i in range(3)];put(fx,S('ding',2),a+at[-1]+.1,.35)
v2=st(vo);e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=np.convolve(1-.42*np.clip(e/.06,0,1),np.ones(9600)/9600,'same')[:,None];rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.004]**2).mean())
mu*=.13*10**(-14/20)/rms(mu)/np.mean(duck);mix=v2+mu*duck+fx*.62;f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];sf.write(f'/tmp/k/_r{name}.wav',mix*.7,SR,subtype='FLOAT')
subprocess.run(f'ffmpeg -v error -y -i /tmp/k/_r{name}.wav -af "loudnorm=I=-14:TP=-1.3:LRA=9,aresample=48000" -c:a pcm_s24le /tmp/k/web/{name}.mix.wav',shell=True,check=True);os.remove(f'/tmp/k/_r{name}.wav');print(name,'mix ok')
