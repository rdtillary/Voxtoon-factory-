"""Scenes in every world: python film.py w_<world>_<action>[@sky][:b|:c] OUT.blend. Worlds: env.py. Vehicles and buildings: props.py. List of actions: ACT at the end."""
from props import *
WORLD,ACTION=BLOCK[2:].split('_',1);SKY=os.environ.get('SKY') or dict(desert='dusty',plain='day',hills='day',rock='day',jungle='rain',city='dusty',sea='day',flood='rain',snow='day')[WORLD]
# ---------------------------------------------------------------- people
GREEN=((.075,.085,.040),(.155,.135,.075),(.035,.045,.022),(.21,.19,.12));TAN=((.36,.27,.165),(.25,.17,.095),(.46,.36,.24),(.15,.12,.075));KHAKI=(.36,.28,.15);NAVY=((.045,.055,.075),(.09,.10,.13),(.02,.025,.035),(.16,.17,.19))
UNI=dict(army=dict(camo=GREEN,vest=(.085,.095,.050)),desert=dict(camo=TAN,vest=(.30,.23,.14),hatmat=TAN),old=dict(plain=(.105,.115,.055),vest=(.16,.15,.085),hatcol=(.085,.095,.045)),khaki=dict(plain=KHAKI,vest=(.22,.18,.10),hatcol=(.20,.17,.10)),navy=dict(camo=NAVY,vest=(.03,.033,.04)),air=dict(plain=(.10,.115,.065),hatcol=(.05,.055,.05)),office=dict(camo=GREEN,hatcol=(.10,.012,.012)))
SHIRT=((.62,.60,.55),(.20,.30,.42),(.42,.14,.10),(.55,.45,.25),(.16,.26,.18),(.35,.35,.38));SARI=((.55,.05,.06),(.62,.33,.03),(.06,.22,.30),(.38,.05,.22),(.10,.28,.10),(.55,.42,.06))
def jawan(pose,root,uni=None,hat='helmet',**k):
    u=uni or ('desert' if WORLD=='desert' else 'army')
    if WORLD=='snow':return Man(pose,root,suitcol=(WHITE,OLIVE,BEIGE)[rng.integers(3)],**k)
    return Man(pose,root,kit=dict(UNI[u],tone=float(rng.uniform(.40,.68))),hat=hat,**k)
def person(pose,root,i=0,woman=False,child=1.,**k):
    if WORLD=='snow':return Man(pose,root,suitcol=((.45,.06,.05),(.06,.12,.30),(.10,.10,.12),(.40,.28,.05))[i%4],goggles=False,trouser=(.05,.05,.06),cap=((.30,.26,.20),(.12,.10,.10))[i%2],**k)
    kit=dict(plain=SARI[i%6],legs=SARI[i%6],skirt=SARI[i%6],top=tuple(c*.55 for c in SARI[(i+2)%6]),hatcol=SARI[i%6],boot=(.17,.09,.05),tone=.55) if woman else dict(plain=SHIRT[i%6],legs=((.07,.07,.09),(.16,.13,.10),(.10,.11,.14))[i%3],short=i%2==0,boot=(.05,.04,.035),tone=.5)
    r=root
    if child!=1:r=lambda t:root(t)@Matrix.Scale(child,4)
    return Man(pose,r,kit=kit,hat='scarf' if woman else 'hair',curl=.4,**k)
def idle(i=0,look=(0,0),lean=0,hands=None):return lambda t:dict(lean=lean+.8*math.sin(t*.9+i),head=(look[0]+2*math.sin(t*.8+i),look[1]+4*math.sin(t*.55+i*2)),hands=hands(t) if hands else {},feet={'l':(.13,-.04,0,0,8),'r':(-.13,.05,0,0,-8)})
ATEASE=lambda t:{k:((s*.10,.17,.95),(-s*.8,.1,-.5),(0,1,0)) for k,s in(('l',1),('r',-1))}
PORT={'r':((-.15,-.24,1.00),(.55,-.55,.25),(.35,.75,.25)),'l':((.14,-.33,1.20),(-.25,-.55,.75),(-.75,.45,-.05))}      # rifle across the chest
AIM={'r':((-.075,-.24,1.40),(.10,-.85,.35),(.95,.10,.05)),'l':((.02,-.56,1.41),(-.10,-.65,.70),(-.3,.55,.75))}
def armed(pose,root,hold='port',**k):
    """soldier with a rifle: hold = port (across the chest), aim (at the shoulder), low (hanging, on the move)"""
    H=dict(port=PORT,aim=AIM,low={'r':((-.20,-.20,.92),(.45,-.6,-.3),(.4,.7,.1)),'l':((.16,-.42,1.02),(-.3,-.6,.4),(-.7,.4,.4))})[hold]
    def p(t):q=dict(pose(t));q['hands']=H;q['elbow']={'l':(.55,-.02,.85),'r':(-.60,.10,.95)};return q
    m=jawan(p,root,**k);R=rifle();a,b=np.array(H['r'][0])+(0,0,.0),np.array(H['l'][0]);d=Vector(b-a).normalized();q=Vector((0,-1,0)).rotation_difference(d).to_matrix().to_4x4()
    def fn(t):
        z=pose(t);h=np.array(z.get('hip',(0,0,0)))
        return root(t)@Matrix.Translation(Vector(a+np.array((.02,-.02,-.02))))@q
    held(R.e,fn);return m
