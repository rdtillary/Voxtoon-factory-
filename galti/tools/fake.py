# stand-in timings (no voice yet) so the scenes can be looked at
import json
exec(open('/tmp/g/scripts.py').read().split('\nif __name__')[0])
cta=json.load(open('/tmp/w/shows/jawab.vo.json'))['lines'][-1]
for k in('trap','ppdt','waiting','piq','lecturette'):
    ls=R[k].split('\n') if isinstance(R[k],str) else R[k];t=.1;L=[]
    for l in [x for x in ls if x.strip()]:
        w,s=l.split(' ',1);W=[];a=t
        for x in s.split():
            d=.13+.045*len(x);W.append([x,round(t,2),round(t+d,2)]);t+=d
        L.append(dict(who=w,a=a,b=t,w=W));t+=.25
    d=t-cta['a'];L.append(dict(who='n',a=t,b=cta['b']+d,w=[[x,p+d,q+d] for x,p,q in cta['w']]));T=cta['b']+d+1.3
    json.dump(dict(dur=T,lines=L,env=[.3]*int(T*30+5)),open(f'/tmp/w/shows/{k}.vo.json','w'))
