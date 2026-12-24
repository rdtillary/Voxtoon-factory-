"""Sounds of the army stories, made with the sound-effects skill (github.com/owoevan-dev/sfx-skill), no recordings needed.
python sfx_palette.py; then sfx.py render project.json --output out; the masters are kept in blender/army/masters."""
import sys,os
sys.path.insert(0,os.path.expanduser('~/.sfx-skill/repo/skills/sound-effects/scripts'))
from sfxkit import *
import random
R=random.Random(4)
def env(*p):return [list(x) for x in p]
wind_=[wind(0,12,150,.24,.28,gain=0,spread=.9),wind(0,12,420,.2,.17,gain=-9,spread=.9),noise(0,12,'pink',filt=lp(180),gain=-12)]
storm=[wind(0,12,110,.38,.45,gain=0,spread=1),wind(0,12,650,.36,.5,gain=-8,spread=1),wind(0,12,1700,.4,.7,gain=-17,spread=1),noise(0,12,'brown',filt=lp(140),gain=-9)]
E8=env([0,0,'db'],[1.0,.35],[3.2,1.0],[6.0,.95],[8.0,0,'db'])
aval=[rumble(0,90,8,gain=2,attack=1.5),noise(0,8,'brown',env=E8,filt=lp(320),gain=0),noise(0,8,'pink',env=E8,filt=bp(700,.6),gain=-9),noise(.8,7.2,'white',env=env([0,0,'db'],[3.4,1],[5.4,.8],[7.2,0,'db']),filt=bp(3200,.5),gain=-19)]
for i in range(26):
    t=.3+R.random()*5.8;aval+=[thump(t,R.uniform(70,130),R.uniform(32,48),R.uniform(.25,.6),gain=R.uniform(-13,-5)),noise(t,.22,'pink',env=decay(.22),filt=bp(R.uniform(500,1500),.8),gain=R.uniform(-20,-12))]
crackl=[crack(0,gain=0,cutoff=1800,length=.012),thump(0,120,38,.9,gain=0,glide=.25),noise(0,.5,'pink',env=decay(.5),filt=bp(1300,.7),gain=-6),crack(.09,gain=-5,cutoff=2600),crack(.21,gain=-8,cutoff=2200),rumble(.05,140,1.8,gain=-5)]
rot=[]
for i in range(66):       # blade slap ~11 a second, with turbine and wash
    t=i/11;g=-1.5 if i%2 else 0;rot+=[thump(t,95,48,.085,gain=g),noise(t,.075,'pink',env=decay(.075,.012),filt=bp(420,.8),gain=g-6)]
