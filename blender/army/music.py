"""Real background music under a story (public domain, CC0): blender/army/music/{tension,sad,hope}/*.
Two pieces per reel: one for the danger, then, from the first 'hope' line on, one for the rescue. The story's name picks them, so a reel always keeps its music
and neighbours in stories/ORDER.txt never share one."""
import os,glob,subprocess
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
def load(f,SR):
    # room for the voice: no deep rumble, a wide dip where words are understood
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=45,equalizer=f=2200:t=q:w=.7:g=-5','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(float).reshape(-1,2).T
def part(x,sec,SR,calm):
    """the stretch to use: past a quiet beginning, not into the ending, and even in loudness"""
    h=SR//2;e=np.array([np.sqrt((x[:,i:i+h]**2).mean())+1e-6 for i in range(0,x.shape[1]-h,h)]);db=20*np.log10(e);k=int(sec*2)+4
    if len(db)<=k+8:o=0
    else:
        med=np.median(db);c=[(abs(np.median(db[i:i+k])-med-(0 if calm else 1.5))+db[i:i+k].std()+max(0,med-3-db[i:i+4].mean()),i) for i in range(0,len(db)-k-6)];o=min(c)[1]
    y=x[:,o*h:o*h+int(sec*SR)]
    while y.shape[1]<int(sec*SR):      # a short piece starts again, over a second of its own end
        f=SR;u=np.linspace(0,1,f);m=x[:,:max(f*2,x.shape[1])];y=np.concatenate([y[:,:-f],y[:,-f:]*(1-u)+m[:,:f]*u,m[:,f:]],1)
    return y[:,:int(sec*SR)]
def level(y,SR):
    """evens out loud and quiet passages slowly, so that the music neither jumps up nor disappears"""
    h=SR//4;e=np.sqrt(np.array([(y[:,i:i+h]**2).mean() for i in range(0,y.shape[1],h)])+1e-9);e=np.convolve(np.pad(e,8,mode='edge'),np.hanning(17)/np.hanning(17).sum(),'valid')
    g=np.clip((np.median(e)/e)**.6,.4,2.2);return y*np.interp(np.arange(y.shape[1]),np.arange(len(g))*h+h/2,g)/np.median(e)
def files(kind):return sorted(f for f in glob.glob(f'{H}/music/{kind}/*') if f.rsplit('.',1)[-1] in('mp3','ogg','flac','m4a'))
def choose(name,moods):
    order=[l.split()[0] for l in open(H+'/stories/ORDER.txt') if l.strip()];i=order.index(name) if name in order else sum(map(ord,name))
    a=files('sad') if moods.count('sad')>=3 and files('sad') else files('tension');b=files('hope')
    return (a[i%len(a)],b[i%len(b)]) if a and b else None
def score(S,LN,FPS,n,SR,key):
    """stereo music of n samples, or None when there are no files. key = name of the story's folder"""
    mo=[s.get('mood','dark') for s in S['lines']];o=S.get('music') or choose(key,mo)
    if not o:return None
    o=[f if os.path.isabs(f) else f'{H}/music/{f}' for f in o];x=2.4;T=n/SR
    late=[i for i,m in enumerate(mo) if m in('hope','call') and i>=len(mo)*.4];t=LN[late[0]]['f0']/FPS if late else T
    out=np.zeros((2,n));print('music:',*[os.path.basename(f) for f in o],'change at',round(t,1))
    for f,a,b in((o[0],0,min(T,t+x/2)),(o[1],max(0,t-x/2),T)):
        if b-a<1:continue
        y=level(part(load(f,SR),b-a,SR,f==o[1]),SR);m=y.shape[1];q=int(x*SR);u=np.sin(np.linspace(0,np.pi/2,q))
        if a>0:y[:,:q]*=u
        else:y[:,:SR//5]*=np.linspace(0,1,SR//5)
        if b<T:y[:,-q:]*=u[::-1]
        else:y[:,-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR))**1.5
        s=int(a*SR);m=min(m,n-s);out[:,s:s+m]+=y[:,:m]
    return out
