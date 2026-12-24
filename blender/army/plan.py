"""story.yaml + recorded lines -> timing.json (what is on screen when) and the list of render chunks.
python plan.py stories/NAME            write timing.json from stories/NAME/vo/LNN.wav
python plan.py stories/NAME matrix     print the chunks as JSON for the render machines (only blocks named in env ONLY, if set). A shot's "from: 120" renders it from frame 121 of the action. HEAD=1.15 renders shots 15% longer than a draft voice needs, so the final voice can still change"""
import sys,os,json,wave,yaml,math
# {block: X, src: "06", skip: 60} shows a later part of an already rendered shot again
def ident(b,shots):   # second angles (block:b) keep the number of their main shot, so main shots never get renumbered
    m=[s for s in shots if ':' not in s['block'] and 'src' not in s and not s.get('extra')]
    i=f"{len(m)+1:02d}" if ':' not in b else f"{len(m):02d}"+b.split(':')[1];u={s['id'] for s in shots}
    while i in u:i+=b.split(':')[1] if ':' in b else 'x'
    return i
d=sys.argv[1];FPS=30;S=yaml.safe_load(open(d+'/story.yaml'));T=d+'/timing.json'
if len(sys.argv)<3:
    one=d+'/vo/align.json';f=0;L=[];shots=[]
    if S.get('photo') and not any('photo' in (x if isinstance(x,str) else x['block']) for l in S['lines'] for x in l['shots']):S['lines'][-2]['shots']=['photo']      # every story ends on a real picture of the event, just before the comment line
    if os.path.exists(one):      # one non-stop narration: the voice sets the time, scenes change on its words ("at: 3" = when phrase 3 of the line starts, "early: .3" = that much sooner)
        A=json.load(open(one));tp=S.get('tempo',1);PH=[[p for p in A['phrases'] if p['line']==i+1] for i in range(len(S['lines']))];fr=lambda p,e=.08:round((p['a']/tp-e)*FPS)
        st=[0]+[fr(p[0]) for p in PH[1:]];st.append(round((PH[-1][-1]['b']/tp+S['lines'][-1].get('pause',1))*FPS))
        for i,l in enumerate(S['lines'],1):
            f,e1=st[i-1],st[i];L.append(dict(id=f'L{i:02d}',f0=f,n=e1-f,vo=PH[i-1][0]['a']/tp,sec=round((PH[i-1][-1]['b']-PH[i-1][0]['a'])/tp,3)));sh=[s if isinstance(s,dict) else dict(block=s) for s in l['shots']]
            go=[f]+[fr(PH[i-1][s['at']-1],.08+s.get('early',0)) for s in sh[1:]]+[e1]
            MIN=54      # shots under 1.8 s look hectic: a short one takes time from its neighbour, or gives way when there is none to spare
            for k in range(len(sh)-1,-1,-1):
                if len(sh)>1 and go[k+1]-go[k]<MIN:
                    if k and go[k+1]-go[k-1]>=2*MIN:go[k]=go[k+1]-MIN
                    elif k<len(sh)-1 and go[k+2]-go[k]>=2*MIN:go[k+1]=go[k]+MIN
                    else:del sh[k];del go[k if k else 1]
            for k,s in enumerate(sh):shots.append(dict(s,line=i,f0=go[k],n=go[k+1]-go[k],id=s.get('id') or (s['src']+'r' if 'src' in s else ident(s['block'],shots))))
        f=st[-1]
    else:
        for i,l in enumerate(S['lines'],1):
            w=wave.open(f"{d}/vo/L{i:02d}.wav");sec=w.getnframes()/w.getframerate()/S.get('tempo',1)
            lead=l.get('lead',0);n=max(round((lead+sec+l.get('pause',.28))*FPS),l.get('min',0));L.append(dict(id=f'L{i:02d}',f0=f,n=n,vo=f/FPS+lead,sec=round(sec,3)))
            sh=[s if isinstance(s,dict) else dict(block=s) for s in l['shots']];W=sum(s.get('w',1) for s in sh);g=f
            for k,s in enumerate(sh):
                e=f+n if k==len(sh)-1 else g+round(n*s.get('w',1)/W);shots.append(dict(s,line=i,f0=g,n=e-g,id=s['src']+'r' if 'src' in s else s.get('id') or ident(s['block'],shots)));g=e
            f+=n
    json.dump(dict(fps=FPS,frames=f,lines=L,shots=shots),open(T,'w'),indent=1);print(f,'frames',round(f/FPS,1),'s');[print(s['id'],s['block'],s['n']) for s in shots]
else:
    only=[x for x in os.environ.get('ONLY','').split(',') if x];C=int(os.environ.get('CHUNK',28));out=[]
    for s in json.load(open(T))['shots']:
        if s['block']=='photo' or 'src' in s or only and s['id'] not in only and s['block'] not in only:continue
        s['n']=math.ceil(s['n']*(1 if s.get('exact') else float(os.environ.get('HEAD',1))));k=math.ceil(s['n']/C)   # interleaved frames, so every machine of a shot has the same load
        for j in range(k):out.append(dict(shot=s['id'],block=s['block'],n=s['n']+s.get('from',0),first=s.get('from',0)+j+1,step=k))
    print(json.dumps(out))
