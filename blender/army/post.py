"""Finish a story: voice, captions, big text, photo, music, sounds -> MP4.  python post.py stories/NAME OUT_DIR
python post.py stories/NAME OUT_DIR FINISHED.mp4  makes only the sound again and leaves the pictures of the finished reel untouched.
Needs stories/NAME/{story.yaml,timing.json,vo/LNN.wav,shots/NN.mp4} (a missing shot shows as black)."""
import sys,os,json,re,subprocess,math,glob
import numpy as np,yaml
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../audio')
from dsp import SR,ns,rng,pan,place,fades,make_ir,convolve_st,write_wav,read_wav,lp,hp
from instruments import m2f,pad,timpani,glock,vibes
READY=os.path.abspath(sys.argv[3]) if len(sys.argv)>3 else None;d=os.path.abspath(sys.argv[1]);O=os.path.abspath(sys.argv[2]);W=O+'/work';os.makedirs(W,exist_ok=True)
S=yaml.safe_load(open(d+'/story.yaml'));T=json.load(open(d+'/timing.json'));FPS=T['fps'];N=T['frames'];LN=T['lines'];SH=T['shots'];n=ns(N/FPS)
run=lambda *a:subprocess.run([str(x) for x in a],check=True)
# ---------------------------------------------------------------- voice
def clip(l):
    a=f"{W}/{l['id']}a.wav";b=f"{W}/{l['id']}.wav";run('ffmpeg','-v','error','-y','-i',next((f for f in(f"{d}/vo/{l['id']}.wav",) if os.path.exists(f)),f"{d}/vo/{l['id']}.flac"),'-af','apad=pad_dur=0.3','-ar',48000,'-c:a','pcm_s24le',a)
    run(sys.executable,H+'/../../audio/declick.py',a,b);run('ffmpeg','-v','error','-y','-i',b,'-af',f"atempo={S.get('tempo',1)},highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1:g=1.5",'-ar',SR,'-ac',1,'-c:a','pcm_s24le',a);x,_=read_wav(a);return np.atleast_2d(x).mean(0)
V=np.zeros((2,n));C={};ONE=json.load(open(d+'/vo/align.json')) if os.path.exists(d+'/vo/align.json') else None
if ONE:x=clip(dict(id='one'));place(V,np.stack([x,x]),0)      # non-stop narration, never cut
for l in [] if ONE else LN:x=clip(l);C[l['id']]=x;place(V,np.stack([x,x]),l['vo'])
V=V[:,:n]*.7;ir=make_ir(1.1,3,hf=.8);V=V+.05*convolve_st(V,ir)[:,:n];write_wav(W+'/vo.wav',V)
# ---------------------------------------------------------------- captions
def words(l,cap):
    ch=cap.split('|');x=C[l['id']];h=int(.01*SR);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=np.where(e>.03*e.max())[0];a,b=on[0]*.01,on[-1]*.01+.01
    e=np.convolve(e,np.ones(3)/3,'same');q=e<.045*e.max();sil=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>=9 and i*.01>a and j*.01<b:sil.append((i*.01,j*.01))
            i=j
        else:i+=1
    w=[sum(3.2 if c.isdigit() else 1 for c in k if c.isalnum())+1.5+1.2*(k[-1] in ',.?!') for k in ch];cum=np.cumsum([0]+w)/sum(w);t=a+(b-a)*cum;fix={0:a,len(ch):b};last=a
    for k in range(1,len(ch)):
        if ch[k-1][-1] in ',.?!':
            c=[s for s in sil if abs((s[0]+s[1])/2-t[k])<.75 and s[1]>last+.15]
            if c:s=max(c,key=lambda s:min(s[1]-s[0],.5)-.45*abs((s[0]+s[1])/2-t[k]));fix[k]=s[1];last=s[1]
    K=sorted(fix);t=np.interp(range(len(ch)+1),K,[fix[k] for k in K]) if len(K)==len(ch)+1 else np.array([np.interp(cum[i],[cum[k] for k in K],[fix[k] for k in K]) for i in range(len(ch)+1)])
    return [(l['vo']+t[i],l['vo']+t[i+1],c) for i,c in enumerate(ch)]
