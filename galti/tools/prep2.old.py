# prep2.py NAME : one take per speaker -> lines, clean joined voice /tmp/g/NAME.wav + shows/NAME.vo.json
import sys,re,json,subprocess,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
sys.path.insert(0,'/tmp/g');from comp import parse,disp,spec;from vo import who as whos
name=sys.argv[1];J='/home/user/voxtoon-factory-/voice_jobs/';D=f'{J}galti-{name}/';SR=48000
al=open('/tmp/v/al.py').read();a=al.index("L=yaml.safe_load")
exec(al[:a].replace("D='/home","D_='/home").replace("intra_op_num_threads=4","intra_op_num_threads=2").replace("r=net.run(None,{net.get_inputs()[0].name:c[None]})[0][0]","r=emit(c)").replace("greedy=R.argmax(1);inv={v:k for k,v in tok.items()}","inv={v:k for k,v in tok.items()};dm=np.array([1e-9 if (len(inv.get(i,'x'))==1 and not ('\u0900'<=inv[i]<='\u097f' or inv[i]==' ')) and i else 1 for i in range(R.shape[1])]);greedy=(R*dm).argmax(1)"))
def emit(c):                       # the model hears at most about 30 s, so long takes go in parts cut in the quietest place
    o=[];i=0;n=len(c)
    while i<n:
        if n-i<=9*16000:j=n
        else:
            k=np.arange(i+4*16000,i+9*16000,320);e=[np.abs(c[u-1600:u+1600]).mean() for u in k];j=int(k[int(np.argmin(e))])
        o.append(net.run(None,{net.get_inputs()[0].name:c[None,i:j]})[0][0]);w=round((j-i)/320);q=o[-1];o[-1]=q[:w] if len(q)>=w else np.concatenate([q,np.repeat(q[-1:],w-len(q),0)]);i=j
    return np.concatenate(o)
CTA='और एस-एस-बी की पूरी तैयारी करनी है, तो अभी कमेंट करो, एस-एस-बी। लिंक मैं तुम्हें भेज दूँगा।'
H,S=parse(name)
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
seg={};info=[]
def take(f,ids,texts):
    x,sr=clean(f);t=f'/tmp/g/_d{name}.wav';sf.write(t,x,sr);z=run(t,' '.join(texts));q=z['words'];k=0;end=len(x)/sr
    spans=[]
    for s in texts:n=len(s.split());spans.append(q[k:k+n]);k+=n
    for j,(i,w) in enumerate(zip(ids,spans)):
        p=spans[j-1][-1][2] if j else 0;nx=spans[j+1][0][1] if j+1<len(spans) else end
        A=max(w[0][1]-.10,(p+w[0][1])/2 if j else 0);B=min(w[-1][2]+.24,(w[-1][2]+nx)/2 if j+1<len(spans) else end)
        seg[i]=(x[int(A*sr):int(B*sr)].copy(),sr,A,w)
    wps=sum(len(s) for s in texts)/max(.1,sum(s[-1][2]-s[0][1] for s in spans));info.append((z['score'],wps));return z
import re as _r
for k,w in enumerate(whos(S)):
    ids=[i for i,l in enumerate(S) if l['who']==w];z=take(f'{D}take1/L{k+1:02d}.wav',ids,[S[i]['text'] for i in ids]);print(w,'score',z['score'],'chars/s %.1f'%info[-1][1],'|',z['heard'][:5000] if '-v' in sys.argv else '')
take(f'{J}ssb-5-galti/take2/L14.wav',[len(S)],[CTA])
L=[(l['who'],l['text']) for l in S]+[('n',CTA)]
cps={}                                            # tempo: every voice to the pace of the first reels (about 14.5 characters a second for the narrator)
for k,w in enumerate(whos(S)):cps[w]=info[k][1]
out=[np.zeros(int(.08*SR))];t=.08;res=[]
for i,(w_,say) in enumerate(L):
    last=i==len(L)-1;s,sr,A,q=seg[i];T=1.07 if last else float(np.clip(16.5/cps[w_],1.0,1.16))
    n=int(.01*sr);e=np.array([np.sqrt((s[k:k+n]**2).mean()) for k in range(0,len(s)-n,n)]);qz=e<.032*np.percentile(e,98);cuts=[];k=0
    while k<len(qz):
        j=k
        while j<len(qz) and qz[j]:j+=1
        if (j-k)*.01>.30 and k>3 and j<len(qz)-3:cuts.append((k*.01+.15,j*.01-.15))
        k=max(j,k+1)
    keep=[];p0=0
    for c0,c1 in cuts+[(len(s)/sr,None)]:
        g=s[int(p0*sr):int(c0*sr)].copy();r=min(int(.006*sr),len(g)//2);g[:r]*=np.linspace(0,1,r);g[-r:]*=np.linspace(1,0,r);keep.append(g);p0=c1
    s=np.concatenate(keep);s*=.13/np.sqrt(np.mean(s[np.abs(s)>.01]**2));new=lambda u:(u-A)-sum(min(max(u-A-c0,0),c1-c0) for c0,c1 in cuts)
    sf.write(f'/tmp/g/_s{name}.wav',np.clip(s,-1,1),sr);subprocess.run(f'ffmpeg -v error -y -i /tmp/g/_s{name}.wav -af atempo={T},aresample={SR} /tmp/g/_s2{name}.wav',shell=True,check=True);y,_=sf.read(f'/tmp/g/_s2{name}.wav')
    res.append(dict(who=w_,a=round(t,3),b=round(t+len(y)/SR,3),w=[[disp(w),round(t+new(u0)/T,3),round(t+new(u1)/T,3)] for w,u0,u1 in q]))
    nx=L[i+1][0] if not last else 'n';gap=.22 if nx!=w_ else .26;gap=.34 if i==0 else gap;gap=0 if last else gap
    out+=[y,np.zeros(int(gap*SR))];t+=(len(y)+int(gap*SR))/SR;tail=20*np.log10(np.sqrt((hf(y,SR)[-int(.09*SR):]**2).mean())+1e-9)
    short=min((b-a for _,a,b in q),default=1);d=q[-1][2]-q[0][1]
    thin=sum(1 for _,a,b in q if b-a<=.06)/len(q);fl=(' THIN' if thin>.34 and len(q)>3 else '')+(' TAIL' if tail>-40 else '')+(' PACE' if not 8<len(say)/d<26 else '')
    if fl:print('  line',i+1,f'tail {tail:.0f} {len(say)/d:.1f} c/s',fl)
v=np.concatenate(out+[np.zeros(int(1.6*SR))]);sf.write(f'/tmp/g/{name}.wav',v,SR,subtype='PCM_24')
hop=SR//30;E=np.array([np.sqrt((v[k:k+hop]**2).mean()) for k in range(0,len(v)-hop+1,hop)]);env=np.clip(E/.2,0,1)
json.dump(dict(dur=round(len(v)/SR,3),lines=res,env=[round(float(z),2) for z in env]),open(f'/tmp/w/shows/{name}.vo.json','w'),ensure_ascii=False);print(name,'seconds',round(len(v)/SR,1))
