# takecheck.py: what prep.py keeps of every take; the last 0.165 s of a take is junk and none of it may be kept
import sys,glob,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
src=open('/tmp/k/prep.py').read();a=src.index('def hf');b=src.index('return x,sr')+len('return x,sr');ns=dict(np=np,sf=sf,butter=butter,sosfiltfilt=sosfiltfilt);exec(src[a:b],ns)
sys.path.insert(0,'/tmp/k');import reels as Q;R=[]
for name in Q.P:
    for f in sorted(glob.glob(f'/tmp/w/me/voice_jobs/{name}/take1/L*.wav')):
        x,s=sf.read(f);y,_=ns['clean'](f);loud=np.abs(x)>.5;j=len(x)-int(.165*s)
        keep=len(y)-j   # samples of junk kept (negative = none)
        R.append((keep/s*1000,name,f[-7:],round(np.abs(x[j-120:j]).max(),3),round(np.abs(x[j:j+240]).max(),2),round(np.abs(y[-240:]).max(),3)))
R.sort(reverse=True);print(len(R),'takes; most junk kept (ms):');[print(*r) for r in R[:8]]
