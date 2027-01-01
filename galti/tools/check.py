import re,sys
sys.path.insert(0,'/tmp/g');from comp import parse
B=set(open('/tmp/g/beats.txt').read().split())
for n in sys.argv[1:]:
    H,L=parse(n);x=sum((l['title'] or '').startswith('x') for l in L);c=sum(len(l['text']) for l in L);m=len(H.get('m','').split('|'))
    if x!=5 or m!=5 or not 750<c<1150:print(n,'marks',x,'caption',m,'chars',c)
    for l in L:
        for b in l['beats']:
            q=re.match(r'^(?:([ipow])\.)?([a-z]+)(?:@([a-z]))?!?\^?$',b)
            if b!='#' and (not q or q[2] not in B):print(n,'BAD',b)
        if l['title'] and len(l['title'])>34:print(n,'long title',l['title'])
