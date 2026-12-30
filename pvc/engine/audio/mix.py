import numpy as np,json,subprocess
A='/home/user/w/army/blender/army/';SR=48000
T=json.load(open('../web/timing.json'));L=T['lines'];tot=T['total'];N=int(tot*SR)
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
s=lambda i,f=0:L[i-1][0]+(L[i-1][1]-L[i-1][0])*f
fx=np.zeros((N,2));mu=np.zeros((N,2));C={}
def m(n):
    if n not in C:x=rd(A+'masters/'+n+'.wav');C[n]=x/abs(x).max()
    return C[n]
def put(n,t,db=0,rate=1,a=None,b=None,pan=0,fo=.15,buf=None):
    x=m(n);x=x[int((a or 0)*SR):int(b*SR) if b else None]
    if rate!=1:q=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    x=x.copy();k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k)[:,None];x*=10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)])
    i=int(t*SR);j=max(0,-i);i=max(0,i);x=x[j:][:N-i];fx[i:i+len(x)]+=x
def loop(n,a,b,db,f=.4):
    x=m(n);k=int((b-a)*SR);y=np.resize(x,(k,2)).copy();q=int(f*SR);y[:q]*=np.linspace(0,1,q)[:,None];y[-q:]*=np.linspace(1,0,q)[:,None];i=int(a*SR);y=y[:N-i];fx[i:i+len(y)]+=y*10**(db/20)
def boom(t,db=0):put('boom_01',t,db+2);put('boom_02',t+.02,db,1.35);put('boom_01',t,db-1,.62,fo=.8)
# hook
loop('blaze_01',0,s(3)-.15,-17,.1);loop('wind_01',0,s(3)-.15,-22,.1);boom(.12,-4);boom(1.0,-9);put('burst_01',.3,-15,pan=.5);put('burst_02',1.7,-17,pan=-.5);boom(s(2)+.25,-8);put('burst_03',s(2)+.9,-16,pan=.4)
put('whoosh_01',s(2,.5)-.12,-8);put('heart_01',s(2,.62),-6);put('heart_02',s(2,.62)+.38,-7)
# 24 saal, interview
put('whoosh_03',s(3)-.3,-9);loop('flagflap_01',s(3),s(4)-.1,-22);put('whoosh_02',s(4)-.25,-12);put('whoosh_04',s(4,.5)-.2,-14);put('whoosh_01',s(5)-.2,-8);put('ping_01',s(5)+.12,-7);put('boom_02',s(5)+.1,-9)
# Kargil
put('boom_01',s(6)-.08,-3,.7,fo=.9);loop('wind_01',s(6)-.2,s(8),-15);loop('drone_low_01',s(6)-.1,s(8),-17)
t=s(7);i=0
while t<s(8)-.2:put(f'boot_0{i%6+1}',t,-15,pan=(-.3,.3)[i%2]);t+=.33;i+=1
for k,q in enumerate(np.arange(s(8)-.05,s(9)-.1,.95)):put(f'burst_0{k%3+1}',q,-9 if k<2 else -11,1.0,b=1.1)
for q in(.7,1.9):put('gun_02',s(8)+q,-18,pan=-.6)
t=s(9)-.05;i=0
while t<s(10)-.15:put(f'boot_0{i%6+1}',t,-9);t+=.19;i+=1
put('whoosh_02',s(9)-.2,-9);boom(s(9)+.25,-10);boom(s(9)+.9,-11);put('burst_01',s(9)+.4,-16,pan=.5)
b1=s(10)-.12+1.12;b2=s(10,.52)-.12+.95
put('burst_02',s(10),-13,b=.95);put('whoosh_03',b1-.45,-9);boom(b1,-2);put('burst_03',b1+.62,-14,b=.7);put('whoosh_01',b2-.45,-9);boom(b2,-2);loop('blaze_01',b1,s(13)-.2,-19)
h1=s(11,.38);h2=s(11,.635)
for h in(h1,h2):put('gun_01',h-.04,-2,b=.9);put('boom_02',h,-4,.8);put('clank_01',h+.03,-14)
put('breath_01',h1+.2,-17,b=1.0);put('ping_01',h2+.05,-15);put('heart_01',h2+.75,-7);put('heart_02',h2+1.1,-8)
put('whoosh_04',s(12)-.25,-5);boom(s(12)+.05,-5);boom(s(12)+.6,-8);put('burst_02',s(12)+.8,-15,pan=.4)
# fourth bunker
loop('drone_low_01',s(13)-.1,s(14)+.1,-13);put('burst_01',s(13)-.05,-17,b=.9);[put(f'heart_0{k%2+1}',s(13)+.15+k*.42,-4) for k in range(5)];put('clank_02',s(13,.62),-9);put('riser_01',s(14)-1.6,-8)
put('whoosh_01',s(14)+.02,-4);put('whoosh_03',s(14)+.35,-11,.7);hit=s(14,.78);put('gun_03',hit-.05,1,b=1.2);put('boom_01',hit,-2,.55,fo=1);put('ping_01',hit+.05,-6);put('clank_03',hit+.62,-6);put('clank_04',hit+.86,-13)
b4=s(15)-.05+1.03;put('riser_01',b4-1.0,-10,a=1.3);boom(b4,1);boom(b4+.35,-4);boom(b4+.75,-4);loop('blaze_01',b4,s(16)+.6,-15)
# after
loop('wind_01',s(16)-.4,s(17),-17,.6)
t=s(16,.6);i=0
while t<s(17)-.25:put(f'boot_0{i%6+1}',t,-15,pan=(-.4,.4)[i%2]);t+=.16;i+=1
put('ping_01',s(17)+.8,-12);loop('flagflap_02',s(18),s(18,1)+4.4,-24);e=s(18,1)+.35;put('whoosh_02',e-.3,-13);put('boom_01',e+.1,-6,.6,fo=1);put('boom_02',e+1.8,-12,.8);put('ping_01',e+.75,-15)
# music: tense for the fight, sad for the ending
def best(f,d,want):
    x=rd(A+'music/'+f);h=SR//2;E=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);n=int(d*2);sc=[np.corrcoef(E[i:i+n],np.interp(np.linspace(0,1,n),*want))[0,1]+E[i:i+n].mean()*4 for i in range(len(E)-n)];o=int(np.argmax(sc))*h;print(f,'from',o/SR,'s');return x[o:]
