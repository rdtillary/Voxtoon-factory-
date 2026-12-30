import numpy as np,wave,json,subprocess,re
SR=24000;B='/home/user/voxtoon-factory-/pvc/manoj/vo/Sadaltager-'
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
def env(x,n=480):return np.sqrt(np.convolve(x*x,np.ones(n)/n,'same'))
P={1:("MANOJ PANDEY KO|*GOLIYAN*|LAG CHUKI THI!",[5,3,5]),2:("AUR UNHONE|RUKNE SE...|*MANA* KAR DIYA!",[4,3,5]),3:("UMAR...|*24* SAAL",[2,4]),4:("SSB INTERVIEW MEIN|POOCHHA GAYA...|*ARMY KYUN*|JOIN KARNI HAI?",[7,4,4,5]),5:("*PARAM VIR CHAKRA*|JEETNA HAI, SIR!",[5,5]),6:("*KARGIL*~|1999",[3,6]),7:("RAAT KA ANDHERA...|*KHALUBAR* KI CHOTI",[6,6]),8:("UPAR SE DUSHMAN KI|*MACHINE GUN*~|BARAS RAHI THI!",[7,3,5]),9:("MANOJ...|*SABSE AAGE*|NIKAL PADE!",[2,4,4]),10:("PEHLA BUNKER|*SAAF!*|DOOSRA BUNKER|*SAAF!*",[4,1.4,4,1.4]),11:("TEESRE PE...|*KANDHE* MEIN GOLI!|*PAIR* MEIN GOLI!",[3,5,4]),12:("PAR MANOJ~|*NAHI RUKE!*",[3,4]),13:("CHAUTHA BUNKER...|HAATH MEIN *GRENADE*",[4,5]),14:("GRENADE PHENKA...|AUR TABHI...|*MAATHE* PAR|GOLI LAGI",[4,3,3,4]),15:("PAR CHAUTHA BUNKER~|*TABAAH*|HO CHUKA THA!",[5,3,4]),16:("UNKE AAKHRI SHABD...|*\"NA CHHODNU!\"*|YAANI...|UNHE *CHHODNA MAT!*",[6,3,2,5]),17:("AUR WOH~|*PARAM VIR CHAKRA*~|JO UNHONE|*INTERVIEW* MEIN|MAANGA THA...",[2,5,3,4,4]),18:("UNHE *MILA*|PAR LENE...|UNKE *PITA* AAYE",[4,3,5])}
one=rd(B+'1/full.wav');PICK={14:(34.3,38.12),16:(41.32,46.62)}
TEMPO={3:1.0,5:1.04,13:1.12,16:1.1,17:1.16,18:1.02,6:1.12,7:1.14,2:1.08}
CAP={2:.34,3:.38,14:.34,16:.34,18:.42,13:.3}
GAP={2:.22,3:.24,5:.3,6:.12,12:.18,14:.42,15:.4,16:.36,17:.18}
out=[np.zeros(int(.06*SR))];t=.06;L=[];caps=[]
for i in range(1,19):
    if i in PICK:a,b=PICK[i];x=one[int(a*SR):int(b*SR)]
    else:x=rd(B+f'3/L{i:02d}.wav')
    e=env(x);act=e>.0085
    # cut a noise burst that follows a silent gap at the very end
    n=len(x);z=int(.42*SR);q=np.where(env(x[-z:],240)<.004)[0]
    if len(q) and i not in PICK:
        g=n-z+q[0]
        y=x[g:];ac2=env(y,240)>.008;S=abs(np.fft.rfft(y));fr_=np.fft.rfftfreq(len(y),1/SR);cen=(S*fr_).sum()/S.sum();dur=ac2.sum()/SR
        print(i,'after gap: %.2fs centroid %d'%(dur,cen),'-> cut' if dur<.2 and cen>3300 else 'keep')
        if dur<.2 and cen>3300:x=x[:g+int(.02*SR)];act=act[:len(x)]
    idx=np.where(act)[0];a,b=max(0,idx[0]-int(.03*SR)),min(len(x),idx[-1]+int(.05*SR));x=x[a:b];act=act[a:b]
    # cap the pauses inside the line
    seg=[];k=0;cap=int(CAP.get(i,.2)*SR)
    while k<len(x):
        j=k
        while j<len(x) and act[j]==act[k]:j+=1
        if act[k] or j-k<=cap:seg.append(x[k:j])
        else:h=cap//2;s=np.concatenate([x[k:k+h],x[j-h:j]]);m=min(h,200);s[h-m:h]*=np.linspace(1,0,m);s[h:h+m]*=np.linspace(0,1,m);seg.append(s)
        k=j
    x=np.concatenate(seg);m=int(.012*SR);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
    tp=TEMPO.get(i,1.07)
    if tp!=1:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
    # even out level but keep the acting: quiet lines come up part of the way
    r=20*np.log10(env(x)[env(x)>.015].mean());tg=-15.5;x=x*10**(min(12,(tg-r)*(.8 if i in(3,7,13) else .62))/20)
    e=env(x);ac=e>.012;cum=np.cumsum(ac)/max(1,ac.sum());txt,w=P[i];ph=txt.split('|');w=np.cumsum(w)/sum(w)
    pau=[];k=0
    while k<len(ac):
        j=k
        while j<len(ac) and ac[j]==ac[k]:j+=1
        if not ac[k] and j-k>.07*SR and k>0:pau.append((k,j))
        k=j
    cuts=[0]
    for v,pp in zip(w[:-1],ph):
        c=int(np.searchsorted(cum,v));n2=[p for p in pau if min(abs(p[0]-c),abs(p[1]-c))<.34*SR and p[1]>cuts[-1]*SR+2000]
        if n2 and (pp[-1] in '.!~' or pp[-2:]=='!*'):c=min(n2,key=lambda p:min(abs(p[0]-c),abs(p[1]-c)))[1]-int(.03*SR)
        cuts.append(c/SR)
    d=len(x)/SR;g=GAP.get(i,.13);cuts.append(d+g)
    for p,c0,c1 in zip(ph,cuts,cuts[1:]):caps.append([round(t+c0,3),round(t+c1,3),p.strip('~')])
    L.append([round(t,3),round(t+d,3)]);out+=[x,np.zeros(int(g*SR))];t+=len(x)/SR+int(g*SR)/SR
END=4.6;out.append(np.zeros(int(END*SR)));x=np.concatenate(out);x=np.tanh(x*1.05)/1.05
s=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=1.6,equalizer=f=3200:t=q:w=1:g=2','-ar','48000','vo.wav'],input=x.astype(np.float32).tobytes())
tot=len(x)/SR;ev=env(x,800);E=[round(float(min(1,ev[min(len(ev)-1,int(f/30*SR))]/.2)),3) for f in range(int(tot*30))]
json.dump(dict(lines=L,caps=caps,total=round(tot,3),env=E),open('../web/timing.json','w'),ensure_ascii=False)
print('speech end',round(L[-1][1],2),'total',round(tot,2));[print(i+1,l,round(l[1]-l[0],2)) for i,l in enumerate(L)]
