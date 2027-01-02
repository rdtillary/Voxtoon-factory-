# fake timings for a look at the pictures before the voice exists
import sys,json;sys.path.insert(0,'/tmp/k');from reels import P;from vo import lines
import os;os.makedirs('/tmp/k/web/jobs',exist_ok=True)
for n in sys.argv[1:] or P:
    t=.08;L=lines(n);out=[]
    for i,l in enumerate(L):
        d=max(.7,len(l['text'])/16);l['a']=t;l['b']=t+d;t+=d+.15
        o=P[n]['scenes'][l['s']]['o']
        if 'hold' in o and (i+1==len(L) or L[i+1]['s']!=l['s']):t+=o['hold']
    from build import job;job(n,L,t+.6)
