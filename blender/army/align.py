"""Time every caption phrase in a non-stop narration, and shorten pauses that are too long.
python align.py stories/NAME MODEL_DIR [take.wav] -> vo/one.wav + vo/align.json (start and end of each "|" phrase of "say")
MODEL_DIR: sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8 (GitHub release of k2-fsa/sherpa-onnx)."""
import sys,os,re,json,glob,yaml,numpy as np,soundfile as sf,onnxruntime as ort
d,M=sys.argv[1:3];S=yaml.safe_load(open(d+'/story.yaml'));V=S.get('voice',{});f=sys.argv[3] if len(sys.argv)>3 else d+'/vo/full1.wav'
ROMAN=dict(line.split() for line in open(os.path.dirname(os.path.abspath(__file__))+'/roman.txt',encoding='utf8') if line.strip())   # english word -> how it sounds in Hindi letters
tok={};[tok.__setitem__(l.rstrip('\n').rsplit(' ',1)[0],int(l.rsplit(' ',1)[1])) for l in open(M+'/tokens.txt',encoding='utf8')]
blank=0
# The model knows 1600 languages and may hear Hindi and write it half in Devanagari, half in Urdu: both spellings of a sound count together.
URDU={'क':'ک','ख':'ک','ग':'گ','घ':'گ','च':'چ','छ':'چ','ज':'جزذظض','झ':'ج','ट':'ٹ','ठ':'ٹ','ड':'ڈڑ','ढ':'ڈڑ','त':'تط','थ':'ت','द':'د','ध':'د','न':'ن','ण':'ن','प':'پ','फ':'پف','ब':'ب','भ':'ب','म':'م','य':'یئ','र':'ر','ल':'ل','व':'و','श':'ش','ष':'ش','स':'سصث','ह':'ہحھه','ा':'اآع','आ':'آا','अ':'اع','ी':'ی','ई':'یئ','इ':'ای','े':'ےی','ए':'اے','ै':'ےی','ऐ':'ا','ो':'و','ओ':'او','ौ':'و','औ':'ا','ू':'و','उ':'ا','ऊ':'او','ं':'ںن','ँ':'ں'}
def spell(w):
    w=re.sub(r'[।,.!?…]','',w);w=ROMAN.get(w.lower(),w);assert not re.search('[A-Za-z0-9]',w),f'add "{w}" to roman.txt'
    return [tok[c] for c in w if c in tok]
P=[];T=[];own=[]      # phrases, tokens, phrase of each token
for i,l in enumerate(S['lines']):
    say,cap=l['say'].split('|'),l['cap'].split('|');assert len(say)==len(cap),(i+1,len(say),len(cap))
    for s,c in zip(say,cap):
        for w in s.split():
            for t in spell(w):T.append(t);own.append(len(P))
            if ' ' in tok:T.append(tok[' ']);own.append(-1)
        P.append(dict(line=i+1,cap=c,say=s))
T=T[:-1] if own[-1]<0 else T;own=own[:len(T)]
x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);n16=int(len(x)/sr*16000);y=np.interp(np.arange(n16)/16000,np.arange(len(x))/sr,np.convolve(x,np.ones(2)/2,'same')).astype(np.float32)
o=ort.SessionOptions();o.intra_op_num_threads=os.cpu_count();net=ort.InferenceSession(M+'/model.int8.onnx',o);W,Q=20*16000,2*16000;LP=[];pos=0      # 20 s windows with 2 s of context on both sides
while pos<len(y):
    if len(y)-pos<W*1.6:W=len(y)-pos      # a short last window is heard badly, so it joins the one before
    a=max(0,pos-Q);z=min(len(y),pos+W+Q);c=y[a:z];c=(c-c.mean())/(c.std()+1e-7);r=net.run(None,{net.get_inputs()[0].name:c[None]})[0][0];r=r-r.max(1,keepdims=True);r=r-np.log(np.exp(r).sum(1,keepdims=True));R=np.exp(r);r=R.copy()
    for h,u in URDU.items():
        if h in tok:r[:,tok[h]]=R[:,tok[h]]+sum(R[:,tok[c]] for c in u if c in tok)
    r=np.log(r+1e-9);PB=1-R[:,blank]-(R[:,tok[' ']] if ' ' in tok else 0);r=np.c_[r,np.log(PB+1e-9)]      # last column: how surely any letter is heard here
    k0=round((pos-a)/320);k1=k0+round((min(pos+W,len(y))-pos)/320);LP.append(r[k0:k1]);pos+=W