rot+=[noise(0,6,'pink',filt=bp(900,.5),gain=-19),tone(0,6,640,'saw',filt=bp(1300,2),gain=-34),noise(0,6,'brown',filt=lp(160),gain=-10)]
dig=[noise(0,.10,'white',env=decay(.10,.004),filt=bp(2600,.8),gain=-4),noise(.012,.24,'pink',env=env([0,0],[.02,1],[.24,0,'db']),filt=bp(900,.7),gain=0),thump(0,150,70,.09,gain=-6),modal(0,.18,1850,16,modes=4,hardness=.7,gain=-20),noise(.42,.30,'pink',env=env([0,0],[.08,1],[.30,0,'db']),filt=bp(1500,.6),gain=-11)]
dig[1]['tremolo']={'rate_hz':38,'depth':.6}
boot=[noise(0,.17,'pink',env=env([0,0],[.025,1],[.08,.55],[.17,0,'db']),filt=bp(1250,.7),gain=0),noise(.01,.11,'white',env=decay(.11,.02),filt=bp(3600,.8),gain=-11),thump(0,95,55,.09,gain=-8)]
boot[0]['tremolo']={'rate_hz':52,'depth':.7}
heart=[thump(0,68,40,.19,gain=0),noise(0,.06,'pink',env=decay(.06),filt=bp(300,1),gain=-10),thump(.27,60,38,.16,gain=-4)]
ping=[tone(0,.9,1180,'sine',env=env([0,0],[.004,1],[.9,0,'db']),gain=-2),tone(0,.5,2360,'sine',env=decay(.5,.004),gain=-20)]
flagf=[noise(0,1.6,'pink',env=env([0,0],[.1,1],[1.3,.8],[1.6,0]),filt=bp(650,.7),gain=0)]
flagf[0]['tremolo']={'rate_hz':8.5,'depth':.9}
boom=[thump(0,82,28,2.2,gain=0,glide=.5),rumble(0,110,3.2,gain=-5),noise(0,.7,'pink',env=decay(.7),filt=bp(420,.7),gain=-8),crack(0,gain=-12,cutoff=1300,length=.012)]
drone=[tone(0,12,55,'saw',filt=lp(190),gain=-3),tone(0,12,55.35,'saw',filt=lp(210),gain=-4),tone(0,12,82.4,'sine',gain=-9),noise(0,12,'brown',filt=bp(240,.7),gain=-13)]
riser=[noise(0,2.4,'pink',env=env([0,0,'db'],[2.2,1],[2.4,0]),filt={'type':'bandpass','cutoff':[[0,250],[2.3,3200]],'q':1.1},gain=0),tone(0,2.4,[[0,55],[2.3,110]],'saw',env=env([0,0,'db'],[2.2,1],[2.4,0]),filt=lp(500),gain=-10)]
breath=[noise(0,.95,'pink',env=env([0,0],[.38,1],[.95,0]),filt=bp(1500,.8),gain=0),noise(1.35,1.25,'pink',env=env([0,0],[.25,1],[1.25,0]),filt=bp(850,.8),gain=-2)]
voices={'d1':{'kind':'creature','size':1.3,'pitch':190,'range':6}}
L=dict(use='loop',channels=2,variants=1)
S=[sound('wind','ambience','High glacier wind.',wind_,loop={'seconds':12},**L),sound('storm','ambience','Blizzard.',storm,loop={'seconds':12},**L),
 sound('drone_low','ambience','Dark low note under the story.',drone,loop={'seconds':12},**L),
 sound('avalanche','impact','Avalanche coming down.',aval,channels=2,variants=1,chain={'saturation':{'drive':.4,'mix':.4},'room':{'size':3,'decay':2.6,'mix':.22}}),
 sound('icecrack','impact','The ice wall breaking.',crackl,channels=2,variants=2,vary={'pitch_cents':60},chain={'room':{'size':3,'decay':2.8,'mix':.35}}),
 sound('rotor','foley','Helicopter close by.',rot,channels=2,variants=1,chain={'saturation':{'drive':.3,'mix':.4},'room':{'size':2.5,'decay':.9,'mix':.12}}),
 sound('dig','foley','Shovel in hard snow.',dig,variants=5,vary={'pitch_cents':120,'time_pct':10,'gain_db':2}),
 sound('boot','foley','Boot on packed snow.',boot,variants=6,vary={'pitch_cents':140,'time_pct':12,'gain_db':2}),
 sound('heart','foley','Heartbeat.',heart,variants=2,vary={'pitch_cents':20}),
 sound('ping','scifi','Radar ping.',ping,channels=2,variants=1,chain={'room':{'size':2.5,'decay':2.4,'mix':.4}}),
 sound('flagflap','foley','Flag in the wind.',flagf,variants=3,vary={'time_pct':12,'pitch_cents':120}),
 sound('boom','impact','Deep hit.',boom,channels=2,variants=2,vary={'pitch_cents':40},chain={'saturation':{'drive':.5,'mix':.5},'room':{'size':3,'decay':2.8,'mix':.28}}),
 sound('riser','foley','Tension rise.',riser,channels=2,variants=1),sound('breath','foley','Slow breath in the cold.',breath,variants=2,vary={'time_pct':8}),
 sound('whoosh','foley','Drone rushing past.',[whoosh(0,1.0,160,1500,peak=.6),noise(0,1.0,'brown',env=env([0,0],[.6,1],[1.0,0]),filt=lp(200),gain=-6)],channels=2,variants=4,vary={'pitch_cents':200,'time_pct':18}),
 sound('radio','scifi','Radio hiss and click.',[noise(0,.5,'white',env=env([0,1],[.45,.8],[.5,0]),filt=bp(2200,1.4),gain=-3),crack(0,gain=-4),crack(.48,gain=-4)],variants=2)]
