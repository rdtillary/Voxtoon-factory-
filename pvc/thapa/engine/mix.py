import numpy as np,json,subprocess
A='/home/user/w/army/blender/army/';SR=48000
T=json.load(open('../web4/timing.json'));L=T['lines'];tot=T['total'];N=int(tot*SR)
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
loop('wind_01',0,s(2),-24,.1);put('ping_01',.02,-9);put('boom_01',.0,-8,.6,fo=1);put('clank_01',s(2)+.12,-15);put('whoosh_03',s(2)+.1,-10);put('riser_01',s(2,.5)-1.5,-9);put('boom_02',s(2,.5),-3);put('whoosh_01',s(2,.5)-.12,-6);put('ping_01',s(2,.5)+.1,-9);put('heart_01',s(2,.7),-8);put('heart_02',s(2,.7)+.38,-9)
# who
put('whoosh_02',s(3)-.25,-12);loop('flagflap_01',s(3),s(4)-.1,-20)
put('boom_01',s(4)-.08,-4,.7,fo=.9);loop('wind_01',s(4)-.2,s(6),-15);loop('drone_low_01',s(5)-.2,s(6)+.1,-14);put('clank_02',s(5,.4),-15)
# wave
for k,q in enumerate(np.arange(s(6)-.05,s(7)-.1,.9)):put(f'burst_0{k%3+1}',q,-12,b=1.0,pan=(-.4,.4)[k%2])
boom(s(6)-.1+.35,-6);boom(s(6)+.9,-8)
t=s(6);i=0
while t<s(7)-.1:put(f'boot_0{i%6+1}',t,-12,pan=(-.4,.4)[i%2]);t+=.13;i+=1
put('radio_01',s(7)-.1,-12,b=max(.8,s(8)-s(7)));boom(s(7)+.15,-9);boom(s(7)+.8,-10)
loop('blaze_01',s(6),s(11),-20);put('radio_02',s(8)-.05,-20,b=.5);boom(s(8)+.3,-7);put('boom_02',s(8,.5),-4);put('burst_02',s(8,.45),-18,b=.7)
# two attacks
for i0,f0,f1 in((9,0,.24),(9,.5,.76)):
    a0,b0=s(i0,f0),s(i0,f1);put('burst_01',a0-.05,-9,b=max(.5,b0-a0),pan=-.3);put('gun_02',a0+.15,-12,b=.6,pan=.4);put('gun_01',a0+.35,-13,b=.6)
    boom(b0+.12,-1);boom(b0+.42,-6)
# tanks, no bullets
loop('tank_01',s(10)-.4,s(10,.4)+.1,-6,.25);boom(s(10)-.1+.5,-1);put('whoosh_04',s(10,.4)-.15,-10);put('clank_03',s(10,.4)+.3,-6);put('clank_04',s(10,.4)+.75,-9);loop('wind_01',s(10,.5),s(12)-.2,-17)
loop('drone_low_01',s(11)-.2,s(12)-.1,-13);[put(f'heart_0{k%2+1}',s(11)+.1+k*.42,-5) for k in range(5)];put('ping_01',s(11,.55),-5,1.2);put('clank_01',s(11,.52),-11);put('riser_01',s(12)-1.6,-8)
boom(s(12)-.02,-3);loop('blaze_01',s(12)-.1,s(13)-.2,-16);h=s(12,.48);boom(h+.15,-4);boom(h+.6,-5)
t=h;i=0
while t<s(13)-.25:put(f'boot_0{i%6+1}',t,-9,pan=(-.3,.3)[i%2]);t+=.12;i+=1
put('burst_03',h+.1,-13,b=1.2,pan=.4);e=s(13)-.35;put('boom_01',e,-2,.55,fo=1.2)
# silence, loss
loop('wind_01',s(13)-.4,s(15)-.1,-13,.5);loop('flagflap_02',s(14),s(15)-.1,-22);put('boom_02',s(14)-.05,-10,.7,fo=1);put('ping_01',s(14,.45),-12);put('ping_01',s(15)-.1,-15,.8);put('heart_01',s(16,.55),-7);put('heart_02',s(16,.55)+.4,-8);put('whoosh_02',s(16,.58)-.15,-12)
# letter
loop('storm_01',s(17)-.2,s(17,.56),-22,.3);put('whoosh_03',s(17,.56)-.15,-10);loop('wind_01',s(17,.56),s(18)-.1,-15,.15);put('breath_01',s(18)-.35,-18,b=.9);put('heart_01',s(18,.3),-8);put('heart_02',s(18,.3)+.42,-9)
# home
put('riser_01',s(19)-1.45,-13);put('boom_02',s(19)-.08,-10);put('clank_01',s(19)-.05,-18);put('whoosh_01',s(19)-.2,-10);put('ping_01',s(19,.55),-12);loop('blaze_01',s(20)-.1,s(21)-.1,-22);put('ping_01',s(20)+.1,-15,1.1);put('ping_01',s(21,.85),-9,.9)
e=s(21,1)+.35;loop('flagflap_02',e,e+4.2,-23);put('whoosh_02',e-.3,-13);put('boom_01',e+.1,-6,.6,fo=1);put('boom_02',e+1.8,-12,.8);put('ping_01',e+.75,-15)
hit=s(13)-.35
# music: tense for the fight, sad for the ending
def best(f,d,want):
    x=rd(A+'music/'+f);h=SR//2;E=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);n=int(d*2);sc=[np.corrcoef(E[i:i+n],np.interp(np.linspace(0,1,n),*want))[0,1]+E[i:i+n].mean()*4 for i in range(len(E)-n)];o=int(np.argmax(sc))*h;print(f,'from',o/SR,'s');return x[o:]
