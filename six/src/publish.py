# publish.py json|post NAME... : TR Pilot body for a finished reel (video + cover already pushed)
import sys,re,json,os,urllib.request,datetime
sys.path.insert(0,'/tmp/k');import reels as Q
RAW='https://raw.githubusercontent.com/rdtillary/Voxtoon-factory-/claude/project-thread-tnyzpi/six/'
START='https://ssbarena.onrender.com/start?utm_source=youtube&utm_medium=shorts'
DEC=['pro-promo-%d'%i for i in(1,2,3,4)]
PD=dict(zip(['pro-pehla-interview','pro-promo-1','pro-srt-30','pro-promo-2','pro-screening','pro-piq-pakda','pro-promo-3','pro-wat-failure','pro-30din','pro-promo-4','pro-do-dost','pro-99-hisaab'],['2027-01-%02d'%d for d in(5,7,9,12,14,16,19,21,23,26,28,30)]))
DATE={**PD,**{n:d for d,n in Q.ORDER_EXAM}}
def body(n):
    r=Q.P[n];cap=r['cap'].strip()
    lines=[l for l in cap.split('\n')]
    rest=re.sub(r'(Aur link chahiye toh |Link chahiye\? )?[Cc]omment karo PRO[^\n]*','',cap).strip()
    if not any('comment' in l.lower() and 'PRO' in l for l in lines):cap+='\n\nComment karo PRO, link DM mein aa jayega.'
    tg=Q.TAGS[r['tag']]
    f=f'/tmp/k/out/{n}.mp4';b=dict(title=r['title'],videoUrl=RAW+f'reels/{n}.mp4',fileName=f'{n}.mp4',fileSizeBytes=os.path.getsize(f),coverUrl=RAW+f'covers/{n}.jpg',caption=cap+'\n\n'+tg,job='promo' if n.startswith('pro-') else 'exam',youtubeTitle=r['yt'],youtubeDescription=rest+'\n\nFree practice: '+START+'\n\n'+tg,tags=[r['tag'],'six-am'])
    if n in DATE:b['showFrom']=DATE[n]
    if r.get('since'):b['showFrom']=max(b.get('showFrom',''),r['since'])
    if r.get('until'):b['showUntil']=r['until']
    return b
if __name__=='__main__':
    for n in sys.argv[2:]:
        b=body(n)
        if sys.argv[1]=='json':print(json.dumps(b,ensure_ascii=False,indent=1));continue
        q=urllib.request.Request('https://trpilot.vercel.app/api/reels',json.dumps(b).encode(),{'content-type':'application/json'})
        try:print(n,urllib.request.urlopen(q,timeout=90).read()[:400])
        except urllib.error.HTTPError as e:print(n,e.code,e.read()[:400])
