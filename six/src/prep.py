# prep.py NAME : takes -> clean joined voice web/NAME.wav + web/jobs/NAME.json (line times)
import sys,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/k')
from scipy.signal import butter,sosfiltfilt
from reels import P;from vo import lines,who;from align2 import run;from build import job
SR=48000;name=sys.argv[1];D=f'/tmp/w/me/voice_jobs/{name}/take1/'
def hf(x,sr):return sosfiltfilt(butter(4,(4000,min(11000,sr*.46)),'band',fs=sr,output='sos'),x)
def debuzz(x,sr):
    h=hf(x,sr);h_=int(.004*sr);lv=np.array([20*np.log10(np.sqrt((h[i:i+h_]**2).mean())+1e-9) for i in range(0,len(x)-h_,h_)]);n=len(lv);k=int(.30/.004);j=n-k+int(lv[-k:].argmax())
    full=20*np.log10(np.sqrt((x[j*h_:(j+1)*h_]**2).mean())+1e-9)
    if lv[j]>-26 and lv[j]>full-9:
        i=j
        while i>0 and lv[i]>-45 and i>j-int(.2/.004):i-=1
        f=int(.012*sr);i=i*h_;x=x[:i].copy();x[-f:]*=np.linspace(1,0,f);return x,(n*h_-i)/sr
    return x,0
def clean(f):
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);cut=0
    for _ in range(5):
        y,c=debuzz(x,sr)
        if not c or cut+c>.23:break
        x=y;cut+=c
        if cut>.14:break
    return x,sr
L=lines(name);seg={};cps={}
for k,w in enumerate(who(L)):
    ids=[i for i,l in enumerate(L) if l['who']==w];T=[L[i]['text'] for i in ids]
    x,sr=clean(f'{D}L{k+1:02d}.wav');t=f'/tmp/k/_d{name}.wav';sf.write(t,x,sr);z=run(t,' '.join(T));q=z['words'];n0=0;sp=[]
    for s in T:n=len(s.split());sp.append(q[n0:n0+n]);n0+=n
    end=len(x)/sr;cps[w]=sum(map(len,T))/max(.1,sum(s[-1][2]-s[0][1] for s in sp));print(name,w,'score',z['score'],'chars/s %.1f'%cps[w])
    if '-v' in sys.argv:print(z['heard'])
    for j,(i,u) in enumerate(zip(ids,sp)):
        p=sp[j-1][-1][2] if j else 0;nx=sp[j+1][0][1] if j+1<len(sp) else end
        A=max(u[0][1]-.10,(p+u[0][1])/2 if j else 0);B=min(u[-1][2]+.24,(u[-1][2]+nx)/2 if j+1<len(sp) else end);seg[i]=(x[int(A*sr):int(B*sr)].copy(),sr,A,u)
out=[np.zeros(int(.06*SR))];t=.06
for i,l in enumerate(L):
    s,sr,A,q=seg[i];T=float(np.clip(16.5/cps[l['who']],.95,1.16));lc=len(l['text'])/max(.3,q[-1][2]-q[0][1])
    if lc*T>23.5:T=max(.84,min(T,22.5/lc))
    n=int(.01*sr);e=np.array([np.sqrt((s[k:k+n]**2).mean()) for k in range(0,len(s)-n,n)]);qz=e<.032*np.percentile(e,98);cuts=[];k=0
    while k<len(qz):
        j=k
        while j<len(qz) and qz[j]:j+=1
        if (j-k)*.01>.30 and k>3 and j<len(qz)-3:cuts.append((k*.01+.15,j*.01-.15))
        k=max(j,k+1)
    keep=[];p0=0
    for c0,c1 in cuts+[(len(s)/sr,None)]:
        g=s[int(p0*sr):int(c0*sr)].copy();r=max(1,min(int(.006*sr),len(g)//2));g[:r]*=np.linspace(0,1,r);g[-r:]*=np.linspace(1,0,r);keep.append(g);p0=c1
    s=np.concatenate(keep);s*=.13/np.sqrt(np.mean(s[np.abs(s)>.01]**2))
    sf.write(f'/tmp/k/_s{name}.wav',np.clip(s,-1,1),sr);subprocess.run(f'ffmpeg -v error -y -i /tmp/k/_s{name}.wav -af atempo={T},aresample={SR} /tmp/k/_t{name}.wav',shell=True,check=True);y,_=sf.read(f'/tmp/k/_t{name}.wav')
    fd=int(.06*SR);y=y.copy();y[-fd:]*=np.linspace(1,0,fd)**1.5;l['a']=t+.06;l['b']=t+len(y)/SR-.1
    last=i==len(L)-1;end=last or L[i+1]['s']!=l['s'];gap=0 if last else .2 if end else .1
    o=P[name]['scenes'][l['s']]['o']
    if end and 'hold' in o:gap+=o['hold']
    out+=[y,np.zeros(int(gap*SR))];t+=(len(y)+int(gap*SR))/SR;d=q[-1][2]-q[0][1];c=len(l['text'])/max(d,.05);thin=sum(1 for _,a,b in q if b-a<=.06)/len(q)
    if not 7<c<27 or (thin>.4 and len(q)>3):print('  CHECK line',i+1,l['cap'],'%.1f c/s thin %.2f'%(c,thin))
v=np.concatenate(out+[np.zeros(int(1.5*SR))]);sf.write(f'/tmp/k/web/{name}.wav',v,SR,subtype='PCM_24');job(name,L,len(v)/SR);print(name,round(len(v)/SR,1),'s')
for f in('_d','_s','_t'):os.remove(f'/tmp/k/{f}{name}.wav')
