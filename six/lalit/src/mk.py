import json,sys,os,subprocess,numpy as np
# lines: (caption with *highlight*, devanagari length for fake times)
C=["Tumne kaha tha... Lalit *recommend hoga* ya nahi? *Aaj pata chalega!*","*Day 30.* Lalit... *SSB pahunch gaya.*","Pehla din, *screening.* Lalit ne apni kahani *shaanti se* sunai... aur *andar!*","WAT, SRT... *60 mein se 60!*","Ground pe... sabse pehle *plank* usi ne uthaya.","Lalit, *30 din pehle* tum kya the?","Lalit muskuraya... Sir, *10 baje tak* sone wala ladka.","Aakhri din. Sab *line mein* khade hain. *Sannata.*","*Chest number 30!*","*RECOMMENDED!*","Mera beta... *afsar banega!*","Maine kaha tha na, *laddoo kaam aayenge!*","Glow-up... *100 percent!*","Lalit ki kahani *poori hui.* Ab *tumhari baari.*","Jahan Lalit ne roz practice ki, wo hai *SSB Arena.* Pro, sirf *99 rupaye* mahina.","Comment karo... *PRO!* Link DM mein."]
W=sys.argv[1] if len(sys.argv)>1 else ''
if W=='fake':
    t=.05;LN=[]
    for c in C:d=max(1.0,len(c)/17);LN.append([t,t+d]);t+=d+.15
    segs=[[a,b,c] for (a,b),c in zip(LN,C)];end=t+.5;LN7=LN
    open('voice.mp3','wb').write(b'')
else:
    d=json.load(open('lines.json'));LN=d['lines'];segs=d['segs'];end=d['end']
S=[0]+[round(a[0]-.08,3) for a in LN[1:]]+[round(end,3)]
g=S[12];k=LN[12];GA=(k[1]-k[0])*.45+.08;GB=min((k[1]-k[0])*.95,S[13]-S[12]-.15)
s=open('scenes.src.html').read().replace('/*S*/[]',json.dumps(S)).replace('GLA',f'{GA:.2f}').replace('GLB',f'{GB:.2f}')
open('scenes.html','w').write(s);json.dump(segs,open('seg.json','w'),ensure_ascii=False)
json.dump(dict(day=30,days_left=0,end=round(end,2),glow_from=96,glow_to=100,glow_t0=round(g+GA,2),glow_t1=round(g+GB,2),scenes=['scenes.html']),open('episode.json','w'))
subprocess.run('cd .. && python3 work/build_episode.py ep30',shell=True,check=True);print(S)