html=lambda c:' '.join(f'<b>{w[1:]}</b>' if w[0]=='*' else w for w in c.split())
CAP=[]
if ONE:
    Z=ONE['phrases'];tp=S.get('tempo',1);CAP=[(p['a']/tp,min(p['b']/tp+.35,Z[i+1]['a']/tp if i+1<len(Z) else 1e9),p['cap']) for i,p in enumerate(Z)]
else:
    for l,s in zip(LN,S['lines']):CAP+=words(l,s['cap'])
ease=lambda u:1-(1-min(max(u,0),1))**3
photo=[s for s in SH if s['block']=='photo'];states=[]
for f in range(N):
    t=f/FPS;s={};i=next(k for k,l in enumerate(LN) if l['f0']<=f<l['f0']+l['n']);l=LN[i];y=S['lines'][i];k=f-l['f0'];r=l['n']-k;first=next(q for q in SH if q['line']==i+1);big_end=min(first['f0']+first['n']-l['f0'],80)
    for a,b,c in CAP:
        if a-.03<=t<b+.10:s=dict(cap=html(c),cs=round(.90+.10*ease((t-a+.03)/.12),2))
    if y.get('big') and k<big_end:
        s.update(big=y['big'],bo=round(min(1,max(0,(k-3)/6),max(0,(big_end-k)/8)),2),bl=round(min(k,60)/12)/2)
    if y.get('count'):      # height counter, same curve as film.climb
        u=(k/first['n']-.10)/.74;u=min(1,max(0,u));c=(u*u*(3-2*u))**1.15*y['count'];b0=first['n']+34
        if k<b0:s.update(big=f"{int(round(c/10)*10 if c<y['count']-5 else y['count']):,} FEET",bo=round(min(1,k/6,(b0-k)/8),2),bs=215)
    if y.get('name') and k>8:s.update(name=y['name'],no=round(min(1,(k-8)/8,r/6),2))
    if i==len(LN)-1:
        c0=next(a for a,b,c in CAP if S.get('cta','OFFICER') in c)
        if t>=c0:u=t-c0;s.update(cta=S.get('cta','OFFICER'),ck=round(.8+.2*ease(u/.25)+(.02*math.sin(u*5) if u>.4 else 0),2))
    if photo and photo[0]['f0']<=f<photo[0]['f0']+photo[0]['n']:s['credit']=S['photo']['credit']
    states.append(s)
