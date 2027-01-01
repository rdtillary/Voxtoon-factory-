# comp.py NAME... : /tmp/g/r/NAME.txt -> shows/NAME.json (+ stand-in timings when there is no voice yet)
import sys,re,json,os
W='/tmp/w/shows/'
def parse(n):
    H={};L=[]
    for l in open(f'/tmp/g/r/{n}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        m=re.match(r'^([a-z]+): (.*)$',l)
        if m:H[m[1]]=m[2];continue
        m=re.match(r'^([nicd]) (?:\[([^\]]*)\] ?)?(?:\{([^}]*)\} ?)?(?:\((\w+)\) ?)?(?:(.*?) ?:: )?(.*)$',l);assert m,(n,l)
        L.append(dict(who=m[1],beats=[re.sub(r'\^(@\w)$',r'\1^',b.strip()) for b in m[2].split(',')] if m[2] else [],scr=m[3],set=m[4],title=m[5] or None,text=m[6].strip()))
    return H,L
def spec(n):
    H,L=parse(n);s=dict(name=n,set=H.get('set','io'),lines=L)
    if 'model' in H:s['model']=dict(x.split('=') for x in H['model'].split())
    if 'scr' in H:s['scr']=H['scr']
    if 'guys' in H:s['guys']=H['guys'].replace(' ','').split(',')
    return s
def disp(w):
    D={'एस-एस-बी':'SSB','आई-ओ':'I.O.','पी-आई-क्यू':'PIQ','जी-डी':'GD','जी-टी-ओ':'GTO','पी-पी-डी-टी':'PPDT'};m=re.match(r'^(.*?)([।,!?]*)$',w);return D.get(m[1],m[1])+m[2]
def fake(n,L):
    cta=json.load(open(W+'jawab.vo.json'))['lines'][-1];t=.1;o=[]
    for l in L:
        a=t;q=[]
        for x in l['text'].split():
            d=.10+.040*len(x);q.append([disp(x),round(t,2),round(t+d,2)]);t+=d
        o.append(dict(who=l['who'],a=a,b=t,w=q));t+=.25
    d=t-cta['a'];o.append(dict(who='n',a=t,b=cta['b']+d,w=[[x,p+d,q+d] for x,p,q in cta['w']]));T=cta['b']+d+1.3
    json.dump(dict(dur=T,lines=o,env=[.3]*int(T*30+5),fake=1),open(f'{W}{n}.vo.json','w'),ensure_ascii=False);return T
if __name__=='__main__':
    for n in sys.argv[1:]:
        s=spec(n);json.dump(s,open(f'{W}{n}.json','w'),ensure_ascii=False);v=f'{W}{n}.vo.json'
        T=fake(n,s['lines']) if not os.path.exists(v) or json.load(open(v)).get('fake') else 0
        print(n,len(s['lines']),sum(len(l['text']) for l in s['lines']),round(T))
