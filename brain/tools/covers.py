# covers.py NAME... : cover (face + strong expression, top line + big yellow line) and caption of each reel, into galti/reels/
import sys,json,os,subprocess,zlib;sys.path.insert(0,'/tmp/g');from comp import parse
P=dict(shock=9,phone=10,shout=10,angry=8,argue=8,sleepy=8,yawn=9,sad=7,floor=6,scratch=7,point=8,grin=6,proud=6,worry=6,laugh=7,over=5,beg=8,tie=7,watch=7,arms=7,cross=7,eat=8,eatfast=10,fists=7,ceil=6,stammer=5,touch=6,nervous=6,slouch=7,deny=6,call=7,read=4,fast=5,clap=5,carry=7,run=6,**{'raise':5})
OV=json.load(open('/tmp/g/cover_ov.json')) if os.path.exists('/tmp/g/cover_ov.json') else {}
OUT='/home/user/voxtoon-factory-/galti/reels/'
TAIL='\n\nSSB ki poori taiyari ke liye comment karo "SSB", link DM mein mil jayega.\nUs dost ko bhejo jiska SSB aane wala hai.\n\n#ssb #ssbinterview #nda #cds #indianarmy #defenceaspirants #ssbarena\n'
def pick(n,L):
    io=parse(n)[0].get('set','io') in('io','piq','conf');P_=dict(P)
    if io:P_.update(shout=5,point=5,argue=6.5,call=6)      # seated, an arm thrown forward hides the chest and looks odd
    S=json.load(open(f'/tmp/g/{n}.tl.json'))['S'];c=[]
    for i,l in enumerate(L):
        sh=[s for s in S if s[2]==i+1 or (i==0 and s[2] is None and s[0]==0)];k=len(sh);b=l['beats']
        if not b or b[0]=='#':continue
        for q,s in enumerate(sh):
            x=b[min(len(b)-1,q*len(b)//k)];nm,_,cam=x.partition('@');cam=cam[:1]
            if '.' in nm or nm.strip('!^') not in P_ or cam not in('m','c'):continue
            c.append((P_[nm.strip('!^')]+(1.5 if (l['title'] or '')[:1]=='x' else .5 if l['who']=='c' else 0)+(1 if cam=='m' else 0)+(zlib.crc32((n+str(i)).encode())%100)/60,round(s[0]+(s[1]-s[0])*.62,2),nm+'@'+cam))
    return sorted(c,reverse=True)[:5]
for n in sys.argv[1:]:
    H,L=parse(n);top,big=[x.strip() for x in H['cover'].split('|')];c=pick(n,L);t=OV.get(n) or (c[0][1] if c else 6);print(n,t,c,flush=True)
    d=f'/home/user/voxtoon-factory-/galti/jobs/{n}';os.makedirs(d,exist_ok=True);json.dump(dict(top=top,big=big,t=([t]+[x[1] for x in c if x[1]!=t])[:5]),open(f'{d}/{n}.cover.json','w'),ensure_ascii=False)
    open(OUT+f'galti-{n}.txt','w').write(H['cap'].strip()+'\n\n'+'\n'.join(f'{i+1}. {x.strip()}' for i,x in enumerate(H['m'].split('|')))+TAIL)