def kneel(x,y,yaw,**k):
    """kneeling behind cover with the rifle at the shoulder"""
    r=still(x,y,yaw);dz=-.42;H={s:((v[0][0],v[0][1],v[0][2]+dz),v[1],v[2]) for s,v in AIM.items()}
    m=jawan(lambda t:dict(hip=(0,.05,dz),lean=10,head=(-4,0),hands=H,elbow={'l':(.45,-.1,.6),'r':(-.6,.1,.75)},feet={'l':(.13,-.32,0,0,5),'r':(-.13,.42,.10,55,-5)},knee={'l':(.2,-2,.6),'r':(-.2,-2.,-.6)}),r,**k);R=rifle();held(R.e,lambda t:r(t)@Matrix.Translation((-.055,-.26,1.38+dz+.010*(math.sin(t*23+x)>.93))));return m
def sit(x,y,z,yaw,i=0,maker=None,move=None,hands=None,**k):
    """seated on a bench at height z"""
    base=move or (lambda t:Matrix.Identity(4));L=Matrix.Translation((x,y,z-.86))@Matrix.Rotation(rad(yaw),4,'Z');f={s:(q*.12,-.36,.44,0,0) for s,q in(('l',1),('r',-1))}
    h=hands or (lambda t:{'l':((.13,-.34,.95),(0,-1,-.2),(0,0,-1)),'r':((-.13,-.34,.95),(0,-1,-.2),(0,0,-1))});return (maker or jawan)(lambda t:dict(hip=(0,.05,0),lean=8+1.5*math.sin(t+i),head=(-4,8*math.sin(t*.6+i)),feet=f,hands=h(t),knee={'l':(.25,-3,1.2),'r':(-.25,-3,1.2)}),lambda t:base(t)@L,**k)
def cams(**k):
    """k: a, b, c = lists of (seconds, position, look-at); the block's :b picks the second one"""
    o={q:k.pop(q) for q in('a','b','c') if q in k};return drone(scale(o.get(ANG or 'a') or o['a']),**k)
def crowd(L,maker=None,**k):
    for i,(x,y,a) in enumerate(L):(maker or jawan)(idle(i),still(x,y,a),**k)
def air(n=1200):
    if SKY=='rain':rainfall()
    elif WORLD=='desert':dustfall(n)
    elif WORLD=='snow':snowfall(2600,8,(0,0,3),(-3,.6,-.3))
EXPO=dict(day=0,dawn=.05,dusty=-.05,rain=.15,night=1.0,blue=.65,storm=.2)
def end(e=0):finish(EXPO.get(SKY,0)+e)
# ---------------------------------------------------------------- scenes
def lineup():
    """test picture of the clothes"""
    sky(SKY);U=[('army','helmet'),('desert','helmet'),('old','turban'),('office','beret'),('navy','helmet'),('army','hat')]
    for i,(u,h) in enumerate(U):x=(i%3-1)*.85;y=(i//3)*1.3;(armed if i in(0,2,4) else jawan)(idle(i),still(x,y,0),uni=u,hat=h)
    person(idle(1),still(-1.7,-.1,10),1);person(idle(2),still(1.7,-.1,-10),2,True);kneel(0,-1.4,0);cams(a=[(0,(.3,-4.6,1.5),(0,0,1.0)),(1,(.2,-4.5,1.5),(0,0,1.0))],b=[(0,(-1.5,-2.3,1.6),(-.9,0,1.35)),(1,(-1.5,-2.3,1.6),(-.9,0,1.35))],c=[(0,(1.5,-2.3,1.6),(1.0,0,1.35)),(1,(1.5,-2.3,1.6),(1.0,0,1.35))]);end()
def show():
    """test picture of one vehicle: env PROP"""
    sky(SKY);p=os.environ['PROP'];K=eval(p);put(K,0,0,float(os.environ.get('YAW',40)),float(os.environ['PZ']) if 'PZ' in os.environ else None);r=float(os.environ.get('PR',9));cams(a=[(0,(0,-r,r*.35),(0,0,r*.12)),(1,(.1,-r,r*.35),(0,0,r*.12))],floor=None);end()
ACT=dict(line=lineup,show=show)
CFGW={}
if __name__=='__main__':
    t=time.time();ACT[ACTION]();sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]),compress=True);print('BUILT',BLOCK,round(time.time()-t,1),flush=True)
