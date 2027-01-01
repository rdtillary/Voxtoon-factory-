import sys,numpy as np,soundfile as sf
al=open('/tmp/v/al.py').read();exec(al[:al.index("L=yaml.safe_load")].replace("D='/home","D_='/home"))
x,sr=sf.read('/home/user/voxtoon-factory-/voice_jobs/galti-dost/take1/L01.wav');print(sr,len(x)/sr,x.ndim);n=int(len(x)/sr*16000);import scipy.signal as S
def rs(mode):
    if mode=='interp':return np.interp(np.arange(n)/16000,np.arange(len(x))/sr,np.convolve(x,np.ones(2)/2,'same')).astype(np.float32)
    return S.resample_poly(x,2,3).astype(np.float32)
def f(c):q=net.run(None,{net.get_inputs()[0].name:c[None].astype(np.float32)})[0][0];g=q.argmax(1);return (g!=0).mean()
nz=np.random.default_rng(1).normal(0,1,16000*30)
for m in('interp','poly'):
    y=rs(m)
    for W in(5,8,12,20):
        for a in(10,30):
            s=y[a*16000:(a+W)*16000];z=(s-s.mean())/s.std();pad=np.zeros(8000)
            print(m,W,a,'raw %.2f norm %.2f x.5 %.2f pad %.2f noise %.2f'%(f(s),f(z),f(z*.5),f(np.r_[pad,z,pad]),f(z+.01*nz[:len(z)])))
