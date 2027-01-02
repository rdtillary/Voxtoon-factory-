# align2.py: word times of a known Hindi text. The model writes what it hears in Hindi or in Urdu letters, so both are summed per sound; short vowels may be missing.
import glob,re,numpy as np,soundfile as sf,onnxruntime as ort
M=glob.glob('/tmp/asr/*300M*')[0];tok={}
for l in open(M+'/tokens.txt',encoding='utf8'):a,b=l.rstrip('\n').rsplit(' ',1);tok[a]=int(b)
inv={v:k for k,v in tok.items()};o=ort.SessionOptions();o.intra_op_num_threads=2;net=ort.InferenceSession(M+'/model.int8.onnx',o);INP=net.get_inputs()[0].name
G={}                                                # letter -> letters that may stand for it
def g(a,b):
    for c in a:G[c]=set(a+b)
g('क','کقक़');g('ख','کخक');g('ग','گغ');g('घ','گग');g('च','چ');g('छ','چच');g('ज','جزذظض');g('झ','جज');g('टत','ٹتط');g('ठथ','ٹتتط');g('डद','ڈدر');g('ढध','ڈد');g('णनङञ','نںण');g('प','پ');g('फ','پف');g('ब','ب');g('भ','ب');g('म','م');g('य','یيے');g('र','رڑ');g('ड','ڈڑरر');g('ढ','ڈڑ');g('ल','ل');g('व','و');g('शषस','سشصثس');g('ह','ہھهح');g('ंँ','نںनम')
g('अ','اعآ');g('आा','اآعہ');g('इिईीएेऐै','یےيئِعا');g('उुऊूओोऔौऑॉ','وؤُا');g('ऋृ','رर')
H=set('खघछझठथफभढध');OPT=set('िुअंँइउेैृ')
def toks(w):
    out=[]
    for ch in re.sub(r'[।,.!?\-़्]','',w):
        if ch not in G:
            if ch in tok:out.append(([tok[ch]],True))
            continue
        ids=sorted({tok[c] for c in G[ch]|{ch} if c in tok})
        if ids:out.append((ids,ch in OPT))
        if ch in H:
            h=[tok[c] for c in 'ھہه' if c in tok]
            if h:out.append((h,True))
    return out
def emit(c):
    n=len(c);o=[];i=0
    while i<n:
        if n-i<=14*16000:j=n
        else:
            k=np.arange(i+8*16000,i+14*16000,320);e=[np.abs(c[u-1600:u+1600]).mean() for u in k];j=int(k[int(np.argmin(e))])
        x=c[i:j];x=(x-x.mean())/(x.std()+1e-7);q=net.run(None,{INP:x[None].astype(np.float32)})[0][0];w=round((j-i)/320);o.append(q[:w] if len(q)>=w else np.concatenate([q,np.repeat(q[-1:],w-len(q),0)]));i=j
    r=np.concatenate(o);r=r-r.max(1,keepdims=True);return np.exp(r-np.log(np.exp(r).sum(1,keepdims=True)))
def run(f,say):
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);n=int(len(x)/sr*16000);y=np.interp(np.arange(n)/16000,np.arange(len(x))/sr,np.convolve(x,np.ones(2)/2,'same')).astype(np.float32);R=emit(y)
    W=say.split();T=[];own=[];opt=[]
    for i,w in enumerate(W):
        a=toks(w)
        for ids,p in a:T.append(ids);own.append(i);opt.append(p)
        if i<len(W)-1:T.append([tok[' ']]);own.append(-1);opt.append(True)
    K=2*len(T)+1;N=len(R);E=np.zeros((N,K));E[:,0::2]=R[:,:1]
    for j,ids in enumerate(T):E[:,2*j+1]=R[:,ids].sum(1)
    E=np.log(E+1e-5);opt=np.array(opt);J=len(T);pen=-.15
    ok=np.zeros((4,K),bool)                       # jump 2,3,4,5 back
    for j in range(J):
        s=2*j+1
        if j>=1:ok[0,s]=T[j]!=T[j-1]
        if j>=1 and opt[j-1]:ok[1,s]=True;ok[2,s]=j>=2
        if j>=2 and opt[j-1] and opt[j-2]:ok[3,s]=True
    D=np.full(K,-1e18);D[0]=E[0,0];D[1]=E[0,1];B=np.zeros((N,K),np.int8);NI=-1e18
    def sh(d,k):return np.r_[np.full(k,NI),d[:-k]]
    for k in range(1,N):
        A=np.stack([D,sh(D,1)]+[np.where(ok[q],sh(D,q+2)+(pen if q else 0),NI) for q in range(4)]);B[k]=A.argmax(0);D=A.max(0)+E[k]
    k=K-1 if D[-1]>D[-2] else K-2;score=float(max(D[-1],D[-2])/N);P=np.zeros(N,int)
    for j in range(N-1,-1,-1):P[j]=k;k-=int(B[j,k])
    at={}
    for fr,s in enumerate(P):
        if s%2:at.setdefault(own[(s-1)//2],[]).append(fr)
    out=[];last=0
    for i,w in enumerate(W):
        q=at.get(i)
        if q:out.append([w,round(q[0]*.02,2),round((q[-1]+1)*.02,2)]);last=out[-1][2]
        else:out.append([w,last,round(last+.04,2)])
    gr=R.argmax(1);tx=''.join(inv[c] for i,c in enumerate(gr) if c and (i==0 or gr[i-1]!=c));return dict(score=round(score,3),words=out,heard=tx,dur=len(x)/sr)