json.dump(states,open(W+'/states.json','w'),ensure_ascii=False)
open(W+'/ov.cjs','w').write("""const{chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,html,w]=process.argv,S=JSON.parse(fs.readFileSync(w+'/states.json'));const U=[...new Set(S.map(s=>JSON.stringify(s)))];fs.mkdirSync(w+'/ov',{recursive:true});
const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{});let n=0;await Promise.all([0,1,2].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+html);await p.evaluate(()=>{show({cap:'अ A',big:'A'})});await p.evaluate(()=>document.fonts.ready);
for(;;){const i=n++;if(i>=U.length)break;await p.evaluate(s=>show(s),JSON.parse(U[i]));await p.screenshot({path:`${w}/ov/${i}.png`,omitBackground:true})}}));await b.close();
let o='';for(let i=0;i<S.length;){let j=i;const k=JSON.stringify(S[i]);while(j<S.length&&JSON.stringify(S[j])===k)j++;for(let q=i;q<j;q++)o+=`file 'ov/${U.indexOf(k)}.png'\\nduration ${1/30}\\n`;i=j}fs.writeFileSync(w+'/ov.txt',o);console.log(U.length,'overlays')})()""")
if not READY:run('node',W+'/ov.cjs',H+'/overlay.html',W)
# ---------------------------------------------------------------- picture
X='1080:1920:flags=lanczos,setsar=1';parts=[]
for s in [] if READY else SH:
    o=f"{W}/{s['id']}.mp4";src=f"{d}/shots/{s.get('src',s['id'])}.mp4";n_=s['n'];enc=['-frames:v',n_,'-r',FPS,'-c:v','libx264','-crf',12,'-preset','veryfast','-pix_fmt','yuv420p',o]
    if s['block']=='photo':
        P_=d+'/'+S['photo']['file'];w_,h_=map(int,subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0:s=x',P_],capture_output=True,text=True).stdout.strip().split('x')[:2])
        k_=min(1080/w_,900/h_);pw,ph=[int(x*k_)//2*2 for x in(w_,h_)];y_=790-ph//2      # whole picture, over a blurred copy of itself, with a slow push in
        run('ffmpeg','-v','error','-y','-loop',1,'-framerate',FPS,'-i',P_,'-filter_complex',f"[0]scale=in_range=pc:out_range=tv,format=yuv420p,split[i][j];[i]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-.22:saturation=.7[b];[j]scale={pw*3}:{ph*3},zoompan=z='1+.05*on/{n_}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={pw}x{ph}:fps={FPS}[p];[b][p]overlay={(1080-pw)//2}:{y_},fade=in:0:6,format=yuv420p",*enc)
    elif os.path.exists(src):
        have=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip());sp=min(max((have-s.get('skip',0))/n_,.85),s.get('fast',1.5))   # a longer render is played faster (max 1.5x), then cut
        run('ffmpeg','-v','error','-y','-i',src,'-vf',f"trim=start_frame={s.get('skip',0)},setpts=(PTS-STARTPTS)/{sp:.4f},fps={FPS},scale={X},tpad=stop_mode=clone:stop_duration=2",*enc)
    else:print('MISSING',s['id'],s['block']);run('ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s=1080x1920:r={FPS}',*enc)
    parts.append(f"file '{o}'")
open(W+'/parts.txt','w').write('\n'.join(parts))
# ---------------------------------------------------------------- sound
import soundfile as sf
def M(name,v=1):
    f=f'{H}/masters/{name}_{v:02d}.wav';f=f if os.path.exists(f) else f'{H}/masters/{name}_01.wav';x,_=sf.read(f,always_2d=True);return x.T.astype(float)
fx=np.zeros((2,n+SR*12));cnt={}
def P(name,t,db,pn=0.,dur=None,fi=.02,fo=.3):
    k=len(glob.glob(f'{H}/masters/{name}_*.wav'));cnt[name]=cnt.get(name,-1)+1;x=M(name,cnt[name]%k+1);x=pan(x[0],pn) if len(x)==1 else x
    if dur:
        x=np.tile(x,(1,int(ns(dur)/x.shape[1])+1))[:,:ns(dur)];x=fades(x.copy(),min(fi,dur/3),min(fo,dur/3))
    if t<0:x=x[:,ns(-t):];t=0
    place(fx,x,t,10**(db/20))
r=np.random.default_rng(7)
CUE=dict(peaks=[('wind',-13)],flagdrone=[('wind',-16),('flagflap',-14)],aftermath=[('wind',-11),('flagflap',-13)],night=[('storm',-11)],march=[('storm',-15),('boot*.29',-11)],search=[('wind',-15),('boot*.21',-15),('dig*.45',-17)],dogs=[('wind',-15),('boot*.18',-15)],radar=[('ping*1.05',-6)],dig=[('wind',-17),('dig*.62',-5),('dig*.81',-11)],
  storm=[('storm',-3)],under=[('breath*2.9',-6),('heart*1.15',-6)],shaft=[('wind',-20),('riser^',-9)],pulse=[('heart*.92',-1)],stretcher=[('wind',-17),('boot*.27',-10)],heli=[('rotor',-6),('wind',-16)],lamps=[('wind',-15)],salute=[('wind',-14),('flagflap',-12)],avalanche=[('wind',-14)],photo=[])
CUE.update(climb=[('wind',-12),('riser^3.6',-9)],camp10=[('wind',-13),('flagflap',-15)],buried=[('drone_low',-10),('heart',-8),('breath^1.0',-8)],k_carry=[('storm',-13),('boot*.24',-9)],k_carrytop=[('storm',-12),('boot*.2',-11)],k_village=[('wind',-11)],k_village2=[('storm',-6)],k_night=[('wind',-14),('radio^2.2',-9)],k_march=[('storm',-9),('boot*.3',-9)],k_clear=[('wind',-17),('dig*.4',-6)],k_ambulance=[('storm',-15),('dig*.5',-9),('boot*.35',-14)],k_hospital=[('wind',-17),('heart*1.2',-7)],k_window=[('wind',-18)],k_flag=[('wind',-15),('flagflap',-12)]);CUE.update({k:[tuple(c) for c in v] for k,v in (S.get('cues') or {}).items()})
# scenes of world.py: the place gives the bed, the action gives the rest
BED=dict(desert=[('wind',-16)],plain=[('wind',-19)],hills=[('wind',-19)],rock=[('wind',-15)],jungle=[('wind',-20)],city=[('wind',-21)],sea=[('sea',-8)],flood=[('rain',-10)],valley=[('wind',-17)],cliff=[('wind',-11)])
DO=dict(patient=[('heart*1.2',-10)],childward=[('heart*1.2',-10)],dive=[('splash*.5',-14),('drone_low',-12)],airship=[('wind',-11)],cycles=[('wind',-11)],newcarrier=[('splash*1.4',-10),('drone_low',-14)],tunnel=[('tank',-14),('clank*1.7',-14),('drone_low',-15)],carrier=[('jet',-7),('splash*1.5',-16)],skijump=[('jet',-4)],swim=[('splash*.9',-9)],bike=[('tank',-11),('wind',-13)],riders=[('tank',-10),('wind',-14)],loadplane=[('tank',-10),('jet',-15)],locust=[('rotor',-11),('wind',-10)],climbers=[('boot*.65',-11),('wind',-11)],summit=[('flagflap',-11),('wind',-12)],stitched=[('splash*1.2',-10),('flagflap',-15)],tilt=[('splash*1.2',-10),('clank*2.3',-15)],zodiac=[('splash*.8',-9)],boarders=[('splash*.8',-9)],tankriver=[('boot*.5',-12),('clank*1.9',-15)],listing=[('splash*1.2',-10),('clank*2.3',-15)],spray=[('blaze',-7),('splash*.6',-11)],rig=[('rotor',-7),('splash*1.4',-15)],engine=[('clank*.9',-13),('drone_low',-13)],supply=[('rotor',-7),('dig*1.4',-15)],skiff=[('splash*.6',-8)],drift=[('splash*1.3',-11)],cargo=[('splash*1.2',-12)],lostcar=[('wind',-12)],carhelp=[('wind',-13),('boot*.4',-14)],wildfire=[('blaze',-6)],bambi=[('rotor',-7),('blaze',-12)],plough=[('tank',-9),('wind',-13)],stranded=[('rotor',-18)],checkup=[('rotor',-13),('heart*1.1',-12)],street=[('splash*1.1',-14)],cockpit=[('rotor',-8)],lower=[('rotor',-6)],ward=[('heart*1.2',-10)],scramble=[('rotor',-10)],incabin=[('wind',-11)],childlift=[('rotor',-7),('wind',-13)],rescued=[('splash*1.4',-15)],lookout=[('splash*1.2',-12)],barge=[('splash*1.1',-9)],digout=[('wind',-13)],langar=[('wind',-15)],control=[('radio*2.6',-12),('drone_low',-16)],citadel=[('heart*1.1',-9),('drone_low',-14)],fishboat=[('splash*1.2',-11)],fishaid=[('splash*1.1',-12)],fishnavy=[('splash*1.1',-12)],fireship=[('blaze',-6)],firehose=[('blaze',-7),('splash*.5',-14)],shipwinch=[('rotor',-6)],overboard=[('splash*1.2',-11),('heart*1.1',-11)],ropeway=[('rotor',-7),('wind',-13)],snowcars=[('wind',-11),('boot*.33',-14)],tanks=[('tank',-3),('burst*1.9',-13),('gun*1.7',-8)],post=[('burst*1.1',-8),('gun*2.3',-11)],jets=[('jet',-3)],burning=[('blaze',-5),('gun*2.6',-14)],bombed=[('blaze',-5)],repair=[('dig*.55',-9),('dig*.8',-14)],hide=[('jet',-9),('heart*1.1',-8)],takeoff=[('jet',-3)],land=[('prop',-6)],board=[('prop',-9),('boot*.2',-13)],flight=[('prop',-6)],flightj=[('jet',-8),('wind',-10)],
  choppers=[('rotor',-8)],winch=[('rotor',-6)],thanks=[('rotor',-15)],boat=[('splash*1.1',-13)],hospital=[('heart*1.2',-9)],bridge=[('clank*.6',-9),('clank*1.05',-14)],cross=[('tank',-9),('clank*.9',-14)],ship=[('splash*1.4',-15)],hijack=[('drone_low',-12)],drop=[('wind',-10)],raid=[('tank',-12),('splash*.7',-9)],custody=[('radio*2.4',-13)],yacht=[('splash*1.2',-13)],tarini=[('splash*1.2',-13)],wreck=[('splash*1.2',-12),('heart*1.15',-10)],patrol=[('prop',-7)],pickup=[('splash*.9',-11)],shipheli=[('rotor',-9)],
  cliffman=[('heart*1.1',-8)],rope=[('boot*.65',-12),('breath*2.8',-13)],cliffup=[('boot*.6',-12)],pull=[('boot*.5',-11)],cliffheli=[('rotor',-7)],march=[('boot*.29',-10)],convoy=[('tank',-8)],brief=[('radio*2.6',-13)],salute=[('flagflap',-13)],flag=[('flagflap',-12)],village=[('boot*.34',-16)],people=[('boot*.36',-16)],smoke=[('gun*1.2',-13),('blaze',-14)])
# fighter scenes: every plane kind has the same set
for k in 'mig','suk','tej','bis','jag':
    DO.update({k+a:v for a,v in dict(fly=[('jet',-8),('wind',-13)],shake=[('jet',-6),('clank*.7',-13),('wind',-9)],fire=[('jet',-8),('blaze',-7)],smoke=[('jet',-11),('wind',-9)],city=[('jet',-7)],gale=[('storm',-3),('jet',-13)],land=[('jet',-8)],landfire=[('jet',-10),('blaze',-8)]).items()})
DO.update(cordon=[('gun*1.6',-11)],loadtank=[('tank',-9),('jet',-15)],loadtruck=[('tank',-12),('jet',-15)],freefall=[('wind',-5)],dsrv=[('drone_low',-12),('splash*.5',-15),('ping*1.3',-13)],capsule=[('splash*.9',-9)],chutepod=[('wind',-10),('splash*1.4',-15)],barque=[('splash*1.1',-9),('flagflap',-15),('wind',-15)],raillaunch=[('blaze',-3),('boom*3',-6)],rocket=[('blaze',-2),('boom*3',-6)],station=[('drone_low',-10),('radio*2.6',-15)],ditch=[('splash*1.1',-9),('rotor',-17)],flightfire=[('prop',-7),('blaze',-7)],alarm=[('ping*.55',-9),('jet',-15),('heart*1.0',-10)],fcockpit=[('jet',-14),('radio*2.6',-14)],refuel=[('jet',-9),('wind',-12)],buddy=[('jet',-9),('wind',-12)],hosecut=[('jet',-9),('clank*.5',-10),('wind',-9)],flipjet=[('jet',-13),('blaze',-10)],ambush=[('burst*1.1',-8),('gun*2.0',-12)])
AIR={'freefall','station'}|{k+a for k in('mig','suk','tej','bis','jag') for a in('fly','shake','fire','smoke','city','gale')}|{'alarm','fcockpit','refuel','buddy','hosecut'}
def cues(b):
    if b[:2]!='w_':return CUE.get(b.split(':')[0],[])
    b,_,sky=b.split(':')[0].partition('@');_,w,act=b.split('_',2);o=[] if act in('station','dsrv') else list(BED.get(w,[]))
    if w=='flood' and sky in('day','dawn') or w=='sea' and act in('flightj',):o=[('wind',-17)]
    if sky=='rain' and w!='flood':o.append(('rain',-9))
    if sky=='rain' and w=='sea':o.append(('storm',-8))
    if sky=='night' and w in('plain','hills') and act not in AIR|{'bombed','jets'}:o.append(('crickets',-4))
    return o+DO.get(act,[])
for k,s in enumerate(SH):
    a,D=s['f0']/FPS,s['n']/FPS
    if k and SH[k-1]['block']!=s['block']:P('whoosh',a-.55,-16 if ':' in s['block'] or ':' in SH[k-1]['block'] else -13 if s['block'] in('lamps','salute','photo') else -7,r.uniform(-.3,.3))
    for c,db in cues(s['block']):
        if '*' in c:
            c,st=c.split('*');st=float(st);t=a+r.uniform(.1,.3)
            while t<a+D-.12:P(c,t,db+r.uniform(-2,1),r.uniform(-.5,.5));t+=st*(1 if c in('heart','ping','breath') else r.uniform(.85,1.2))
        elif '^' in c:P(c.split('^')[0],a+D-float(c.split('^')[1] or 2.4),db)
        else:P(c,a-.25,db,dur=D+.5,fi=.3,fo=.35)
    if s['block']=='avalanche':L_=sum(x['n'] for x in SH if x['block'].startswith('avalanche'))/FPS;P('icecrack',a+.55,2);P('icecrack',a+1.0,-3,.3);P('avalanche',a+.6,5,dur=min(8,L_+.4),fo=.8)
    if SH[k]['line']!=(SH[k-1]['line'] if k else 0) and S['lines'][s['line']-1].get('big'):P('boom',a+.08,-3)
P('boom',0,0)
for k,s in enumerate(SH):
    if s['block']=='climb':
        P('boom',(s['f0']+.84*s['n'])/FPS,0)
        for i in range(20):u=np.interp((i+1)/20,[(lambda x:(x*x*(3-2*x))**1.15)(j/200) for j in range(201)],[j/200 for j in range(201)]);P('ping',(s['f0']+(.10+.74*u)*s['n'])/FPS,-22)
P('boom',SH[-1]['f0']/FPS,-6);fx=fades(fx[:,:n].copy(),.0,.5);write_wav(W+'/sfx.wav',fx/np.abs(fx).max()*.5)
mu=np.zeros((2,n+SR*8));R=rng(77)
PRG=dict(dark=[[38,45,53,57],[38,46,53,58]],still=[[38,45,50,57]],danger=[[38,45,53,56],[37,44,52,56]],drive=[[38,45,53,57],[34,46,53,58],[36,43,52,55],[33,45,52,57]],sad=[[34,46,53,62],[41,48,57,60],[36,43,55,60],[38,45,53,57]],hope=[[34,46,53,58],[41,48,53,57],[36,48,55,60],[38,50,57,62]],call=[[41,48,53,60],[36,48,55,60],[34,46,53,62],[41,48,57,60]])
sec=[]
for l,s in zip(LN,S['lines']):
    m=s.get('mood','dark')
    if sec and sec[-1][0]==m:sec[-1][2]=(l['f0']+l['n'])/FPS
    else:sec.append([m,l['f0']/FPS,(l['f0']+l['n'])/FPS])
for m,a,b in sec:
    bar=2.4;t=a;i=0
    while t<b-.1:
        ch=PRG[m][i%len(PRG[m])];L=min(bar,b-t);place(mu,pad([m2f(q) for q in ch],L+.8,.06,R,att=.5 if i else .25,rel=.9,warm=dict(dark=520,still=420,danger=800,drive=950,sad=800,hope=1300,call=1500)[m]),t,.42)
        if m in('drive','danger'):
            for q in range(int(L/.3)):place(mu,pan(timpani(m2f(26 if q%8<4 else 29),.35+.25*(q%4==0),R,.5),0),t+q*.3,.16 if q%4 else .28)
        if m in('sad','hope','call'):
            for q,x in enumerate((ch[3]+12,ch[2]+12,ch[3]+19 if m!='sad' else ch[1]+24)):
                if q*.8<L:place(mu,pan(vibes(m2f(x),.4,R,2.2),.2*(q-1)),t+q*.8,.09)
        t+=bar;i+=1
x=M('drone_low');x=np.tile(x,(1,int(mu.shape[1]/x.shape[1])+1))[:,:mu.shape[1]];g=np.interp(np.arange(mu.shape[1])/SR,[p for m,a,b in sec for p in(a+.2,b-.2)],[v for m,a,b in sec for v in[dict(dark=1,still=1.2,danger=1.1,drive=.8,sad=.4,hope=.2,call=.1)[m]]*2]);mu+=x*g*.35
mu=mu+.18*convolve_st(mu,make_ir(2.4,9,hf=.7))[:,:mu.shape[1]];mu=fades(mu[:,:n].copy(),.05,.9);write_wav(W+'/music.wav',mu/np.abs(mu).max()*.5)
import music
real=music.score(S,LN,FPS,n,SR,os.path.basename(d))
if real is not None:write_wav(W+'/music.wav',real/np.abs(real).max()*.5)      # without music files the soft pads above stay
env=dict(os.environ,MUSDB=str(S.get('music_db',13 if real is None else 12)),SFXDB=str(S.get('sfx_db',8 if real is None else 10.5)),SFXPK='0.62',DUCK='5');A=H+'/../../audio/'
subprocess.run([sys.executable,A+'mix.py',W+'/vo.wav',W+'/music.wav',W+'/sfx.wav',W+'/mix.wav'],check=True,env=env,cwd=A);subprocess.run([sys.executable,A+'finish_audio.py',W+'/mix.wav',W+'/final.wav'],check=True,cwd=A)
# ---------------------------------------------------------------- join
if READY:
    run('ffmpeg','-v','error','-y','-i',READY,'-i',W+'/final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f"{O}/{S['name']}.mp4");print('NEW SOUND',N/FPS,'s');sys.exit()
G="eq=contrast=1.08:saturation=1.10:gamma=1.16,vignette=PI/9,unsharp=5:5:.45"
run('ffmpeg','-v','error','-y','-f','concat','-safe',0,'-i',W+'/parts.txt','-f','concat','-safe',0,'-i',W+'/ov.txt','-i',W+'/final.wav','-filter_complex',f"[0]{G}[v];[1]fps={FPS},format=rgba[o];[v][o]overlay=0:0:format=auto,format=yuv420p[x]",'-map','[x]','-map','2:a','-frames:v',N,'-r',FPS,'-c:v','libx264','-crf',19,'-maxrate','11M','-bufsize','22M','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart',f"{O}/{S['name']}.mp4")
print('DONE',N/FPS,'s')
