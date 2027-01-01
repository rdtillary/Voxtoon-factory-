# python prep.py NAME : takes -> clean joined voice (/tmp/g/NAME.wav) + shows/NAME.vo.json (word times, lip envelope)
import sys,re,json,subprocess,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
sys.path.insert(0,'/tmp/g');from scripts import R
name=sys.argv[1];J='/home/user/voxtoon-factory-/voice_jobs/';D=f'{J}galti-{name}/';SR=48000;T=1.07
al=open('/tmp/v/al.py').read();a=al.index("L=yaml.safe_load");src_=al[:a].replace("D='/home","D_='/home").replace("greedy=R.argmax(1);inv={v:k for k,v in tok.items()}","inv={v:k for k,v in tok.items()};dm=np.array([1e-9 if (len(inv.get(i,'x'))==1 and not ('\u0900'<=inv[i]<='\u097f' or inv[i]==' ')) and i else 1 for i in range(R.shape[1])]);greedy=(R*dm).argmax(1)")
exec(src_)
CTA='और एस-एस-बी की पूरी तैयारी करनी है, तो अभी कमेंट करो, एस-एस-बी। लिंक मैं तुम्हें भेज दूँगा।'
L=[l.split(' ',1) for l in R[name].split('\n')]+[['n',CTA]]
DISP={'एस-एस-बी':'SSB','आई-ओ':'I.O.','पी-आई-क्यू':'PIQ','जी-डी':'GD','जी-टी-ओ':'GTO','पी-पी-डी-टी':'PPDT'}
def fix(w):
    m=re.match(r'^(.*?)([।,!?]*)$',w);return DISP.get(m.group(1),m.group(1))+m.group(2)
def hf(x,sr):return sosfiltfilt(butter(4,(4000,min(11000,sr*.46)),'band',fs=sr,output='sos'),x)
def debuzz(x,sr):      # the noise burst at the very end of a Gemini take
    h=hf(x,sr);H=int(.004*sr);lv=np.array([20*np.log10(np.sqrt((h[i:i+H]**2).mean())+1e-9) for i in range(0,len(x)-H,H)]);n=len(lv);k=int(.30/.004);j=n-k+int(lv[-k:].argmax())
    full=20*np.log10(np.sqrt((x[j*H:(j+1)*H]**2).mean())+1e-9)
    if lv[j]>-26 and lv[j]>full-9:
        i=j
        while i>0 and lv[i]>-45 and i>j-int(.2/.004):i-=1
        f=int(.012*sr);i=i*H;x=x[:i].copy();x[-f:]*=np.linspace(1,0,f);return x,(n*H-i)/sr
    return x,0
out=[np.zeros(int(.08*SR))];t=.08;res=[];bad=[]
for i,(who,say) in enumerate(L):
    last=i==len(L)-1;f=f'{J}ssb-5-galti/take2/L14.wav' if last else f'{D}take1/L{i+1:02d}.wav'
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);cut=0
    for _ in range(5):
        y,c_=debuzz(x,sr)
        if not c_ or cut+c_>.23:break
        x=y;cut+=c_
        if cut>.14:break
    sf.write(f'/tmp/g/_d{name}.wav',x,sr);z=run(f'/tmp/g/_d{name}.wav',say);q=z['words']
    a=max(0,q[0][1]-.10);b=min(len(x)/sr,q[-1][2]+.24);s=x[int(a*sr):int(b*sr)].copy()
    n=int(.01*sr);e=np.array([np.sqrt((s[k:k+n]**2).mean()) for k in range(0,len(s)-n,n)]);qz=e<.032*np.percentile(e,98);cuts=[];k=0
    while k<len(qz):
        j=k
        while j<len(qz) and qz[j]:j+=1
        if (j-k)*.01>.30 and k>3 and j<len(qz)-3:cuts.append((k*.01+.15,j*.01-.15))
        k=max(j,k+1)
    keep=[];p0=0
    for c0,c1 in cuts+[(len(s)/sr,None)]:
        g=s[int(p0*sr):int(c0*sr)].copy();r=min(int(.006*sr),len(g)//2);g[:r]*=np.linspace(0,1,r);g[-r:]*=np.linspace(1,0,r);keep.append(g);p0=c1
    s=np.concatenate(keep);s*=.13/np.sqrt(np.mean(s[np.abs(s)>.01]**2));new=lambda u:(u-a)-sum(min(max(u-a-c0,0),c1-c0) for c0,c1 in cuts)
    sf.write(f'/tmp/g/_s{name}.wav',np.clip(s,-1,1),sr);subprocess.run(f'ffmpeg -v error -y -i /tmp/g/_s{name}.wav -af atempo={T},aresample={SR} /tmp/g/_s2{name}.wav',shell=True,check=True);y,_=sf.read(f'/tmp/g/_s2{name}.wav')
    res.append(dict(who=who,a=round(t,3),b=round(t+len(y)/SR,3),w=[[fix(w),round(t+new(u0)/T,3),round(t+new(u1)/T,3)] for w,u0,u1 in q]))
    nx=L[i+1][0] if not last else 'n';gap=.22 if nx!=who else .26;gap=.34 if i==0 else gap;gap=0 if last else gap
    out+=[y,np.zeros(int(gap*SR))];t+=(len(y)+int(gap*SR))/SR
    tail=20*np.log10(np.sqrt((hf(y,SR)[-int(.09*SR):]**2).mean())+1e-9)
    print(f"{i+1:2d} {who} {z['score']:.2f} cut {cut:.2f} tail {tail:.0f} {res[-1]['a']:.2f}-{res[-1]['b']:.2f} {len(cuts)} | {z['heard']}")
v=np.concatenate(out+[np.zeros(int(1.6*SR))]);sf.write(f'/tmp/g/{name}.wav',v,SR,subtype='PCM_24')
hop=SR//30;E=np.array([np.sqrt((v[k:k+hop]**2).mean()) for k in range(0,len(v)-hop+1,hop)]);env=np.clip(E/.2,0,1)
json.dump(dict(dur=round(len(v)/SR,3),lines=res,env=[round(float(z),2) for z in env]),open(f'/tmp/w/shows/{name}.vo.json','w'),ensure_ascii=False);print(name,round(len(v)/SR,1))
