# enqueue.py NAME... : puts checked reels into galti/queue.json, always in the planned order (/tmp/g/order)
import json,os,sys;sys.path.insert(0,'/tmp/g');from comp import parse
D='/home/user/voxtoon-factory-/galti/';p=D+'queue.json';q=json.load(open(p));O=open('/tmp/g/order').read().split();old=[r for r in q['reels'] if r['name'][6:] not in O];have={r['name'][6:]:r for r in q['reels'] if r['name'][6:] in O}
import subprocess;TR=set(subprocess.run(['git','-C',D,'ls-tree','-r','--full-tree','--name-only','HEAD','galti/reels'],capture_output=True,text=True).stdout.split())
for n in sys.argv[1:]:
    assert all(f'galti/reels/galti-{n}.{e}' in TR for e in('mp4','jpg','txt')),n+' not in git'
    assert all(os.path.getsize(D+f'reels/galti-{n}.{e}')>100 for e in('mp4','jpg','txt')),n
    have.setdefault(n,dict(name='galti-'+n,title=parse(n)[0]['post'].strip()))
q['reels']=old+sorted(have.values(),key=lambda r:(r.get('posted') or '9',O.index(r['name'][6:])));json.dump(q,open(p,'w'),ensure_ascii=False,indent=1);print(len(q['reels']),'waiting',sum(not r.get('posted') for r in q['reels']))