LP=np.concatenate(LP);N=len(LP);st=[blank]
for t in T:st+=[t,blank]
st=np.array(st);K=len(st);D=np.full(K,-1e18);D[0]=LP[0,blank];D[1]=LP[0,st[1]];B=np.zeros((N,K),np.int8);can=np.zeros(K,bool);can[3::2]=st[3::2]!=st[1:-2:2]
for n in range(1,N):
    a=D;b=np.r_[-1e18,D[:-1]];c=np.where(can,np.r_[-1e18,-1e18,D[:-2]],-1e18);A=np.stack([a,b,c]);B[n]=A.argmax(0);D=A.max(0)+LP[n,st]
k=K-1 if D[-1]>D[-2] else K-2;path=np.zeros(N,int)
for n in range(N-1,-1,-1):path[n]=k;k-=int(B[n,k])
tm=np.full((len(T),2),np.nan);score=[]
for j in range(len(T)):q=np.where(path==2*j+1)[0];tm[j]=q[0]*.02,(q[-1]+1)*.02;score.append((LP[q,T[j]]-LP[q,-1]).max())
own=np.array(own);score=np.array(score)
for i,p in enumerate(P):q=own==i;p['a'],p['b'],p['ok']=float(tm[q][0,0]),float(tm[q][-1,1]),round(float(np.minimum(np.exp(score[q]),1).mean()),2)
# pauses: silence is kept as recorded up to a limit, longer when a sentence ends, longest where the story asks (pause:)
STOP,COMMA=V.get('stop',.40),V.get('comma',.18)      # longest pause kept after a sentence / a comma (story.yaml, voice:)
h=int(.01*sr);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);q=np.convolve(e,np.ones(3)/3,'same')<.03*np.percentile(e,99);cut=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]:j+=1
    if j-i>=8:
        a,z=i*.01,j*.01;m=(a+z)/2;nx=min(range(len(P)),key=lambda k:abs(P[k]['a']-z));pr=P[nx-1] if nx else P[0];near=abs(P[nx]['a']-z)<.35;ln=S['lines'][pr['line']-1];end=near and nx and P[nx]['line']!=pr['line']
        lim=max(ln.get('pause',0),STOP if pr['say'].rstrip()[-1] in '।.!?' else COMMA+.02) if end else .32 if near and nx and pr['say'].rstrip()[-1] in '।.!?' else COMMA if near and nx and pr['say'].rstrip()[-1]==',' else .10
        if a<.05:lim=.03
        if end and ln.get('pause',0)>z-a+.02:cut.append((m,m,z-a,ln['pause'],pr['cap']))      # a wished pause (real photo): add silence
        elif z-a>lim:cut.append((a+lim/2,z-lim/2,z-a,lim,pr['cap'] if near else '(inside) '+min(P,key=lambda p:abs((p['a']+p['b'])/2-m))['cap']))
    i=max(j,i+1)
out=[];p0=0;add=lambda c:max(c[3]-c[2],0);r=int(.008*sr);keep=[]
for c in cut+[(len(x)/sr,0,0,0)]:
    a,z=c[:2]
    s=x[int(p0*sr):int(a*sr)].copy();keep.append((p0,a))
    if len(out) and len(s)>r:o_=out[-1];o_[-r:]=o_[-r:]*np.linspace(1,0,r)+s[:r]*np.linspace(0,1,r);s=s[r:]
    out.append(s);p0=z
    if add(c):out.append(np.zeros(int(add(c)*sr)))
one=np.concatenate(out);sf.write(d+'/vo/one.wav',one,sr,subtype='PCM_16')
def new(t):return t-sum(min(max(t-c[0],0),c[1]-c[0]) for c in cut)+sum(add(c)-(.016 if add(c) else .008) for c in cut if t>c[1])
for p in P:p['a'],p['b']=round(new(p['a']),3),round(new(p['b']),3)
json.dump(dict(sec=len(one)/sr,phrases=P),open(d+'/vo/align.json','w'),ensure_ascii=False,indent=1)
for p in P:print(f"{p['line']:2d} {p['a']:6.2f}-{p['b']:6.2f} {p['ok']:.2f} {p['cap']}")
print(f'{len(x)/sr:.1f} s recorded, {len(one)/sr:.1f} s after adjusting {len(cut)} pauses');[print(f'  {l:.2f} -> {m:.2f} s after {c}') for a,z,l,m,c in cut if l>.3]