def lay(x,a,b,g,fi,fo):
    n=int((b-a)*SR);y=x[:n].copy();y/=np.sqrt((y**2).mean())+1e-9;p=int(fi*SR);y[:p]*=np.linspace(0,1,p)[:,None];p=int(fo*SR);y[-p:]*=np.linspace(1,0,p)[:,None];i=int(a*SR);y=y[:N-i];mu[i:i+len(y)]+=y*g
ta=best('tension/beginning-of-conflict.m4a',39.5,([0,.12,.16,.32,.36,1],[.9,.9,.3,.3,.7,1]));lay(ta,0,hit+.03,.075,.02,.05)
sa=best('sad/after-the-end.m4a',18,([0,.6,1],[.4,.7,1]));lay(sa,s(16)-.6,tot,.075,.8,1.6)
dip=np.ones(N);a,b=int((s(3)-.1)*SR),int(s(6)*SR);dip[a:b]=.55;a,b=int((s(13)-.1)*SR),int(s(14)*SR);dip[a:b]=.6;k=int(.15*SR);dip=np.convolve(dip,np.ones(k)/k,'same');mu*=dip[:,None]
vo=rd('vo.wav')[:N];vo=np.pad(vo,((0,N-len(vo)),(0,0)));v=np.sqrt((vo**2).mean());vv=vo[abs(vo[:,0])>.02];print('vo rms',20*np.log10(np.sqrt((vv**2).mean())))
en=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.62*np.clip(en/.06,0,1);kk=int(.08*SR);duck=np.convolve(duck,np.ones(kk)/kk,'same')
fx=np.tanh(fx*.62);dfx=1-.6*np.clip(en/.06,0,1)
x=vo*1.0+fx*(dfx*.46)[:,None]+mu*duck[:,None]*.95
x[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
for nm,y in(('mix',x),('bed',x-vo)):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=11' if nm=='mix' else 'anull','-ar','48000',nm+'.wav'],input=y.astype(np.float32).tobytes())
bd=x-vo;W=SR//2
print('voice minus bed dB while speaking:',[int(round(20*np.log10((np.sqrt((vo[int(a*SR):int(b*SR)]**2).mean())+1e-6)/(np.sqrt((bd[int(a*SR):int(b*SR)]**2).mean())+1e-6)))) for a,b in L])
