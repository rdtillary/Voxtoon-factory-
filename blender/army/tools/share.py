import json,sys,collections,glob
for f in sys.argv[1:] or sorted(glob.glob('stories/*/timing.json')):
    T=json.load(open(f));c=collections.Counter()
    for x in T['shots']:
        if x['block']!='photo':c[x['block'].split('@')[0].split(':')[0]]+=x['n']
    t=sum(c.values());print(f.split('/')[1],[(b.split('_',1)[1],round(n/t,2)) for b,n in c.most_common(3)])