def lay(x,a,b,g,fi,fo):
    n=int((b-a)*SR);y=x[:n].copy();y/=np.sqrt((y**2).mean())+1e-9;p=int(fi*SR);y[:p]*=np.linspace(0,1,p)[:,None];p=int(fo*SR);y[-p:]*=np.linspace(1,0,p)[:,None];i=int(a*SR);y=y[:N-i];mu[i:i+len(y)]+=y*g
ta=best('tension/beginning-of-conflict.m4a',hit,([0,.1,.13,.3,.36,1],[.8,.8,.3,.4,.8,1]));lay(ta,0,hit+.05,.075,.02,.06)
sa=best('sad/after-the-end.m4a',s(19)-s(13),([0,.6,1],[.4,.6,.8]));lay(sa,s(13)-.1,s(19)+.1,.07,.8,.5)
ho=best('hope/emotional-blockbuster-2.m4a',tot-s(19),([0,.5,1],[.6,.9,1]));lay(ho,s(19)-.25,tot,.075,.3,1.6)
dip=np.ones(N)
for a,b,g in((s(3)-.1,s(5),.55),(s(11)-.1,s(12)-.05,.55),(s(18)-.1,s(18,1),.45)):dip[int(a*SR):int(b*SR)]=g
k=int(.15*SR);dip=np.convolve(dip,np.ones(k)/k,'same');mu*=dip[:,None]
vo=rd('vo.wav')[:N];vo=np.pad(vo,((0,N-len(vo)),(0,0)));v=np.sqrt((vo**2).mean());vv=vo[abs(vo[:,0])>.02];print('vo rms',20*np.log10(np.sqrt((vv**2).mean())))
en=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.62*np.clip(en/.06,0,1);kk=int(.08*SR);duck=np.convolve(duck,np.ones(kk)/kk,'same')
fx=np.tanh(fx*.62);dfx=1-.6*np.clip(en/.06,0,1)
x=vo*1.0+fx*(dfx*.36)[:,None]+mu*duck[:,None]*.95
x[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
for nm,y in(('mix',x),('bed',x-vo)):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=11' if nm=='mix' else 'anull','-ar','48000',nm+'.wav'],input=y.astype(np.float32).tobytes())
bd=x-vo;W=SR//2
print('voice minus bed dB while speaking:',[int(round(20*np.log10((np.sqrt((vo[int(a*SR):int(b*SR)]**2).mean())+1e-6)/(np.sqrt((bd[int(a*SR):int(b*SR)]**2).mean())+1e-6)))) for a,b in L])
