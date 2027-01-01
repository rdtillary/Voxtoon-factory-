import re,os
from scripts import R
V={'n':'Achird','c':'Puck','i':'Charon','d':'Umbriel'};B='/home/user/voxtoon-factory-/voice_jobs/'
for k,s in R.items():
    L=[l.split(' ',1) for l in s.split('\n')];d=f'{B}galti-{k}';os.makedirs(d,exist_ok=True)
    with open(d+'/reel.yaml','w') as f:
        f.write(f'# "5 galtiyan" series: {k}. Voice only; the picture is made by the 3D engine in galti/.\nvoice: Achird\ncast:\n'+''.join(f'  {w}: {{voice: {v}}}\n' for w,v in V.items() if w!='n')+'lines:\n')
        for w,t in L:f.write(f'- say: "{t}"\n'+('' if w=='n' else f'  who: {w}\n'))
    print(k,len(L),sum(len(t) for w,t in L))
