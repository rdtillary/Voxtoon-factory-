import json,sys;sys.path.insert(0,'/tmp/k');from reels import P
def job(n,L,dur):
    S=P[n]['scenes'];out=[]
    for i,s in enumerate(S):
        q=[l for l in L if l['s']==i];a=0 if i==0 else q[0]['a']-.1;nx=[l for l in L if l['s']==i+1];b=nx[0]['a']-.1 if nx else dur
        e=dict(k=s['k'],o=s['o'],a=round(a,3),b=round(b,3),at=[round(l['a']-a,3) for l in q])
        if 'hold' in s['o']:e['hold']=[round(q[-1]['b']-a+.1,3),round(q[-1]['b']-a+.1+s['o']['hold'],3)]
        out.append(e)
    json.dump(dict(name=n,dur=round(dur,3),scenes=out,lines=[dict(cap=l['cap'],a=round(l['a'],3),b=round(l['b'],3),who=l['who']) for l in L]),open(f'/tmp/k/web/jobs/{n}.json','w'),ensure_ascii=False)
