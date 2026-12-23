"""python pitch.py DIR -> median voice pitch and level per line, to see that one narrator speaks throughout"""
import sys,glob,soundfile as sf,numpy as np
R=[]
for f in sorted(glob.glob(sys.argv[1]+'/L*.wav')):
    x,sr=sf.read(f);n=int(sr*.05);p=[]
    for a in range(0,len(x)-n,n//2):
        w=x[a:a+n]*np.hanning(n)
        if np.abs(w).max()<.05:continue
        c=np.correlate(w,w,'full')[n-1:];lo,hi=sr//260,sr//70;l=np.argmax(c[lo:hi])+lo
        if c[l]>.5*c[0]:p.append(sr/l)
    R.append((int(np.median(p)),round(20*np.log10(np.sqrt((x**2).mean())),1)))
print('pitch Hz',[a for a,_ in R],'\nlevel dB',[b for _,b in R])
