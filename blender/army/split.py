"""Cut a one-take narration into lines: python split.py stories/NAME [vo/full1.wav] -> stories/NAME/vo/LNN.wav
Picks the pauses that fit the length of the text of each line best (dynamic programming), long pauses first."""
import sys,re,yaml,numpy as np,soundfile as sf
d=sys.argv[1];f=sys.argv[2] if len(sys.argv)>2 else d+'/vo/full1.wav';L=yaml.safe_load(open(d+'/story.yaml'))['lines'];x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1)
h=int(.01*sr);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);q=np.convolve(e,np.ones(3)/3,'same')<.02*np.percentile(e,99);sil=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]:j+=1
    if j-i>=12 and i>20 and j<len(q)-20:sil.append((i*.01,j*.01))
    i=max(j,i+1)
def size(s):   # rough spoken length: syllable signs, latin words and pauses
    return sum(1. for c in s if '\u0905'<=c<='\u0939' or '\u0958'<=c<='\u095f')-.6*s.count('\u094d')+.55*len(re.findall('[A-Za-z]',s))+2.2*len(re.findall(r'[।,.!?]+',s))
w=np.array([size(l['say']) for l in L]);T=len(x)/sr;w=w/w.sum()*T;n=len(L);P=[(0.,0.)]+sil+[(T,T)];m=len(P);C=np.full((n+1,m),1e9);B=np.zeros((n+1,m),int);C[0,0]=0
for k in range(1,n+1):
    for b in range(k,m):
        if (b==m-1)!=(k==n):continue
        for a in range(k-1,b):
            if C[k-1,a]>=1e9:continue
            t=P[b][0]-P[a][1];c=C[k-1,a]+(np.log(max(t,.1)/w[k-1])/.28)**2-(min(P[b][1]-P[b][0],1.)*6 if b<m-1 else 0)
            if c<C[k,b]:C[k,b]=c;B[k,b]=a
b=m-1;cut=[b]
for k in range(n,0,-1):b=B[k,b];cut.append(b)
cut=cut[::-1]
for k in range(n):
    a=max(0,P[cut[k]][1]-.05);z=min(T,P[cut[k+1]][0]+.08);y=x[int(a*sr):int(z*sr)].copy();r=int(.01*sr);y[:r]*=np.linspace(0,1,r);y[-r:]*=np.linspace(1,0,r);sf.write(f'{d}/vo/L{k+1:02d}.wav',y,sr,subtype='PCM_16');print(f'L{k+1:02d} {a:6.2f}-{z:6.2f} {z-a:5.2f}s (guess {w[k]:.1f}) pause after {P[cut[k+1]][1]-P[cut[k+1]][0]:.2f}')