# ---- desert, runway, sea, flood and night
sea=[wind(0,12,300,.18,.55,gain=0,spread=1),noise(0,12,'brown',filt=lp(260),gain=-3),wind(0,12,1500,.22,.9,gain=-11,spread=1)]
rain=[noise(0,12,'white',filt=bp(5200,.4),gain=-6),noise(0,12,'pink',filt=bp(1500,.5),gain=-4),noise(0,12,'brown',filt=lp(200),gain=-12)]
prop=[tone(0,6,68,'saw',filt=lp(420),gain=-3),tone(0,6,68.5,'saw',filt=lp(380),gain=-5),tone(0,6,136.5,'saw',filt=lp(700),gain=-12),noise(0,6,'pink',filt=bp(700,.5),gain=-12),noise(0,6,'brown',filt=lp(170),gain=-6)]
prop[0]['tremolo']={'rate_hz':17,'depth':.45}
jet=[noise(0,5,'pink',env=env([0,0,'db'],[1.7,1],[2.4,.8],[5,0,'db']),filt={'type':'bandpass','cutoff':[[0,2600],[1.7,1500],[5,300]],'q':.5},gain=0),noise(0,5,'brown',env=env([0,0,'db'],[1.9,1],[5,0,'db']),filt=lp(300),gain=0),tone(0,5,[[0,2500],[1.6,2300],[2.2,1500],[5,1100]],'saw',env=env([0,0,'db'],[1.6,1],[3,0,'db'],[5,0]),filt=bp(2200,2),gain=-26)]
tank=[noise(0,6,'brown',filt=lp(240),gain=0),tone(0,6,42,'saw',filt=lp(260),gain=-2),noise(0,6,'pink',filt=bp(900,.7),gain=-13)]
tank[1]['tremolo']={'rate_hz':14,'depth':.6}
for i in range(54):tank+=[modal(i/9+R.uniform(-.012,.012),.10,R.uniform(620,900),9,modes=4,hardness=.6,gain=R.uniform(-11,-6))]
gun=[crack(0,gain=0,cutoff=2600,length=.014),thump(0,110,34,.8,gain=1,glide=.2),noise(0,.9,'pink',env=decay(.9),filt=bp(600,.6),gain=-4),rumble(.05,120,1.6,gain=-7)]
burst=[]
for i in range(6):burst+=[crack(i*.095,gain=-1,cutoff=3200,length=.008),thump(i*.095,160,70,.07,gain=-4),noise(i*.095,.09,'pink',env=decay(.09),filt=bp(1300,.7),gain=-7)]
blaze=[noise(0,8,'brown',filt=lp(420),gain=-4),noise(0,8,'pink',filt=bp(800,.5),gain=-14)]
blaze[0]['tremolo']={'rate_hz':5.5,'depth':.4}
for i in range(60):blaze+=[crack(R.uniform(0,7.9),gain=R.uniform(-9,3),cutoff=R.uniform(1800,4200),length=R.uniform(.002,.007))]
clank=[modal(0,.7,R.uniform(480,560),26,modes=6,hardness=.8,gain=0),crack(0,gain=-6,cutoff=3000,length=.004),thump(0,140,70,.08,gain=-8)]
crick=[]
for i in range(20):crick+=[tone(i*.4+R.uniform(0,.05),.14,4300,'sine',env=env([0,0],[.02,1],[.12,.8],[.14,0]),gain=-10,tremolo={'rate_hz':42,'depth':.9})]
crick+=[noise(0,8,'pink',filt=lp(500),gain=-16)]
splash=[noise(0,.9,'white',env=env([0,0],[.02,1],[.9,0,'db']),filt=bp(1700,.5),gain=0),thump(0,150,60,.14,gain=-3),noise(.12,.8,'pink',env=decay(.8,.05),filt=bp(3200,.6),gain=-8)]
S+=[sound('sea','ambience','Open sea.',sea,loop={'seconds':12},**L),sound('rain','ambience','Heavy monsoon rain.',rain,loop={'seconds':12},**L),sound('prop','ambience','Propeller plane engine.',prop,loop={'seconds':6},**L),
 sound('jet','foley','Jet passing low.',jet,channels=2,variants=2,vary={'pitch_cents':150,'time_pct':10},chain={'saturation':{'drive':.4,'mix':.4},'room':{'size':3,'decay':2,'mix':.15}}),
 sound('tank','ambience','Tank engine and tracks.',tank,loop={'seconds':6},**L),
 sound('gun','impact','Cannon shot.',gun,channels=2,variants=3,vary={'pitch_cents':120},chain={'saturation':{'drive':.5,'mix':.5},'room':{'size':3,'decay':2.4,'mix':.25}}),
 sound('burst','impact','Short machine gun burst, far.',burst,channels=2,variants=3,vary={'pitch_cents':100,'time_pct':12},chain={'room':{'size':3,'decay':1.8,'mix':.4}}),
 sound('blaze','ambience','Big fire.',blaze,loop={'seconds':8},**L),sound('clank','foley','Steel parts of a bridge.',clank,variants=4,vary={'pitch_cents':250,'gain_db':3},chain={'room':{'size':2,'decay':.8,'mix':.15}}),
 sound('crickets','ambience','Quiet night.',crick,loop={'seconds':8},**L),sound('splash','foley','Water splash.',splash,variants=3,vary={'pitch_cents':200,'time_pct':15})]
save('project.json','Army stories',S)
