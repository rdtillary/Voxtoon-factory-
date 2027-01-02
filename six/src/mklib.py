import json,math,random
# clip library: one beat per line, no text. (name, set, who, beat)
C=[('io_ask','io','i','i.say@i'),('io_stern','io','n','i.stern@j'),('io_smile','io','n','i.smile@j'),('c_nerv','io','n','nervous@c'),('c_stam','io','c','stammer@m'),('wide','io','c','say@t'),('over','io','i','i.say@o'),
('c_sure','io','c','sure@m'),('c_floor','io','n','floor@s'),('c_good','io','n','good@c'),('c_shock','io','n','shock@c'),('io_note','io','n','i.nod@i'),
('hall_w','hall','n','write@w'),('hall_fast','hall','n','fast@m'),('hall_stop','hall','n','stop@c'),('ppdt_w','ppdt','n','calm@w'),('ppdt_c','ppdt','n','think@c'),
('gd_shout','gd','n','argue@w'),('gd_quiet','gd','n','worry@m'),('conf_w','conf','n','nervous@w'),('conf_c','conf','n','worry@c'),
('st_sad','station','n','sad@m'),('st_w','station','n','sad@w'),('dorm_ph','dorm','n','phone@m'),('dorm_read','dorm','n','read@m'),('home_lap','home','n','laptop@m'),('home_ph','home','n','phone@s')]
D=3.6;random.seed(3);L=[];V=[];t=0
for n,s,w,b in C:
    L.append(dict(who=w,beats=[b],scr=None,set=s,title=None,text='x'));V.append(dict(who=w,a=round(t+.02,3),b=round(t+D-.02,3),w=[['x',round(t+.02,3),round(t+D-.02,3)]]));t+=D
c=json.load(open('shows/_cta.json')) if 0 else None
V.append(dict(who='n',a=t,b=t+4,w=[['x',t+i*.2,t+i*.2+.1] for i in range(16)]))
env=[round(max(0,.35+.35*math.sin(i*.9)+.3*math.sin(i*.37+1)),2) for i in range(int((t+6)*30))]
json.dump(dict(name='lib',set='io',lines=L),open('shows/lib.json','w'));json.dump(dict(dur=t+6,lines=V,env=env),open('shows/lib.vo.json','w'));json.dump([c[0] for c in C],open('/tmp/w/clips.json','w'));print(t)
