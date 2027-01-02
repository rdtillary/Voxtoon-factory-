import json,subprocess,os,sys,numpy as np,soundfile as sf
A='/tmp/w/me/audio';sys.path.insert(0,A);from instruments import m2f,pluck,pad,brush,glock
SR=48000;E='/tmp/l/engine/ep30/';D=json.load(open(E+'lines.json'));LN=D['lines'];S=[0]+[a[0]-.08 for a in LN[1:]]+[D['end']]
vo,_=sf.read(E+'vo.wav');N=len(vo);mu=np.zeros((N,2));fx=np.zeros((N,2));r=np.random.default_rng(30)
def st(x):x=np.asarray(x);x=x if x.ndim==2 else np.stack([x,x],1);return x if x.shape[1]==2 else x.T
def put(b,x,t,g=1,p=0):
    x=st(x)*g*np.array([1-max(p,0),1+min(p,0)]);i=max(0,int(t*SR));n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]
def M(n,v=1):x,_=sf.read(f'{A}/masters/{n}_{v:02d}.wav');x=st(x);return x/np.abs(x).max()
c={}
def K(f,*a,**k):
    h=f.__name__+str(a)+str(k)
    if h not in c:c[h]=f(*a,r=np.random.default_rng(3),**k)
    return c[h]
B=60/118;CH=[(48,[67,72,76]),(55,[67,71,74]),(57,[69,72,76]),(53,[69,72,77])];P=[0,1,2,1,0,2,1,2]
def kick():n=int(.18*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+2.1*(1-np.exp(-t/.03))))*np.exp(-t/.07)
t=0;i=0
while t<N/SR-.9:
    root,ch=CH[int(t/(4*B))%4];s=i%8;win=t>=S[9];quiet=S[7]<=t<S[9]
    if not quiet:
        put(mu,K(pluck,m2f(ch[P[s]]),vel=.5 if s%4==0 else .4,dur=.5,bright=.55 if win else .45),t,.3,-.25 if s%2 else .25)
        if s in(0,3,4,6):put(mu,K(pluck,m2f(root-12),vel=.7,dur=.6,bright=.25),t,.5)
        if s%4==0:put(mu,kick(),t,.6 if win else .45)
        if s%4==2:put(mu,K(brush,vel=.5,dur=.2),t,.22)
        if win and s%2==0:put(mu,K(glock,m2f(ch[(s//2)%3]+12),vel=.5,dur=1.2),t,.16,.2)
        if s==0:put(mu,K(pad,[m2f(n-12) for n in ch],4*B,vel=.4),t,.16)
    i+=1;t=i*B/2
t=S[7]+.1
while t<S[8]-.3:put(fx,M('heartbeat'),t,.6);t+=.86
for j,a in enumerate(S[1:-1]):put(fx,M('whoosh_short',1+j%2),a-.16,.16)
def slam(t,g=1):put(fx,M('table_slam'),t,.55*g);put(fx,M('low_boom'),t,.32*g)
slam(.03,.9);d=lambda i:S[i+1]-S[i]
put(fx,M('stamp',2),S[2]+d(2)*.78+.1,.5);put(fx,M('ding'),S[3]+d(3)*.72,.3);put(fx,M('thunk'),S[4]+d(4)*.5,.4);slam(S[8]+.3);slam(S[9]+.1,1.15);put(fx,M('stamp',2),S[9]+.12,.5)
for k in range(5):put(fx,M('ding',1+k%2),S[9]+.35+k*.22,.22)
put(fx,M('ding',2),S[12]+d(12)*.6,.35);put(fx,M('stamp',2),S[13]+d(13)*.3,.3);put(fx,M('ding',2),S[15]+1.2,.35)
for k in range(90):put(fx,r.normal(0,1,int(.012*SR))*np.exp(-np.arange(int(.012*SR))/SR/.003),S[9]+.35+abs(r.normal(.5,.45)),.13,r.uniform(-.6,.6))   # short applause
v2=st(vo);e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=np.convolve(1-.42*np.clip(e/.06,0,1),np.ones(9600)/9600,'same')[:,None];rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.004]**2).mean())
mu*=.13*10**(-14/20)/rms(mu)/np.mean(duck);mix=v2+mu*duck+fx*.62;f=int(.5*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];sf.write('/tmp/l/raw.wav',mix*.7,SR,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i /tmp/l/raw.wav -af "loudnorm=I=-14:TP=-1.3:LRA=9,aresample=48000" -c:a pcm_s24le '+E+'mix.wav',shell=True,check=True);print('ok',N/SR)
