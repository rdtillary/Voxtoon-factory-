"""The daily story factory: small steps used by .github/workflows/blender-army-daily.yml
python factory.py pick            -> name of the next story, or nothing when enough finished reels already wait for their 1 PM post (STORY=name forces one, KEEP = how many may wait)
python factory.py voice NAME ASR  -> records the narration in one take, times it and plans the shots; a take that does not match the script is thrown away
python factory.py frames NAME DIR -> joins rendered frames into stories/NAME/shots, copies the frame before for the odd missing one
python factory.py cover NAME OUT  -> OUT/cover.jpg from the scene named in "cover:"
python factory.py check NAME OUT  -> stops when the finished reel is black, silent, too short or too long
python factory.py done NAME TAG   -> remembers that the story is made, and the release that holds it
python factory.py next            -> name of the reel to post now: the oldest finished one that is not on Instagram yet (nothing when none, or when one was posted today)
python factory.py try NAME        -> counts one more attempt to make it; post_fail NAME = one more failed post (three put it behind the others)
python factory.py state           -> 'posted' when today's reel is up, 'empty' when no finished reel is left
python factory.py other SERIES     -> today's place went to another series (factory.json "other"), so no story is posted today
python factory.py posted NAME URL -> remembers that the reel is on Instagram, so it is never posted twice"""
import sys,os,json,yaml,subprocess,glob,re,time
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);cmd=sys.argv[1];name=sys.argv[2] if len(sys.argv)>2 else '';d=f'stories/{name}';py=sys.executable
STATE=json.load(open('factory.json'));order=open('stories/ORDER.txt').read().split()
wait=[s for s in STATE['made'] if s not in STATE.setdefault('posted',{}) and s not in STATE.get('hold',[])];n_=lambda k,s:STATE.get(k,{}).get(s,0);wait.sort(key=lambda s:n_('post_fails',s)//3);today=time.strftime('%Y-%m-%d',time.gmtime(time.time()+19800))      # India
story=lambda:yaml.safe_load(open(d+'/story.yaml'))
def out(*a,**k):return subprocess.run([str(x) for x in a],capture_output=True,text=True,**k)
if cmd=='pick':
    if os.environ.get('STORY'):print(os.environ['STORY']);sys.exit()
    q=len(wait)
    has=lambda s:'photo' in yaml.safe_load(open(f'stories/{s}/story.yaml'));left=[s for s in order if s not in STATE['made'] and has(s)]      # a story waits until it has its real photo
    print('waiting for their post:',q,' stories left:',len(left),file=sys.stderr)
    left.sort(key=lambda s:n_('tries',s)//2)      # a story that failed twice goes behind the others, so it can never stop the factory
    if q<int(os.environ.get('KEEP',10)) and left:print(left[0])
elif cmd=='voice':
    f=d+'/vo/full1.wav';M=sys.argv[3];again=os.path.exists(d+'/vo/one.flac') and os.path.exists(d+'/vo/align.json')      # recorded by an earlier run
    if not again and os.path.exists(f[:-3]+'flac'):subprocess.run(['ffmpeg','-v','error','-y','-i',f[:-3]+'flac',f])      # a take recorded before
    for k in [] if again else range(4):
        if not os.path.exists(f):subprocess.run([py,'voice.py',d])
        if not os.path.exists(f):sys.exit('no voice today: the free Google AI Studio limit is used up, the next run tries again')
        r=out(py,'align.py',d,M);print(r.stdout[-2500:],r.stderr[-800:])
        if r.returncode==0:
            ok=[float(x) for x in re.findall(r'^ *\d+ +[\d.]+- *[\d.]+ ([\d.]+) ',r.stdout,re.M)];sec=json.load(open(d+'/vo/align.json'))['sec']/story().get('tempo',1);bad=sum(x<.30 for x in ok);print('match',round(sum(ok)/len(ok),2),'weak phrases',bad,'length',round(sec,1))
            if sum(ok)/len(ok)>.62 and bad<=2 and 30<sec<75:break
        elif 'roman.txt' in r.stderr:sys.exit(r.stderr[-200:])
        os.remove(f);os.path.exists(f[:-3]+'flac') and os.remove(f[:-3]+'flac')
    else:
        if not again:sys.exit('four takes did not match the script')
    if not again:subprocess.run(['ffmpeg','-v','error','-y','-i',d+'/vo/one.wav',d+'/vo/one.flac'],check=True)      # small enough to keep in the repository
    print(subprocess.run([py,'plan.py',d],capture_output=True,text=True).stdout)
elif cmd=='frames':
    src=sys.argv[3];os.makedirs(d+'/shots',exist_ok=True);T=json.load(open(d+'/timing.json'));miss=tot=0
    for s in T['shots']:
        if s['block']=='photo':continue      # the real picture is drawn by post.py
        i=s['id'];last=None;have=sorted(glob.glob(f'{src}/{i}_*.jpg'));tot+=s['n'];by={int(f[-8:-4]):f for f in have}
        if not have:sys.exit(f'shot {i} has no pictures')
        with open('/tmp/l.txt','w') as l:
            for f in range(1,s['n']+1):
                if f not in by:miss+=1
                last=by.get(f,last or have[0]);l.write(f"file '{last}'\nduration {1/T['fps']}\n")
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt','-r',str(T['fps']),'-frames:v',str(s['n']),'-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',f'{d}/shots/{i}.mp4'],check=True)
    print(tot,'frames,',miss,'missing')
    if miss>tot*.03:sys.exit('too many frames are missing')
elif cmd=='cover':
    import numpy as np
    S=story();o=os.path.abspath(sys.argv[3]);T=json.load(open(d+'/timing.json'));c=[s for s in T['shots'] if s['block']==S.get('cover')] or [s for s in T['shots'] if s['block'].split(':')[0]==S.get('cover','').split(':')[0]] or T['shots'][:1]
    best=(-1,None,0)      # fast drone moves blur: take the sharpest moment of the cover scene
    for s in c:
        for u in [S['cover_at']] if 'cover_at' in S else np.linspace(.3,.95,14):
            t=u*s['n']/T['fps'];g=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f"{d}/shots/{s['id']}.mp4",'-frames:v','1','-vf','scale=360:640,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8)
            if g.size==360*640:
                g=g.reshape(640,360).astype(float);v=np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean()
                if v>best[0]:best=(v,s,t)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(best[2]),'-i',f"{d}/shots/{best[1]['id']}.mp4",'-frames:v','1','-vf','scale=1080:1920,eq=contrast=1.08:saturation=1.12:gamma=1.16','-q:v','2',o+'/cover_bg.jpg'],check=True)
    big=S.get('cover_big') or next(l['big'] for l in S['lines'] if l.get('big') and '?' not in l['big']);t=S['title'];open(H+'/cover_tmp.html','w').write(f"""<!doctype html><meta charset=utf8><style>
@font-face{{font-family:An;src:url(fonts/anek-devanagari-latin-standard-normal.woff2);font-weight:100 800;font-stretch:75% 125%}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;font-family:An;color:#fff;background:url('file://{o}/cover_bg.jpg') center/cover}}
i{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 38%,rgba(0,0,0,.78) 78%)}}
div{{position:absolute;left:80px;right:80px;bottom:430px}}b{{display:block;font-weight:800;font-stretch:78%;line-height:.88;font-size:{min(260,int(1900/max(6,len(big))))}px;color:#ffb02e}}p{{font-weight:700;font-size:78px;line-height:1.02;margin-top:22px;text-shadow:0 3px 14px rgba(0,0,0,.7)}}</style><i></i><div><b>{big}</b><p>{t}</p></div>""")
    open('/tmp/cv.cjs','w').write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(process.env.CHROME?{executablePath:process.env.CHROME}:{}),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[3],type:'jpeg',quality:90});await b.close()})()""")
    subprocess.run(['node','/tmp/cv.cjs',H+'/cover_tmp.html',o+'/cover.jpg'],check=True);os.remove(H+'/cover_tmp.html');os.remove(o+'/cover_bg.jpg')
elif cmd=='check':
    f=f'{sys.argv[3]}/{name}.mp4';T=json.load(open(d+'/timing.json'));p=json.loads(out('ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,width,height','-of','json',f).stdout);sec=float(p['format']['duration']);mb=int(p['format']['size'])/1e6;kinds={s['codec_type'] for s in p['streams']}
    e=out('ffmpeg','-i',f,'-vf','blackdetect=d=0.25:pix_th=0.04:pic_th=0.985','-af','ebur128','-f','null','-').stderr;black=re.findall(r'black_start:([\d.]+)',e);lu=float(re.findall(r'I: +(-?[\d.]+) LUFS',e)[-1]);bad=[]
    if abs(sec-T['frames']/T['fps'])>.3:bad.append('wrong length')
    if black:bad.append('black picture at '+', '.join(black))
    if not -20<lu<-10:bad.append('loudness')
    if mb>280:bad.append('file too big')
    if kinds!={'video','audio'}:bad.append('sound or picture missing')
    print(f'{sec:.1f} s, {mb:.0f} MB, {lu} LUFS');bad and sys.exit('; '.join(bad))
elif cmd=='done':
    STATE['made'].setdefault(name,today)
    if len(sys.argv)>3 and sys.argv[3]:STATE.setdefault('release',{})[name]=sys.argv[3]
    json.dump(STATE,open('factory.json','w'),indent=1)
elif cmd=='next':
    if any(v['date']==today for v in STATE['posted'].values()) or today in STATE.get('other',{}):print('one reel is already posted today',file=sys.stderr)
    elif wait:print(wait[0])
elif cmd in('try','post_fail'):k={'try':'tries','post_fail':'post_fails'}[cmd];STATE.setdefault(k,{})[name]=n_(k,name)+1;json.dump(STATE,open('factory.json','w'),indent=1)      # counts attempts
elif cmd=='state':print('posted' if any(v['date']==today for v in STATE['posted'].values()) or today in STATE.get('other',{}) else 'waiting' if wait else 'empty')
elif cmd=='other':STATE.setdefault('other',{})[today]=name;json.dump(STATE,open('factory.json','w'),indent=1)
elif cmd=='posted':STATE['posted'][name]={'date':today,'url':sys.argv[3]};json.dump(STATE,open('factory.json','w'),indent=1)
