import sys,os,json;sys.path.insert(0,'/tmp/k');from reels import P
V={'n':'Achird','c':'Puck','i':'Charon'}
def lines(n):
    L=[]
    for si,s in enumerate(P[n]['scenes']):
        for l in s['l']:
            w='n'
            if l[:2] in('i:','c:'):w,l=l[0],l[2:]
            c,t=l.split(' | ');L.append(dict(who=w,cap=c,text=t,s=si))
    return L
def who(L):return [w for w in 'nci' if any(l['who']==w for l in L)]
if __name__=='__main__':
    for n in sys.argv[1:]:
        L=lines(n);d=f'/tmp/w/me/voice_jobs/{n}';os.makedirs(d,exist_ok=True)
        with open(d+'/reel.yaml','w') as f:
            f.write(f'# 6 AM reel {n}. One take per speaker.\nvoice: Achird\nlines:\n')
            for w in who(L):f.write('- say: '+json.dumps(' '.join(l['text'] for l in L if l['who']==w),ensure_ascii=False)+f'\n  who: p{w}\n  voice: {V[w]}\n')
