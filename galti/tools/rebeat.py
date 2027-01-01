import re
E={'garmi':{9:'beg@m, p.worry, worry@c',10:'p.calm, good@c',13:'p.over, stammer@m, worry@c',14:'laugh@m, p.laugh, smile@c'},
'recommend':{9:'proud@m, p.sad, cheer@c',10:'p.sad, calm@m, p.smile',15:'over@m, p.listen, proud@c',16:'p.listen, smile@m, p.smile'},
'screenout':{8:'breathe@c, p.calm',9:'angry@m, p.listen, argue@c',13:'shrug@m, p.say, deny@c',16:'say@m, p.nod'},
'dorm2':{7:'idle@m, p.worry, calm@w',9:'call@m, p.sleepy, laugh@c',11:'grin@m, p.angry',12:'palm@m, p.smile',13:'phone@m, p.calm, idle@c',14:'p.say, laugh@m, calm@w',15:'over@m, p.sad, point@c',16:'p.sad, good@m, p.smile'},
'maa':{6:None,7:'shout@m, i.angry, angry@c',8:'calm@m, i.calm',9:'away@m, i.stern, touch@c',10:'read@m, i.nod',11:'angry@m, i.worry',12:'listen@m, i.say, nod@c',13:'over@m, i.stern',14:'proud@m, i.smile',16:'call@m, i.smile, good@c',17:'i.calm, good@m'}}
for n,d in E.items():
    p=f'/tmp/g/r/{n}.txt';L=open(p).read().split('\n')
    for k,b in d.items():
        if b:L[k-1]=re.sub(r'\[[^]]*\]',f'[{b}]',L[k-1],count=1)
    open(p,'w').write('\n'.join(L))
