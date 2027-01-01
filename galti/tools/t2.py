import sys,numpy as np,soundfile as sf
al=open('/tmp/v/al.py').read();exec(al[:al.index("L=yaml.safe_load")].replace("D='/home","D_='/home"))
x,sr=sf.read('/home/user/voxtoon-factory-/voice_jobs/galti-dost/take1/L01.wav');n=int(len(x)/sr*16000);y=np.interp(np.arange(n)/16000,np.arange(len(x))/sr,x).astype(np.float32);inv={v:k for k,v in tok.items()}
for a,b in((0,9),(8,17),(20,28),(30,38)):
    s=y[a*16000:b*16000];z=(s-s.mean())/s.std();q=net.run(None,{net.get_inputs()[0].name:z[None]})[0][0];g=q.argmax(1);print(a,''.join(inv[k] for i,k in enumerate(g) if k and (i==0 or g[i-1]!=k)))
