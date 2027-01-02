# Lalit Day 30: 16 takes -> vo.wav + lines.json (word-timed captions)
import sys,json,subprocess,numpy as np,soundfile as sf,yaml
sys.path.insert(0,'/tmp/k');from align2 import run
from concurrent.futures import ThreadPoolExecutor
import re
D='/tmp/w/me/voice_jobs/lalit-d30/';Y=yaml.safe_load(open(D+'reel.yaml'))['lines'];SR=48000
src=open('/tmp/l/engine/ep30/mk.py').read();C=eval(re.search(r'^C=(\[.*\])$',src,re.M).group(1));assert len(C)==len(Y)==16
def debuzz(x):   # every Gemini take ends with 0.165 s of junk: loud static, digital silence, loud static. Make it silent (rd heard it as a buzz, 2 Jan 2027)
    k=len(x)-int(.168*24000);assert np.abs(x[k-240:k]).max()<.05,np.abs(x[k-240:k]).max()
    x=x.copy();x[k-120:]=0;return x
out=[np.zeros(int(.05*SR))];t=.05;LN=[];seg=[]
for i,(y,c) in enumerate(zip(Y,C)):
    f=f'{D}take1/L{i+1:02d}.wav';x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);x=debuzz(x);z=run(f,y['say']);w=z['words'];a=max(0,w[0][1]-.08);b=min(len(x)/sr,w[-1][2]+.28)
    cps=len(y['say'])/(w[-1][2]-w[0][1]);T=float(np.clip(15.5/cps,1,1.18));print(i+1,'score',z['score'],'%.1f c/s T %.2f'%(cps,T),z['heard'][:70])
    s=x[int(a*sr):int(b*sr)].copy()
    n=int(.01*sr);e=np.array([np.sqrt((s[k:k+n]**2).mean()) for k in range(0,len(s)-n,n)]);q=e<.03*np.percentile(e,98);cuts=[];k=0
    while k<len(q):
        j=k
        while j<len(q) and q[j]:j+=1
        if (j-k)*.01>.5 and k>3 and j<len(q)-3:cuts.append((k*.01+.2,j*.01-.2))
        k=max(j,k+1)
    keep=[];p=0
    for c0,c1 in cuts+[(len(s)/sr,None)]:
        g=s[int(p*sr):int(c0*sr)].copy();r=max(1,min(int(.006*sr),len(g)//2));g[:r]*=np.linspace(0,1,r);g[-r:]*=np.linspace(1,0,r);keep.append(g);p=c1
    s=np.concatenate(keep);s*=.13/np.sqrt(np.mean(s[np.abs(s)>.01]**2));sf.write('/tmp/l/_a.wav',np.clip(s,-1,1),sr)
    subprocess.run(f'ffmpeg -v error -y -i /tmp/l/_a.wav -af atempo={T},aresample={SR} /tmp/l/_b.wav',shell=True,check=True);v,_=sf.read('/tmp/l/_b.wav');f_=int(.05*SR);v[-f_:]*=np.linspace(1,0,f_)
    new=lambda u:t+((u-a)-sum(min(max(u-a-c0,0),c1-c0) for c0,c1 in cuts))/T
    # captions: split at sentence marks; each part gets its words' times by share of letters
    ws=w;tot=sum(len(k_[0]) for k_ in ws);parts=[p_ for p_ in re.split(r'(?<=[.!?,]\*)\s|(?<=[.!?,])\s',c) if p_];L=[len(p_) for p_ in parts];acc=0;st=0
    for pi,p_ in enumerate(parts):
        acc+=L[pi];k=st;ll=0;tg=acc/sum(L)*tot;cum=sum(len(k_[0]) for k_ in ws[:st])
        while k<len(ws) and (cum<tg-1.5 or k==st):cum+=len(ws[k][0]);k+=1
        if pi==len(parts)-1:k=len(ws)
        if k<=st:seg[-1][2]+=' '+p_;continue
        seg.append([round(new(ws[st][1]),2),round(new(ws[k-1][2]),2),p_]);st=min(k,len(ws)-1) if pi<len(parts)-1 else k
    LN.append([round(t+.05,2),round(t+len(v)/SR-.12,2)]);gap={6:.35,7:.9,8:.12}.get(i,.16);out+=[v,np.zeros(int(gap*SR))];t+=(len(v)+int(gap*SR))/SR
v=np.concatenate(out+[np.zeros(int(1.0*SR))]);sf.write('/tmp/l/engine/ep30/vo.wav',v,SR);json.dump(dict(lines=LN,segs=seg,end=len(v)/SR),open('/tmp/l/engine/ep30/lines.json','w'),ensure_ascii=False);print(len(v)/SR);print(seg)
