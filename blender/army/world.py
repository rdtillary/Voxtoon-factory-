"""Scenes in every world: python film.py w_<world>_<action>[@sky][:b|:c] OUT.blend. Worlds: env.py. Vehicles and buildings: props.py. List of actions: ACT at the end."""
from props import *
WORLD,ACTION=BLOCK[2:].split('_',1);SKY=os.environ.get('SKY') or dict(desert='dusty',plain='day',hills='day',rock='day',jungle='day',city='dusty',sea='day',flood='rain',valley='day',cliff='day',snow='day')[WORLD]
# ---------------------------------------------------------------- people
GREEN=((.075,.085,.040),(.155,.135,.075),(.035,.045,.022),(.21,.19,.12));TAN=((.36,.27,.165),(.25,.17,.095),(.46,.36,.24),(.15,.12,.075));KHAKI=(.36,.28,.15);NAVY=((.045,.055,.075),(.09,.10,.13),(.02,.025,.035),(.16,.17,.19))
UNI=dict(army=dict(camo=GREEN,vest=(.085,.095,.050)),desert=dict(camo=TAN,vest=(.30,.23,.14),hatmat=TAN),old=dict(plain=(.105,.115,.055),vest=(.16,.15,.085),hatcol=(.085,.095,.045)),khaki=dict(plain=KHAKI,vest=(.22,.18,.10),hatcol=(.20,.17,.10)),navy=dict(camo=NAVY,vest=(.03,.033,.04)),air=dict(plain=(.10,.115,.065),hatcol=(.05,.055,.05)),office=dict(camo=GREEN,hatcol=(.10,.012,.012)))
SHIRT=((.62,.60,.55),(.20,.30,.42),(.42,.14,.10),(.55,.45,.25),(.16,.26,.18),(.35,.35,.38));SARI_=[(.55,.05,.06),(.62,.33,.03),(.06,.22,.30),(.38,.05,.22),(.10,.28,.10),(.55,.42,.06)]
def jawan(pose,root,uni=None,hat='helmet',**k):
    u=uni or ('desert' if WORLD=='desert' else 'army')
    if WORLD=='snow':return Man(pose,root,suitcol=(WHITE,OLIVE,BEIGE)[rng.integers(3)],**k)
    return Man(pose,root,kit=dict(UNI[u],tone=float(rng.uniform(.40,.68))),hat=hat,**k)
def person(pose,root,i=0,woman=False,child=1.,**k):
    if WORLD=='snow':return Man(pose,root,suitcol=((.45,.06,.05),(.06,.12,.30),(.10,.10,.12),(.40,.28,.05))[i%4],goggles=False,trouser=(.05,.05,.06),cap=((.30,.26,.20),(.12,.10,.10))[i%2],**k)
    kit=dict(plain=SARI_[i%6],legs=SARI_[i%6],skirt=SARI_[i%6],top=tuple(c*.55 for c in SARI_[(i+2)%6]),hatcol=SARI_[i%6],boot=(.17,.09,.05),tone=.55) if woman else dict(plain=SHIRT[i%6],legs=((.07,.07,.09),(.16,.13,.10),(.10,.11,.14))[i%3],short=i%2==0,boot=(.05,.04,.035),tone=.5)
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
    o={q:k.pop(q) for q in('a','b','c') if q in k};K=o.get(ANG or 'a') or o['a'];e=K[-1][0];live=k.pop('live',False) or not k.get('base') and abs(e-D)<1e-6;r=glide(K if live or abs(e-D)<1e-6 else scale(K),live=live,**k)
    if SKY=='rain':sc.camera.data.clip_start=.7      # no huge drops right in front of the lens
    return r
def track(p0,p1,fn,n=12,up=0):
    """camera keys: drift from p0 to p1 while looking at a fast object; fn(t) = where it is"""
    return [(D*i/n,tuple(np.array(p0)+(np.array(p1)-np.array(p0))*i/n),tuple(np.array(fn(D*i/n),float)+(0,0,up))) for i in range(n+1)]
def ride(B,o0,o1,l0,l1):
    """camera keys next to something fast: B(t) = where it is, o = camera seen from it (start, end), l = look-at seen from it"""
    v=lambda t,o:tuple(np.array(B(t),float)+np.array(o,float));return [(0,v(0,o0),v(0,l0)),(D,v(D,o1),v(D,l1))]
def crowd(L,maker=None,**k):
    for i,(x,y,a) in enumerate(L):(maker or jawan)(idle(i),still(x,y,a),**k)
def air(n=1200):
    if SKY=='rain':rainfall()
    elif WORLD=='desert':dustfall(n)
    elif WORLD=='snow':snowfall(2600,8,(0,0,3),(-3,.6,-.3))
EXPO=dict(day=0,dawn=.05,dusty=-.05,rain=.6,night=1.25,blue=.65,storm=.2)
def end(e=0):finish(EXPO.get(SKY,0)+dict(jungle=1.9 if SKY!='rain' else 1.5).get(WORLD,0)+(.45 if WORLD=='hills' and SKY=='night' else 0)+e)
# ---------------------------------------------------------------- scenes
def lineup():
    """test picture of the clothes"""
    sky(SKY);U=[('army','helmet'),('desert','helmet'),('old','turban'),('office','beret'),('navy','helmet'),('army','hat')]
    for i,(u,h) in enumerate(U):x=(i%3-1)*.85;y=(i//3)*1.3;(armed if i in(0,2,4) else jawan)(idle(i),still(x,y,0),uni=u,hat=h)
    person(idle(1),still(-1.7,-.1,10),1);person(idle(2),still(1.7,-.1,-10),2,True);kneel(0,-1.4,0);cams(a=[(0,(.3,-4.6,1.5),(0,0,1.0)),(1,(.2,-4.5,1.5),(0,0,1.0))],b=[(0,(-1.5,-2.3,1.6),(-.9,0,1.35)),(1,(-1.5,-2.3,1.6),(-.9,0,1.35))],c=[(0,(1.5,-2.3,1.6),(1.0,0,1.35)),(1,(1.5,-2.3,1.6),(1.0,0,1.35))]);end()
def show():
    """test picture of one vehicle: env PROP"""
    sky(SKY);p=os.environ['PROP'];K=eval(p);K=K if isinstance(K,(tuple,list)) else [K];[put(q,i*float(os.environ.get('PX',9)),0,float(os.environ.get('YAW',40)),float(os.environ['PZ']) if 'PZ' in os.environ else None) for i,q in enumerate(K)];(lambda *a:0)(K,0,0,float(os.environ.get('YAW',40)),float(os.environ['PZ']) if 'PZ' in os.environ else None);r=float(os.environ.get('PR',9));cams(a=[(0,(0,-r,r*.35),(0,0,r*.12)),(1,(.1,-r,r*.35),(0,0,r*.12))],floor=None);end()
def run_(v=2.7,ph=0):return walk(v,.72,ph,16,swing=1.5,head=(-8,0))
def at(x,y,z,yaw=0):m=Matrix.Translation((x,y,z))@Matrix.Rotation(rad(yaw),4,'Z');return lambda t:m
def movers(L,v=1.1,T=1.1,maker=None,**k):
    for i,(x,y,a) in enumerate(L):(maker or jawan)(walk(v,T,i*.37,8,head=(-4,0)),march(x,y,a,v),**k)
def strip(w=11,L=420,craters=(),y0=-60):
    """concrete runway along Y"""
    m=dirty('runway',(.21,.205,.20),.9,.35);xs=np.linspace(-w,w,45);ys=np.unique(np.concatenate([np.linspace(-26,40,331),np.linspace(y0,L,90)]));X,Y=np.meshgrid(xs,ys);Z=.09+0*X;hole=np.zeros_like(X)
    for cx,cy,r in craters:d=np.hypot(X-cx,Y-cy)/r+.12*fbm(X*1.7,Y*1.7,0*X+cx,3);hole=np.maximum(hole,ss(1.05,.8,d));Z=Z-ss(1.02,.35,d)*r*.42+.22*np.exp(-((d-1.08)/.13)**2)
    v=np.stack([X,Y,Z],-1).reshape(-1,3);nx=len(xs);f=[[j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i] for j in range(len(ys)-1) for i in range(nx-1)];o=mesh('strip',v,f,m,smooth=False);o.data.materials.append(dirty('soil',(.17,.115,.07),.95));h=hole.ravel()
    for p,q in zip(o.data.polygons,f):
        if h[q].mean()>.5:p.material_index=1
    w_=shade('wline',(.8,.8,.8),.7)
    for i in range(24):
        y=-50+i*18
        if all(math.hypot(cx,cy-y)>cr+5 for cx,cy,cr in craters):mesh('ln',[(-.25,y-4,.10),(.25,y-4,.10),(.25,y+4,.10),(-.25,y+4,.10)],[[0,1,2,3]],w_,smooth=False)
    r=np.random.default_rng(6)
    for cx,cy,cr in craters:
        for _ in range(26):a=r.uniform(0,6.3);d=cr*r.uniform(1.0,1.7);K=Kit('c');K.box((0,0,0),tuple(r.uniform(.08,.45,3)*(1,1,.5)),m,.02);K.e.location=(cx+d*math.cos(a),cy+d*math.sin(a),.16);K.e.rotation_mode='XYZ';K.e.rotation_euler=r.normal(0,.4,3)
# ---- desert war
def tanks():
    """armoured column rolling at the camera"""
    sky(SKY)
    for i,(x,y) in enumerate(((0,4),(-9,13),(8,16),(-3,27),(14,33),(-17,31),(4,43),(-11,49),(20,52),(-26,50))):
        K=tank(SAND,turret=(-6,4,-3)[i%3],gun=4);drive(K,x,y+5,0,3.2,rock=.012);dust=puff_smoke
        for s in(-1,1):K.box((s*1.0,-3.0,1.12),(.22,.10,.18),glow('thead',(1,.90,.70),9))
        if SKY in('night','blue') and i<4:l=lamp((0,-3.2,1.2),500,(1,.88,.65),.08,'SPOT',angle=.8);l.parent=K.e;l.rotation_euler=(rad(84),0,math.pi)
    for i in range(7):x=(-9,0,8,-3,14,-17,4)[i];y=(20,11,23,34,40,38,50)[i];puff_smoke(x,y,0,9,2.4,.9,(.3,1.6),(.55,.42,.27),False,.32,3.,i)
    air();cams(a=[(0,(-22,-46,15),(0,16,1)),(1.6,(-8,-20,4),(0,10,1.2)),(3,(4.2,-9.5,1.1),(0,6,1.2)),(4.4,(6.5,-9,2.0),(-1,10,1.3))],b=[(0,(-3.6,-14,.55),(0,4,1.4)),(3,(-3.0,-10.5,.6),(1,6,1.6))],lens=17);end()
def post():
    """small company post on a dune, sandbags, rifles at the shoulder"""
    sky(SKY)
    for x,y,a,w in((0,-1.1,0,4.6),(-4.4,.3,28,3.2),(4.4,.3,-28,3.2)):sandbags(x,y,a,w,5)
    for x,y,a in((-1.4,-.35,4),(-.1,-.35,-3),(1.3,-.35,6),(-4.1,1.2,25),(4.3,1.2,-26)):kneel(x,y,a,uni='old',hat=('turban','helmet')[int(x*7)%2])
    if WORLD!='snow':put(jeep(gun=True),3.0,6.0,-12)
    armed(idle(3,(0,10)),still(.4,3.2,10),uni='old',hat='turban');f=flag(-2.6,5.6,gz(-2.6,5.6),4.4,1.9,1.0)
    if SKY in('night','blue'):
        flash(-1.45,-1.55,1.05,[D*.2,D*.45,D*.7],350,(1,.65,.3),.10);flash(1.25,-1.55,1.05,[D*.3,D*.55,D*.85],350,(1,.65,.3),.10);flash(2.7,3.6,1.6,[D*.4],2500);tracers(26,(0,-2,1.2),(0,-160,3),3.5);flash(-14,-60,2,[D*.25,D*.75],60000,size=3);flash(18,-75,2,[D*.5],60000,size=3);lamp((0,2.2,1.4),60,(1,.6,.28),.2)
    air();cams(a=[(0,(-9,-13,4.4),(0,0,1)),(1.5,(-2.6,-4.6,1.35),(0,.4,1.0)),(3,(2.6,-4.2,1.3),(.2,.6,1.05)),(4.4,(7,-5,3.6),(0,2,1))],b=[(0,(2.6,3.4,2.4),(-.6,-3,1.0)),(3,(-1.8,3.0,2.1),(.8,-8,1.0))],c=[(0,(4.8,2.0,1.9),(2.8,6,1.5)),(3,(5.6,3.6,1.7),(2.6,6.4,1.5))],lens=17);end(.1)
def jets():
    """two fighters come in low"""
    sky(SKY);v=70;Y=lambda t,y:y-150-40+v*D*.72-v*t
    for i,(x,y) in enumerate(((0,150),(-14,172))):
        K=jet(enemy=WORLD=='plain' and SKY=='night');held(K.e,lambda t,x=x,y=y,i=i:Matrix.Translation((x+4*math.sin(t*.8),Y(t,y),15+i*2+1.5*math.sin(t*1.7+i)))@Matrix.Rotation(rad(12*math.sin(t*1.1+i)),4,'Y'))
    if WORLD=='desert':
        for x,y in((-20,60),(16,85),(4,110)):puff_smoke(x,y,0,16,3,5,(2,.4),seed=int(y));put(tank(),x,y,int(x)*5)
    L_=lambda t:(-5,Y(t,160),16);air();cams(a=ride(L_,(20,-31,1),(15,-27,3),(0,4,0),(1,3,0)),b=ride(L_,(-17,36,9),(-10,31,7),(0,-8,-1),(1,-8,-1)),lens=17,base=L_);end()
def burning():
    """knocked out tanks in the morning"""
    sky(SKY)
    for i,(x,y,a) in enumerate(((0,3,35),(-9,13,-60),(9,17,100),(-4,30,15),(17,36,-30),(-19,34,75))):
        K=tank(tuple(c*.45 for c in SAND) if i<3 else SAND,turret=(40,-70,120)[i%3],gun=-3);put(K,x,y,a);puff_smoke(x,y+.4,1.3,20,1.7,3.6,(1.6,.3),fire=i<3,seed=i+2)
    movers(((-3.2,-4,150),(3.4,-5.2,165)),.9,uni='old',hat='helmet');air()
    cams(a=[(0,(-16,-22,9),(0,10,3)),(1.6,(-5,-9,2.0),(0,4,1.8)),(3.2,(3.6,-6.4,1.6),(-1,8,2.2)),(4.8,(12,-10,8),(0,20,3))],b=[(0,(.6,-6.2,1.2),(0,3,1.8)),(3,(.2,-8.6,1.6),(0,4,2.4))],lens=17);end()
# ---- airfield
def bombed():
    """craters on the runway, smoke at night"""
    sky(SKY);C=((-1,3,3.6),(4,15,3.0),(-5,27,3.4),(2,42,4));strip(craters=C)
    for x,y,r in C[:3]:puff_smoke(x,y,-1.0,16,1.9,3.4,(1.3,.5),fire=True,seed=int(y))
    air();cams(a=[(0,(10,-60,34),(0,20,0)),(1.6,(5,-22,10),(0,8,0)),(3.4,(3.4,-7,2.4),(-1,5,.3)),(4.8,(-5,-3,5),(0,18,0))],b=[(0,(-6,-3.6,1.5),(-1,4,.2)),(3,(-4,-4.4,2),(0,8,.6))],lens=17);end()
def greens():
    for i,c in enumerate(((.05,.17,.05),(.09,.22,.08),(.04,.13,.06),(.12,.20,.05),(.06,.19,.10),(.10,.16,.04))):SARI_[i]=c
def repair():
    """villagers, mostly women, fill the craters by hand"""
    sky(SKY);greens();strip(craters=((0,3,2.7),(-3,17,3.0),(4,30,3.2)));L=[((-1.9,.1),30,'dig',0,1.9,WHITE),((2.6,1.4),-60,'dig',.45,2.1,OLIVE)];K_=0
    for i,(x,y,a,b) in enumerate(((-2.9,2.0,70,1),(-2.4,4.9,120,1),(-3.3,-.2,130,0),(2.9,4.3,-110,1),(1.2,6.3,190,1),(-.9,6.6,170,1),(3.1,.2,-150,1))):
        def p(t,i=i):u=.5-.5*math.cos(t*2.4+i*1.3);return dict(hip=(0,.04,-.16*u),lean=18+34*u,head=(-8,0),hands={'l':((.13,-.52+.05*u,.98-.52*u),(0,-.8,-.6),(-1,0,0)),'r':((-.13,-.52+.05*u,.98-.52*u),(0,-.8,-.6),(1,0,0))},knee={'l':(.3,-2.4,.6),'r':(-.3,-2.4,.6)})
        person(p,still(x,y,a),i,woman=b)
        bk=Kit('bk');bk.cyl(.13,(0,0,-.09),(0,0,.05),dirty('basket',(.30,.20,.09)),16,.21);bk.cyl(.18,(0,0,.03),(0,0,.085),dirty('soil',(.17,.115,.07),.95),14,.10);r=still(x,y,a);held(bk.e,lambda t,r=r,i=i:r(t)@Matrix.Translation((0,-.62,.92-.56*(.5-.5*math.cos(t*2.4+i*1.3)))))
    for i,(x,y,a) in enumerate(((-6,12,-160),(-5.2,14.5,-150),(6.5,9,200),(7,12,190),(-7,20,170),(6,22,200),(-1,24,180),(1.5,25,175))):person(walk(.9,1.1,i*.4,6,hands=lambda t:{'l':((.12,-.10,1.80),(-.3,0,1),(-1,0,0)),'r':((-.12,-.10,1.80),(.3,0,1),(1,0,0))}),march(x,y,a,.9),i+1,woman=i%5!=2)
    air(500);cams(a=[(0,(9,-24,11),(0,8,0)),(1.6,(3.4,-6.4,2.2),(0,3,.6)),(3.2,(-3.6,-3.4,1.5),(0,4,.7)),(4.8,(-8,-6,6),(0,14,0))],b=[(0,(1.6,-3.4,1.35),(-.4,3,.6)),(3,(-.8,-3.8,1.6),(0,5,.7))],c=[(0,(0,-6,22),(0,10,0)),(3,(0,2,13),(0,16,0))],lens=17);end()
def hide():
    """crouching in the scrub while a bomber passes"""
    sky(SKY);greens()
    for i,(x,y,a) in enumerate(((-1.0,0,15),(0,.5,-5),(1.0,.1,-20),(-1.9,.9,30),(1.9,1.0,-30),(.4,1.6,5))):person(lambda t,i=i:dict(hip=(0,.12,-.52),lean=38,head=(-26+6*math.sin(t+i),10*math.sin(t*.7+i)),hands={'l':((.12,-.36,.62),(-.5,-.4,.7),(0,.9,.3)),'r':((-.12,-.36,.62),(.5,-.4,.7),(0,.9,.3))},feet={'l':(.13,-.22,0,0,8),'r':(-.13,.16,.05,35,-8)},knee={'l':(.35,-2.5,.7),'r':(-.35,-2.5,.5)}),still(x,y,a),i,woman=i!=4)
    r=np.random.default_rng(3);bark=mat('bark2',(.13,.09,.06),.9);B=[env_.bush(scene_,r,[env_.leafmat(scene_,'hideb',(.075,.10,.035)),bark],520,False) for _ in range(3)]
    for i,(x,y) in enumerate(((-2.8,-.4),(2.8,-.3),(-1.6,2.6),(1.4,2.9),(3.4,2.2),(-3.7,1.8),(0,3.8),(-.2,-1.1))):o=bpy.data.objects.new('b',B[i%3]);sc.collection.objects.link(o);s=1.9 if i<7 else .75;o.location=(x,y,gz(x,y));o.scale=(s,s,s);o.rotation_euler=(0,0,i)
    K=jet((.42,.44,.45),True);held(K.e,lambda t:Matrix.Translation((-30+18*t,150-85*t,46)));cams(a=[(0,(3.8,-6.5,1.0),(0,.5,.9)),(1.5,(1.6,-3.6,.8),(0,.6,1.2)),(3.4,(-1.4,-3.3,.65),(0,1,1.9))],b=[(0,(0,-4.6,.9),(0,1,1.4)),(3,(-.8,-3.6,1.1),(.1,1,1.3))],lens=17);end()
def takeoff():
    """fighter leaves the repaired runway"""
    sky(SKY);strip();J=lambda t:(0,62-46*t,1.55+max(0,t-D*.36)**1.6*3.4);K=jet();held(K.e,lambda t:Matrix.Translation(J(t))@Matrix.Rotation(-rad(min(12,max(0,t-D*.30)*12)),4,'X'))
    for i,(x,y) in enumerate(((-15,2),(-16,4),(-14.6,5.5),(-16.4,-.5),(15,3),(16,5),(15.4,.6))):person(lambda t,i=i:dict(lean=-3,head=(8,0),hands={'r':((-.32,-.14,1.95+.07*math.sin(t*8+i)),(-.1,-.1,1),(0,-1,0))}),still(x,y,(-90 if x>0 else 90)+20),i,woman=i%4!=3)
    air(500);cams(a=ride(J,(9.5,-18,.4),(6.5,-14.5,.1),(0,1.5,.3),(0,1,.3)),b=ride(J,(-8,21,3.2),(-5,17,2.6),(0,-6,.2),(0,-6,.4)),lens=17,base=J);end()
def land():
    """transport plane lands on a dark strip"""
    sky(SKY);strip();K=transport(os.environ.get('KIND','prop'));held(K.e,lambda t:Matrix.Translation((0,175-52*t,K.ground+.1+max(0,D*.62-t)*5.0))@Matrix.Rotation(-rad(5*max(0,min(1,(D*.75-t)/.8))),4,'X'));air()
    if SKY=='night':lamp((-9,-4,5),900,(.55,.75,1),2.)
    k=1.35 if os.environ.get('KIND')=='jet' else 1.;m=lambda *q:tuple(k*x for x in q);B=lambda t:(0,175-52*t,K.ground+max(0,D*.62-t)*5.0);cams(a=ride(B,m(19,-40,2),m(14,-33,1),m(0,0,2),m(0,0,2)),b=ride(B,m(-21,40,8),m(-15,33,6),m(0,-8,2),m(0,-8,2)),lens=17,floor=1.,base=B);end(.25)
def board():
    """people hurry to the open ramp, commandos on guard, propellers turning"""
    sky(SKY);strip();K=transport();put(K,0,-15,0,K.ground+.09);K.box((0,9.2,-1.75),(3.0,5.6,.14),dirty('trpprop',(.24,.27,.29)),0,(rad(-17),0,0));K.box((0,7.6,-.35),(3.1,.1,2.7),glow('hold',(1,.62,.30),2.2));lamp((0,-6.0,2.4),500,(1,.70,.40),.4)
    for i in range(12):x=(-.9,.2,1.0,-.3)[i%4]+.2*(i%3);person(run_(1.9,i*.29),march(x,2.2+i*1.15,0,1.9),i,woman=i%3==1,child=.68 if i%5==4 else 1.)
    for i,(x,y,a) in enumerate(((-3.8,-4.5,-120),(3.8,-4.5,120),(-4.6,4,-100),(4.6,4.6,100),(-4.2,11,-150),(4.4,12,150))):armed(idle(i),still(x,y,a),uni='army')
    air(500);cams(a=[(0,(11,20,5.6),(0,-2,2)),(1.6,(4.6,10,1.9),(0,-3,1.8)),(3.2,(-2.6,6.5,1.5),(0,-6,1.8)),(4.4,(-8,10,4),(0,-8,2))],b=[(0,(-2.4,-3.4,1.5),(.4,6,1.2)),(3,(-1.8,-4.6,1.9),(.6,8,1.1))],lens=17,shake=.03);end(.35)
def flight():
    """transport plane over the clouds or the dark land"""
    sky(SKY)
    if WORLD=='sea':
        for o in list(bpy.data.objects):
            if o.name.split('.')[0] in('sea','waterfar'):bpy.data.objects.remove(o)
        import env;m=env.groundmat(scene_,'sea_high',(.010,.040,.058),(.020,.062,.080),(.010,.040,.058),.9,14.,5200);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.28;mesh('seahigh',[(-9e3,-9e3,0),(9e3,-9e3,0),(9e3,9e3,0),(-9e3,9e3,0)],[[0,1,2,3]],m,smooth=False)
    K=transport(os.environ.get('KIND','prop'));held(K.e,lambda t:Matrix.Translation((0,-60*t,400+2*math.sin(t)))@Matrix.Rotation(rad(3*math.sin(t*.9)),4,'Y'));p=lambda t,a,b,c:(a,-60*t+b,400+c);cams(a=[(0,p(0,46,-60,16),p(0,0,0,0)),(D*.5,p(D*.5,14,-44,3),p(D*.5,0,-2,0)),(D,p(D,-26,-30,8),p(D,0,2,0))],b=[(0,p(0,-34,34,9),p(0,0,0,1)),(D,p(D,-20,30,14),p(D,0,-12,0))],lens=17,floor=None,base=lambda t:(0,-60*t,400));end()
# ---- flood
def fhouses(n=9,seed=2,keep=14):
    r=np.random.default_rng(seed);k=0
    while k<n:
        x,y=r.uniform(-60,60),r.uniform(-10,95)
        if math.hypot(x,y)<keep or abs(x)<9 and y<20:continue
        K=pukka(r.uniform(7,10),r.uniform(6,8),1+int(r.random()<.3),HOUSE[k%4],roof=('tile','flat')[k%2]);put(K,x,y,r.uniform(0,360),-1.7);k+=1
def flood():
    """whole village under brown water"""
    sky(SKY);fhouses(14,keep=7);put(pukka(9,7,1,HOUSE[1],roof='tile'),0,8,25,-1.9);air();cams(a=[(0,(16,-70,30),(0,30,0)),(2,(5,-26,9),(0,14,1)),(3.6,(-6,-7,3),(0,14,1.5)),(5,(-10,4,6),(4,50,1))],b=[(0,(9,-8,2.2),(0,8,1)),(3,(4,-10,3),(0,14,1))],lens=16,floor=1.);end()
def chopper(col=None):
    e=helicopter();return e
def winch():
    """helicopter holds still over a roof and pulls a person up"""
    sky(SKY);fhouses(9);H=put(pukka(9,7.5,1,HOUSE[1]),0,3,12,-1.5);z=1.75;h=chopper();hz=15.5;held(h,lambda t:Matrix.Translation((.3*math.sin(t*.9),2.6+.25*math.sin(t*.7),hz+.25*math.sin(t*1.1)))@Matrix.Rotation(rad(70),4,'Z')@Matrix.Rotation(rad(2.5*math.sin(t)),4,'X'));up=lambda t:z+1.2+(hz-6.5-z)*float(ss(.05,1.05,t/D));sw=lambda t:(.95+.25*math.sin(t*1.5),2.6+.22*math.sin(t*1.2+1))
    hang=lambda s:lambda t:dict(lean=s*6,head=(-14,0),hands={'l':((.16,-.24,1.62),(0,-.1,1),(-1,0,0)),'r':((-.16,-.24,1.62),(0,-.1,1),(1,0,0))},feet={'l':(.10,-.10,.05,30,0),'r':(-.10,.08,-.02,35,0)})
    rt=lambda dy,a:lambda t:Matrix.Translation((sw(t)[0],sw(t)[1]+dy,up(t)))@Matrix.Rotation(rad(a+25*math.sin(t*.8)),4,'Z');lifejacket(person(hang(1),rt(-.22,180),0,woman=True));jawan(hang(-1),rt(.22,0),uni='air',hat='helmet')
    c=cyl(.018,(0,0,0),(0,0,1),shade('chass',(.03,.03,.032),.6),6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=Vector((*sw(t),up(t)+1.75));b=Vector((.8,2.6,hz-.4));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    for i,(x,y,a) in enumerate(((-2.2,2.0,-60),(-2.8,3.4,-80),(-1.8,4.6,-120))):person(idle(i,(-22,0),hands=lambda t,i=i:{'r':((-.36,-.18,1.80+.06*math.sin(t*6+i)),(-.1,-.1,1),(0,-1,0))}),at(x,y,z,a),i+1,woman=i==1,child=.7 if i==2 else 1.)
    air();cams(a=[(0,(20,-24,19),(0,3,7)),(1.6,(8,-9,8),(.5,2.6,6)),(3.2,(-5.5,-6.5,5),(.8,2.6,8)),(4.8,(-10,-10,12),(.5,3,9))],b=[(0,(4.6,-3.4,4.6),(.9,2.6,5)),(3,(3.4,-4.4,7.5),(.8,2.6,9))],c=[(0,(-3.6,-2.6,3.1),(-1,3.4,4)),(3,(-4.4,-1.4,3.4),(.5,3,9))],lens=17,shake=.03);end()
def thanks():
    """a word painted on a roof, seen from the air"""
    sky(SKY);fhouses(9);put(pukka(11,8,1,HOUSE[2],txt=os.environ.get('WORD','THANKS')),0,3,0,-1.2);air();cams(a=[(0,(0,-26,34),(0,4,0)),(1.6,(1,-7,17),(0,3,1)),(3.2,(0,-3,11),(0,3,1)),(5,(-2,-8,19),(0,3,1))],b=[(0,(6,-8,9),(0,3,1)),(3,(-4,-6,9),(0,3,1))],lens=17);end()
def boat():
    """soldiers bring people out by boat"""
    sky(SKY);fhouses(11);v=1.9
    for j,(x,y) in enumerate(((0,3),(-5.5,13),(5,20))):
        K=rboat();fn=lambda t,x=x,y=y,j=j:Matrix.Translation((x,y-v*t,.03*math.sin(t*2+j)))@Matrix.Rotation(.02*math.sin(t*1.6+j),4,'X')@Matrix.Rotation(.03*math.sin(t*1.3+j),4,'Y');held(K.e,fn)
        for i,(a,b) in enumerate(((-.42,-1.0),(.42,-1.0),(-.42,.3),(.42,.3))):lifejacket(sit(a,b,.44,(8,-8)[i%2],i,(lambda p,r,**k:person(p,r,i+j,woman=i%2==0,**k)) if i>0 else jawan,fn,**({} if i>0 else dict(uni='army',hat='hat'))))
        lifejacket(sit(0,1.55,.60,0,5,jawan,fn,uni='army',hat='hat'))
    air();cams(a=[(0,(9,-20,6),(0,2,.6)),(1.6,(3.0,-7.5,1.7),(0,.5,.7)),(3.2,(-2.6,-7.6,1.4),(0,-2,.7)),(4.6,(-6,-9,5),(0,4,.5))],b=[(0,(2.0,-3.6,1.3),(0,2,.8)),(3,(2.2,-7.6,1.5),(0,-3,.8))],lens=17,floor=.6);end()
def hospital():
    """relief camp or hospital with a red cross"""
    sky(SKY);K=pukka(20,9,2,(.60,.60,.56),.5);put(K,0,16,0);wh=shade('white',(.8,.8,.8),.5);rd=glow('redx',(.8,.02,.015),.6)
    for c,s_,m in(((0,-4.75,5.2),(2,.1,2),wh),((0,-4.85,5.2),(.45,.06,1.5),rd),((0,-4.85,5.2),(1.5,.06,.45),rd)):K.box(c,s_,m)
    put(truck(),-7.5,5.5,-60)
    for i,(x,y,a) in enumerate(((-1.4,5.0,160),(.2,5.6,185),(1.7,5.0,200),(-3,6.4,150),(3.2,6.4,215),(.9,7.2,180))):(person if i%2 else jawan)(idle(i),still(x,y,a),**(dict(i=i,woman=i==3) if i%2 else dict(uni='army',hat='hat')))
    air();cams(a=[(0,(-9,-12,6),(0,14,3)),(1.6,(-2.6,-1.5,1.7),(0,10,2.4)),(3.2,(2.6,.4,2.2),(0,14,3.6)),(4.6,(3,2.8,4.4),(0,14,5))],b=[(0,(3,1.0,1.5),(0,6.4,1.4)),(3,(1.4,.4,1.7),(0,8,2))],lens=17);end()
# ---- river and bridge
def river(M_=None):
    """mud river across the view at y 4..34, 3 m below the banks"""
def gorge():
    """the old bridge is gone, people wait on the far side"""
    sky(SKY);slab=dirty('conc',(.33,.31,.28),.95)
    for y,a in((-2,0),(36,0)):K=Kit('ab');K.box((0,0,-1.2),(7,5,3.2),slab,.05);K.e.location=(0,y,0)
    for i,(x,y,r_) in enumerate(((-3,8,.5),(2,15,-.4),(-1,24,.35))):K=Kit('sl');K.box((0,0,0),(5.5,5.5,.5),slab,.05);K.e.rotation_mode='XYZ';K.e.rotation_euler=(r_,.3*r_,i);K.e.location=(x,y,-.2)
    mud(3);crowd(((-1.3,-1.6,175),(.2,-1.3,185),(1.6,-1.8,190)),uni='army',hat='hat');[person(idle(i),at(-2+i*.9,35.2,.4,0),i,woman=i%2==0) for i in range(5)]
    air();cams(a=[(0,(16,-34,17),(0,18,0)),(1.6,(5,-12,5.4),(0,14,0)),(3.2,(-2.8,-5.4,2.3),(0,12,.6)),(4.6,(-1,3,3.4),(0,34,1))],b=[(0,(12,4,3),(0,16,0)),(3,(9,12,4),(-2,20,0))],c=[(0,(3,2,24),(0,14,0)),(3,(-3,6,17),(0,19,0))],lens=16,floor=1.);end()
def mud(seed=3,n=200):
    """boulders, tree trunks and broken wood in the water"""
    r=np.random.default_rng(seed);st=[env_.stone(scene_,r,dirty('mudst',(.20,.15,.10),.9)) for _ in range(5)];bk=mat('log',(.12,.08,.05),.9)
    for i in range(n):
        x,y=r.uniform(-45,45),r.uniform(1,40)
        if abs(x)<4 and y<3:continue
        o=bpy.data.objects.new('st',st[i%5]);sc.collection.objects.link(o);s=min(3.2,.35+.5*r.pareto(2.));o.location=(x,y,-.25*s);o.scale=(s,s,s*.8);o.rotation_euler=r.uniform(0,6.3,3)
    for i in range(34):x,y,a,L=r.uniform(-30,30),r.uniform(3,34),r.uniform(0,6.3),r.uniform(3,8);cyl(r.uniform(.10,.24),(x,y,r.uniform(-.1,.4)),(x+L*math.cos(a),y+L*math.sin(a),r.uniform(-.1,1.2)),bk,9)
def bridge():
    """sappers push a steel bridge across"""
    sky(SKY);slab=dirty('conc',(.33,.31,.28),.95)
    for y in(-3,36):K=Kit('ab');K.box((0,0,-1.2),(9,7,3.2),slab,.05);K.e.location=(0,y,0)
    mud(4);K=bailey(11,3.6,False);held(K.e,lambda t:Matrix.Translation((0,-4.5+.35*t,.75)));put(truck(),-9,-9,40,.0) if 0 else None;v=.35
    for i in range(12):
        s=(-1,1)[i%2];y=-6.3+(i//2)*.95;f=walk(v,1.5,i*.31,34,hands=lambda t,s=s:{'l':((.16,-.52,1.05),(0,-.6,.8),(0,1,.2)),'r':((-.16,-.52,1.05),(0,-.6,.8),(0,1,.2))});r_=lambda t,s=s,y=y:Matrix.Translation((s*3.05,y+v*t-.6,.42))@Matrix.Rotation(rad(-s*90+(180 if 0 else 0)+s*35*0),4,'Z')
        jawan(idle(i,(4,0),lean=22,hands=lambda t:{'l':((.16,-.48,1.10),(0,-.7,.6),(0,.8,.4)),'r':((-.16,-.48,1.10),(0,-.7,.6),(0,.8,.4))}),(lambda t,s=s,y=y:Matrix.Translation((s*2.95,y+v*t,.42))@Matrix.Rotation(rad(-s*90),4,'Z')),uni='army',hat=('helmet','hat')[i%3==0])
    if SKY in('night','blue'):[lamp((x,y,5),1500,(1,.86,.62),.4) for x,y in((-6,-5),(6,2))]
    air();cams(a=[(0,(17,-20,13),(0,8,1)),(1.6,(8.4,-11,3.8),(0,0,1.2)),(3.2,(6.4,-7.2,2.1),(1.2,-1.5,1.3)),(4.8,(8,-4,3.4),(1,-1,1.2))],b=[(0,(5.4,-5.6,1.7),(1.5,0,1.3)),(3,(5.2,-2.4,1.8),(1.5,3,1.3))],c=[(0,(12,16,8),(0,4,1)),(3,(9,22,3),(0,6,1))],lens=17,floor=1.);end(.1)
def cross():
    """first vehicle over the finished bridge"""
    sky(SKY);slab=dirty('conc',(.33,.31,.28),.95)
    for y in(-3,36):K=Kit('ab');K.box((0,0,-1.2),(9,7,3.2),slab,.05);K.e.location=(0,y,0)
    mud(4);K=bailey(12,3.6);K.e.location=(0,-1.2,.62);J=jeep();drive(J,0,19,0,2.6,.72);drive(truck(),0,30,0,2.6,.72)
    for i,(x,y,a) in enumerate(((-3.3,-4.6,60),(3.3,-4.4,-60),(-3.6,-2.8,80),(3.7,-3,-80),(-2.9,-6,40))):jawan(idle(i,hands=lambda t,i=i:{'r':((-.32,-.16,1.92+.07*math.sin(t*8+i)),(-.1,-.1,1),(0,-1,0))}),at(x,y,.42,a),uni='army',hat='helmet')
    air();cams(a=[(0,(15,-24,12),(0,14,1)),(1.6,(5,-11,3.4),(0,8,1.4)),(3.2,(-1.0,-7.4,2.2),(0,8,1.6)),(4.6,(-7,-9,7),(0,14,1))],b=[(0,(9,5,3),(0,14,1.4)),(3,(8,-1,3),(0,7,1.4))],lens=17,floor=1.);end()
# ---- sea
def deckman(K,x,y,yaw,maker,**k):return maker(k.pop('pose',idle(int(x*3+y))),at(x,y,K.D+.05,yaw),**k)
def ship():
    """warship at speed"""
    sky(SKY);K=warship();drive(K,0,20,0,11,0,rock=.008);wake(K);h=flag(0,0,0,.1,.1) if 0 else None;air();v=11;cams(a=[(0,(120,-190,46),(0,0,8)),(1.7,(46,-118,14),(0,-20,9)),(3.4,(-18,-116,7),(0,-40,9)),(5,(-60,-120,24),(0,-40,8))],b=[(0,(38,-10,16),(0,-34,13)),(3,(30,-60,12),(0,-60,12))],lens=17,floor=2.);end()
def wake(K,w=None):
    m=mat('foamw',(.8,.85,.88),.8);nt=m.node_tree;n=nt.nodes;L=nt.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.55;t.inputs['Detail'].default_value=8;t.inputs['Roughness'].default_value=.7;g=n.new('ShaderNodeNewGeometry');L.new(g.outputs['Position'],t.inputs['Vector']);a=n.new('ShaderNodeAttribute');a.attribute_name='fade';r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.40;r.inputs[2].default_value=.62;L.new(t.outputs[0],r.inputs[0]);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';L.new(r.outputs[0],k.inputs[0]);L.new(a.outputs['Fac'],k.inputs[1]);L.new(k.outputs[0],n['Principled BSDF'].inputs['Alpha']);L_=getattr(K,'L',4.4);B=getattr(K,'B',1.7);z=max(.5,min(1.6,L_*.012))
    for s in(-1,0,1):
        vs=[];fd=[];R=40;C=6
        for i in range(R+1):
            u=i/R
            for j in range(C+1):
                c=(j/C-.5)*2;
                if s:y=-L_*.44+u*L_*1.9;x=s*(B*.42+L_*.30*u)+c*(B*.10+L_*.05*u);f=(1-u)**1.1*(1-abs(c)**2)
                else:y=L_*.46+u*L_*2.2;x=c*(B*.5+L_*.05*u);f=(1-u)**.7*(1-abs(c)**3)
                vs.append((x,y,z*(.75 if s else .55)*(1-.6*u)));fd.append(f)
        o=mesh('wake',vs,[[i*(C+1)+j,i*(C+1)+j+1,(i+1)*(C+1)+j+1,(i+1)*(C+1)+j] for i in range(R) for j in range(C)],m);a_=o.data.attributes.new('fade','FLOAT','POINT');a_.data.foreach_set('value',np.array(fd,np.float32));o.parent=K.e
def hijack():
    """captured cargo ship, armed men on deck"""
    sky(SKY);K=merchant();drive(K,0,0,0,4,0,rock=.004);wake(K)
    for i,(x,y) in enumerate(((-8,-56),(-3,-60),(6,-52),(9,-44),(-10,-40),(3,-66))):
        r=lambda t,x=x,y=y,i=i:K.e.matrix_world@Matrix.Identity(4) if 0 else Matrix.Translation((x,y-4*t,K.D*(1+.55*max(0,(.45-(y+90)/180)/.45)**1.7)))@Matrix.Rotation(rad((60,-40,10,-80,90,0)[i]),4,'Z');m=person(idle(i),r,i);
    air();cams(a=[(0,(130,-220,60),(0,0,10)),(1.7,(48,-128,24),(0,-30,14)),(3.4,(16,-88,17.5),(0,-54,15)),(5,(-14,-100,24),(0,-40,14))],b=[(0,(60,-30,10),(0,-20,14)),(3,(52,-60,14),(0,-30,14))],c=[(0,(-3,-78,22),(0,-55,14)),(3,(5,-74,18),(0,-55,14))],lens=17,floor=2.);end()
def drop():
    """commandos and boats float down under parachutes next to the ship"""
    sky(SKY);K=transport('jet',(.36,.39,.41));held(K.e,lambda t:Matrix.Translation((40-8*t,150-55*t,150)));r=np.random.default_rng(5);S_=warship(120);put(S_,-75,130,30,0)
    for i in range(8):
        x,y,z=(i%3-1)*13+r.uniform(-3,3),4+i*9+r.uniform(-3,3),16+i*6.5;C=chute((.16,.19,.10) if i>1 else (.55,.30,.06));fn=lambda t,x=x,y=y,z=z,i=i:Matrix.Translation((x+1.2*t,y-1.5*t,z-4.2*t))@Matrix.Rotation(.10*math.sin(t*1.3+i),4,'X')@Matrix.Rotation(.10*math.sin(t*1.1+i*2),4,'Y')@Matrix.Rotation(i*1.1,4,'Z');held(C.e,fn)
        if i>1:jawan(lambda t:dict(lean=4,head=(14,0),hands={'l':((.22,-.06,1.86),(0,0,1),(-1,0,0)),'r':((-.22,-.06,1.86),(0,0,1),(1,0,0))},feet={'l':(.10,-.12,.1,25,0),'r':(-.10,.05,.02,30,0)}),fn,uni='navy',pack=True)
        else:B=rboat();B.e.parent=C.e;B.e.location=(0,0,-.2)
    cams(a=[(0,(26,-56,46),(0,20,38)),(1.6,(9,-20,24),(0,14,22)),(3.2,(-9,-15,14),(0,14,18)),(4.6,(-20,-22,10),(0,18,18))],b=[(0,(5,-8,14),(-2,16,22)),(3,(1,-10,9),(-2,16,17))],lens=17,floor=1.5);end()
def raid():
    """commandos race to the ship in rubber boats"""
    sky(SKY);S_=merchant();put(S_,-64,114,28,0);W=warship(130);put(W,95,190,-35,0);v=9
    for j,(x,y) in enumerate(((0,3),(7.5,12))):
        K=rboat();fn=lambda t,x=x,y=y,j=j:Matrix.Translation((x,y+v*t-v*D*.5,.55+.30*math.sin(t*3.1+j)))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(-.10-.07*math.sin(t*3.1+j+.9),4,'X')@Matrix.Rotation(.04*math.sin(t*2.3+j),4,'Y');held(K.e,fn);wake(K)
        for i,(a,b) in enumerate(((-.62,-1.1),(.62,-.7),(-.62,.0),(.62,.5))):
            m=sit(a,b,.48,(-22,22)[i%2],i,jawan,fn,uni='navy',hat='helmet');R=rifle();held(R.e,lambda t,a=a,b=b,fn=fn:fn(t)@Matrix.Translation((a,b-.32,.70))@Matrix.Rotation(rad((60,-60)[a>0]),4,'Z')@Matrix.Rotation(rad(-20),4,'X'))
        sit(0,1.5,.62,0,6,jawan,fn,uni='navy',hat='helmet')
    q=lambda t,a,b,c:(a,b+v*t-v*D*.5,c);cams(a=[(0,q(0,14,-20,7),q(0,0,6,1)),(D*.35,q(D*.35,4.2,-5.4,2.1),q(D*.35,1,8,1.4)),(D*.7,q(D*.7,-3.4,-4.2,1.8),q(D*.7,-3,16,2.5)),(D,q(D,5,-10,5),q(D,-2,8,2.5))],b=[(0,q(0,3.0,6.5,1.7),q(0,.3,2,1.0)),(D,q(D,2.4,6.8,1.6),q(D,.6,2,1.0))],lens=17,base=lambda t:(0,v*t-v*D*.5,0),floor=1.4,shake=.05);end()
def zodiac(ship_=False):
    """unarmed rescue team in an orange rubber boat on its way to a fishing boat (boarders: to a cargo ship)"""
    sky(SKY);v=7;y0=-v*D*.5
    if ship_:put(merchant(150,(.05,.09,.16)),-52,96,24,0)
    else:T=trawler(17,(.03,.16,.30));held(T.e,lambda t:Matrix.Translation((-11,40,.15*math.sin(t*1.1)-.1))@Matrix.Rotation(rad(62),4,'Z')@Matrix.Rotation(.06*math.sin(t*1.2),4,'Y'))
    put(warship(100,'',True),70,150,-38,0)
    K=rboat((.55,.13,.02));fn=lambda t:Matrix.Translation((0,3+v*t+y0,-.16+.10*math.sin(t*2.6)))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(-.08-.06*math.sin(t*2.6+.9),4,'X')@Matrix.Rotation(.04*math.sin(t*2.1),4,'Y');held(K.e,fn);wake(K)
    for i,(a,b) in enumerate(((-.62,-1.1),(.62,-.7),(-.62,.0),(.62,.5))):lifejacket(sit(a,b,.48,(-22,22)[i%2],i,jawan,fn,uni='navy',hat='helmet'))
    lifejacket(sit(0,1.5,.62,0,6,jawan,fn,uni='navy',hat='helmet'))
    if SKY in('night','blue'):lamp((0,30,16),5200,(1,.86,.62),1.2);lamp((3,y0+4,5),260,(1,.86,.66),.4)
    q=lambda t,a,b,c:(a,b+v*t+y0,c);cams(a=[(0,q(0,7,-13,4.4),q(0,-1,10,1.6)),(4,q(4,5.4,-10.5,3.4),q(4,-1,10,1.6))],b=[(0,q(0,3.4,7.4,1.9),q(0,.2,2.4,1.0)),(4,q(4,2.4,7.8,1.7),q(4,.3,2.2,1.0))],c=[(0,q(0,-9,-6,13),q(0,0,9,0)),(4,q(4,-7,-7,12),q(4,0,9,0))],lens=17,base=lambda t:(0,v*t+y0,0),floor=1.3,shake=.04);end(.1)
def tilt():
    """a cargo ship or tanker leans over hard and sits low, no smoke, no containers"""
    sky(SKY);K=merchant(130,(.24,.05,.03),False);p=dirty('pipe',(.45,.16,.05),.6);[K.cyl(.32,(x,-46,K.D+.9),(x,24,K.D+.9),p,10) for x in(-1.6,0,1.6)];[K.box((0,y,K.D+.5),(6.5,.3,.9),p) for y in range(-44,25,10)]
    held(K.e,lambda t:Matrix.Translation((0,10,-2.2+.3*math.sin(t*.8)))@Matrix.Rotation(rad(17+1.3*math.sin(t*.7)),4,'Y')@Matrix.Rotation(rad(-1.6),4,'X'))
    if SKY in('night','blue'):lamp((30,-40,34),16000,(1,.86,.62),2)
    air();cams(a=[(0,(58,-78,17),(0,2,6)),(4,(50,-72,14),(0,2,6))],b=[(0,(-40,-54,8),(0,2,6)),(4,(-36,-58,7),(0,2,6))],c=[(0,(48,-14,52),(0,4,2)),(4,(42,-20,54),(0,4,2))],lens=17,floor=2.);end(.05)
def boarders():zodiac(True)
def gastanker():
    """tank lorry: orange cab, long silver tank"""
    K=Kit('gt');b=dirty('gtc',(.55,.16,.02),.6,.3);s_=dirty('gts',(.60,.60,.57),.45,.5);r=shade('gtr',(.55,.04,.03),.5);k=shade('tyre',(.018,.018,.019),.9);g=shade('glass',(.02,.03,.045),.06,.3);d=shade('chass',(.03,.03,.032),.6)
    K.pris([(-5.6,.9),(-5.65,2.0),(-5.35,3.0),(-3.7,3.05),(-3.7,.9)],2.4,b,.08);K.pris([(-5.67,2.05),(-5.42,2.85),(-5.38,2.83),(-5.60,2.03)],2.1,g,.01);[K.box((s*1.21,-4.6,2.35),(.02,1.0,.7),g) for s in(-1,1)]
    K.box((0,.6,.95),(1.1,10.6,.26),d);K.cyl(1.22,(0,-3.1,2.3),(0,5.6,2.3),s_,36);K.ball((0,-3.1,2.3),(1.22,.5,1.22),s_);K.ball((0,5.6,2.3),(1.22,.5,1.22),s_);K.cyl(1.235,(0,.6,2.3),(0,1.5,2.3),r,36);K.cyl(.32,(0,1,3.4),(0,1,3.75),d,16)
    for s in(-1,1):
        for y in(-4.7,-1.9,3.4,4.6):K.cyl(.54,(s*.80,y,.54),(s*1.16,y,.54),k,24);K.cyl(.26,(s*1.10,y,.54),(s*1.18,y,.54),b,14)
    return K
def tankriver():
    """a gas tanker lies in the river, soldiers pull it out with a thick rope, a rubber boat beside it"""
    sky(SKY);mud(5,120);bank=dirty('bankm',(.17,.105,.06),.97,.5);r=np.random.default_rng(3)
    for x,y,sx,sy in((0,-9,19,11),(-13,-6,9,7),(14,-8,9,8)):G=Kit('bk');G.ball((0,0,0),(sx,sy,1.5),bank);put(G,x,y,0,-1.02)
    for i in range(26):G=Kit('rk');q=r.uniform(.2,.75);G.ball((0,0,0),(q,q*.8,q*.6),dirty('bkr',(.22,.19,.16),.95,.8));put(G,r.uniform(-15,15),r.uniform(-.6,1.6),r.uniform(0,360),.05)
    z=.40;K=gastanker();held(K.e,lambda t:Matrix.Translation((.8,11-.10*t,-1.25+.04*math.sin(t*1.3)))@Matrix.Rotation(rad(28),4,'Z')@Matrix.Rotation(rad(11),4,'Y')@Matrix.Rotation(rad(9),4,'X'))
    for i in range(7):
        y=-2.4-i*1.05;s=(-1,1)[i%2];jawan(lambda t,i=i:dict(hip=(0,.12,-.16+.03*math.sin(t*4)),lean=-16,head=(6,0),hands={'l':((.05,-.50,1.02),(-.3,-.8,.2),(-1,0,0)),'r':((-.05,-.36,1.00),(.3,-.8,.2),(1,0,0))},feet={'l':(.13,-.36,0,-8,6),'r':(-.13,.14,0,8,-6)}),at(s*.17,y,z,180),uni=('navy','army')[i%2],hat='helmet')
    m=shade('ropem',(.75,.30,.03),.7);cyl(.03,(0,-1.0,z+1.0),(-1.0,7.2,.7),m,8);cyl(.022,(0,-1.0,z+1.0),(0,-9.6,z+.9),m,8)
    B=rboat((.55,.13,.02));fb=lambda t:Matrix.Translation((-5.2,12.5+.1*math.sin(t),-.02+.08*math.sin(t*1.7)))@Matrix.Rotation(rad(-70),4,'Z')@Matrix.Rotation(.04*math.sin(t*1.4),4,'Y');held(B.e,fb)
    for i,(a,b) in enumerate(((-.62,-.9),(.62,-.4),(0,1.3))):lifejacket(sit(a,b,.48,(-22,22,0)[i],i,jawan,fb,uni='navy',hat='helmet'))
    if SKY in('night','blue'):lamp((-6,-2,7),1800,(1,.84,.6),.8)
    air();cams(a=[(0,(7.6,-12,4.6),(0,4,.9)),(4,(6.0,-10.6,3.8),(0,4,.9))],b=[(0,(-6.6,-1.4,2.7),(-.4,9,.8)),(4,(-5.6,-2.4,2.5),(-.4,9,.8))],c=[(0,(9,2,6.5),(-1,9,.5)),(4,(7.8,.8,5.8),(-1,9,.5))],lens=17,floor=.8);end()
def tunnel():
    """inside a road tunnel under the mountain: workers, lamps, a lorry drives through"""
    sky(SKY);z=gz(0,0)+60;w=dirty('tunw',(.30,.27,.24),.95,.5);f=dirty('tunf',(.10,.095,.09),.9,.6);k=shade('chass',(.03,.03,.032),.6);R=5.0;n=22;Y=list(range(-26,72,7));vs=[(R*math.cos(math.pi*(j/n*1.16-.08)),y,z+1.0+R*math.sin(math.pi*(j/n*1.16-.08))) for y in Y for j in range(n+1)]
    mesh('tun',vs,[[i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j] for i in range(len(Y)-1) for j in range(n)],w);K=Kit('tn');K.box((0,22,-.2),(10.6,98,.4),f);[K.box((s*4.45,22,.12),(.9,98,.24),w) for s in(-1,1)]
    for y in Y[:-1]:
        K.cyl(.10,(-4.55,y,.2),(-4.55,y,3.2),k,6);K.box((0,y,5.72),(1.5,.35,.10),glow('tunl',(1,.80,.50),26))
        if y<50:lamp((0,y,z+5.4),170,(1,.76,.46),.5)
    [K.cyl(.09,(s*4.5,-26,3.0),(s*4.5,70,3.0),k,6) for s in(-1,1)];K.box((0,71,3),(10,.1,7),glow('tune',(.85,.93,1),3.4));put(K,0,0,0,z);T=truck();drive(T,1.7,34,0,4.5,z+.02);l=lamp((0,0,0),260,(1,.92,.75),.2,'SPOT',angle=1.);l.parent=T.e;l.location=(0,-4.0,1.3);l.rotation_euler=(rad(80),0,math.pi)
    pt=lambda t:{'r':((-.24,-.60,1.42),(0,-1,.2),(0,0,-1)),'l':((.18,-.26,.98),(0,-1,0),(0,0,-1))}
    for i,(x,y,a) in enumerate(((-2.6,1.2,40),(-1.7,.2,150),(-3.1,-.4,70),(-2.9,7,20),(3.6,11,-80),(-3.3,14,60))):jawan(idle(i,hands=pt if i in(0,3) else None),at(x,y,z+.02,a),uni=('khaki','army')[i%3==1],hat='helmet')
    P=lambda L:[(t,(a[0],a[1],a[2]+z),(b[0],b[1],b[2]+z)) for t,a,b in L];cams(a=P([(0,(2.6,-9,2.9),(-.4,8,1.8)),(4,(2.0,-7.2,2.4),(-.4,8,1.8))]),b=P([(0,(-.4,-3.6,1.5),(-2.6,2,1.3)),(4,(-.9,-3.2,1.5),(-2.5,2,1.3))]),lens=16,floor=.3,shake=.01);end(.25)
def carrier_(L=230):
    """aircraft carrier: flat deck, island on the right, ski jump at the bow (-y)"""
    K=Kit('ac');h=dirty('ach',(.24,.27,.30),.6,.14);d=dirty('acd',(.075,.08,.085),.85,.3);w=shade('acw',(.75,.75,.72),.7);g=shade('glass',(.02,.03,.045),.06,.3);D=13.;hullmesh(K,L,30,D-1.5,h,shade('antif2',(.05,.012,.01),.8));K.pris([(-L*.40,D-1.2),(-L*.40,D),(L*.47,D),(L*.47,D-1.2)],46,d,.1)
    K.pris([(-L*.40,D-1.2),(-L*.40,D),(-L*.46,D+1.6),(-L*.52,D+4.6),(-L*.52,D+3.4)],26,d,.1);X=17
    K.box((X,6,D+4),(8,44,8),h,.3);K.box((X,-2,D+10.5),(7,20,5.4),h,.3);K.box((X-.1,-12.2,D+11.4),(6.6,.3,1.4),g);K.box((X-3.6,-2,D+11.4),(.3,18,1.2),g);K.cyl(1.2,(X,2,D+12),(X,2,D+27),h,12,.5);K.box((X,2,D+20),(7,.8,.8),h);K.cyl(2.0,(X,14,D+8),(X,15,D+16),h,14)
    for y in np.linspace(-L*.38,L*.45,26):K.box((-3,y,D+.03),(.5,5,.04),w)
    for x in(-12,6):K.box((x,2,D+.03),(.35,L*.86,.04),w)
    for y in(52,62,72):K.cyl(.05,(-14,y,D+.12),(9,y,D+.12),shade('chass',(.03,.03,.032),.6),6)
    K.D=D;K.L=L;return K
def carrier(up=False):
    """a fighter jet lands on an aircraft carrier (takejump: it takes off over the ski jump)"""
    sky(SKY);K=carrier_();put(K,0,0,0,0);wake(K);z=K.D;night=SKY in('night','blue');c=(.30,.33,.36)
    for i,(x,y,a) in enumerate(((12.5,48,-60),(12.5,62,-60),(13,-34,-50))):put(jet(c),x,y,a,z+1.25)
    J=jet(c)
    if up:B=lambda t:(-3,14-30*t,z+1.25+(0 if 14-30*t>-92 else min(1,(-92-(14-30*t))/26)**1.6*4.6+max(0,-118-(14-30*t))*.22))
    else:B=lambda t:(-3,118-26*t,z+1.35+max(0,(4-t*2.1))*2.2)
    held(J.e,lambda t:Matrix.Translation(B(t))@Matrix.Rotation(rad((-9 if B(t)[1]<-96 else 0) if up else -5),4,'X'))
    for i,(x,y,a) in enumerate(((10,20,-90),(11,30,-100),(9.6,-8,-70),(-14,26,90))):jawan(idle(i,hands=lambda t,i=i:{'r':((-.40,-.30,1.55+.12*math.sin(t*4+i)),(-.3,-.6,.8),(0,-1,0))} if i%2==0 else {}),at(x,y,z+.02,a),uni='navy',hat='helmet')
    if night:[lamp((x,y,z+7),900,(1,.72,.42),.6) for x,y in((12,30),(-10,60),(10,-20))];l=lamp((0,0,0),9000,(1,.95,.85),.2,'SPOT',angle=.7);l.parent=J.e;l.location=(0,-6.6,-.6);l.rotation_euler=(rad(82),0,math.pi)
    if up:cams(a=ride(B,(26,30,7),(20,16,8),(0,-10,1),(0,-6,2)),b=[(0,(-24,-150,z+9),(-3,-60,z+1)),(4,(-22,-146,z+8),(-3,-80,z+3))],lens=17,floor=2.)
    else:cams(a=ride(B,(20,32,7),(15,21,5.5),(0,-14,-1),(0,-10,0)),b=[(0,(-19,-6,z+4.5),(-3,60,z+4)),(4,(-17,-10,z+4),(-3,26,z+1.6))],c=[(0,(120,-190,54),(0,0,10)),(4,(108,-182,48),(0,0,10))],lens=17,floor=2.)
    end(.1)
def newcarrier():
    """the new aircraft carrier at sea without any aircraft, crew on the empty deck"""
    sky(SKY);K=carrier_();put(K,0,0,0,0);wake(K);z=K.D
    for i in range(14):jawan(idle(i),at(-10+1.6*(i%7),-34+4*(i//7)+.3*(i%3),z+.02,8*(i%3)-8),uni='navy',hat='cap' if i%4==0 else 'none')
    if SKY in('night','blue'):[lamp((x,y,z+7),900,(1,.72,.42),.6) for x,y in((12,30),(-10,-20),(10,-30))]
    cams(a=[(0,(-105,-200,26),(0,-6,12)),(4,(-92,-196,24),(0,-10,12))],b=[(0,(-15,-50,z+2.6),(2,-10,z+4)),(4,(-13,-47,z+2.4),(3,-10,z+4))],c=[(0,(80,-170,90),(0,0,8)),(4,(66,-164,86),(0,0,8))],lens=17,floor=2.);end(.1)
def skijump():carrier(True)
def swim():
    """a girl swims alone in the open sea, an escort boat stays beside her"""
    sky(SKY);v=1.0;g=dict(plain=(.55,.06,.10),legs=(.55,.06,.10),hatcol=(.75,.62,.05),boot=(.30,.18,.12),tone=.5)
    def pose(t):
        a=t*3.2;H=lambda s,a:((s*.20,-.10-.34*math.sin(a)*.6-.10,1.38+.62*math.cos(a)),(0,-.2,1),(0,-1,0));return dict(lean=0,head=(-26,14*math.sin(a)),hands={'l':H(1,a),'r':H(-1,a+math.pi)},feet={'l':(.10,.10*math.sin(t*9),.10,40,0),'r':(-.10,-.10*math.sin(t*9),.10,40,0)})
    fn=lambda t:Matrix.Translation((0,.8-v*t,-.10+.05*math.sin(t*1.6)))@Matrix.Rotation(rad(84),4,'X')@Matrix.Scale(.86,4)
    Man(pose,fn,kit=dict(g),hat='scarf',curl=.2)
    K=rboat((.55,.13,.02));fb=lambda t:Matrix.Translation((4.6,3.2-v*t,.10+.07*math.sin(t*1.5)))@Matrix.Rotation(.03*math.sin(t*1.2),4,'Y');held(K.e,fb)
    for i,(a,b) in enumerate(((-.62,-1.0),(.62,-.5),(-.3,1.4))):lifejacket(sit(a,b,.48,(-30,20,-20)[i],i,lambda p,r,i=i,**k:person(p,r,i,**k),fb))
    put(warship(80,'',True),46,120,-20,0)
    if SKY in('night','blue'):lamp((3,2,4.5),420,(1,.86,.62),.5)
    q=lambda t,a,b,c:(a,b-v*t,c);cams(a=[(0,q(0,-4.6,-6.6,2.5),q(0,.8,.8,.1)),(4,q(4,-3.6,-6.0,2.1),q(4,.8,.8,.1))],b=[(0,q(0,-2.0,-3.4,1.0),q(0,.2,.4,0)),(4,q(4,-2.4,-3.0,1.0),q(4,.2,.4,0))],c=[(0,q(0,-5,4,15),q(0,1.4,0,0)),(4,q(4,-4,3,17),q(4,1.4,0,0))],lens=17,base=lambda t:(0,-v*t,0),floor=.7,shake=.02);end(.1)
def bike_(col=(.30,.03,.02)):
    """touring motorbike"""
    K=Kit('mb');b=shade('mbp',col,.35);k=shade('tyre',(.018,.018,.019),.9);m=shade('mbm',(.35,.35,.36),.3,.8);d=shade('chass',(.03,.03,.032),.6)
    for y in(-.72,.72):K.cyl(.34,(-.06,y,.34),(.06,y,.34),k,28);K.cyl(.22,(-.065,y,.34),(.065,y,.34),m,20)
    K.box((0,0,.42),(.26,.46,.34),m,.05);K.box((0,-.20,.82),(.28,.50,.24),b,.10);K.box((0,.38,.80),(.26,.72,.10),d,.05);K.cyl(.03,(0,-.72,.36),(0,-.50,1.02),m,8);K.cyl(.022,(-.36,-.44,1.08),(.36,-.44,1.08),d,8);K.cyl(.10,(0,-.62,.92),(0,-.70,.92),glow('headl',(1,.92,.75),6),16);K.cyl(.045,(.16,.1,.32),(.18,.95,.40),m,10)
    [K.box((s*.30,.72,.62),(.20,.42,.34),dirty('mbb',(.06,.07,.05),.8),.04) for s in(-1,1)];K.box((0,.82,.98),(.42,.30,.26),dirty('mbb2',(.45,.24,.03),.8),.05);return K
def bikes(n=1):
    """a rider on a motorbike on the mountain road (riders: a group)"""
    sky(SKY);v=6.
    for i,(x,y) in enumerate(((0,0),(1.3,4.5),(-1.0,9),(1.1,14))[:n]):
        K=bike_(((.30,.03,.02),(.05,.07,.04),(.03,.06,.16),(.10,.10,.10))[i]);fn=lambda t,x=x,y=y,i=i:Matrix.Translation((x,y+12-v*t,gz(x,y+12-v*t)+.03*math.sin(t*9+i)))@Matrix.Rotation(rad(2.0*math.sin(t*1.1+i)),4,'Y');held(K.e,fn)
        h=lambda t:{'l':((.32,-.60,1.14),(0,-1,-.2),(0,0,-1)),'r':((-.32,-.60,1.14),(0,-1,-.2),(0,0,-1))};jawan(lambda t,i=i:dict(hip=(0,.02,0),lean=14,head=(-8,5*math.sin(t*.7+i)),feet={'l':(.20,-.02,.42,0,0),'r':(-.20,-.02,.42,0,0)},hands=h(t),knee={'l':(.4,-3,1.0),'r':(-.4,-3,1.0)}),lambda t,fn=fn:fn(t)@Matrix.Translation((0,.28,-.02)),hat='helmet')
    air();B=lambda t:(0,12-v*t,gz(0,12-v*t));cams(a=ride(B,(3.0,-5.4,1.7),(2.4,-4.6,1.5),(0,.6,.95),(0,.6,.95)),b=ride(B,(-2.4,5.4,2.6),(-1.6,6.0,2.8),(0,-6,.8),(0,-6,.8)),c=ride(B,(10,-10,8),(8,-12,7),(0,2,.6),(0,2,.6)),lens=17,floor=.5);end()
def riders():bikes(4)
def loadplane(what='tanker'):
    """an oxygen tanker lorry goes up the ramp into a big transport plane"""
    sky(SKY);strip();K=transport('jet');put(K,0,-16,0,K.ground+.09);p=dirty('trpjet',(.24,.27,.29));K.box((0,14.4,-2.9),(4.4,10.5,.18),p,0,(rad(-15),0,0));K.box((0,9.6,-.5),(4.6,.1,3.9),glow('hold',(1,.62,.30),1.6))
    T=dict(tanker=gastanker,tank=lambda:tank(OL),truck=truck)[what]();fn=lambda t:Matrix.Translation((0,7.2-.55*t,.12+max(0,(1.2-(7.2-.55*t))*.05)));held(T.e,fn)
    sg=lambda t:{'r':((-.34,-.30,1.72+.10*math.sin(t*3)),(-.2,-.6,.8),(0,-1,0)),'l':((.34,-.30,1.72-.10*math.sin(t*3)),(.2,-.6,.8),(0,-1,0))}
    for i,(x,y,a) in enumerate(((-3.6,2.2,-150),(3.8,4.0,120),(-4.2,9,-80),(4.4,11,70),(-3.4,15,-30))):jawan(idle(i,hands=sg if i in(0,4) else None),still(x,y,a),uni='air',hat='helmet')
    if SKY in('night','blue'):lamp((-6,16,8),2600,(1,.80,.52),1.);lamp((7,4,8),1600,(1,.80,.52),1.)
    air(500);cams(a=[(0,(11,25,5.4),(0,4,2.6)),(4,(9,22.5,4.4),(0,4,2.6))],b=[(0,(-6.4,13.5,2.0),(0,2,2.2)),(4,(-5.8,12.2,1.9),(0,1,2.2))],c=[(0,(26,34,17),(0,-6,3)),(4,(23,31,15),(0,-6,3))],lens=17,floor=.6);end(.15)
def locust():
    """a swarm of locusts over the fields, a helicopter sprays behind it"""
    sky(SKY);r=np.random.default_rng(8);m=shade('loc',(.16,.10,.03),.8);w=shade('locw',(.42,.36,.24),.7)
    for q in range(7):
        n=520;C=np.stack([r.normal(0,7,n),r.uniform(-1.5,34,n),r.uniform(.3,1,n)*r.uniform(.6,9,n)+.4],1);vs=[];fs=[];ms=[]
        for c in C:
            a=r.uniform(-.7,.7);u=np.array((math.sin(a),-math.cos(a),0));s=np.array((u[1],-u[0],0));l=.055;i=len(vs);vs+=[tuple(c+u*l),tuple(c+s*.016),tuple(c-u*l),tuple(c-s*.016),tuple(c+s*.07+(0,0,.035)),tuple(c-u*.045),tuple(c-s*.07+(0,0,.035))];fs+=[[i,i+1,i+2,i+3],[i,i+4,i+5],[i,i+5,i+6]]
        o=mesh('swarm',vs,fs,w if q%2 else m);held(o,lambda t,q=q:Matrix.Translation(((.5+.3*q%2)*t*(-1)**q+.4*math.sin(t*2.1+q),-1.6*t-.2*q*t,.35*math.sin(t*1.7+q*1.3))))
    h=chopper();held(h,lambda t:Matrix.Translation((5-1.0*t,30-3.2*t,12+.2*math.sin(t)))@Matrix.Rotation(rad(-6),4,'X'));mist=soft('spraym',(.92,.94,.95),.16,0)
    for i in range(22):
        b=Kit('mi');b.ball((0,0,0),(1.3+.16*i,2.4+.12*i,.9+.08*i),mist);held(b.e,lambda t,i=i:Matrix.Translation((5-1.0*t+((-1)**i)*1.6,33+1.1*i-3.2*t,10.2-.30*i)))
    air();cams(a=[(0,(3,-9,2.0),(0,8,4.6)),(4,(2,-7.6,1.8),(0,8,4.6))],b=[(0,(13,13,10),(1,26,9)),(4,(11,10,9.6),(1,20,9))],lens=17,floor=.5);end()
def climbers():
    """a roped team in bright jackets climbs in the snow, no weapons"""
    sky(SKY);v=.55;Y=[i*2.3-4 for i in range(7)];ax=lambda t:{'r':((-.30,-.42,1.02),(0,-.6,-.8),(0,0,-1))}
    for i,y in enumerate(Y):person(walk(v,1.35,i*.31,17,head=(-4,0)),march(.35*math.sin(i*1.9),y,0,v),i,pack=i%2==0)
    m=shade('ropem',(.75,.30,.03),.7)
    for i in range(6):
        c=cyl(.012,(0,0,0),(0,0,1),m,6);x0,x1=.35*math.sin(i*1.9),.35*math.sin((i+1)*1.9);a=lambda t,i=i,x0=x0,x1=x1:(Vector((x0,Y[i]-v*t+.15,gz(x0,Y[i]-v*t)+.85)),Vector((x1,Y[i+1]-v*t-.15,gz(x1,Y[i+1]-v*t)+.85)))
        held(c,lambda t,a=a:(lambda p,q:Matrix.Translation(p)@(q-p).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((1,1,(q-p).length,1)))(*a(t)))
    air();cams(a=[(0,(4.6,-11,2.6),(0,0,1.0)),(4,(3.6,-10,2.1),(0,-.6,1.0))],b=[(0,(-2.2,-7.4,1.1),(0,-2.6,1.05)),(4,(-1.8,-8.4,1.1),(0,-4,1.05))],c=[(0,(8,10,8),(0,1,.6)),(4,(6.6,8.6,7),(0,-.6,.6))],lens=17);end()
def summit():
    """climbers in bright jackets around the flag on the top"""
    sky(SKY);h=gz(0,0);flag(0,0,h,3.4,1.9,.9);up=lambda t:{'r':((-.36,-.16,1.86+.05*math.sin(t*4)),(-.1,-.1,1),(0,-1,0))}
    for i,(x,y,a) in enumerate(((-1.0,.2,-10),(1.0,.3,10),(-1.9,.8,-18),(1.9,.9,16),(-.5,1.2,0),(.7,1.3,4))):person(idle(i,hands=up if i%2 else None),still(x,y,a),i)
    air();cams(a=[(0,(-3.0,-5.6,1.1),(0,0,1.6)),(4,(-1.6,-5.8,1.4),(0,0,1.6))],b=[(0,(7,-9,6.5),(0,.4,1.4)),(4,(8.6,-10.6,8),(0,.4,1.4))],lens=17);end()
def stitched():
    """old style wooden ship sewn with ropes, two square sails"""
    sky(SKY);K=Kit('st');L=21.;B=6.6;D=2.6;h=dirty('sth',(.20,.105,.045),.85,.9);d=dirty('std',(.28,.17,.08),.9,.8);p=dirty('stp',(.17,.10,.05),.8);rp=shade('ropel',(.50,.38,.20),.9);hullmesh(K,L,B,D,h,dirty('sta',(.10,.05,.025),.9),fl=1.5,n=30)
    sl=dirty('sail2',(.62,.55,.42),.95,.6);rd=dirty('sailr',(.45,.05,.03),.9,.6)
    for y,H,W in((-3.6,11.,6.4),(4.2,9.6,5.2)):
        K.cyl(.14,(0,y,D-.6),(0,y,D+H),p,10,.08);K.cyl(.09,(-W/2-.3,y-.2,D+H-.9),(W/2+.3,y-.2,D+H-.9),p,8);K.cyl(.07,(-W/2-.2,y-.3,D+2.2),(W/2+.2,y-.3,D+2.2),p,8);z0,z1=D+2.2,D+H-.9;n=12
        K.add(mesh('sq',[(-W/2+W*i/n,y-.3-1.1*math.sin(math.pi*i/n)*math.sin(math.pi*j/n),z0+(z1-z0)*j/n) for j in range(n+1) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],sl))
        zc=(z0+z1)/2;K.add(mesh('sun',[(0,y-1.46,zc)]+[((1.5 if i%2 else .85)*math.cos(i*math.pi/12),y-1.46+.12*(i%2),zc+(1.5 if i%2 else .85)*math.sin(i*math.pi/12)) for i in range(24)],[[0,1+i,1+(i+1)%24] for i in range(24)],rd))
        for s in(-1,1):K.cyl(.02,(0,y,D+H),(s*B*.45,y+1.6,D+.3),rp,5)
    for i in range(30):
        for s in(-1,1):y=-L*.40+i*L*.027;u=(y+L/2)/L;ww=B/2*(min(1,u/.38)**.62 if u<.38 else 1)*.97;K.cyl(.02,(s*ww,y,D*.55),(s*ww*1.01,y+.12,D*.95),rp,5)
    fn=lambda t:Matrix.Translation((0,2-1.6*t,-.35+.18*math.sin(t*1.1)))@Matrix.Rotation(.05*math.sin(t*.9),4,'Y')@Matrix.Rotation(.025*math.sin(t*1.1+1),4,'X');held(K.e,fn)
    for i,(x,y,a) in enumerate(((-1.2,.4,20),(1.2,1.6,-30),(-.6,7.2,10),(1.0,6.4,-20),(.2,-1.2,180))):jawan(idle(i),lambda t,x=x,y=y,a=a:fn(t)@Matrix.Translation((x,y,D+.05))@Matrix.Rotation(rad(a),4,'Z'),uni='navy',hat='hat')
    air();cams(a=[(0,(17,-24,6),(0,0,5)),(4,(14,-23,5),(0,-3,5))],b=[(0,(-9,-15,3),(0,0,4.6)),(4,(-8.4,-18,3),(0,-4,4.6))],c=[(0,(20,8,24),(0,0,3)),(4,(18,2,25),(0,-4,3))],lens=17,floor=1.6,shake=.03);end(.1)
def dive():
    """deep under water: two divers with lamps come down to an old wreck on the sea bed"""
    sky('night');z=60.;K=Kit('uw');w=glow('uwall',(.004,.030,.055),1.0);bed=dirty('ubed',(.10,.14,.13),.95,.9);h=dirty('uhull',(.16,.13,.10),.9,1.);r=np.random.default_rng(4)
    K.ball((0,0,8),(46,46,46),w);n=30;vs=[(-44+88*i/n,-44+88*j/n,.35*math.sin(i*.9)*math.cos(j*.7)+.12*r.normal()) for j in range(n+1) for i in range(n+1)];K.add(mesh('bed',vs,[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],bed))
    K.cyl(2.7,(-9,9,1.5),(10,7.4,2.1),h,28,1.7);[K.cyl(2.78-.055*i,(-7.6+i*1.9,8.9-.16*i,1.55+.06*i),(-7.4+i*1.9,8.88-.16*i,1.56+.06*i),h,28) for i in range(9)];K.box((-1.5,8,4.7),(4.2,1.5,2.4),h,.4);K.cyl(.10,(-1,8,5.8),(-2.4,8.3,9.4),h,8);K.box((9.8,7.4,2.2),(.2,5.2,1.0),h);K.box((9.8,7.4,2.2),(.2,1.0,4.6),h)
    for i in range(70):x,y=r.uniform(-16,16),r.uniform(-9,18);K.ball((x,y,.1),(r.uniform(.1,.55),r.uniform(.1,.5),r.uniform(.08,.3)),h)
    put(K,0,0,0,z);b=soft('bub',(.75,.92,1),.35,0);tk=shade('tank',(.55,.42,.05),.4,.3)
    for i,(x,y,hz,a) in enumerate(((-1.5,1.0,2.7,172),(1.7,2.4,3.5,190))):
        f=lambda t,x=x,y=y,hz=hz,a=a,i=i:Matrix.Translation((x,y+.30*t,z+hz-.16*t+.08*math.sin(t*1.3+i)))@Matrix.Rotation(rad(a),4,'Z')@Matrix.Rotation(rad(62),4,'X')
        Man(lambda t,i=i:dict(head=(-24,6*math.sin(t+i)),hands={'r':((-.16,-.62,1.42),(0,-1,.3),(0,0,-1)),'l':((.30,-.30,1.05),(.2,-1,0),(0,0,-1))},feet={'l':(.12,.16*math.sin(t*2.4+i),.10,30,0),'r':(-.12,-.16*math.sin(t*2.4+i),.10,30,0)}),f,kit=dict(plain=(.02,.022,.026),legs=(.02,.022,.026),hatcol=(.60,.45,.04),boot=(.03,.03,.03),tone=.5),hat='helmet')
        T=Kit('tk');[T.cyl(.085,(s*.10,.24,.95),(s*.10,.24,1.50),tk,14) for s in(-1,1)];held(T.e,f)
        L=Kit('dl');L.ball((0,0,0),(.05,.05,.05),glow('dlamp',(1,.95,.8),30));g=lambda t,f=f:Matrix.Translation(f(t)@Vector((-.16,-.72,1.46)));held(L.e,g);l=lamp((0,0,0),420,(.85,.97,1),.12,'SPOT',angle=1.25);tg=Vector((x*.8,8,z+2.2));held(l,lambda t,g=g,tg=tg:(lambda p:Matrix.Translation(p)@(p-tg).to_track_quat('Z','Y').to_matrix().to_4x4())(g(t).translation))
        for q in range(16):
            o=Kit('bb');s=.018+.022*r.random();o.ball((0,0,0),(s,s,s*.8),b);p0=r.uniform(0,4);dx=r.uniform(-.12,.12);held(o.e,lambda t,f=f,p0=p0,dx=dx,q=q:Matrix.Translation(f(0)@Vector((0,-.1,1.7))+Vector((dx+.06*math.sin(t*5+q),.2*t+dx,((t*.9+p0)%4)*1.0))))
        R=lambda t:0
        cyl(.018,(x,y+.6,z+hz+1.3),(x*.6,y-1.5,z+26),shade('ropel',(.50,.38,.20),.9),6)
    lamp((0,-3,z+16),7500,(.18,.55,.75),6.);cams(a=[(0,(4.4,-5.4,z+3.4),(-.3,4,z+2.6)),(4,(3.6,-4.6,z+3.0),(-.3,4.6,z+2.4))],b=[(0,(-5.2,-1.2,z+1.6),(1.0,5.0,z+3.0)),(4,(-4.6,-.6,z+1.5),(1.0,5.6,z+2.6))],c=[(0,(0,-12,z+7.0),(0,6,z+2)),(4,(0,-10.6,z+6.4),(0,6,z+2))],lens=17,shake=.02);end()
def airship():
    """a big white airship without crew rises into the sky, small team on the ground; b: high up next to it"""
    sky(SKY);A=Kit('as');w=shade('asw',(.78,.79,.80),.55);g=shade('asg',(.35,.37,.40),.6);A.ball((0,0,0),(3.0,10.5,3.0),w)
    for a in(45,135,225,315):c,s_=math.cos(rad(a)),math.sin(rad(a));A.add(mesh('fin',[(c*1.6,6.4,s_*1.6),(c*4.2,8.4,s_*4.2),(c*4.2,10.4,s_*4.2),(c*.7,10.2,s_*.7)],[[0,1,2,3]],g))
    A.box((0,-.6,-3.3),(1.1,2.6,.8),g,.15);[A.cyl(.02,(s*.4,y,-2.9),(s*1.2,y*2.2,-2.6),g,5) for s in(-1,1) for y in(-1.4,.4)];high=ANG=='b'
    if high:
        z=330.;held(A.e,lambda t:Matrix.Translation((.4*t,-1.0*t,z+.9*t))@Matrix.Rotation(rad(-7),4,'X'));air(600);cams(a=[(0,(17,-24,z+5),(0,0,z)),(4,(15,-25,z+6.5),(.8,-2,z+2.6))],lens=17)
    else:
        held(A.e,lambda t:Matrix.Translation((.5*t,2-.4*t,gz(0,0)+10+1.7*t))@Matrix.Rotation(rad(-10-2*t),4,'X'))
        for i,(x,y,a) in enumerate(((-2.4,-3,160),(-1.2,-4,175),(.6,-3.4,186),(2.0,-4.4,200),(3.4,-2.6,215))):person(idle(i,(-26,0)),still(x,y,a),i)
        put(jeep(),-7,1,30);air(300);cams(a=[(0,(5,-15,1.7),(0,1,8.0)),(4,(4,-14,1.7),(1,1,11.5))],lens=15,floor=.5)
    end()
def cycles():
    """a group on bicycles on the road, blue jerseys and helmets"""
    sky(SKY);v=4.2;d=shade('chass',(.03,.03,.032),.6);m=shade('mbm',(.35,.35,.36),.3,.8);k=shade('tyre',(.018,.018,.019),.9)
    for i,(x,y) in enumerate(((0,0),(1.3,2.6),(-1.2,3.8),(.4,6.4),(-1.0,8.8))):
        K=Kit('cy');c=shade('cyc%d'%i,((.45,.03,.03),(.03,.10,.35),(.55,.55,.55),(.03,.20,.10),(.45,.24,.02))[i],.4)
        for yy in(-.52,.50):
            [K.cyl(.013,(0,yy+.33*math.cos(a),.35+.33*math.sin(a)),(0,yy+.33*math.cos(a+.33),.35+.33*math.sin(a+.33)),k,6) for a in np.arange(0,6.28,.314)]
            [K.cyl(.003,(0,yy,.35),(0,yy+.33*math.cos(a),.35+.33*math.sin(a)),m,4) for a in np.arange(0,6.28,.52)]
        for a,b in(((0,-.40,.88),(0,-.02,.30)),((0,-.40,.92),(0,.20,.86)),((0,-.02,.30),(0,.22,.96)),((0,-.02,.30),(0,.50,.35)),((0,.20,.80),(0,.50,.35)),((0,-.38,.98),(0,-.52,.35))):K.cyl(.017,a,b,c,8)
        K.box((0,.23,.98),(.13,.25,.05),d,.02);K.cyl(.013,(-.24,-.44,1.02),(.24,-.44,1.02),d,8);K.cyl(.012,(-.12,-.02,.30),(.12,-.02,.30),m,8)
        fn=lambda t,x=x,y=y,i=i:Matrix.Translation((x,y+8-v*t,gz(x,y+8-v*t)))@Matrix.Rotation(rad(1.6*math.sin(t*3+i)),4,'Y');held(K.e,fn)
        def pose(t,i=i):
            a=t*7+i*1.7;F=lambda s,a:(s*.11,-.30+.16*math.cos(a),.24+.16*math.sin(a),10,0);return dict(hip=(0,.0,.06),lean=34,head=(-26,4*math.sin(t+i)),feet={'l':F(1,a),'r':F(-1,a+math.pi)},hands={'l':((.21,-.70,1.02),(0,-1,-.3),(0,0,-1)),'r':((-.21,-.70,1.02),(0,-1,-.3),(0,0,-1))},knee={'l':(.12,-3,1.2),'r':(-.12,-3,1.2)})
        Man(pose,lambda t,fn=fn:fn(t)@Matrix.Translation((0,.27,0)),kit=dict(plain=(.04,.14,.38),legs=(.03,.03,.04),hatcol=(.70,.70,.68),boot=(.05,.05,.06),tone=.5),hat='helmet')
    air();B=lambda t:(0,11-v*t,gz(0,11-v*t));cams(a=ride(B,(3.2,-7.2,1.6),(2.6,-6.6,1.5),(0,0,.9),(0,0,.9)),b=ride(B,(-4.6,-1.4,1.5),(-4.2,-2.2,1.5),(0,-.4,.9),(0,-.4,.9)),c=ride(B,(7,-9,6),(6,-10,5.6),(0,1,.6),(0,1,.6)),lens=18,floor=.5);end()
def custody():
    """men with raised hands sit on deck, commandos around them"""
    sky(SKY);K=Kit('dk');d=dirty('deck2',(.15,.09,.065),.8,.6);g=dirty('navy2',(.50,.49,.44),.6);K.box((0,6,4.9),(26,60,.2),d);[K.cyl(.035,(s*12.6,y,5),(s*12.6,y,6.1),g,6) for s in(-1,1) for y in range(-20,34,2)];[K.cyl(.03,(s*12.6,-22,z),(s*12.6,34,z),g,6) for s in(-1,1) for z in(5.55,6.08)];K.box((0,26,10),(20,8,10),g,.2);[K.box((x,21.9,z),(1.2,.2,1.0),shade('glass',(.02,.03,.045),.06,.3)) for x in np.linspace(-8,8,8) for z in(8,11.5,14)];K.box((0,13,5.8),(12,7,1.6),d,.2)
    for i in range(12):
        x,y=-3.0+(i%4)*2.0,1.5+(i//4)*1.7;person(lambda t,i=i:dict(hip=(0,.05,-.79),lean=10,head=(16,0),hands={'l':((.17,-.02,1.02),(-.5,.3,.8),(0,-1,0)),'r':((-.17,-.02,1.02),(.5,.3,.8),(0,-1,0))},elbow={'l':(.75,-.1,.95),'r':(-.75,-.1,.95)},feet={'l':(.14,-.46,0,0,10),'r':(-.14,-.42,0,0,-10)},knee={'l':(.4,-1.6,1.6),'r':(-.4,-1.6,1.6)}),at(x,y,5.0,0),i)
    for i,(x,y,a) in enumerate(((-5.4,.2,-70),(5.4,.4,70),(-5.8,4,-95),(5.8,4.4,95),(0,-1.6,180),(-2.5,7.8,-10),(2.8,7.9,10))):armed(idle(i),at(x,y,5.0,a),uni='navy')
    cams(a=[(0,(16,-22,17),(0,3,5)),(1.6,(5.4,-7.4,7.4),(0,2,5.6)),(3.2,(-3.4,-5.4,6.7),(0,3,5.7)),(4.6,(-9,-9,10),(0,5,5.5))],b=[(0,(3.4,-3.6,6.5),(-.6,2.4,5.8)),(3,(1.8,-4.4,6.6),(-.6,2.6,5.8))],lens=17,floor=5.6);end()
def crew2(pose,root,i=0,**k):
    """sailors in foul-weather jackets"""
    return Man(pose,root,kit=dict(plain=((.62,.44,.03),(.45,.05,.04))[i%2],legs=(.05,.06,.09),hatcol=(.05,.07,.16),boot=(.05,.05,.05),tone=.55),hat='scarf',curl=.4,**k)
def tarini():
    """two women officers on a white sail boat"""
    yacht(True)
def yacht(two=False):
    """one man on a small sailing boat"""
    sky(SKY);bad=SKY in('storm','blue','night','rain');K=sailboat(white=two);fn=lambda t:Matrix.Translation((0,-2.2*t,(1.1 if bad else .15)*math.sin(t*1.5)-.1))@Matrix.Rotation((.26 if bad else .05)*math.sin(t*1.5+1),4,'X')@Matrix.Rotation((-.34 if bad else -.14)+(.24 if bad else .04)*math.sin(t*1.1),4,'Y');held(K.e,fn);wake(K);lifejacket(sit(.35,3.2,1.42,20,1,person,fn),(.75,.12,.01)) if not two else (sit(.55,3.2,1.42,25,0,crew2,fn),sit(-.55,2.5,1.42,-20,1,crew2,fn));spray(bad);air()
    cams(a=[(0,(26,-34,13),(0,0,4)),(1.6,(9,-13,3.6),(0,-1,3.4)),(3.2,(-6,-12,2.4),(0,-3,3.6)),(4.8,(-13,-16,8),(0,-6,3))],b=[(0,(3.4,8.4,3.2),(0,-1,2.2)),(3,(2.4,7.0,3.0),(0,-4,2.4))],lens=17,floor=1.4 if not bad else 2.4,shake=.05 if bad else .02);end()
def spray(bad):
    if bad:snowfall(5200,9,(0,-3,3),(-13,3,-1.2),(.004,.014),2,8)
def wreck():
    """the mast is gone, the boat drifts"""
    sky(SKY);bad=SKY in('storm','blue','night','rain');K=sailboat(True);fn=lambda t:Matrix.Translation((0,0,(.8 if bad else .25)*math.sin(t*1.3)-.1))@Matrix.Rotation((.18 if bad else .06)*math.sin(t*1.3+1),4,'X')@Matrix.Rotation(.22+(.20 if bad else .07)*math.sin(t*1.05),4,'Y');held(K.e,fn);spray(bad)
    lying(fn);cams(a=[(0,(20,-30,18),(0,0,1)),(1.8,(6,-9,6),(0,1,1)),(3.6,(-3.4,-2,4.6),(.2,2.4,1)),(5,(-2.2,3.6,5.6),(.2,2.6,1))],b=[(0,(-2.3,5.6,3.0),(.0,2.8,1.1)),(3,(-1.9,4.9,2.9),(.0,2.9,1.1))],c=[(0,(0,-30,70),(0,0,0)),(3,(0,-14,34),(0,1,0))],lens=17,floor=1.2,shake=.03);end()
def lying(fn):
    """a hurt man on his back on the deck hatch, moving only his head"""
    L=Matrix.Translation((.0,2.05,1.20))@Matrix.Rotation(rad(-90),4,'X');lifejacket(person(lambda t:dict(lean=0,head=(6,14*math.sin(t*.9)),hands={'l':((.27,-.03,.82),(0,-.1,-1),(-1,0,0)),'r':((-.10,-.20,1.12),(.6,-.1,.2),(0,1,0))},feet={'l':(.12,-.02,0,-20,10),'r':(-.12,-.02,0,-20,-10)}),lambda t:fn(t)@L,1),(.75,.12,.01))
def patrol():
    """search aircraft low over the empty ocean, small wreck below"""
    sky(SKY);K=transport();held(K.e,lambda t:Matrix.Translation((8,70-38*t,26))@Matrix.Rotation(rad(-9),4,'Y'));B=sailboat(True);put(B,-8,-30,40,-.1);cams(a=[(0,(-16,-64,30),(4,30,20)),(1.6,(-20,-52,14),(4,14,16)),(3.2,(-16,-44,5),(-4,-18,8)),(4.6,(-11,-40,4),(-8,-30,3))],b=[(0,(40,100,44),(6,20,20)),(3,(30,20,40),(-2,-30,6))],lens=17,floor=1.5);end()
def pickup():
    """rubber boat reaches the drifting yacht"""
    sky(SKY);K=sailboat(True);f0=lambda t:Matrix.Translation((0,0,.2*math.sin(t*1.3)-.1))@Matrix.Rotation(.06*math.sin(t*1.3+1),4,'X')@Matrix.Rotation(.16+.06*math.sin(t*1.05),4,'Y');held(K.e,f0);W=warship(90,'');put(W,-46,85,60,0);B=rboat((.32,.06,.02));fn=lambda t:Matrix.Translation((-3.2-2.2*max(0,1-t/D/.6),1.5+5*max(0,1-t/D/.6),.12*math.sin(t*1.7)))@Matrix.Rotation(rad(-24+0*t),4,'Z')@Matrix.Rotation(.05*math.sin(t*1.7),4,'X');held(B.e,fn)
    for i,(a,b) in enumerate(((-.45,-.9),(.45,-.6),(0,1.4))):lifejacket(sit(a,b,.46,0,i,lambda *q,i=i,**w:person(*q,i*2,**w),fn))
    lying(f0)
    cams(a=[(0,(-22,-24,12),(0,2,1)),(1.6,(-8,-7,3.4),(-1,2,1)),(3.2,(-6.5,-2.4,2.6),(-1,2,1)),(4.6,(-8,-8,7),(0,4,1))],b=[(0,(3.6,6.6,4.2),(-1.6,1.8,.9)),(3,(2.4,6.4,3.8),(-1.8,1.6,.9))],lens=17,floor=1.2);end()
def shipheli():
    """helicopter over the warship deck"""
    sky(SKY);K=warship();put(K,0,0,0,0);wake(K);h=chopper();held(h,lambda t:Matrix.Translation((14-3*t,62+0*t,26-2.2*t))@Matrix.Rotation(rad(20),4,'Z')@Matrix.Rotation(rad(3*math.sin(t)),4,'Y'));[jawan(idle(i),at(x,y,K.D+.1,a),uni='navy',hat='helmet') for i,(x,y,a) in enumerate(((-5,56,-160),(5,57,160),(-5.5,66,-60)))];cams(a=[(0,(60,120,40),(0,50,12)),(2,(26,96,19),(4,60,15)),(4,(-10,92,15),(4,60,14))],b=[(0,(-9,74,9),(4,58,14)),(3,(-7,76,10),(3,58,13))],lens=17,floor=2.);end()
# ---- cliff
def onwall(x,y,yaw=0,out=.10):
    """standing on the steep face, leaning back on a rope"""
    z=gz(x,y);return Matrix.Translation((x,y-out,z))@Matrix.Rotation(rad(yaw),4,'Z')
def rocksky():
    o=sky(SKY)
    if SKY in('day','dawn'):o.rotation_euler=Vector((-.52,-.70,.55)).to_track_quat('Z','Y').to_euler()
def cliffman():
    """a man alone on a tiny ledge, the valley far below"""
    rocksky();r=still(0,.10,0);k=ANG=='c';person(lambda t:dict(hip=(0,.10,-.77),lean=10,head=(-4+5*math.sin(t*.8),16*math.sin(t*.5)),hands={'l':((.20,-.36,.72),(0,-.8,-.4),(0,0,-1)),'r':((-.32,-.18,1.40+.10*math.sin(t*5)),(-.2,-.1,1),(0,-1,0))} if not k else {'l':((.20,-.36,.72),(0,-.8,-.4),(0,0,-1)),'r':((-.20,-.36,.72),(0,-.8,-.4),(0,0,-1))},feet={'l':(.13,-.54,0,0,10),'r':(-.13,-.47,0,0,-10)},knee={'l':(.35,-1.6,1.5),'r':(-.35,-1.6,1.5)}),r,1)
    air();cams(a=[(0,(60,-230,-60),(0,0,20)),(1.3,(12,-40,-6),(0,0,2)),(2.4,(3,-9,1.4),(0,0,.8)),(4.4,(-1.2,-3.4,1.4),(0,.1,.6))],b=[(0,(-1.2,-3.0,1.3),(0,.1,.62)),(3,(1.2,-3.2,1.6),(0,.1,.6))],c=[(0,(1.0,1.6,6.2),(0,-1.2,-3)),(3,(.4,1.9,8.2),(0,-2.5,-8))],lens=16,floor=.7);end()
def rope():
    """soldier comes down the rock on a rope"""
    rocksky();v=.75;y0=4.0
    def base(t):y=y0-v*t/3.;z=gz(0,y);return Matrix.Translation((0,y-.50,z+.05))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(rad(30),4,'X')
    def pose(t):
        F={}
        for k,sg,o in(('l',1,0),('r',-1,.5)):u=(t/1.3+o)%1;F[k]=(sg*.15,-.36+.05*math.sin(6.28*u),.16+.10*max(0,math.sin(6.28*u)),-34,sg*6)
        return dict(hip=(0,.16,-.12),lean=6,head=(10,24*math.sin(t*.9)),feet=F,hands={'l':((.06,-.40,1.42),(0,-.2,1),(-1,0,0)),'r':((-.22,-.02,.86),(0,-.5,-1),(1,0,0))})
    jawan(pose,base,uni='army',hat='helmet',pack=True);m=shade('ropem',(.75,.30,.03),.7);top=(0,22,gz(0,22)+.3);cyl(.013,(0,y0-.35,gz(0,y0)+1.5),top,m,6);cyl(.013,(.05,1.0,gz(0,1.0)+.3),(0,y0-.35,gz(0,y0)+1.5),m,6);person(lambda t:dict(hip=(0,.10,-.77),lean=4,head=(-26,8*math.sin(t)),hands={'l':((.20,-.36,.72),(0,-.8,-.4),(0,0,-1)),'r':((-.20,-.36,.72),(0,-.8,-.4),(0,0,-1))},feet={'l':(.13,-.54,0,0,10),'r':(-.13,-.47,0,0,-10)},knee={'l':(.35,-1.6,1.5),'r':(-.35,-1.6,1.5)}),still(0,.10,0),1)
    air();cams(a=[(0,(26,-60,34),(0,3,9)),(1.3,(5,-7,13),(0,3,10)),(3,(-4,-4.2,12.4),(0,3,10)),(4.4,(-3.2,-1.6,17),(0,2.4,7))],b=[(0,(2.4,-.6,12.6),(0,3.2,11)),(3,(2.2,-1.6,11),(0,2.8,9.6))],lens=17,floor=.8);end()
def cliffup():
    """both go up on one rope"""
    rocksky();v=.8;y0=5.
    def base(dx,tilt):return lambda t:Matrix.Translation((dx,y0+v*t/3.-.50,gz(0,y0+v*t/3.)+.05))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(rad(tilt),4,'X')
    F=lambda t,q=0:{k:(sg*.15,-.36,.14+.12*max(0,math.sin(6.28*(t/1.2+o+q))),-34,sg*6) for k,sg,o in(('l',1,0),('r',-1,.5))};H={'l':((.06,-.40,1.44),(0,-.2,1),(-1,0,0)),'r':((-.06,-.42,1.26),(0,-.2,1),(1,0,0))}
    jawan(lambda t:dict(hip=(0,.16,-.12),lean=8,head=(-14,0),feet=F(t),hands=H),base(-.34,30),uni='army',hat='helmet');person(lambda t:dict(hip=(0,.16,-.12),lean=8,head=(-10,0),feet=F(t,.3),hands=H),base(.34,30),1);m=shade('ropem',(.75,.30,.03),.7)
    for x in(-.34,.34):cyl(.013,(x,y0-.3,gz(0,y0)+.8),(x*.4,24,gz(0,24)+.3),m,6)
    air();cams(a=[(0,(24,-54,20),(0,5,16)),(1.3,(4,-4,16),(0,5,16)),(3,(-3.4,-1.4,17),(0,5.4,17)),(4.4,(-6,-4,27),(0,7,20))],b=[(0,(2.2,.6,18),(0,5.4,16.4)),(3,(1.6,1.2,19.4),(0,5.8,17.4))],lens=17,floor=.8);end()
def pull():
    """team on the rope pulls together"""
    sky(SKY);v=.25
    for i in range(7):
        y=1.4+i*1.05;s=(-1,1)[i%2];jawan(lambda t,i=i:dict(hip=(0,.12,-.16+.03*math.sin(t*4)),lean=-16,head=(6,0),hands={'l':((.05,-.50,1.02),(-.3,-.8,.2),(-1,0,0)),'r':((-.05,-.36,1.00),(.3,-.8,.2),(1,0,0))},feet={'l':(.13,-.36,0,-8,6),'r':(-.13,.14,0,8,-6)}),still(s*.17,y,0),uni='army',hat=('helmet','hat')[i%2])
    z=gz(0,4);cyl(.014,(0,-9,gz(0,-9)+.35),(0,1.0,gz(0,1)+1.0),shade('ropem',(.75,.30,.03),.7),6);cyl(.014,(0,1.0,gz(0,1)+1.0),(0,9,gz(0,9)+.9),shade('ropem',(.75,.30,.03),.7),6);air();cams(a=[(0,(9,-15,5),(0,3,1)),(1.6,(3.0,-3.4,1.6),(0,3,1)),(3.2,(-2.4,-1.6,1.5),(0,4,1)),(4.6,(-5,-3,4),(0,5,1))],b=[(0,(1.7,-1.2,1.3),(0,3,1.05)),(3,(1.9,1.4,1.4),(0,5,1.05))],lens=17);end()
def cliffheli():
    """helicopter cannot get close to the rock"""
    rocksky();h=chopper();held(h,lambda t:Matrix.Translation((5+2.0*math.sin(t*.8),-20+1.6*math.sin(t*1.3),8+1.4*math.sin(t*1.7)))@Matrix.Rotation(rad(200),4,'Z')@Matrix.Rotation(rad(9*math.sin(t*1.9)),4,'Y')@Matrix.Rotation(rad(6*math.sin(t*1.4)),4,'X'));person(lambda t:dict(hip=(0,.10,-.77),lean=4,head=(-16,0),hands={'l':((.20,-.36,.72),(0,-.8,-.4),(0,0,-1)),'r':((-.34,-.18,1.46+.1*math.sin(t*6)),(-.2,-.1,1),(0,-1,0))},feet={'l':(.13,-.54,0,0,10),'r':(-.13,-.47,0,0,-10)},knee={'l':(.35,-1.6,1.5),'r':(-.35,-1.6,1.5)}),still(0,.10,0),1)
    air();cams(a=[(0,(34,-74,26),(3,-12,6)),(1.6,(13,-37,12),(3,-14,6)),(3.4,(-9,-31,7),(3,-14,6)),(4.6,(-13,-25,5),(2,-8,4))],b=[(0,(-1.5,-1.5,2.6),(4,-20,7.4)),(3,(1.3,-1.4,2.8),(5,-20,8))],lens=17,floor=.9);end()
# ---- everywhere
def march2():
    sky(SKY);v=1.15
    for i in range(9):armed(walk(v,1.15,i*.37,11,head=(-6,0)),march(.55*math.sin(i*1.7),i*1.75-3,0,v),hold='low',hat=('helmet','helmet','hat')[i%3],pack=i%2==0)
    air();cams(a=[(0,(5,-11,3.4),(0,-3,1.1)),(1.3,(3.2,-9.6,1.5),(0,-4,1.15)),(2.6,(1.8,-11.4,1.3),(0,-5,1.1)),(4,(-4,-9,4),(0,2,.9))],b=[(0,(1.1,-7.6,.40),(0,-2.5,.9)),(3,(.8,-9,.5),(0,-3.5,1.0))],lens=17);end()
def convoy():
    sky(SKY);v=6
    for i in range(5):drive(truck() if i else jeep(),.6*math.sin(i*1.3),4+i*12,0,v);i<4 and puff_smoke(0,14+i*12,0,8,1.6,.7,(.2,2.),(.42,.35,.25),False,.22,3.,i)
    air();cams(a=[(0,(20,-44,16),(0,4,1)),(1.6,(6,-24,3),(0,-6,1.5)),(3.2,(6.5,-28,2.0),(0,-12,1.5)),(4.6,(9,-29,6),(0,-12,1))],b=[(0,(-3.4,-20,.9),(0,0,1.5)),(3,(-3.2,-26,1.1),(0,-8,1.6))],lens=17);end()
def brief():
    """officer and men round a map"""
    sky(SKY);K=Kit('tb');w=dirty('wood3',(.24,.15,.08),.7);K.box((0,0,.84),(1.7,1.05,.05),w,.01);[K.box((x,y,.42),(.06,.06,.82),w) for x in(-.75,.75) for y in(-.45,.45)];K.box((0,0,.872),(1.35,.85,.008),mapmat());K.cyl(.012,(.2,.1,.88),(.2,.1,1.02),shade('redp',(.7,.03,.02),.4));put(K,0,0)
    pt=lambda t:{'r':((-.14,-.60,.98+.02*math.sin(t*3)),(.1,-1,-.35),(0,.3,-1)),'l':((.26,-.42,.93),(0,-1,-.2),(0,.2,-1))};ln=lambda t:{'l':((.28,-.40,.93),(0,-1,-.2),(0,.2,-1)),'r':((-.28,-.40,.93),(0,-1,-.2),(0,.2,-1))}
    for i,(x,y,a,h,u) in enumerate(((0,1.02,0,pt,'beret'),(-1.25,.35,60,ln,'helmet'),(1.25,.35,-60,ln,'hat'),(-.85,1.35,20,ATEASE,'helmet'),(.85,1.4,-20,ATEASE,'helmet'))):jawan(idle(i,(22 if i<3 else 12,0),lean=20 if i<3 else 4,hands=h),still(x,y,a),uni='office' if u=='beret' else None,hat=u)
    WORLD!='snow' and (put(truck(),-5.5,8,20),put(jeep(),5.2,7,-30));lamp((0,.2,2.2),45 if SKY in('night','blue') else .1,(1,.8,.5),.1);air(500);cams(a=[(0,(6,-10,4.5),(0,.4,1)),(1.5,(1.6,-3.0,1.75),(0,.4,1.05)),(3,(-1.3,-2.3,1.7),(0,.5,1.05)),(4.2,(-.5,-1.7,2.5),(0,.3,.9))],b=[(0,(.9,-1.7,1.35),(0,.9,1.3)),(3,(-.7,-1.8,1.4),(0,.9,1.3))],lens=18);end()
def mapmat():
    m=bpy.data.materials.get('map')
    if m:return m
    m=mat('map',(.6,.55,.4),.8);n=m.node_tree.nodes;L=m.node_tree.links;g=n.new('ShaderNodeNewGeometry');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2;t.inputs['Detail'].default_value=4;L.new(g.outputs['Position'],t.inputs['Vector']);k=n.new('ShaderNodeMath');k.operation='PINGPONG';k.inputs[1].default_value=.03;L.new(t.outputs[0],k.inputs[0]);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.28,.16,.07,1);e[1].position=.007;e[1].color=(.62,.57,.42,1);r.color_ramp.interpolation='LINEAR';L.new(k.outputs[0],r.inputs[0]);L.new(r.outputs[0],n['Principled BSDF'].inputs['Base Color']);return m
def salute2():
    sky(SKY);h=0
    if WORLD=='sea':K=warship();put(K,0,-.415*K.L,0,0);h=K.D+.09
    flag(0,0,h or gz(0,0),5.2,2.4,1.1);H={'r':((-.235,-.135,1.565),(.80,-.10,.55),(.10,-.75,-.60)),'l':((.235,-.02,.80),(0,-.05,-1),(-1,0,0))}
    for i,(x,y,a) in enumerate(((-1.2,-1.0,-14),(-2.1,-.3,-18),(1.1,-.9,12),(2.0,-.2,16))):jawan(lambda t,i=i:dict(lean=-2,head=(3+math.sin(t+i),0),hands=H,elbow={'r':(-.9,-.05,1.35)},feet={'l':(.07,0,0,0,8),'r':(-.07,0,0,0,-8)}),at(x,y,h,a) if h else still(x,y,a),uni='office' if WORLD!='sea' else 'navy',hat='beret',curl=.12)
    U=lambda k:[(t,(p[0],p[1],p[2]+h),(q[0],q[1],q[2]+h)) for t,p,q in k];air(500);cams(a=U([(0,(-2.4,-4.2,1.2),(-1.0,-1.0,1.5)),(1.5,(-.1,-4.4,1.35),(-.5,-.9,1.6)),(3.2,(2.9,-4.2,2.2),(0,-.5,2.1)),(5.4,(8,-9,6.4),(0,0,2.8))]),b=U([(0,(-2.2,-2.9,1.55),(-1.2,-1.0,1.55)),(3,(-1.4,-3.1,1.6),(-1.2,-1.0,1.58))]),lens=18);end()
def flag2():
    """closing shot, empty space on top for the comment text"""
    sky(SKY);h=0
    if WORLD=='sea':      # on the helicopter deck of a warship
        K=warship();put(K,0,-.415*K.L,0,0);h=K.D+.09
    flag(0,0,h or gz(0,0),4.6,2.2,1.0)
    for i,(x,y,a) in enumerate(((-1.1,.2,-8),(1.15,.25,8),(-2.2,.9,-14),(2.3,1.0,12))):jawan(idle(i,hands=ATEASE),at(x,y,h,a) if h else still(x,y,a),hat=('beret','helmet','hat','beret')[i],**(dict(uni='navy') if h else {}))
    U=lambda k:[(t,(p[0],p[1],p[2]+h),(q[0],q[1],q[2]+h)) for t,p,q in k];air(500);cams(a=U([(0,(-3.6,-5.2,1.0),(0,0,1.7)),(1.6,(.6,-5.0,1.25),(0,0,1.9)),(3.4,(4.6,-6.4,3.2),(0,.4,2.6)),(6,(13,-17,12),(0,6,5))]),lens=18);end()
def village2():
    """quiet village in the plains, women on their way"""
    sky(SKY)
    for i,(x,y,a) in enumerate(((-9,10,12),(9,13,-14),(-12,26,30),(11,30,-8),(-3,42,4),(24,20,-30))):put(pukka(7+i%3,6,1+(i%4==0),HOUSE[i%4],.5 if SKY in('blue','night') else 0,roof=('flat','tile')[i%2]),x,y,a)
    for i in range(9):x=(-1.3,-.2,1.0)[i%3];person(walk(1.0,1.1,i*.37,5),march(x+.2*(i%2),i*1.0-2,0,1.0),i,woman=i%4!=3)
    air(500);cams(a=[(0,(12,-30,13),(0,8,2)),(1.6,(4,-12,2.6),(0,2,1.3)),(3.2,(-2.2,-9.2,1.5),(0,-1,1.2)),(4.6,(-5,-9,5),(0,10,1.5))],b=[(0,(1.8,-6.4,1.3),(0,0,1.2)),(3,(1.6,-9.2,1.4),(0,-3,1.2))],c=[(0,(-1.8,-7.4,1.1),(0,-1,1.2)),(3,(-3.4,-8,2.6),(0,2,1.4))],lens=17);end()
def choppers():
    """two rescue helicopters cross the flood (or the forest)"""
    sky(SKY);WORLD=='flood' and fhouses(12);v=17;up=9 if WORLD=='jungle' else 0
    for i,(x,y,z) in enumerate(((0,34,13),(-11,48,16))):h=chopper();held(h,lambda t,x=x,y=y,z=z,i=i:Matrix.Translation((x+2*math.sin(t*.7+i),y-v*t,z+up+.6*math.sin(t*1.3+i)))@Matrix.Rotation(rad(9),4,'X')@Matrix.Rotation(rad(5*math.sin(t*.9+i)),4,'Y'))
    air();q=lambda t,a,b,c:(a,34-v*t+b,c+up);cams(a=[(0,q(0,22,-44,20),q(0,0,0,13)),(D*.4,q(D*.4,7,-15,11),q(D*.4,-1,0,13)),(D*.75,q(D*.75,-6,-13,10),q(D*.75,-1,2,13)),(D,q(D,-9,-14,15),q(D,0,-2,12))],b=[(0,q(0,7,13,17),q(0,-1,-6,12)),(D,q(D,5,11,16),q(D,-2,-10,11))],lens=17,base=lambda t:(0,34-v*t,0),floor=1.);end()
def smoke():
    """a town at war seen from far away"""
    sky(SKY);r=np.random.default_rng(8)
    for i in range(46):
        x,y=r.uniform(-70,70),r.uniform(8,120)
        if abs(x)<6:continue
        put(pukka(r.uniform(7,12),r.uniform(6,9),int(r.integers(1,4)),HOUSE[(0,2)[i%2]]),x,y,float(r.integers(0,4)*90+r.normal(0,6)))
    for x,y,s_ in((-22,46,3.2),(26,70,4),(-4,96,4.4),(48,40,3)):puff_smoke(x,y,3,20,s_,5,(2.2,.4),fire=s_<4,seed=int(y))
    air();cams(a=[(0,(20,-60,34),(0,40,2)),(1.6,(6,-24,12),(0,40,4)),(3.2,(0,-4,5),(-6,46,8)),(4.8,(-2,14,9),(4,70,12))],b=[(0,(0,-14,2),(-6,40,7)),(3,(0,-4,2.4),(4,50,9))],lens=17);end()
def people():
    """ordinary people; desert: tired families with bags, elsewhere friends on a hill walk"""
    sky(SKY)
    if WORLD=='desert':
        for i,(x,y,a) in enumerate(((-1.5,0,20),(-.6,.8,5),(.4,.2,-10),(1.4,.9,-20),(-2.3,1.3,25),(2.3,.3,-30),(.1,1.9,0),(1.1,2.2,-8),(-1.3,2.4,10))):person(idle(i,(12,0),5),still(x,y,a),i,woman=i%3==1,child=.66 if i==5 else 1.)
        for i,(x,y) in enumerate(((-1.0,-.6),(.8,-.5),(1.9,.0),(-2.0,.5),(2.9,.9))):K=Kit('bag');K.box((0,0,.2),(.55,.3,.38),dirty('bag%d'%(i%3),((.10,.12,.20),(.25,.06,.05),(.20,.16,.09))[i%3],.8),.08);put(K,x,y,i*37)
        put(pukka(9,7,1,HOUSE[0]),-9,12,20);put(pukka(8,7,2,HOUSE[2]),9,15,-15)
        cams(a=[(0,(8,-13,5),(0,1,1)),(1.6,(2.6,-4.6,1.6),(0,.8,1.2)),(3.2,(-2.2,-3.6,1.5),(0,.8,1.2)),(4.4,(-5,-5,3),(0,2,1))],b=[(0,(-1.9,-2.7,1.5),(.3,.6,1.3)),(3,(.6,-2.9,1.5),(-.2,.7,1.3))],lens=17)
    else:
        v=.95
        for i,(x,y) in enumerate(((0,0),(-.8,1.3),(.7,2.2),(-.2,3.4))):person(walk(v,1.15,i*.37,14,head=(-8,(12,-10)[i%2])),march(x,y,0,v),(1,3,2,5)[i])
        cams(a=[(0,(9,-16,6),(0,0,1)),(1.6,(2.8,-6.2,1.5),(0,-.6,1.1)),(3.2,(-2.4,-6,1.4),(0,-2,1.1)),(4.4,(-6,-7,5),(0,0,1))],b=[(0,(1.3,-5.2,1.2),(0,-.6,1.2)),(3,(.9,-7,1.3),(0,-2.6,1.2))],lens=17)
    air(500);end()
def flightj():
    """heavy jet transport high over the sea"""
    os.environ['KIND']='jet';flight()
def landj():
    """heavy jet transport lands on the dark strip"""
    os.environ['KIND']='jet';land()
def airlift():
    """a line of army helicopters low over the river"""
    sky(SKY);v=19
    for i,(x,y,z) in enumerate(((0,34,12),(-10,47,14),(8,60,13),(-5,78,16),(11,96,15))):
        h=chopper();fn=lambda t,x=x,y=y,z=z,i=i:Matrix.Translation((x+1.4*math.sin(t*.7+i),y-v*t,z+.6*math.sin(t*1.3+i)))@Matrix.Rotation(rad(9),4,'X')@Matrix.Rotation(rad(4*math.sin(t*.9+i)),4,'Y');held(h,fn)
        if SKY in('night','blue'):
            b=ball(.13,shade_glow('nav',(1,.12,.05),30));held(b,lambda t,fn=fn:fn(t)@Matrix.Translation((0,-.3,-1.0)))
    air();q=lambda t,a,b,c:(a,34-v*t+b,c);cams(a=[(0,q(0,24,-40,21),q(0,0,10,12)),(D*.4,q(D*.4,8,-15,9.5),q(D*.4,-1,6,13)),(D*.75,q(D*.75,-6,-13,8),q(D*.75,-1,10,13)),(D,q(D,-11,-15,15),q(D,0,10,12))],b=[(0,q(0,7,70,20),q(0,0,20,10)),(D,q(D,-4,64,15),q(D,1,0,11))],lens=17,base=lambda t:(0,34-v*t,0),floor=1.);end(.15)
def shade_glow(n,c,e):return glow(n,c,e)
def ball(r,m):
    K=Kit('bl');K.ball((0,0,0),(r,r,r),m);return K.e
def heliland():
    """helicopters land in a marked field, soldiers jump out and run"""
    sky(SKY);night=SKY in('night','blue')
    for k,(x,y,dy) in enumerate(((0,4,0),(-13,17,1.1),(12,24,2.0))):
        h=chopper();gx=gz(x,y);held(h,lambda t,x=x,y=y,g=gx,dy=dy,k=k:Matrix.Translation((x+.15*math.sin(t),y+4*max(0,1-(t+.9)/(2.0+dy))**1.5,g+1.40+(9*max(0,1-(t+.9)/(2.0+dy))**1.5 if k else 0)))@Matrix.Rotation(rad((0,14,-10)[k]),4,'Z')@Matrix.Rotation(rad(-7*max(0,1-t/2.2) if k else 0),4,'X'))
    for i in range(8):
        s=(-1,1)[i%2];a=(-26,22,-12,34,-40,10,-20,30)[i];x,y=s*(1.6+.9*(i//2)),3.6-.5*(i//2);armed(run_(3.0,i*.23),march(x,y,a,3.0),hold='low',pack=i%3==0)
    for x,y,a in((-3.4,-3.6,-30),(3.6,-4.4,30)):kneel(x,y,a)
    f=glow('torch',(1,.62,.25),30 if night else 4)
    for x,y in((-5,-2),(5,-2),(-5,9),(5,9),(-18,12),(-8,12),(-18,22),(-8,22),(7,19),(17,19),(7,29),(17,29)):
        K=Kit('tc');K.cyl(.03,(0,0,0),(0,0,.42),shade('chass',(.03,.03,.032),.6),6);K.ball((0,0,.46),(.055,.055,.07),f);put(K,x,y)
        if night and y<13:lamp((x,y,gz(x,y)+.55),26,(1,.62,.28),.06)
    if night:lamp((-7,-9,9),1500,(.62,.78,1),2.5)
    air(500)
    cams(a=[(0,(15,-24,11),(0,6,1)),(1.6,(5,-9.5,2.4),(-.6,3,1.3)),(3.2,(-3.4,-7.6,1.6),(0,4,1.6)),(4.6,(-9,-10,5),(-3,12,2))],b=[(0,(2.6,-6.4,.8),(0,3,1.6)),(3,(.6,-7.6,.9),(-1,4,1.8))],c=[(0,(-24,-4,9),(-8,14,3)),(3,(-19,-3,5),(-6,14,2.5))],lens=17);end(.25)
def oil():
    """fuel tanks at the harbour on fire"""
    sky(SKY);m=dirty('oilt',(.55,.55,.52),.6,.3);k=shade('chass',(.03,.03,.032),.6)
    for i,(x,y) in enumerate(((0,18),(-19,24),(19,26),(-9,42),(11,46),(-30,46),(31,50),(0,68),(-20,72),(22,74))):
        K=Kit('ot');K.cyl(7.4,(0,0,0),(0,0,8.4),m,48);K.cyl(7.55,(0,0,8.2),(0,0,8.5),k,48);[K.cyl(7.46,(0,0,z),(0,0,z+.12),k,48) for z in(2.8,5.6)];[K.box((7.5*math.cos(a),7.5*math.sin(a),4.2),(.5,.08,8.4),k,0,(0,0,a)) for a in(-1.9,)];put(K,x,y)
        if i<5:puff_smoke(x,y,8.2,22,4.0,6.,(3.2,.8),fire=True,seed=i+3);SKY in('night','blue') and lamp((x,y-1,gz(x,y)+13),26000,(1,.42,.12),3.)
    air();cams(a=[(0,(34,-70,30),(0,30,8)),(1.6,(11,-26,9),(0,24,9)),(3.2,(-7,-15,3),(0,22,11)),(4.8,(-22,-22,14),(0,34,12))],b=[(0,(8,-6,2.2),(-2,20,11)),(3,(4,-11,2.4),(0,22,13))],lens=17);end()
# ---- navy strike
def mboats():
    """three missile boats race through the dark in arrowhead"""
    sky(SKY);v=15
    for j,(x,y) in enumerate(((0,0),(-19,27),(20,31))):K=missileboat();held(K.e,lambda t,x=x,y=y,j=j:Matrix.Translation((x,y-v*t+v*D*.5,.15*math.sin(t*1.9+j)-.1))@Matrix.Rotation(-.045-.03*math.sin(t*1.9+j),4,'X')@Matrix.Rotation(.035*math.sin(t*1.3+j),4,'Y'));wake(K)
    air();q=lambda t,a,b,c:(a,b-v*t+v*D*.5,c);cams(a=[(0,q(0,46,-70,30),q(0,0,6,2)),(D*.35,q(D*.35,14,-33,6),q(D*.35,0,0,4)),(D*.7,q(D*.7,-9,-27,3.4),q(D*.7,0,4,4.5)),(D,q(D,-20,-18,9),q(D,0,10,3))],b=[(0,q(0,8.5,16,9),q(0,-1,-10,4)),(D,q(D,-8,18,11),q(D,1,-12,3.5))],lens=17,base=lambda t:(0,v*D*.5-v*t,0),floor=1.6,shake=.04);end(.2)
def launch():
    """a missile leaves its tube, flame and smoke"""
    sky(SKY);v=5;K=missileboat();f0=lambda t:Matrix.Translation((0,-v*t,.10*math.sin(t*1.7)-.1))@Matrix.Rotation(.02*math.sin(t*1.7),4,'X')@Matrix.Rotation(.03*math.sin(t*1.2),4,'Y');held(K.e,f0);wake(K);B=missileboat();held(B.e,lambda t:Matrix.Translation((34,46-v*t,-.1)));wake(B)
    a=Vector(K.tubes[0]);t0=min(.9,D*.28);el=rad(9);pos=lambda t:(lambda u:a+Vector((0,-v*t0-(6*u+13*u*u) if u else -v*t+3.2,(6*u+13*u*u)*.16+.5*u*u if u else -.5)))(max(0,t-t0));M_=missile();held(M_.e,lambda t:Matrix.Translation(pos(t))@Matrix.Rotation(-el,4,'X'),step=1)
    r=np.random.default_rng(4);P=smoke_shapes(soft('trail',(.55,.53,.50),.55,.02 if SKY in('night','blue') else .12))
    for i in range(70):
        tb=t0+.012+i*.026*(1-.004*i);p=pos(tb)+Vector((r.normal(0,.12),4.6+r.uniform(-.5,.5),r.normal(0,.12)));o=bpy.data.objects.new('tr',P[i%len(P)]);sc.collection.objects.link(o);g=r.uniform(.8,1.3)*(.42 if i<14 else 1);dr=Vector((r.normal(0,.3),0,.35))
        for f in range(1,N+4,3):
            u=(f-1)/FPS-tb;s=.001 if u<=0 else g*(.35+1.5*min(u,2.4)**.6);o.location=p+dr*max(u,0);o.scale=(s,)*3;o.rotation_euler=(i,i*.7,i*1.3+.3*max(u,0));o.keyframe_insert('location',frame=f);o.keyframe_insert('scale',frame=f);o.keyframe_insert('rotation_euler',frame=f)
        linear(o)
    L_=lamp((0,0,0),1,(1,.50,.18),.5)
    for f in range(1,N+3):
        t=(f-1)/FPS;o=L_ if hasattr(L_,'location') else bpy.context.object;o.location=pos(t)+Vector((0,4.4,-.1));o.data.energy=0 if t<t0 else 3500;o.keyframe_insert('location',frame=f);o.data.keyframe_insert('energy',frame=f)
    air();boat=lambda t:(0,-v*t,0);cams(a=ride(boat,(17,-33,6.5),(13,-29,5),(0,-6,4.5),(0,-7,5.5)),b=[(0,(-7.5,16,7.5),(1.6,-12,5)),(D,(-6,12,8.5),(2.4,-60,14))],lens=17,base=boat if ANG!='b' else None,live=ANG=='b',floor=1.6,shake=.06);end(.2)
def shiphit():
    """an enemy warship burns at night"""
    sky(SKY);K=warship(120,'');e=put(K,0,0,64,-.6);e.rotation_euler=(rad(1.5),rad(5),rad(64));bpy.context.view_layer.update();w=e.matrix_world
    for i,(y,z,s_) in enumerate(((-14,9,3.6),(8,7,4.2),(26,5,3.0),(-30,5,2.4))):
        p=w@Vector((0,y,z));puff_smoke(p.x,p.y,p.z,22,s_,6.,(2.6,.8),fire=True,seed=i+5);lamp((p.x,p.y-2,p.z+5),16000,(1,.42,.12),2.)
    air();cams(a=[(0,(74,-128,44),(0,0,10)),(1.6,(28,-66,12),(0,0,12)),(3.4,(-10,-46,7),(0,0,14)),(4.8,(-40,-60,20),(0,0,16))],b=[(0,(30,-36,4),(0,0,14)),(3,(18,-42,5),(-4,0,16))],lens=17,floor=2.);end()
def paradrop():
    """planes overhead, the sky full of parachutes, first men already on the ground"""
    sky(SKY);r=np.random.default_rng(7)
    for j,(x,y,z) in enumerate(((-30,60,120),(28,130,128),(-60,190,134))):K=transport('prop',(.36,.38,.39));held(K.e,lambda t,x=x,y=y,z=z:Matrix.Translation((x,y-42*t,z)))
    for i in range(20):
        x,y,z=r.uniform(-30,30),2+i*4.2+r.uniform(-3,3),9+i*3.1+r.uniform(-3,3)
        if abs(x)<4 and i<5:x+=7
        C=chute(((.30,.31,.24),(.20,.24,.13),(.44,.42,.34))[i%3]);fn=lambda t,x=x,y=y,z=z,i=i:Matrix.Translation((x+.9*t,y-1.0*t,max(gz(x,y)+.1,z-4.4*t)))@Matrix.Rotation(.09*math.sin(t*1.3+i),4,'X')@Matrix.Rotation(.09*math.sin(t*1.1+i*2),4,'Y')@Matrix.Rotation(i*1.1,4,'Z');held(C.e,fn)
        if i<13:jawan(lambda t:dict(lean=4,head=(14,0),hands={'l':((.22,-.06,1.86),(0,0,1),(-1,0,0)),'r':((-.22,-.06,1.86),(0,0,1),(1,0,0))},feet={'l':(.10,-.12,.1,25,0),'r':(-.10,.05,.02,30,0)}),fn,pack=True)
    for i,(x,y,a) in enumerate(((-2.6,1,-14),(1.8,3,10),(-.6,6,-4),(4.4,7,16))):armed(run_(2.7,i*.27),march(x,y,a,2.7),hold='low',pack=i%2==0)
    kneel(3.6,-3.4,24);air(500);cams(a=[(0,(30,-46,50),(0,34,38)),(1.6,(12,-20,24),(0,26,26)),(3.2,(-4,-10,5),(0,18,15)),(4.6,(-7,-9,2),(0,20,10))],b=[(0,(1.6,-7.4,1.0),(0,8,8)),(3,(-1.2,-8.6,1.3),(0,8,7))],c=[(0,(-16,-16,40),(4,34,36)),(3,(-11,-10,27),(4,34,25))],lens=16);end()
def ferry():
    """small boats bring families to the waiting warship"""
    sky(SKY);W=warship(130);put(W,-34,60,62,0);v=3.2
    for j,(x,y,c) in enumerate(((0,3,(.32,.06,.02)),(7.5,17,(.05,.05,.05)),(-9,24,(.32,.06,.02)))):
        K=rboat(c);fn=lambda t,x=x,y=y,j=j:Matrix.Translation((x,y+v*t-v*D*.5,.03+.08*math.sin(t*2.1+j)))@Matrix.Rotation(rad(180+(14,24,6)[j]),4,'Z')@Matrix.Rotation(-.04-.04*math.sin(t*2.1+j+.9),4,'X')@Matrix.Rotation(.03*math.sin(t*1.7+j),4,'Y');held(K.e,fn);wake(K)
        for i,(a,b) in enumerate(((-.45,-1.1),(.45,-.9),(-.45,.05),(.45,.25))):lifejacket(sit(a,b,.46,(-16,16)[i%2],i+j,lambda *q,i=i,j=j,**w:person(*q,i*2+j,woman=i%2==(j%2),child=.68 if i==2 and j!=1 else 1.,**w),fn))
        sit(0,1.5,.60,0,6,jawan,fn,uni='navy',hat='beret')
    air();cams(a=[(0,(24,-34,17),(-4,10,2)),(1.6,(7,-9,3.2),(0,2,1.1)),(3.2,(-4,-7.4,2.2),(0,4,1.3)),(4.6,(-9,-12,6),(-6,16,3))],b=[(0,(3.4,8.6-v*D*.5,2.3),(.2,2.4-v*D*.5,.8)),(D,(-2.6,8.4+v*D*.5,2.5),(0,2.4+v*D*.5,.8))],lens=17,floor=1.4,shake=.03);end()
# ---- fires at sea, winch over a deck, people in the water, cable cars, cars in the snow (24 Dec 2026)
def fireship():
    """a cargo ship burns, a warship comes to help"""
    sky(SKY);K=merchant(170,(.05,.09,.16));e=put(K,0,0,58,-.5);bpy.context.view_layer.update();w=e.matrix_world;W=warship(130);drive(W,-95,95,-64,4,0,rock=.004)
    for i,(y,z,s_) in enumerate(((38,14,5.2),(20,12,4.4),(52,20,3.6))):
        p=w@Vector((0,y,z));puff_smoke(p.x,p.y,p.z,24,s_,7.,(3.2,1.0),fire=i<2,seed=i+3)
    air();cams(a=[(0,(84,-134,40),(-6,6,14)),(1.6,(46,-100,24),(-10,8,14)),(3.4,(14,-84,15),(-18,10,15)),(4.8,(-24,-90,22),(-20,12,15))],b=[(0,(-2,-58,8),(-30,18,20)),(3,(-12,-60,9),(-30,18,21))],c=[(0,(-70,-60,46),(-6,10,10)),(3,(-54,-72,40),(-6,10,10))],lens=17,floor=2.);end()
def steelwall(K,y,g):
    K.box((0,y,7.4),(16,.5,5.2),g,.05);[K.box((x,y-.28,8.4),(.75,.1,.75),shade('glass',(.02,.03,.045),.06,.3),.1) for x in(-5.4,-3.6,3.6,5.4)];K.box((0,y-.3,6.2),(1.5,.12,2.5),shade('chass',(.03,.03,.032),.6),.05)
def firehose():
    """Navy men with a hose against the smoke on a ship's deck"""
    sky(SKY);K=Kit('dk');d=dirty('deck3',(.055,.12,.085),.8,.6);g=dirty('mvw',(.55,.53,.47),.6,.2);K.box((0,6,4.9),(16,46,.2),d);steelwall(K,11.4,g);[K.cyl(.035,(s*7.7,y,5),(s*7.7,y,6.1),g,6) for s in(-1,1) for y in range(-16,12,2)];[K.cyl(.03,(s*7.7,-16,z),(s*7.7,11,z),g,6) for s in(-1,1) for z in(5.55,6.08)]
    puff_smoke(.2,9.6,5.4,16,1.5,3.,(.5,-.2),fire=True,seed=4);puff_smoke(3.4,10.2,5.2,12,1.2,2.6,(.5,-.2),fire=False,seed=9);n0=(.0,2.35,6.28)
    H={'r':((-.10,-.34,1.10),(.3,-.85,.2),(.5,.6,.1)),'l':((.08,-.60,1.22),(-.2,-.8,.3),(-.7,.5,0))}
    for i,(x,y) in enumerate(((-.12,3.0),(.10,4.0),(-.10,5.1))):jawan(lambda t,i=i:dict(hip=(0,.10,-.14+.02*math.sin(t*2+i)),lean=12,head=(-6,0),hands=H,feet={'l':(.13,-.36,0,-6,6),'r':(-.13,.26,0,8,-6)}),at(x,8.2-y,5,180),uni='navy',hat='helmet')
    r=shade('hosem',(.62,.10,.03),.7);P=[(0,5.75,6.25),(0,4.2,6.1),(.05,3.1,6.0),(.2,2.0,5.4),(.9,.4,5.07),(2.6,-2,5.06),(2.2,-6,5.06),(4.6,-12,5.06)];[cyl(.045,P[i],P[i+1],r,10) for i in range(7)];cyl(.035,(0,6.15,6.3),(0,5.7,6.25),shade('chass',(.03,.03,.032),.6),10)
    j=mat('jet',(.85,.9,.95),.3);q=j.node_tree.nodes['Principled BSDF'];q.inputs['Alpha'].default_value=.38;J=[(0,6.15+3.4*u,6.3+.42*u-.55*u*u) for u in np.linspace(0,1,9)];[cyl(.03+.02*i,J[i],J[i+1],j,12,.05+.02*i) for i in range(8)]
    armed(idle(3),at(-4.6,2.4,5,150),uni='navy');cams(a=[(0,(6.4,-6.5,9.2),(0,6,6.2)),(1.6,(4.4,-.6,7.4),(0,6.4,6.3)),(3.2,(-2.6,.2,6.9),(0,7,6.3)),(4.6,(-5.2,-2.4,8.2),(0,7,6.3))],b=[(0,(2.7,5.9,6.9),(-.1,4.8,6.2)),(3,(2.4,7.0,6.8),(-.1,5.2,6.2))],lens=17,floor=5.6);end()
def shipwinch():
    """helicopter lifts a sailor off the deck of a cargo ship"""
    sky(SKY);K=merchant(170,(.05,.09,.16),False);put(K,0,35.7,0,0);wake(K);z=K.D+2.25;hz=z+21;h=chopper();held(h,lambda t:Matrix.Translation((.5*math.sin(t*.9),1.2+.4*math.sin(t*.7),hz+.35*math.sin(t*1.1)))@Matrix.Rotation(rad(64),4,'Z')@Matrix.Rotation(rad(2.5*math.sin(t)),4,'X'));up=lambda t:z+2.2+7.5*float(ss(.0,1.1,t/D));sw=lambda t:(.9+.35*math.sin(t*1.3),1.2+.3*math.sin(t*1.1+1))
    hang=lambda s:lambda t:dict(lean=s*6,head=(-14,0),hands={'l':((.16,-.24,1.62),(0,-.1,1),(-1,0,0)),'r':((-.16,-.24,1.62),(0,-.1,1),(1,0,0))},feet={'l':(.10,-.10,.05,30,0),'r':(-.10,.08,-.02,35,0)})
    rt=lambda dy,a:lambda t:Matrix.Translation((sw(t)[0],sw(t)[1]+dy,up(t)))@Matrix.Rotation(rad(a+25*math.sin(t*.8)),4,'Z');lifejacket(person(hang(1),rt(-.22,180),0));jawan(hang(-1),rt(.22,0),uni='air',hat='helmet')
    c=cyl(.018,(0,0,0),(0,0,1),shade('chass',(.03,.03,.032),.6),6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=Vector((*sw(t),up(t)+1.75));b=Vector((.9+.5*math.sin(t*.9),1.2+.4*math.sin(t*.7),hz-.4));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    for i,(x,y,a) in enumerate(((-3.2,-.6,60),(-3.8,1.2,85),(-3.0,2.8,120),(-4.6,.4,80))):lifejacket(person(idle(i,(-24,0),hands=(lambda t,i=i:{'r':((-.36,-.18,1.80+.06*math.sin(t*6+i)),(-.1,-.1,1),(0,-1,0))}) if i<2 else None),at(x,y,z,a),i+1))
    air();cams(a=[(0,(44,-40,34),(0,4,20)),(1.6,(18,-19,24),(.5,2,20)),(3.2,(-9,-12,19),(.8,1.6,20)),(4.8,(-16,-15,23),(.5,2,21))],b=[(0,(6.4,-5.2,z+3.4),(.6,1.2,z+4.4)),(3,(5.0,-6.6,z+7),(.6,1.2,z+8))],lens=17,shake=.03);end()
def overboard():
    """men in life jackets hold on to each other in the water, a warship comes closer"""
    sky(SKY);W=warship(140);drive(W,-26,92,20,3,0,rock=.006);r=np.random.default_rng(4)
    for i in range(9):
        a=i/7*2*math.pi if i<7 else 0;x,y=((1.25*math.sin(a),-1.25*math.cos(a)) if i<7 else ((5.2,3.4),(-4.6,6.2))[i-7]);yaw=math.degrees(a)+180 if i<7 else (40,-60)[i-7]
        fn=lambda t,x=x,y=y,yaw=yaw,i=i:Matrix.Translation((x+.08*math.sin(t+i),y+.08*math.cos(t*.8+i),-1.02+.16*math.sin(t*1.25+x*.5+y*.4)))@Matrix.Rotation(rad(yaw),4,'Z')@Matrix.Rotation(.10*math.sin(t*1.25+i*.4),4,'X')
        hold={'l':((.60,-.18,1.18),(.9,-.2,.2),(0,-.3,1)),'r':((-.60,-.18,1.18),(-.9,-.2,.2),(0,-.3,1))};wv=lambda t,i=i:dict(hold,r=((-.36,-.18,1.84+.07*math.sin(t*5+i)),(-.1,-.1,1),(0,-1,0)))
        lifejacket(person(lambda t,i=i:dict(lean=-6,head=(-10+4*math.sin(t+i),10*math.sin(t*.7+i)),hands=wv(t) if i in(2,5,7,8) else hold,feet={'l':(.13,-.10,.1,25,0),'r':(-.13,.12,.05,30,0)}),fn,i))
    if SKY in('night','blue'):lamp((-20,58,17),260000,(.95,.97,1),.5,'SPOT',rot=(rad(72),0,rad(200)),angle=.5);lamp((-3,-5,7),420,(.6,.75,1),1.5)
    air();cams(a=[(0,(15,-24,11),(0,4,1)),(1.6,(6,-9,3.4),(0,2,.9)),(3.2,(-3.6,-6.4,2.3),(-.2,1,.9)),(4.6,(-5,-8.4,3.6),(-.6,3,1.2))],b=[(0,(2.9,-3.5,1.9),(-.3,.4,.5)),(3,(1.5,-4.1,1.8),(-.3,.5,.5))],lens=17,floor=1.35,shake=.03);end()
CREW=((-1.2,-3.2,150),(.9,-3.8,200),(-.6,-1.4,170),(1.5,-.9,120),(-1.7,.5,80),(.2,-5.2,185))
def fishmen(fn,K,n=6,wave=(1,3,5)):
    for i,(x,y,a) in enumerate(CREW[:n]):
        u=(y+K.L/2)/K.L;z=K.D*(1+.55*max(0,(.45-u)/.45)**1.7);person(idle(i,(-6,0),hands=(lambda t,i=i:{'r':((-.36,-.18,1.80+.07*math.sin(t*6+i)),(-.1,-.1,1),(0,-1,0))}) if i in wave else None),lambda t,x=x,y=y,z=z,a=a:fn(t)@Matrix.Translation((x,y,z+.02))@Matrix.Rotation(rad(a-180),4,'Z'),i)
def fishboat():
    """a fishing boat with six men, low in the water and leaning"""
    sky(SKY);bad=SKY in('storm','night','rain','blue');K=trawler();a=(.10 if bad else .05);fn=lambda t:Matrix.Translation((0,0,(.35 if bad else .14)*math.sin(t*1.3)-.42))@Matrix.Rotation(a*math.sin(t*1.3+1),4,'X')@Matrix.Rotation(.11+a*math.sin(t*1.05),4,'Y');held(K.e,fn);fishmen(fn,K)
    if SKY in('night','blue'):l=lamp((0,2.1,4.6),160,(1,.78,.5),.12);l.parent=K.e;l.location=(0,1.5,K.D+2.5);lamp((-6,-9,8),260,(.6,.75,1),1.5)
    air();cams(a=[(0,(17,-27,11),(0,0,1.6)),(1.6,(8,-15,5),(0,-.6,2)),(3.2,(-3.5,-14,3.8),(0,-1,2)),(4.6,(-10,-14,6),(0,0,1.8))],b=[(0,(4.6,-9.4,4.4),(0,-1.6,2.5)),(3,(2.6,-10.4,4.2),(0,-1.6,2.6))],c=[(0,(2,-24,34),(0,0,0)),(3,(1,-14,22),(0,0,0))],lens=17,floor=1.6,shake=.03);end()
def fishaid():
    """the Coast Guard ship is there, a rubber boat comes alongside the fishing boat"""
    sky(SKY);K=trawler();f0=lambda t:Matrix.Translation((0,0,.14*math.sin(t*1.3)-.25))@Matrix.Rotation(.04*math.sin(t*1.3+1),4,'X')@Matrix.Rotation(.05+.04*math.sin(t*1.05),4,'Y');held(K.e,f0);fishmen(f0,K,6,(1,4));W=warship(96,'',cg=ACTION!='fishnavy');put(W,-36,62,58,0);B=rboat((.32,.06,.02));fn=lambda t:Matrix.Translation((-4.0-2.6*max(0,1-t/D/.7),-1.5-5*max(0,1-t/D/.7),.10*math.sin(t*1.7)))@Matrix.Rotation(rad(166),4,'Z')@Matrix.Rotation(.05*math.sin(t*1.9),4,'X');held(B.e,fn);wake(B)
    for i,(a,b) in enumerate(((-.45,-.9),(.45,-.6),(0,1.4),(-.45,.3))):lifejacket(sit(a,b,.46,0,i,jawan,fn,uni='navy',hat='helmet'))
    if SKY in('night','blue'):l=lamp((0,0,0),160,(1,.78,.5),.12);l.parent=K.e;l.location=(0,1.5,K.D+2.5);lamp((-12,-9,9),420,(.7,.8,1),1.5)
    air();cams(a=[(0,(-24,-27,13),(-1,1,1.5)),(1.6,(-13,-13,5),(-1.6,0,1.6)),(3.2,(-8.4,-9.6,3.6),(-1.8,0,1.6)),(4.6,(-6,-14,6),(-1,2,1.6))],b=[(0,(5.6,-8.6,4.6),(-1.4,-1,1.9)),(3,(4.4,-9.6,4.4),(-1.6,-1,1.9))],lens=17,floor=1.5,shake=.03);end()
def cabin(col,n=4,s=0):
    """one hanging cable car with people inside; the cable is at z=0 of the kit"""
    K=Kit('cab');b=dirty('cab%d'%int(col[0]*100),col,.45);k=shade('chass',(.03,.03,.032),.6);K.cyl(.05,(0,0,-.05),(0,0,-1.6),k,10);K.box((0,0,-.02),(.7,.16,.18),k,.03);K.box((0,0,-1.66),(1.7,1.5,.12),b,.05);K.box((0,0,-3.72),(1.7,1.5,.14),b,.05);[K.box((sx*.82,sy*.72,-2.7),(.07,.07,2.0),b,.02) for sx in(-1,1) for sy in(-1,1)];[K.box((0,sy*.73,-3.32),(1.66,.05,.72),b,.02) for sy in(-1,1)];K.box((.83,0,-3.32),(.05,1.46,.72),b,.02);[K.cyl(.02,(-.8,sy*.73,-2.55),(.8,sy*.73,-2.55),k,6) for sy in(-1,1)];return K
def ropeway():
    """cable cars stand still high over the rocks, a helicopter lowers a commando"""
    sky(SKY);k=shade('chass',(.03,.03,.032),.6);Z=34.;cz=lambda x:Z+.0016*x*x+.10*x;f0=lambda s,i:lambda t:Matrix.Translation((s,0,cz(s)))@Matrix.Rotation(rad(-90),4,'Z')@Matrix.Rotation(.035*math.sin(t*1.1+i),4,'X')@Matrix.Rotation(.05*math.sin(t*.9+i*2),4,'Y')
    for y in(0,5.5):[cyl(.035,(x,y,cz(x)),(x+10,y,cz(x+10)),k,8) for x in range(-150,150,10)]
    for i,(s,c) in enumerate(((0,(.62,.07,.03)),(-26,(.70,.38,.02)),(27,(.05,.22,.45)),(54,(.62,.07,.03)))):
        K=cabin(c);fn=f0(s,i);held(K.e,fn)
        for j,(a,b) in enumerate(((-.42,-.30),(.42,-.34),(-.05,.36))[:3 if i<3 else 0]):person(idle(j+i,(-8,0),hands=(lambda t,j=j:{'r':((-.30,-.24,1.55+.06*math.sin(t*5+j)),(-.1,-.1,1),(0,-1,0))}) if j==1 else None),lambda t,fn=fn,a=a,b=b,j=j:fn(t)@Matrix.Translation((a,b,-3.62))@Matrix.Rotation(rad((0,20,180)[j]),4,'Z'),i+j,woman=j==1,child=.66 if j==2 else 1.)
    hz=Z+15;h=chopper();held(h,lambda t:Matrix.Translation((.4*math.sin(t*.9),-3.0+.4*math.sin(t*.7),hz+.35*math.sin(t*1.1)))@Matrix.Rotation(rad(84),4,'Z')@Matrix.Rotation(rad(2.5*math.sin(t)),4,'X'));sw=lambda t:(.25*math.sin(t*1.2),-2.1+.6*float(ss(0,1,t/D))+.15*math.sin(t*1.5));up=lambda t:Z-1.3-2.0*float(ss(0,1,t/D))
    jawan(lambda t:dict(lean=8,head=(6,0),hands={'l':((.16,-.24,1.62),(0,-.1,1),(-1,0,0)),'r':((-.34,-.52,1.30),(-.2,-.8,.2),(1,0,0))},feet={'l':(.12,-.22,.12,20,0),'r':(-.10,.05,-.02,35,0)}),lambda t:Matrix.Translation((*sw(t),up(t)))@Matrix.Rotation(rad(180+14*math.sin(t*.8)),4,'Z'),uni='air',hat='helmet')
    c=cyl(.018,(0,0,0),(0,0,1),k,6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=Vector((*sw(t),up(t)+1.75));b=Vector((.4*math.sin(t*.9),-3.0+.4*math.sin(t*.7),hz-.4));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    air();cams(a=[(0,(26,-46,Z+12),(0,0,Z+2)),(1.6,(12,-21,Z+5),(0,0,Z+2)),(3.2,(-7,-11,Z+1.5),(0,0,Z)),(4.8,(-15,-17,Z+6),(0,0,Z+3))],b=[(0,(4.4,-5.4,Z-1.2),(0,-.6,Z-1.8)),(3,(3.0,-6.2,Z-.2),(0,-.6,Z-1.4))],c=[(0,(-34,-26,Z+16),(8,0,Z-8)),(3,(-26,-30,Z+12),(8,0,Z-6))],lens=17);end()
def car(col,snowy=1):
    K=Kit('car');b=dirty('car%d%d'%(int(col[0]*100),int(col[2]*100)),col,.35);k=shade('tyre',(.018,.018,.019),.9);w=shade('glass',(.02,.03,.045),.06,.3);K.pris([(-2.0,.45),(-2.0,.98),(-1.0,1.12),(2.0,1.12),(2.05,.45)],1.72,b,.06);K.pris([(-1.0,1.08),(-.45,1.72),(1.75,1.72),(1.98,1.08)],1.56,w,.05);K.box((.62,0,1.75) if 0 else (0,.65,1.75),(1.5,2.2,.07),b,.03)
    [K.cyl(.34,(s*.62,y,.34),(s*.88,y,.34),k,22) for s in(-1,1) for y in(-1.3,1.3)];[K.box((s*.58,-2.0,.82),(.34,.06,.16),glow('headl',(1,.92,.75),6)) for s in(-1,1)]
    if snowy:m=shade('snowcap',(.86,.89,.94),.8);K.box((0,.65,1.88),(1.46,2.16,.22),m,.10);K.box((0,-1.5,1.12),(1.5,.9,.16),m,.07)
    return K
def snowcars():
    """tourists' cars stuck on a mountain road in the snow, soldiers bring the people out"""
    sky(SKY);C=((.60,.58,.55),(.35,.04,.03),(.05,.10,.22),(.45,.42,.38),(.08,.08,.09),(.55,.50,.10))
    for i in range(11):K=car(C[i%6]);put(K,(2.5,-3.0)[i%2]+.3*math.sin(i*2.1),-2+i*3.4,(4,-5,2)[i%3])
    v=.8
    for i,(x,y) in enumerate(((-.5,-2),(.5,-1.4),(-.35,1.4),(.6,2.0),(-.5,4.6),(.45,5.4),(-.2,8),(.6,8.8),(-.4,11.5))):
        if i%3==0:jawan(walk(v,1.2,i*.37,9,head=(-4,14)),march(x,y,0,v))
        else:person(walk(v,1.2,i*.31,12,head=(8,0)),march(x,y,0,v),i,child=.68 if i in(4,7) else 1.)
    air();cams(a=[(0,(11,-20,11),(0,6,1)),(1.6,(4.6,-10.5,3.2),(0,1,1.1)),(3.2,(1.4,-9.4,1.9),(0,0,1.1)),(4.6,(-5,-10,5),(0,6,1))],b=[(0,(1.5,-7.0,1.35),(0,0,1.0)),(3,(1.0,-8.2,1.35),(0,-1.4,1.0))],c=[(0,(-9,-4,13),(0,12,0)),(3,(-7,-8,10),(0,10,0))],lens=17);end()
# ---- flood rescue, told in different pictures (so the lift itself is shown once)
ROOF=1.75
def family(doctor=False):
    """the house in the water: a mother resting on the roof, her family round her"""
    fhouses(9);put(pukka(9,7.5,1,HOUSE[1]),0,3,12,-1.5);K=Kit('seat');K.box((0,0,.20),(1.5,.5,.40),dirty('wood3',(.24,.15,.08),.7),.02);K.box((.95,.1,.16),(.42,.34,.32),dirty('bag',(.05,.09,.20),.8),.06);put(K,-.4,2.3,0,ROOF)
    belly=lambda t:{'l':((.10,-.34,1.02),(-.8,-.5,-.1),(0,1,0)),'r':((-.10,-.36,.93),(.8,-.5,-.1),(0,1,0))}
    sit(-.4,2.3,ROOF+.44,-12,1,person,hands=belly,woman=True)
    if doctor:
        r=at(-.18,1.42,ROOF,158);jawan(lambda t:dict(hip=(0,.05,-.42),lean=14,head=(-6,5*math.sin(t*.8)),hands={'l':((.14,-.44,.80),(-.2,-1,.1),(0,0,-1)),'r':((-.10,-.46,.78+.01*math.sin(t*2)),(.2,-1,.1),(0,0,-1))},feet={'l':(.13,-.32,0,0,5),'r':(-.13,.42,.10,55,-5)},knee={'l':(.2,-2,.6),'r':(-.2,-2.,-.6)}),r,uni='navy',hat='helmet')
        K=Kit('kit');K.box((0,0,.15),(.42,.24,.28),shade('kitr',(.55,.03,.02),.6),.03);[K.box((0,-.13,.16),q,shade('white',(.8,.8,.8),.5)) for q in((.15,.012,.05),(.05,.012,.15))];put(K,.55,1.55,14,ROOF)
    wave_=lambda i:lambda t:{'r':((-.36,-.18,1.80+.06*math.sin(t*6+i)),(-.1,-.1,1),(0,-1,0))}
    for i,(x,y,a) in enumerate(((-1.5,2.7,30),(.75,3.1,-24),(1.75,2.2,-40))):person(idle(i,(8,0) if doctor else (-20,0),hands=None if doctor or i==2 else wave_(i)),at(x,y,ROOF,a),i+1,woman=i==1,child=.68 if i==2 else 1.)
def stranded():
    """a family waits on its roof, water on every side"""
    sky(SKY);family();air();cams(a=[(0,(11,-20,11),(0,3,1.8)),(1.6,(5.4,-7.4,7.2),(-.1,2.5,2.0)),(3.2,(2.6,-2.6,5.0),(-.1,2.4,2.2)),(4.8,(.6,-2.4,4.6),(-.2,2.4,2.3))],b=[(0,(1.75,.75,3.35),(-.35,2.35,2.5)),(3,(1.05,.45,3.25),(-.4,2.35,2.55))],c=[(0,(-9,15,9),(0,2,1.5)),(3,(-6,17,11),(0,-2,.5))],lens=17,shake=.01);end()
def checkup():
    """the doctor kneels in front of her on the roof"""
    sky(SKY);family(True);air();cams(a=[(0,(2.3,.1,3.5),(-.2,1.95,2.35)),(3,(1.6,-.15,3.25),(-.25,1.95,2.4))],b=[(0,(-2.7,.5,3.4),(-.1,1.95,2.35)),(3,(-2.2,.1,3.2),(-.15,1.95,2.4))],lens=17,shake=.01);end()
def street():
    """a road and its cars under the water"""
    sky(SKY);k=shade('chass',(.03,.03,.032),.6);r=np.random.default_rng(5)
    for i in range(9):s=(-1,1)[i%2];K=pukka(r.uniform(7,9),r.uniform(6,8),1+i%2,HOUSE[i%4],roof=('flat','tile')[i%2]);put(K,s*(9.6+r.uniform(0,1.4)),-6+i*7.5,r.uniform(-4,4)+90,-1.6)
    C=((.60,.58,.55),(.35,.04,.03),(.05,.10,.22),(.45,.42,.38),(.55,.50,.10))
    for i,(x,y,a,z) in enumerate(((-1.6,0,8,-.72),(1.9,6,-14,-.85),(-2.2,13,3,-.95),(2.3,20,170,-.8),(-1.5,29,24,-.9))):K=car(C[i],0);held(K.e,lambda t,x=x,y=y,a=a,z=z,i=i:Matrix.Translation((x,y,z+.03*math.sin(t*1.3+i)))@Matrix.Rotation(rad(a),4,'Z')@Matrix.Rotation(rad(5+1.2*math.sin(t+i)),4,'X'))
    for i in range(7):
        x=(-4.6,4.6)[i%2];y=-4+i*9;K=Kit('pole');K.cyl(.09,(0,0,-2),(0,0,6.2),dirty('conc',(.36,.35,.32),.9),12);K.box((0,0,5.8),(1.3,.09,.09),k);put(K,x,y,0,0)
    air();cams(a=[(0,(1.5,-24,10),(0,8,0)),(1.6,(.8,-13,4.6),(0,6,.4)),(3.2,(.2,-7.4,2.6),(0,6,.5)),(4.8,(-.4,-3,3.4),(0,14,.6))],b=[(0,(2.6,-3.6,1.5),(-1.6,2,.4)),(3,(.8,-4.2,1.5),(-1.4,4,.4))],lens=17);end()
def cockpit():
    """inside the helicopter: two pilots hold it still over the houses"""
    sky(SKY);r=np.random.default_rng(3)
    H0=dict(hills=40,sea=16).get(WORLD,11)
    if WORLD=='hills':
        k=shade('chass',(.03,.03,.032),.6);cz=lambda x:38+.10*x+.0016*x*x;[cyl(.035,(x,-17,cz(x)),(x+10,-17,cz(x+10)),k,8) for x in range(-150,150,10)];[put(cabin(c),x,-17,0,cz(x)) for x,c in((1,(.62,.07,.03)),(-26,(.70,.38,.02)),(27,(.05,.22,.45)))]
    for i,(x,y) in enumerate(() if WORLD!='flood' else ((-7,-24),(8,-27),(-1,-40),(-20,-44),(17,-46),(4,-62),(-12,-68),(26,-72),(-30,-78),(12,-92))):K=pukka(r.uniform(8,10),r.uniform(6,8),1,HOUSE[i%4],roof=('flat','tile')[i%2]);put(K,x,y,r.uniform(0,360),-1.6)
    B=lambda t:Vector((.10*math.sin(t*.9),.08*math.sin(t*.7),H0+.12*math.sin(t*1.1)));fn=lambda t:Matrix.Translation(B(t))@Matrix.Rotation(rad(1.6*math.sin(t*.8)),4,'Y')@Matrix.Rotation(rad(3+1.0*math.sin(t*1.1)),4,'X')
    K=Kit('ck');d=shade('ckd',(.075,.08,.085),.7);g=shade('ckg',(.22,.24,.22),.6);w=glow('ckw',(.75,.95,.80),1.6);a=glow('cka',(1,.45,.08),2.2);H=1.62
    K.box((0,.3,-.04),(1.9,2.9,.08),d);K.box((0,-.98,.62),(1.62,.34,.36),d,.05);K.box((0,-.70,.40),(.34,.8,.5),d,.04);K.box((0,.2,H+.03),(1.9,2.6,.10),g,.03);K.box((0,-.62,H-.06),(.46,.7,.12),d,.03)
    for x in(-.62,-.42,-.12,.12,.42,.62):
        for z in(.70,.54):K.cyl(.062,(x,-.80,z),(x,-.806+.02,z),g,18);K.cyl(.052,(x,-.805,z),(x,-.775,z),d,18);K.box((x+.012,-.772,z+.012),(.008,.004,.05),w,0,(0,.7*x*4,0))
    for i in range(10):K.box((-.09+.045*(i%5),-.42-.09*(i//5),.662),(.02,.02,.012),(w,a)[i%4==0])
    for s in(-1,1):K.cyl(.035,(s*.80,-1.12,.60),(s*.72,-.72,H),g,10);K.cyl(.035,(s*.93,.45,0),(s*.93,.45,H),g,10);K.box((s*.93,-.25,.28),(.05,1.4,.55),g,.02);K.box((s*.45,.32,.50),(.44,.09,.60),d,.05);K.box((s*.45,.08,.36),(.46,.46,.10),d,.04)
    K.cyl(.026,(0,-1.13,.78),(0,-.76,H),g,10);held(K.e,fn);K0=K.e
    for i,s in enumerate((-1,1)):
        sit(s*.45,.10,.44,0,i,jawan,fn,hands=lambda t,i=i:{'r':((-.05,-.42+.015*math.sin(t*2.3+i),.98),(0,-1,.35),(1,0,0)),'l':((.30,-.30,.86+.02*math.sin(t*1.7+i)),(0,-1,.1),(0,0,-1))},uni='air',hat='helmet')
        K=Kit('st');K.cyl(.016,(s*.45+.05,-.36,.05),(s*.45+.05,-.33,.60),d,8);held(K.e,fn)
    q=lambda x,y,z:(x,y,H0+z);cams(a=[(0,q(.05,1.05,1.36),q(0,-6,-1.7)),(4,q(-.06,.86,1.38),q(0,-6,-1.8))],b=[(0,q(.80,-.86,1.12),q(.02,.12,1.02)),(4,q(.66,-.94,1.10),q(-.04,.10,1.02))],lens=13,floor=.2,shake=.006,base=lambda t:tuple(B(t)-Vector((0,0,H0))))
    for e_,p in((26,(0,.9,1.45)),(9,(0,-.35,1.42))):l=lamp((0,0,0),e_,(.85,.95,1),.35);l.parent=K0;l.location=p
    end(.35)
def lower():
    """the doctor goes down the rope to the roof, seen from the helicopter door"""
    sky(SKY);family();h=chopper();hz=15.5;hp=lambda t:(.3*math.sin(t*.9),2.6+.25*math.sin(t*.7),hz+.2*math.sin(t*1.1));held(h,lambda t:Matrix.Translation(hp(t))@Matrix.Rotation(rad(90),4,'Z')@Matrix.Rotation(rad(2*math.sin(t)),4,'X'))
    up=lambda t:11.2-5.2*float(ss(-.1,1.1,t/D));sw=lambda t:(1.5+.16*math.sin(t*1.4),.9+.14*math.sin(t*1.1+1))
    jawan(lambda t:dict(lean=4,head=(10,0),hands={'l':((.12,-.24,1.62),(0,-.1,1),(-1,0,0)),'r':((-.12,-.24,1.50),(0,-.1,1),(1,0,0))},feet={'l':(.12,-.18,.10,20,0),'r':(-.10,.05,-.02,35,0)}),lambda t:Matrix.Translation((*sw(t),up(t)))@Matrix.Rotation(rad(150+22*math.sin(t*.7)),4,'Z'),uni='navy',hat='helmet',pack=True)
    c=cyl(.018,(0,0,0),(0,0,1),shade('chass',(.03,.03,.032),.6),6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=Vector((*sw(t),up(t)+1.75));b=Vector(hp(t))+Vector((1.2,-1.5,-.3));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    air();cams(a=[(0,(2.9,-1.0,14.4),(1.0,1.2,6)),(4,(2.4,-1.7,11.0),(.8,1.4,3.6))],b=[(0,(-3.4,-4.6,4.0),(1.0,1.2,8.5)),(4,(-2.6,-5.2,3.8),(1.1,1.2,7.0))],lens=15,shake=.02);end()
def ward(kind='mother'):
    """hospital room: the mother in bed with her newborn (patient: a man with an oxygen cylinder, childward: a child; doctors in white)"""
    sky(SKY);z=gz(0,0)+.6;wl=shade('wardw',(.62,.66,.62),.8);lo=shade('wardl',(.22,.40,.38),.7);fl=shade('wardf',(.42,.40,.36),.35);wh=shade('white',(.8,.8,.8),.6);st=shade('steel',(.55,.57,.60),.3,.8);K=Kit('room')
    K.box((0,0,-.35),(7,7,.7),fl);K.box((0,2.6,.6),(7,.16,1.2),lo);K.box((0,2.6,2.8),(7,.16,.8),wl);[K.box((x,2.6,1.8),(w,.16,1.2),wl) for x,w in((-2.6,1.8),(2.6,1.8),(0,1.0))];K.box((-3.4,0,1.6),(.16,7,3.2),wl);K.box((3.4,0,1.6),(.16,7,3.2),wl);K.box((0,.2,3.25),(7,5.2,.1),wh)
    [K.box((x+d,2.58,1.8),(.05,.1,1.2),wh) for x in(-1.1,1.1) for d in(-.58,0,.58)]
    K.box((0,.95,.50),(1.0,2.1,.10),st,.02);K.box((0,.95,.62),(.96,2.05,.16),wh,.06);K.box((0,1.72,.76),(.62,.38,.14),wh,.06);[K.cyl(.025,(sx*.47,y,0),(sx*.47,y,.9 if y<0 else 1.15),st,10) for sx in(-1,1) for y in(-.1,2.0)];[K.cyl(.02,(-.47,y,h_),(.47,y,h_),st,10) for y,h_ in((-.1,.9),(2.0,1.15),(2.0,.9))]
    K.box((0,.42,.91),(.94,1.16,.42),shade('blank',(.16,.30,.46),.95),.12);K.cyl(.015,(.95,1.9,0),(.95,1.9,1.9),st,8);K.box((.95,1.84,1.75),(.13,.05,.22),shade('drip',(.7,.78,.8),.2),.02)
    K.cyl(.11,(1.25,1.95,0),(1.25,1.95,1.25),shade('oxy',(.03,.10,.06),.4),16) if kind!='mother' else None;K.ball((1.25,1.95,1.27),(.10,.10,.09),wh) if kind!='mother' else None
    if kind=='mother':K.ball((.02,1.17,.96),(.21,.12,.11),shade('babyc',(.80,.62,.30),.95));K.ball((-.19,1.21,.99),(.075,.075,.075),shade('babys',(.34,.17,.10),.55));K.ball((-.20,1.235,1.015),(.074,.074,.066),shade('babyc',(.80,.62,.30),.95))
    put(K,0,0,0,z)
    if kind!='mother':
        kid=kind=='childward';sc_=.68 if kid else 1.;L=Matrix.Translation((0,.62 if kid else .12,z+.72))@Matrix.Rotation(rad(-86),4,'X')@Matrix.Scale(sc_,4);dr=dict(plain=(.74,.76,.76),legs=(.08,.09,.12),boot=(.05,.04,.035),tone=.5)
        person(lambda t:dict(lean=0,head=(12,6*math.sin(t*.6)),hands={'l':((.24,-.10,1.02),(0,-.2,-1),(0,1,0)),'r':((-.24,-.10,1.02),(0,-.2,-1),(0,1,0))},feet={'l':(.10,-.02,0,-20,8),'r':(-.10,-.02,0,-20,-8)}),lambda t:L,1 if kid else 4)
        Man(idle(0,(22,8),6,hands=lambda t:{'r':((-.14,-.50,1.10+.02*math.sin(t*2)),(0,-1,-.2),(0,0,-1))}),at(-1.02,1.0,z,72),kit=dr,hat='hair',curl=.4);Man(idle(2,(20,-8)),at(1.0,.75,z,-82),kit=dr,hat='hair',curl=.4);person(idle(4,(14,0)),at(-1.0,.15,z,60),3,woman=True)
    else:
        L=Matrix.Translation((0,.12,z+.72))@Matrix.Rotation(rad(-86),4,'X');person(lambda t:dict(lean=0,head=(16,10+4*math.sin(t*.6)),hands={'l':((.16,-.26,1.12),(-.8,-.1,.1),(0,1,0)),'r':((-.18,-.24,1.18),(.8,-.1,.1),(0,1,0))},feet={'l':(.10,-.02,0,-20,8),'r':(-.10,-.02,0,-20,-8)}),lambda t:L,1,woman=True)
        person(idle(0,(24,10)),at(-1.02,1.25,z,70),2);person(idle(2,(20,-8)),at(.98,.75,z,-82),4,woman=True);person(idle(4,(14,0)),at(-.98,.45,z,80),3,child=.66)
    lamp((0,-.6,z+2.95),95,(1,.90,.76),.5);lamp((1.6,1.0,z+2.9),45,(1,.92,.80),.4)
    cams(a=[(0,(.75,-1.6,z+2.1),(0,1.0,z+.95)),(3,(.35,-.95,z+2.0),(-.03,1.15,z+.98))],b=[(0,(.42,.15,z+1.95),(-.06,1.28,z+1.0)),(3,(.25,.2,z+1.85),(-.08,1.28,z+1.0))],lens=16,floor=.3,shake=.006);end(.55)
def patient():ward('patient')
def childward():ward('childward')
def scramble():
    """rain on the airfield: the crew runs back to its helicopter"""
    sky(SKY);h=chopper();put(h,0,4,-62,gz(0,4)+1.40)
    for i,(x,y) in enumerate(((1.0,-4.6),(2.3,-5.6),(.1,-6.6),(3.0,-7.6))):jawan(run_(2.7,i*.23),march(x,y,190+i*3,2.7),uni='air' if i<2 else camo_(),hat='helmet',pack=i>1)
    h2=chopper();put(h2,-14,17,-62,gz(-14,17)+1.40);jawan(idle(3,(-6,0),hands=lambda t:{'r':((-.42,-.30,1.55+.12*math.sin(t*5)),(-.3,-.6,.8),(0,-1,0))}),still(-3.2,1.2,-20),uni=camo_(),hat='helmet')
    air(500);cams(a=[(0,(4.6,-10.6,2.6),(.4,-1,1.3)),(3,(3.4,-8.6,1.9),(.2,1,1.4))],b=[(0,(-3.4,-3.8,1.2),(.9,-2.4,1.3)),(3,(-3.6,-3.0,1.3),(.4,.6,1.4))],lens=17);end(.1)
def camo_():return 'navy' if WORLD in('flood','sea','plain') else 'army'
def incabin():
    """inside the stuck cable car: a family holds on, the ground far below"""
    sky(SKY);k=shade('chass',(.03,.03,.032),.6);Z=34.;fn=lambda t:Matrix.Translation((0,0,Z))@Matrix.Rotation(.045*math.sin(t*1.1),4,'X')@Matrix.Rotation(.06*math.sin(t*.9),4,'Y');held(cabin((.62,.07,.03)).e,fn)
    for x in range(-150,150,10):cyl(.035,(x,0,Z+.10*x+.0016*x*x),(x+10,0,Z+.10*(x+10)+.0016*(x+10)**2),k,8)
    K=cabin((.70,.38,.02));put(K,-26,0,0,Z-2.6+1.1)
    grip={'l':((.40,-.16,1.12),(.7,-.4,0),(0,0,-1)),'r':((-.10,-.30,1.10),(.6,-.4,.1),(0,1,0))}
    for j,(a,b,w,c,y_) in enumerate(((-.42,-.30,False,1.,60),(-.02,-.46,True,1.,20),(-.45,.28,False,.62,75))):person(idle(j,(16,-10),hands=lambda t:grip),lambda t,a=a,b=b,y_=y_:fn(t)@Matrix.Translation((a,b,-3.62))@Matrix.Rotation(rad(y_),4,'Z'),j+1,woman=w,child=c)
    air();cams(a=[(0,(2.5,1.7,Z-1.7),(-.35,-.1,Z-2.45)),(4,(2.1,2.0,Z-1.65),(-.3,-.1,Z-2.45))],b=[(0,(-2.2,-2.0,Z-1.3),(0,0,Z-2.4)),(4,(-1.7,-2.3,Z-1.4),(0,0,Z-2.4))],lens=15,shake=.008,floor=.3);end(.2)
def childlift():
    """a commando carries a child up the rope, held tight against the chest"""
    sky(SKY);Z=34.;k=shade('chass',(.03,.03,.032),.6)
    for x in range(-150,150,10):cyl(.035,(x,7,Z-6+.10*x+.0016*x*x),(x+10,7,Z-6+.10*(x+10)+.0016*(x+10)**2),k,8)
    put(cabin((.62,.07,.03)),-1,7,0,Z-6);up=lambda t:Z-5.2+2.4*float(ss(-.1,1.1,t/D));sw=lambda t:(.14*math.sin(t*1.3),.12*math.sin(t*1.1+1));r=lambda t:Matrix.Translation((*sw(t),up(t)))@Matrix.Rotation(rad(-14+16*math.sin(t*.7)),4,'Z')
    jawan(lambda t:dict(lean=2,head=(14,-10),hands={'l':((.13,-.22,1.62),(0,-.1,1),(-1,0,0)),'r':((-.02,-.42,1.10),(.9,-.3,.1),(0,1,0))},feet={'l':(.12,-.22,.12,20,0),'r':(-.10,.05,-.02,35,0)}),r,uni='army',hat='helmet')
    lifejacket(person(lambda t:dict(lean=0,head=(-8,24),hands={'l':((.20,-.26,1.36),(-.2,-1,.3),(-1,0,0)),'r':((-.20,-.26,1.36),(.2,-1,.3),(1,0,0))},feet={'l':(.14,-.16,.10,20,0),'r':(-.14,-.12,.06,25,0)}),lambda t:r(t)@Matrix.Translation((-.02,-.36,.50))@Matrix.Rotation(rad(180),4,'Z'),0,child=.62))
    h=chopper();hp=lambda t:(.2*math.sin(t*.8),.2*math.sin(t*.7),Z+7);held(h,lambda t:Matrix.Translation(hp(t))@Matrix.Rotation(rad(70),4,'Z'));c=cyl(.018,(0,0,0),(0,0,1),k,6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=Vector((*sw(t),up(t)+1.75));b=Vector(hp(t))+Vector((0,0,-.4));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    air();cams(a=[(0,(2.5,-3.6,Z-2.7),(0,0,Z-3.4)),(4,(1.6,-3.6,Z-2.3),(0,0,Z-2.3))],b=[(0,(-5.4,-6.4,Z-5.4),(0,.6,Z-2.2)),(4,(-4.4,-7.0,Z-5.2),(0,.6,Z-.8))],lens=17,shake=.012);end(.1)
def rescued():
    """on the warship's deck: rescued men sit down, sailors look after them"""
    sky(SKY);K=warship();put(K,0,0,0,0);wake(K);z=K.D+.10;y0=K.L*.415
    for i in range(8):
        x,y,a=(-2.6+i%4*1.45+.2*math.sin(i*2.3),y0-1.2+(i//4)*1.7,8*math.sin(i*1.9));m=lambda p,r,i=i,**k:person(p,r,i,**k);b=Kit('st%d'%i);b.box((0,0,.17),(.62,.5,.34),shade('crate',(.10,.12,.09),.8),.02);put(b,x,y,a,z);p=sit(x,y,z+.38,a,i,m);i%3==0 and lifejacket(p)
    for i,(x,y,a) in enumerate(((-3.6,y0-2.4,60),(3.3,y0-2.2,-62),(.2,y0-3.2,178))):jawan(lambda t,i=i:dict(lean=20,head=(12,6*math.sin(t*.7+i)),hands={'r':((-.12,-.52,1.02),(0,-1,0),(0,.3,-1)),'l':((.14,-.50,1.02),(0,-1,0),(0,.3,-1))},feet={'l':(.13,-.10,0,0,8),'r':(-.13,.10,0,0,-8)}),at(x,y,z,a),uni='navy',hat='hat')
    air();cams(a=[(0,(4.6,y0-6.6,z+3.2),(0,y0-.4,z+.7)),(4,(2.8,y0-5.6,z+2.3),(-.2,y0-.4,z+.8))],b=[(0,(-3.6,y0-3.6,z+1.5),(.2,y0-.8,z+.85)),(4,(-2.8,y0-3.9,z+1.5),(.6,y0-.8,z+.85))],lens=17,floor=.5,shake=.012);end(.15)
def lookout():
    """sailors at the rail search the waves"""
    sky(SKY);K=warship();f=lambda t:Matrix.Translation((0,0,.25*math.sin(t*.8)))@Matrix.Rotation(.02*math.sin(t*.9),4,'Y');held(K.e,f);z=K.D+.06;x=K.B/2-.95;y0=K.L*.40;k=shade('chass',(.03,.03,.032),.6);bn={'r':((-.075,-.24,1.66),(.15,-.6,.7),(.9,0,0)),'l':((.075,-.24,1.66),(-.15,-.6,.7),(-.9,0,0))};pt={'r':((-.22,-.66,1.45),(0,-1,0),(1,0,0)),'l':((.30,-.30,1.05),(0,-1,0),(0,0,-1))}
    for i,(dy,h) in enumerate(((0,bn),(1.5,pt),(3.1,bn),(-1.6,None))):
        r=lambda t,dy=dy,i=i:f(t)@Matrix.Translation((x,y0+dy,z))@Matrix.Rotation(rad(90+8*math.sin(t*.5+i*2)),4,'Z');p=idle(i,(0,0),4,hands=(lambda t,h=h:h) if h else None);lifejacket(jawan((lambda t,p=p:dict(p(t),elbow={'l':(.30,-.12,1.18),'r':(-.30,-.12,1.18)})) if h is bn else p,r,uni='navy',hat='helmet'))
        if h is bn:b=Kit('bn');[b.cyl(.032,(s*.036,-.17,1.655),(s*.036,-.33,1.655),k,12) for s in(-1,1)];held(b.e,r)
    if SKY in('night','blue'):lamp((x-2,y0+1,z+3.4),260,(1,.82,.58),.3);lamp((x+1.8,y0-4,z+2.4),90,(.7,.82,1),.6)
    air();cams(a=[(0,(x+3.6,y0-4.6,z+1.7),(x-.2,y0+.6,z+1.25)),(4,(x+2.7,y0-3.6,z+1.6),(x-.2,y0+.8,z+1.3))],b=[(0,(x-2.3,y0-1.6,z+2.1),(x+6,y0+3,z+.2)),(4,(x-2.3,y0-.8,z+2.2),(x+6,y0+4,z+.2))],lens=17,floor=1.,shake=.012);end(.1)
def barge():
    """a flat barge with living quarters goes down by the stern in the storm"""
    sky(SKY);K=Kit('bg');h=dirty('bgh',(.30,.07,.03),.75,.2);w=dirty('bgw',(.58,.57,.52),.65,.2);d=dirty('bgd',(.13,.12,.11),.9);g=shade('glass',(.02,.03,.045),.06,.3);y_=dirty('bgy',(.55,.36,.03),.6)
    K.box((0,0,0),(26,84,6),h,.3);K.box((0,0,3.05),(25,83,.15),d);K.box((0,22,9.2),(21,26,12),w,.2);[K.box((s*10.55,12+2.5*i,5.6+3*j),(.12,1.1,1.1),g) for s in(-1,1) for i in range(9) for j in range(4)];[K.box((-8+2.7*i,8.95,5.6+3*j),(1.1,.12,1.1),g) for i in range(7) for j in range(4)];K.box((0,22,15.4),(16,16,.4),d);K.cyl(5.2,(0,22,15.5),(0,22,15.8),shade('wline',(.8,.8,.8),.7),32)
    K.cyl(1.5,(-7,-22,3),(-7,-22,14),y_,16);K.cyl(.6,(-7,-22,13),(5,-46,30),y_,10);[K.box((x,y,4.4),(5,2.4,2.6),c) for x,y,c in((6,-10,dirty('ct1',(.05,.14,.28),.7)),(6,-14,h),(-4,-8,dirty('ct1',(.05,.14,.28),.7)))]
    held(K.e,lambda t:Matrix.Translation((0,20,-1.6-.5*t/max(D,1)+.5*math.sin(t*.7)))@Matrix.Rotation(rad(12+1.2*math.sin(t*.6)),4,'Y')@Matrix.Rotation(rad(-7.5-.8*t/max(D,1)),4,'X'))
    if SKY in('night','blue'):lamp((0,-8,24),5200,(1,.72,.42),1.5)
    air();cams(a=[(0,(66,-76,20),(0,14,7)),(4,(52,-70,14),(0,14,7))],b=[(0,(-34,-40,9),(0,10,9)),(4,(-30,-46,8),(0,10,9))],lens=17,floor=2.);end(.1)
def digout():
    """soldiers dig a buried car out of the snow; everywhere else out of brown mud, with olive army cars"""
    sky(SKY);sw=WORLD=='snow';sn=shade('snowcap',(.86,.89,.94),.8) if sw else dirty('mudcap',(.17,.12,.075),.85);put(car((.35,.04,.03) if sw else (.07,.09,.035),sw),0,2,8);put(car((.05,.10,.22) if sw else (.07,.09,.035),sw),4.2,9,-6)
    for i,(x,y,a,b,c) in enumerate(((-1.4,2.2,1.0,2.6,.75),(1.5,2.4,1.1,2.4,.7),(0,-.1,1.6,1.0,.6),(.2,4.9,1.7,1.3,.95),(5.6,9,1.2,2.7,.9),(2.9,9.4,.9,2.4,.6))):K=Kit('dr');K.ball((0,0,0),(a,b,c),sn);put(K,x,y,0,gz(x,y)-.08)
    k=shade('chass',(.03,.03,.032),.6);w=dirty('wood3',(.24,.15,.08),.7)
    for i,(x,y,a) in enumerate(((-2.3,-.2,140),(2.2,-.4,214),(-2.9,2.6,96),(2.9,2.6,262))):
        q=lambda t,i=i:.5+.5*math.sin(t*2.6+i*1.7);H=lambda t,i=i:((-.16,-.34,1.02+.12*q(t,i)),(.12,-.66,.70+.36*q(t,i)));r=still(x,y,a)
        jawan(lambda t,q=q,H=H:dict(hip=(0,.10,-.12),lean=26-12*q(t),head=(10,0),hands={'r':(H(t)[0],(.3,-.9,-.3),(0,.3,-1)),'l':(H(t)[1],(-.3,-.9,-.3),(0,-.3,1))},feet={'l':(.18,-.26,0,0,8),'r':(-.18,.22,0,0,-12)}),r)
        S_=Kit('sh');S_.cyl(.017,(0,.15,0),(0,-1.0,0),w,8);S_.box((0,-1.12,0),(.25,.32,.02),k,.01)
        def fn(t,r=r,H=H):a_,b_=(Vector(v) for v in H(t));d=(b_-a_).normalized();return r(t)@Matrix.Translation(a_)@Vector((0,-1,0)).rotation_difference(d).to_matrix().to_4x4()
        held(S_.e,fn)
    air();cams(a=[(0,(5.4,-7.0,3.2),(0,1.4,.9)),(4,(3.4,-6.4,2.3),(0,1.4,.9))],b=[(0,(-4.4,-2.6,1.4),(-.4,1.6,.9)),(4,(-4.0,-3.4,1.4),(-.4,1.6,.9))],lens=17);end()
def langar():
    """hot food and tea for the stranded, soldiers serve from big pots"""
    sky(SKY);K=Kit('lg');w=dirty('wood3',(.24,.15,.08),.7);st=shade('steel',(.55,.57,.60),.3,.8);f=glow('stove',(1,.42,.10),14);K.box((0,0,.80),(3.4,.8,.06),w,.01);[K.box((x,y,.39),(.07,.07,.78),w) for x in(-1.6,0,1.6) for y in(-.32,.32)]
    for x in(-1.1,-.1,.9):K.cyl(.27,(x,.02,.83),(x,.02,1.15),st,24);K.cyl(.235,(x,.02,1.13),(x,.02,1.155),shade('dal',(.42,.20,.03),.5),24)
    [K.cyl(.045,(1.4+.11*(i%3),-.25+.13*(i//3),.83),(1.4+.11*(i%3),-.25+.13*(i//3),.93),st,12) for i in range(9)];put(K,0,0)
    sv=lambda i:lambda t:{'r':((-.16,-.50,1.18+.08*math.sin(t*2.2+i)),(.1,-1,-.3),(0,.3,-1)),'l':((.20,-.46,1.06),(0,-1,.1),(0,0,1))};rc=lambda i:lambda t:{'r':((-.09,-.42,1.12+.02*math.sin(t*1.5+i)),(.3,-1,.1),(0,.2,1)),'l':((.09,-.42,1.12+.02*math.sin(t*1.5+i)),(-.3,-1,.1),(0,.2,1))}
    for i,x in enumerate((-1.1,-.1,.9)):jawan(idle(i,(8,0),8,hands=sv(i)),still(x,.86,0))
    for i,(x,y,a) in enumerate(((-1.2,-.95,172),(-.2,-1.0,184),(.9,-.95,190),(-1.9,-1.8,160),(1.9,-1.7,205),(-.7,-2.1,176),(2.7,-.7,240))):
        person(idle(i,(6,0),4,hands=rc(i)),still(x,y,a),i,child=.66 if i in(1,5) else 1.);c=Kit('cup');c.cyl(.042,(0,-.46,1.10),(0,-.46,1.20),st,12);r=still(x,y,a);q=.66 if i in(1,5) else 1.;held(c.e,lambda t,r=r:r(t));c.e.scale=(q,q,q)
    tent(-3.6,4.2,18,(.10,.13,.06),1.5);tent(2.8,4.8,-14,(.10,.13,.06),1.5)
    if SKY in('night','blue','storm'):lamp((0,.2,gz(0,0)+2.5),150,(1,.74,.42),.2)
    air();cams(a=[(0,(4.6,-5.4,2.7),(0,-.2,1.0)),(4,(2.9,-4.6,2.0),(0,-.1,1.05))],b=[(0,(-3.4,-.4,1.7),(.4,-.1,1.05)),(4,(-3.0,-1.1,1.7),(.4,-.1,1.05))],lens=17);end(.05)
def bucketheli(pos,yaw,L=7.5,pour=True,seed=5):
    """helicopter with a red water bucket on a rope; the water falls as long as the shot lasts"""
    h=chopper();held(h,lambda t:Matrix.Translation(pos(t))@Matrix.Rotation(rad(yaw),4,'Z')@Matrix.Rotation(rad(5+1.5*math.sin(t*.9)),4,'X')@Matrix.Rotation(rad(2.5*math.sin(t*1.1)),4,'Y'))
    k=shade('chass',(.03,.03,.032),.6);red=shade('bambi',(.75,.10,.02),.6);bp=lambda t:Vector(pos(t))+Vector((.35*math.sin(t*1.2),.4+.3*math.sin(t*.9),-L));K=Kit('bk');K.cyl(.62,(0,0,0),(0,0,1.25),red,24,.85);K.cyl(.88,(0,0,1.2),(0,0,1.28),k,24)
    [K.cyl(.012,(.82*math.cos(a),.82*math.sin(a),1.25),(0,0,2.7),k,5) for a in(0,1.05,2.1,3.14,4.19,5.24)];held(K.e,lambda t:Matrix.Translation(bp(t)))
    c=cyl(.02,(0,0,0),(0,0,1),k,6);c.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):t=max(f-1,0)/FPS;a=bp(t)+Vector((0,0,2.7));b=Vector(pos(t))+Vector((0,0,-1.2));c.location=a;c.rotation_quaternion=(b-a).to_track_quat('Z','Y');c.scale=(1,1,(b-a).length);[c.keyframe_insert(q,frame=f) for q in('location','rotation_quaternion','scale')]
    if not pour:return bp
    w=soft('pour',(.70,.80,.88),.34,.03 if SKY in('night','blue') else .10,1.1);P=smoke_shapes(w,'w');r=np.random.default_rng(seed);life=2.1;n=110
    for i in range(n):
        o=bpy.data.objects.new('wtr',P[i%len(P)]);sc.collection.objects.link(o);ph=i/n*life;j=r.normal(0,.62,2);r0=r.uniform(0,6.3,3);sz=r.uniform(.7,1.25)
        for f in range(-1,N+6,3):
            t=f/FPS;age=(t+ph)%life;p=bp(t-age);s=sz*(.40+1.15*age)*min(1,(life-age)*4)*min(1,age*12+.15);z=p.z-2.2*age-3.6*age*age
            o.location=(p.x+j[0]*(.3+age),p.y+j[1]*(.3+age),max(z,gz(p.x,p.y)));o.scale=(s*.42,s*.42,s*1.55);o.rotation_euler=r0
            if age<3.2/FPS:o.scale=(.001,)*3
            for q in('location','scale'):o.keyframe_insert(q,frame=f)
        linear(o)
    return bp
def bambi():
    """a helicopter drops water on a forest fire; over open water it fills the bucket"""
    sky(SKY)
    if WORLD in('sea','flood'):
        pos=lambda t:(0,3-1.2*t,8.4+.25*math.sin(t*1.3)+1.6*max(0,t/D-.45));bucketheli(pos,0,8.0,False)
        air();cams(a=[(0,(15,-17,8),(0,2,5)),(4,(10,-15,4.5),(0,-1,5))],b=[(0,(3.6,-5.5,2.2),(0,2,2.2)),(4,(4.4,-9.5,3.0),(0,-1,3))],lens=17,floor=1.);end();return
    F=((-9,34,2.6),(3,30,3.0),(13,38,2.4),(-19,46,3.0),(22,52,3.2),(-3,52,3.4),(-30,60,3.0))
    for i,(x,y,s_) in enumerate(F):puff_smoke(x,y,.2,10,s_*.8,5.0,(3.4,1.6),(.21,.20,.19),fire=i<6,dens=.34,seed=i+2)
    g0=gz(2,30);pos=lambda t:(9-3.2*t,29+.5*math.sin(t*.5),g0+22+.4*math.sin(t*1.2));bucketheli(pos,-78)
    for i,(x,y,a) in enumerate(((-1.6,2.4,170),(.2,3.4,190),(1.9,2.2,200))):jawan(idle(i,(-14,0)),still(x,y,a),hat='hat')
    air();cams(a=[(0,(17,-6,g0+17),(5,29,g0+10)),(4,(11,-2,g0+14),(-1,30,g0+9))],b=[(0,(1.4,-3.2,1.5),(2,24,g0+9)),(4,(.2,-2.4,1.7),(-1,26,g0+9))],c=[(0,(-17,14,g0+31),(3,30,g0+8)),(4,(-15,18,g0+28),(-1,30,g0+7))],lens=17,floor=1.);end()
def plough():
    """a yellow snow cutter opens a buried mountain road, vehicles wait behind it"""
    sky(SKY);yl=dirty('ploughy',(.62,.33,.015),.55);k=shade('tyre',(.018,.018,.019),.9);d=shade('chass',(.03,.03,.032),.6);g=shade('glass',(.02,.03,.045),.06,.3);sn=shade('snowcap',(.86,.89,.94),.8);r=np.random.default_rng(6);v=.8;SP=smoke_shapes(sn,'sn')
    def lump(x,y,z,a,b,c_):o=bpy.data.objects.new('lump',SP[int(r.integers(5))]);sc.collection.objects.link(o);o.location=(x,y,gz(x,y)+z);o.scale=(a*.85,b*.85,c_*.8);o.rotation_euler=(0,0,r.uniform(0,6.3))
    for s in(-1,1):
        for i in range(40):lump(s*(3.1+r.uniform(0,.6)),-16+i*1.05,.05,r.uniform(1.1,1.7),r.uniform(1.0,1.7),r.uniform(.9,1.6))
    for i in range(26):lump((i%3-1)*1.5+r.uniform(-.3,.3),-16+(i//3)*1.15+r.uniform(-.3,.3),0,r.uniform(1.0,1.6),r.uniform(1.0,1.6),r.uniform(.5,1.0))
    K=Kit('plough');K.pris([(-1.1,.75),(-1.1,1.55),(2.7,1.75),(2.7,.75)],1.9,yl,.05);K.box((0,.1,2.25),(1.75,1.7,1.5),yl,.06);K.box((0,-.78,2.38),(1.55,.05,1.0),g);[K.box((s*.89,.1,2.38),(.03,1.3,.95),g) for s in(-1,1)];K.box((0,.1,3.05),(1.9,1.9,.10),yl,.03);K.cyl(.10,(.5,.2,3.1),(.5,.2,3.32),glow('beacon',(1,.40,.02),14),14)
    [K.box((s*.6,-.90,2.98),(.24,.08,.16),glow('headl',(1,.92,.75),6)) for s in(-1,1)]
    for s in(-1,1):
        for y in(-.55,1.9):K.cyl(.66,(s*.88,y,.66),(s*1.30,y,.66),k,28);K.cyl(.30,(s*1.24,y,.66),(s*1.33,y,.66),yl,16)
    K.box((0,-2.05,.95),(2.9,.10,1.5),yl,.03);[K.box((s*1.45,-2.45,.85),(.08,.95,1.4),yl,.02) for s in(-1,1)];K.box((0,-2.4,1.62),(2.9,.8,.08),yl,.02);[K.box((s*.5,-1.6,.8),(.16,1.1,.2),d) for s in(-1,1)];K.cyl(.17,(.7,-2.2,1.6),(1.0,-2.2,2.6),yl,16,.14)
    drive(K,0,-2.4,0,v);R=Kit('rot');R.cyl(.12,(-1.36,0,0),(1.36,0,0),d,12)
    for i in range(16):a=i*1.1;x=-1.25+i*.167;R.box((x,.27*math.cos(a),.27*math.sin(a)),(.10,.40,.40),dirty('rotr',(.45,.06,.02),.5),.01,(a,0,0))
    held(R.e,lambda t:Matrix.Translation((0,-4.85-v*t,gz(0,-4.85-v*t)+.62))@Matrix.Rotation(-t*9,4,'X'))
    w=soft('snowjet',(.90,.93,.97),.8,.10,.9);P=smoke_shapes(w,'j');n=70;life=1.5
    for i in range(n):
        o=bpy.data.objects.new('sj',P[i%len(P)]);sc.collection.objects.link(o);ph=i/n*life;j=r.normal(0,.35,3);sz=r.uniform(.6,1.2);r0=r.uniform(0,6.3,3)
        for f in range(-1,N+6,3):
            t=f/FPS;u=(t+ph)%life;y0=-4.6-v*(t-u);s=sz*(.14+.85*u)*min(1,(life-u)*3);o.location=(1.05+5.4*u+j[0]*u,y0+j[1]*u*2,gz(3,y0)+2.65+4.6*u-4.4*u*u+j[2]*u);o.scale=(s,s,s)if u>3.2/FPS else(.001,)*3;o.rotation_euler=r0
            for q in('location','scale'):o.keyframe_insert(q,frame=f)
        linear(o)
    drive(truck(),0,7.5,0,v);drive(car((.35,.04,.03)),.1,14.5,0,v)
    for i,(x,y) in enumerate(((-1.75,1.2),(1.75,2.6))):jawan(walk(v,1.2,i*.5,9),march(x,y,0,v))
    air();cams(a=[(0,(-7.5,-15,5.2),(0,-3.5,1.4)),(4,(-5.6,-15.5,3.8),(0,-6,1.5))],b=[(0,(-1.9,-11.5,2.3),(.6,-4,1.5)),(4,(-1.7,-14.2,2.4),(.6,-7,1.5))],c=[(0,(9,8,15),(0,-2,0)),(4,(8,2,13),(0,-5,0))],lens=17,floor=1.);end()
def lostcar(help_=False):
    """one car alone on a high plateau, its three people beside it; carhelp: soldiers come to them"""
    sky(SKY);put(car((.50,.05,.03),1 if WORLD=='snow' else 0),0,0,24);wv=lambda i:lambda t:{'r':((-.36,-.18,1.80+.06*math.sin(t*6+i)),(-.1,-.1,1),(0,-1,0))}
    for i,(x,y,a) in enumerate(((-1.75,-1.2,-20),(1.9,-1.7,30),(2.7,-.3,40))):Man(idle(i,(6,0) if help_ else (-6,0),hands=None if help_ or i==1 else wv(i)),still(x,y,a),suitcol=((.06,.12,.30),(.42,.28,.05),(.10,.22,.14))[i],goggles=False,trouser=(.05,.05,.06),cap=((.12,.10,.10),(.45,.06,.10),(.30,.26,.20))[i])
    if help_:
        v=.75
        for i,(x,y) in enumerate(((-.7,-7.2),(.5,-7.8),(1.7,-7.0))):jawan(walk(v,1.2,i*.37,9),march(x,y,180,v))
    air()
    if help_:cams(a=[(0,(-5.6,-10.5,2.9),(.3,-2.4,1.0)),(4,(-4.4,-8.8,2.3),(.5,-1.6,1.0))],b=[(0,(6.4,-7.6,2.0),(.3,-3.0,1.0)),(4,(6.6,-6.0,2.0),(.6,-1.6,1.0))],c=[(0,(-3,-12,9),(0,-2,0)),(4,(-1,-11,8),(.3,-2,0))],lens=20)
    else:cams(a=[(0,(6.5,-9.5,3.0),(.3,0,1.0)),(4,(4.6,-8.2,2.2),(.4,-.2,1.05))],b=[(0,(-4.8,-5.6,1.5),(.4,-.4,1.1)),(4,(-3.4,-6.2,1.5),(.6,-.4,1.1))],c=[(0,(9,-15,17),(0,2,0)),(4,(7,-19,22),(0,4,0))],lens=18)
    end()
def carhelp():lostcar(True)
def wildfire():
    """a forest on fire, nobody there yet"""
    sky(SKY)
    for i,(x,y,s_) in enumerate(((-8,30,2.4),(2,26,2.2),(11,33,2.6),(-17,40,2.6),(19,44,2.8),(-3,46,3.0),(-28,54,2.6),(29,56,2.6))):puff_smoke(x,y,.2,9,s_*.8,5.0,(2.4,.9),(.21,.20,.19),fire=i<7,dens=.34,seed=i+3)
    air();cams(a=[(0,(3,2,6.5),(0,30,5)),(4,(-1,6,5.5),(-1,32,5))],b=[(0,(-9,14,2.6),(1,30,3.6)),(4,(-7,15.5,2.8),(3,30,3.6))],c=[(0,(18,4,24),(0,34,3)),(4,(14,8,21),(-1,34,3))],lens=18,floor=1.);end()
def skiff():
    """a fishing boat runs at full speed, a second one behind it"""
    sky(SKY);v=8.5
    for j,(x,y,c) in enumerate(((0,0,(.30,.05,.03)),(-15,30,(.03,.16,.30)))):
        K=trawler(16,c);fn=lambda t,x=x,y=y,j=j:Matrix.Translation((x,y-v*t+v*D*.5,.14*math.sin(t*1.7+j)-.15))@Matrix.Rotation(-.045-.03*math.sin(t*1.7+j),4,'X')@Matrix.Rotation(.045*math.sin(t*1.2+j),4,'Y');held(K.e,fn);wake(K);fishmen(fn,K,4,())
        if SKY in('night','blue'):l=lamp((0,0,0),160,(1,.78,.5),.12);l.parent=K.e;l.location=(0,1.5,K.D+2.5)
    air();q=lambda t,a,b,c:(a,b-v*t+v*D*.5,c);cams(a=[(0,q(0,11,-19,4.6),q(0,-1,2,1.8)),(4,q(4,8.5,-17,3.6),q(4,-1,1,1.9))],b=[(0,q(0,-9.5,-4,2.7),q(0,0,0,1.9)),(4,q(4,-8.4,-7,2.5),q(4,0,-.4,1.9))],c=[(0,q(0,13,-9,24),q(0,-2,4,0)),(4,q(4,9,-11,26),q(4,-2,4,0))],lens=17,base=lambda t:(0,v*D*.5-v*t,0),floor=1.6,shake=.03);end(.1)
def drift():
    """a white working ship without engine power rolls in the swell"""
    sky(SKY);bad=SKY in('storm','night','rain','blue');K=merchant(78,(.62,.63,.62),False);w=dirty('mvw',(.55,.53,.47),.6,.2);r=shade('trr',(.62,.12,.03),.6);A=K.L;K.cyl(.35,(0,A*.10,K.D),(0,A*.10,K.D+13),w,12);K.cyl(.22,(0,A*.10,K.D+11),(6,-A*.02,K.D+8),r,10);[K.box((s*3.2,A*.22,K.D+1.4),(1.6,4.2,1.5),r,.4) for s in(-1,1)];K.cyl(.12,(0,A*.385,K.D+18),(0,A*.385,K.D+25),w,8);K.cyl(.9,(0,A*.385,K.D+20.2),(0,A*.385,K.D+20.7),w,16)
    a=.085 if bad else .045;held(K.e,lambda t:Matrix.Translation((1.2*t,0,(.55 if bad else .2)*math.sin(t*.9)-.3))@Matrix.Rotation(a*.35*math.sin(t*.9+1),4,'X')@Matrix.Rotation(a*math.sin(t*.8),4,'Y'))
    if SKY in('night','blue'):l=lamp((0,0,0),4200,(1,.8,.55),.6);l.parent=K.e;l.location=(0,-A*.05,K.D+11)
    air();cams(a=[(0,(44,-62,14),(0,2,6)),(4,(36,-60,11),(1,2,6))],b=[(0,(-19,-46,6),(0,0,6)),(4,(-15,-49,5.4),(1,0,6.4))],c=[(0,(38,-22,66),(0,0,2)),(4,(32,-28,70),(1,0,2))],lens=18,floor=2.,shake=.03);end()
def cargo():
    """a loaded cargo ship on its way"""
    sky(SKY);K=merchant(170,(.05,.09,.16));held(K.e,lambda t:Matrix.Translation((0,30-5*t,-.4+.1*math.sin(t*.8)))@Matrix.Rotation(.008*math.sin(t*.8),4,'Y'));wake(K)
    air();q=lambda t,a,b,c:(a,b-5*t,c);cams(a=[(0,q(0,62,-104,18),q(0,0,16,10)),(4,q(4,54,-100,16),q(4,0,14,10))],b=[(0,q(0,-38,-92,9),q(0,0,6,11)),(4,q(4,-34,-92,9),q(4,0,4,11))],c=[(0,q(0,44,-52,112),q(0,0,-6,0)),(4,q(4,36,-56,116),q(4,0,-6,0))],lens=17,floor=2.);end()
def boxship(L=150,col=(.05,.09,.16),gap=()):
    """container ship: merchant hull with coloured stacks on deck"""
    K=merchant(L,col,False);C=[dirty('bx%d'%i,c,.7,.2) for i,c in enumerate(((.42,.06,.03),(.05,.16,.34),(.50,.26,.04),(.08,.26,.16),(.42,.42,.40),(.30,.05,.05)))];r=np.random.default_rng(3);w=K.B*.80/7
    for j in range(7):
        y0=-L*.335+j*L*.093
        for i in range(7):
            n=int(r.integers(2,5))-(j==0)
            for h in range(n):
                if (j,i) in gap and h>0:continue
                K.box((-K.B*.40+w*(i+.5),y0,K.D+2.0+2.6*h+1.3),(w*.95,L*.078,2.5),C[int(r.integers(6))],.05)
    return K
def listing():
    """a container ship leans far over, some boxes already float beside it"""
    sky(SKY);K=boxship();e=K.e;held(e,lambda t:Matrix.Translation((0,0,-1.4+.35*math.sin(t*.8)))@Matrix.Rotation(rad(62),4,'Z')@Matrix.Rotation(rad(-1.5),4,'X')@Matrix.Rotation(rad(24+1.1*math.sin(t*.7)),4,'Y'))
    r=np.random.default_rng(8);C=((.42,.06,.03),(.05,.16,.34),(.50,.26,.04),(.42,.42,.40))
    for i in range(6):
        B_=Kit('fl');B_.box((0,0,0),(2.5,11,2.5),dirty('bx%d'%i,C[i%4],.7,.2),.05);x,y=((-26,-34),(-8,-44),(14,-38),(-40,-22),(30,-46),(2,-60))[i];a=r.uniform(0,180);held(B_.e,lambda t,x=x,y=y,a=a,i=i:Matrix.Translation((x+.5*t,y,-.35+.3*math.sin(t*1.1+i)))@Matrix.Rotation(rad(a),4,'Z')@Matrix.Rotation(.12*math.sin(t*.9+i),4,'X')@Matrix.Rotation(rad(14)+.08*math.sin(t+i*2),4,'Y'))
    air();cams(a=[(0,(34,-112,20),(0,-4,7)),(4,(24,-106,17),(-2,-4,7))],b=[(0,(-46,-62,8),(-6,-8,8)),(4,(-38,-66,7),(-4,-8,8))],c=[(0,(20,-64,84),(0,-8,0)),(4,(10,-68,88),(0,-8,0))],lens=17,floor=2.);end()
def spray():
    """Coast Guard ships throw water on a burning container ship"""
    sky(SKY);K=boxship();e=put(K,0,34,74,-.6);bpy.context.view_layer.update();w=e.matrix_world
    for i,(y,z,s_) in enumerate(((22,15,4.6),(4,15,4.2),(38,16,3.6))):p=w@Vector((0,y,z));puff_smoke(p.x,p.y,p.z,22,s_,7.,(3.0,1.0),fire=i<2,seed=i+3)
    j=mat('jetw',(.80,.87,.93),.3);q=j.node_tree.nodes['Principled BSDF'];q.inputs['Alpha'].default_value=.42
    for n,(x,y,a,tx) in enumerate(((-34,-26,-66,-10),(46,-20,118,20))):
        W=warship(94,'',cg=True);put(W,x,y,a,0);o=Vector((x+(6 if n==0 else -6),y+6,W.D+11));g=Vector((tx,27,15));U=[o.lerp(g,u)+Vector((0,0,17*u*(1-u)*1.6)) for u in np.linspace(0,1,17)];[cyl(.16+.075*i,U[i],U[i+1],j,12,.16+.075*(i+1)) for i in range(16)]
        m=soft('mist',(.82,.88,.93),.3,.06,1.0);P=smoke_shapes(m,'ms');r=np.random.default_rng(n+4)
        for i in range(16):
            b=bpy.data.objects.new('ms',P[i%len(P)]);sc.collection.objects.link(b);ph=r.uniform(0,1.6);jx,jy=r.normal(0,2.2,2)
            for f in range(-1,N+6,4):
                u=((f/FPS+ph)%1.6)/1.6;b.location=(g.x+jx*(1+u),g.y-1+jy*.4,g.z+1.5*u-7*u*u);k=2.6*(.4+u)*min(1,(1-u)*4)+.001;b.scale=(k,k,k)
                for c in('location','scale'):b.keyframe_insert(c,frame=f)
            linear(b)
    air();cams(a=[(0,(6,-96,26),(4,16,12)),(4,(0,-88,22),(2,18,12))],b=[(0,(-62,-52,12),(-4,18,13)),(4,(-56,-56,11),(0,18,13))],c=[(0,(56,-52,104),(4,-2,0)),(4,(47,-57,106),(4,-2,0))],lens=17,floor=2.);end()
def rig():
    """an oil rig on three legs, a helicopter comes in over its round deck"""
    sky(SKY);y_=dirty('rgy',(.60,.36,.03),.6,.4);g=dirty('rgg',(.40,.41,.40),.65,.4);h=dirty('rgh',(.34,.07,.03),.7,.3);w=dirty('rgw',(.58,.57,.52),.65,.2);k=shade('chass',(.03,.03,.032),.6);wl=shade('wline',(.8,.8,.8),.7);gl=shade('glass',(.02,.03,.045),.06,.3);K=Kit('rig');Z=17.
    K.box((0,0,Z),(46,40,5),h,.2);K.box((0,0,Z+2.6),(45.6,39.6,.3),g)
    for x,y in((-17,-13),(17,-13),(0,15)):
        for a,b in((-2.4,-2.4),(2.4,-2.4),(2.4,2.4),(-2.4,2.4)):K.cyl(.42,(x+a,y+b,-8),(x+a,y+b,Z+40),g,10)
        for i in range(13):
            z=-6+i*4.8
            for p,q in(((-2.4,-2.4),(2.4,-2.4)),((2.4,-2.4),(2.4,2.4)),((2.4,2.4),(-2.4,2.4)),((-2.4,2.4),(-2.4,-2.4))):K.cyl(.16,(x+p[0],y+p[1],z),(x+q[0],y+q[1],z+4.8),g,6);K.cyl(.16,(x+p[0],y+p[1],z),(x+q[0],y+q[1],z),g,6)
    K.box((12,8,Z+7.6),(18,18,10),w,.2);[K.box((4+3.*i,-1.1,Z+4.6+3*j),(1.2,.14,1.2),gl) for i in range(6) for j in range(3)]
    for s in(-1,1):
        for t_ in(-1,1):K.cyl(.32,(-10+s*4,6+t_*4,Z+2.6),(-10+s*1.2,6+t_*1.2,Z+38),y_,8)
    for i in range(8):f=4-i*.36;z=Z+3+i*4.4;[K.cyl(.13,(-10+a*f,6+b*f,z),(-10+c*(f-.36),6+d*(f-.36),z+4.4),y_,6) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
    HX,HY,HZ=12,-27,Z+9;K.cyl(10,(HX,HY,HZ-.5),(HX,HY,HZ),shade('hdk',(.05,.16,.10),.8),40);[K.cyl(.3,(HX+a,HY+b,HZ-.4),(HX+a*.7,-19,Z),g,8) for a,b in((-6,2),(6,2),(-5,-5),(5,-5))]
    for t in np.linspace(0,2*np.pi,40,endpoint=False):o=K.box((HX+6.2*math.cos(t),HY+6.2*math.sin(t),HZ+.04),(.9,.3,.05),wl,0,(0,0,t+math.pi/2))
    [K.box((HX+a,HY+b,HZ+.05),c,wl) for a,b,c in((-1.3,0,(.5,3.6,.05)),(1.3,0,(.5,3.6,.05)),(0,0,(2.2,.5,.05)))];K.cyl(.35,(-18,-12,Z+2),(-18,-12,Z+10),y_,10);K.cyl(.3,(-18,-12,Z+10),(-30,-34,Z+24),y_,8);put(K,0,0,0,0)
    H=chopper();held(H,lambda t:Matrix.Translation((HX+1.5-.5*t,HY-1+.5*math.sin(t*.7),HZ+8.4-1.1*t+.2*math.sin(t*1.3)))@Matrix.Rotation(rad(62),4,'Z')@Matrix.Rotation(rad(2.5*math.sin(t)),4,'Y'))
    for i,(a,b,c) in enumerate(((-7.4,3.2,60),(-6.6,4.6,40),(-7.9,1.6,80),(-5.4,6.0,30))):lifejacket(person(idle(i,(-8,0),10),at(HX+a,HY+b,HZ,c),i))
    if SKY in('night','blue'):lamp((HX-6,HY,HZ+10),5000,(1,.8,.55),.6);lamp((8,-6,Z+20),9000,(1,.75,.45),1.)
    air();cams(a=[(0,(52,-96,30),(3,-8,24)),(4,(44,-92,27),(3,-8,24))],b=[(0,(HX-17,HY-15,HZ+5),(HX-1,HY+2,HZ+3.5)),(4,(HX-15,HY-17,HZ+4.4),(HX-1,HY+2,HZ+2.6))],c=[(0,(-40,-52,92),(2,-4,14)),(4,(-32,-57,92),(2,-4,14))],lens=17,floor=2.);end()
def engine():
    """engine room: two technicians repair a ship's diesel by torch light"""
    sky(SKY);z=indoor();room(7,6,3.0,(.30,.33,.31),(.13,.14,.14),z);K=Kit('en');g=dirty('eng',(.10,.24,.20),.5,.4);k=shade('chass',(.03,.03,.032),.6);st=shade('steel',(.55,.57,.60),.3,.8);r_=dirty('engr',(.48,.07,.03),.55,.3);y_=dirty('pipey',(.55,.36,.04),.6)
    K.box((0,1.3,.50),(3.8,1.3,1.0),g,.05);K.box((0,1.3,1.22),(3.5,.95,.50),g,.06)
    for i in range(6):K.cyl(.17,(-1.45+i*.58,1.3,1.4),(-1.45+i*.58,1.3,1.86),st,18);K.box((-1.45+i*.58,1.3,1.90),(.34,.5,.12),r_,.03);K.cyl(.045,(-1.45+i*.58,.86,1.25),(-1.45+i*.58,.70,1.72),st,10);K.box((-1.45+i*.58,.64,.55),(.42,.05,.46),dirty('engp',(.07,.17,.14),.5,.4),.03)
    K.cyl(.11,(-1.8,.70,1.72),(1.8,.70,1.72),y_,14);K.cyl(.42,(2.05,1.3,.75),(2.35,1.3,.75),k,30);K.cyl(.30,(-2.2,1.3,1.3),(-2.2,1.3,3.0),dirty('exh',(.35,.34,.32),.7,.6),18);[K.cyl(.06,(-3.4,2.8-.2*i,2.6),(3.4,2.8-.2*i,2.6),(y_,st,r_)[i],10) for i in range(3)];K.box((2.7,2.7,1.3),(1.1,.4,1.9),dirty('pnl',(.36,.38,.38),.5),.03);[K.cyl(.09,(2.35+.35*i,2.48,1.9),(2.35+.35*i,2.50,1.9),shade('dial',(.8,.8,.75),.4),20) for i in range(3)];[K.box((2.35+.18*i,2.48,1.45),(.06,.03,.06),glow('pl%d'%(i%2),((.1,1,.2),(1,.15,.05))[i%2],5),.01) for i in range(5)]
    K.box((-1.5,-.15,.14),(.62,.30,.26),shade('kitr',(.55,.03,.02),.6),.03);put(K,0,0,0,z)
    for i,(x,y,a,hx) in enumerate(((-.75,.12,176,.10),(.75,.10,188,-.12))):
        H=lambda t,i=i:((-.12,-.44,1.18+.05*math.sin(t*2.6+i)),(.13,-.48,1.05+.04*math.sin(t*2.1+i*2)));jawan(lambda t,H=H,i=i:dict(hip=(0,.05,-.12),lean=20,head=(8,6*math.sin(t*.7+i)),hands={'r':(H(t)[0],(.2,-1,.1),(0,0,-1)),'l':(H(t)[1],(-.2,-1,.1),(0,0,-1))},feet={'l':(.16,-.18,0,0,8),'r':(-.16,.16,0,0,-10)}),at(x,y,z,a),uni='navy',hat='helmet')
        W_=Kit('wr');W_.box((0,-.16,0),(.035,.34,.014),st,.004);W_.box((0,-.35,0),(.075,.07,.018),st,.006);held(W_.e,lambda t,H=H,x=x,y=y,a=a:at(x,y,z,a)(t)@Matrix.Translation(Vector(H(t)[0])+Vector((0,-.02,0)))@Matrix.Rotation(.3*math.sin(t*2.6),4,'X'))
    person(idle(4,(6,0),6),at(2.0,-.35,z,150),1)
    lamp((-.6,-.5,z+2.5),40,(1,.86,.62),.15);lamp((1.6,.2,z+2.3),14,(.7,.85,1),.3);cams(a=[(0,(1.7,-2.7,z+1.9),(-.1,.9,z+1.1)),(4,(1.1,-2.3,z+1.8),(-.2,.9,z+1.15))],b=[(0,(-2.4,-1.5,z+1.65),(.2,.7,z+1.2)),(4,(-2.0,-1.7,z+1.6),(.3,.7,z+1.2))],lens=15,floor=.2,shake=.006);end(.5)
def supply():
    """food sacks and boxes come down from a hovering helicopter to people on a roof"""
    sky(SKY);family();h=chopper();hz=11.5;held(h,lambda t:Matrix.Translation((-.5+.3*math.sin(t*.9),4.2+.25*math.sin(t*.7),hz+.2*math.sin(t*1.1)))@Matrix.Rotation(rad(76),4,'Z')@Matrix.Rotation(rad(2*math.sin(t)),4,'X'))
    sk=dirty('sack',(.50,.42,.28),.95,.5);bx=dirty('cbox',(.36,.22,.10),.85);r=np.random.default_rng(5)
    for i in range(9):
        P=Kit('sk');P.box((0,0,0),(.52,.36,.30) if i%2 else (.70,.42,.22),bx if i%2 else sk,.03 if i%2 else .10);x,y=-1.4+(i%3)*.75+r.uniform(-.2,.2),3.5+(i//3)*.55;t0=-1.2+i*.62;q=r.uniform(-1,1,3)
        def fn(t,x=x,y=y,t0=t0,q=q,i=i):
            u=max(0,t-t0);zz=hz-1.4-3.4*u-1.4*u*u;zf=ROOF+.14;d=zz<=zf;e=0 if d else 1
            if u==0:return Matrix.Translation((-.5,4.2,hz+.2))@Matrix.Scale(.01,4)
            k=min(1,u/1.3);return Matrix.Translation((-.5+(x+.5)*k,4.0+(y-4.0)*k,max(zz,zf)))@Matrix.Rotation(q[2]*2,4,'Z')@Matrix.Rotation(e*q[0]*(zz-zf)*.16,4,'X')@Matrix.Rotation(e*q[1]*(zz-zf)*.14,4,'Y')
        held(P.e,fn,step=1)
    air();cams(a=[(0,(8.4,-10.5,6.2),(0,3.2,5.2)),(4,(6.6,-9.6,5.2),(0,3.2,5.0))],b=[(0,(-5.4,-3.6,3.6),(-.4,3.2,4.0)),(4,(-4.6,-4.4,3.4),(-.3,3.2,3.6))],lens=17,shake=.02);end()
def room(w,d,h,wall,floor,z):
    """a closed room, open towards the camera (-y)"""
    K=Kit('rm');m=shade('rmw%d'%int(wall[1]*100),wall,.8);K.box((0,0,-.3),(w,d,.6),shade('rmf%d'%int(floor[1]*100),floor,.5));K.box((0,d/2,h/2),(w,.16,h),m);[K.box((s*w/2,0,h/2),(.16,d,h),m) for s in(-1,1)];K.box((0,0,h+.05),(w,d,.1),m);put(K,0,0,0,z);return K
def indoor():
    """height for a room: over the grass or the waves"""
    return 6. if WORLD in('sea','flood','valley') else gz(0,0)+.6
def screen(K,x,y,z,w,h,seed=0,lean=0):
    """a glowing map or radar screen facing -y"""
    k=shade('chass',(.03,.03,.032),.6);K.box((x,y+.03,z),(w+.06,.05,h+.06),k,.01);K.box((x,y,z),(w,.012,h),glow('scr',(.02,.10,.16),1.2));r=np.random.default_rng(seed);l=glow('scl',(.15,.75,.70),2.2);a=glow('sca',(1,.35,.06),5.)
    for i in range(1,6):K.box((x-w/2+w*i/6,y-.008,z),(.004,.004,h),l)
    for i in range(1,4):K.box((x,y-.008,z-h/2+h*i/4),(w,.004,.004),l)
    for i in range(5):K.box((x+r.uniform(-.42,.42)*w,y-.012,z+r.uniform(-.38,.38)*h),(.024,.006,.024),l,.004)
    K.box((x+r.uniform(-.3,.3)*w,y-.014,z+r.uniform(-.25,.25)*h),(.05,.006,.05),a,.01)
def control():
    """operations room: the call for help comes in"""
    sky(SKY);z=indoor();room(8,6,3.0,(.10,.13,.15),(.12,.13,.14),z);K=Kit('op');k=shade('chass',(.03,.03,.032),.6);d=shade('desk',(.16,.17,.18),.6);screen(K,-1.35,2.86,1.95,2.3,1.2,1);screen(K,1.35,2.86,1.95,2.3,1.2,5);K.box((0,1.0,.74),(5.4,.8,.05),d,.01);K.box((0,1.36,.36),(5.4,.05,.72),d)
    for i,x in enumerate((-1.9,-.65,.65,1.9)):screen(K,x,1.12,1.10,.62,.40,i+9);K.box((x,.80,.78),(.44,.16,.025),k,.006);K.box((x,-.02,.42),(.46,.44,.08),k,.03);K.cyl(.03,(x,-.02,0),(x,-.02,.4),k,8)
    put(K,0,0,0,z);ty=lambda i:lambda t:{'l':((.13,-.52,.94+.012*math.sin(t*9+i)),(0,-1,-.1),(0,0,-1)),'r':((-.13,-.52,.94+.012*math.sin(t*8+i*2)),(0,-1,-.1),(0,0,-1))};hs=lambda t:{'l':((.13,-.52,.94),(0,-1,-.1),(0,0,-1)),'r':((-.10,-.16,1.50),(.2,-.1,1),(1,0,0))}
    for i,x in enumerate((-1.9,-.65,1.9)):sit(x,.02,z+.46,180,i,hands=hs if i==1 else ty(i),uni='navy' if WORLD=='sea' else 'army',hat='none' if 0 else 'hat')
    jawan(lambda t:dict(lean=12,head=(4,-6+4*math.sin(t*.7)),hands={'r':((-.20,-.62,1.18),(-.1,-1,.1),(0,0,-1)),'l':((.22,-.28,.98),(0,-1,0),(0,0,-1))},feet={'l':(.13,-.08,0,0,8),'r':(-.13,.08,0,0,-8)}),at(.45,-.35,z,192),uni='navy' if WORLD=='sea' else 'army',hat='beret')
    lamp((0,-.6,z+2.8),52,(.75,.88,1),.6);lamp((0,2.2,z+1.6),26,(.35,.85,.95),.5);lamp((-2.8,-1.6,z+2.4),22,(1,.72,.45),.3)
    cams(a=[(0,(1.9,-2.7,z+2.0),(-.2,1.2,z+1.25)),(4,(1.2,-1.9,z+1.8),(-.3,1.3,z+1.3))],b=[(0,(-3.3,-1.7,z+1.7),(.2,1.0,z+1.2)),(4,(-2.7,-2.0,z+1.65),(.4,1.0,z+1.2))],lens=16,floor=.2,shake=.006);end(.5)
def citadel():
    """the ship's strong room: the crew sits locked in and waits"""
    sky(SKY);z=indoor();room(5.6,5.6,2.5,(.33,.36,.33),(.16,.09,.07),z);K=Kit('ct');st=dirty('door',(.42,.44,.42),.5,.4);k=shade('chass',(.03,.03,.032),.6);K.box((0,2.68,1.08),(1.0,.10,2.0),st,.05);K.cyl(.20,(.0,2.60,1.15),(.0,2.58,1.15),k,20);[K.cyl(.016,(.25*math.cos(a),2.56,1.15+.25*math.sin(a)),(-.25*math.cos(a),2.56,1.15-.25*math.sin(a)),k,8) for a in(0,1.05,2.09)];[K.box((s*.42,2.60,h_),(.22,.06,.07),k,.01) for s in(-1,1) for h_ in(.4,1.1,1.8)]
    for i in range(4):K.cyl(.05+.02*(i%2),(-2.7+.02*i,2.5-.16*i,2.3),(2.7,2.5-.16*i,2.3),dirty('pipe%d'%(i%2),((.45,.33,.05),(.35,.36,.36))[i%2],.6),10)
    for s in(-1,1):K.box((s*2.35,.4,.40),(.46,4.0,.08),k,.02);[K.box((s*2.35,y,.18),(.4,.06,.36),k) for y in(-1.4,.4,2.2)]
    put(K,0,0,0,z);low=lambda i:lambda t:{'l':((.12,-.36,1.0),(-.6,-.8,-.1),(0,0,-1)),'r':((-.10,-.38,.98),(.6,-.8,-.1),(0,0,-1))}
    for i in range(8):s=(-1,1)[i%2];sit(s*2.24,-1.2+(i//2)*1.05,z+.46,90*(-s),i,lambda p,r,i=i,**k:person(p,r,i,**k),hands=low(i))
    person(idle(3,(-10,20),0,hands=lambda t:{'l':((.12,-.40,1.25),(0,-1,.6),(0,0,1)),'r':((-.08,-.18,1.52),(.2,-.1,1),(1,0,0))}),at(.55,1.5,z,-150),4);person(idle(5,(8,0)),at(-.75,1.2,z,150),1)
    lamp((0,.4,z+2.25),46,(1,.70,.38),.12);lamp((0,2.2,z+2.1),12,(1,.12,.06),.1);cams(a=[(0,(.5,-2.6,z+1.8),(-.1,1.4,z+1.05)),(4,(.2,-1.8,z+1.7),(-.1,1.6,z+1.05))],b=[(0,(-1.0,-1.9,z+1.35),(1.9,.6,z+.95)),(4,(-1.1,-1.2,z+1.35),(1.9,.9,z+.95))],lens=15,floor=.2,shake=.006);end(.55)
import env as env_,scene as scene_
# ---- today's fighters (kind = twin Su-30/MiG-29, delta Tejas, bison MiG-21, jag Jaguar)
FK=dict(mig='twin',suk='twin',tej='delta',bis='bison',jag='jag')
def rock_(t,k):"""nose up and down, wings left and right; k = how violent""";return (9*k*math.sin(t*4.1)+3*k*math.sin(t*9.7),15*k*math.sin(t*3.1+.6)+4*k*math.sin(t*8.3))
def fpath(v,z,k,x=0,y=0):
    def J(t):p,r=rock_(t,k);return (x+1.2*k*math.sin(t*2.6),y-v*t,z+1.8*k*math.sin(t*3.3)+.4*math.sin(t*.8))
    return J,lambda t:Matrix.Translation(J(t))@Matrix.Rotation(rad(rock_(t,k)[1]+5*math.sin(t*.7)*(1-min(k,1))),4,'Y')@Matrix.Rotation(-rad(rock_(t,k)[0]+2),4,'X')
def trail_(J,at_,n=60,life=1.1,size=1.,col=(.05,.045,.04),fire=True):
    """smoke that stays where the plane was; flame at its root"""
    r=np.random.default_rng(5);P=smoke_shapes(soft('fjsmk',col,.7,.03 if col[0]<.2 else .10));F=smoke_shapes(bpy.data.materials.get('flame') or flamemat(),'fl')
    for i in range(n+(26 if fire else 0)):
        fl=i>=n;o=bpy.data.objects.new('ft',(F if fl else P)[i%5]);sc.collection.objects.link(o);lf=.16 if fl else life;ph=(i/n if not fl else (i-n)/26)*lf;j=r.normal(0,.25,3);r0=r.uniform(0,6.3,3)
        for f in range(-1,N+5,2 if fl else 3):
            t=f/FPS;u=(t+ph)%lf;q=np.array(J(t-u),float)+np.array(at_);s=size*((.55*(1-u/lf)+.08) if fl else (.35+1.9*u))*min(1,(lf-u)*6+.02);s=.001 if u<2.2/FPS and not fl else s;o.location=tuple(q+j*(.25 if fl else 1+2*u)+(0,0,.5*u));o.scale=(s*.8,s*(1.9 if fl else 1),s*.8);o.rotation_euler=(0,0,0) if fl else r0
            for w in('location','scale'):o.keyframe_insert(w,frame=f)
        linear(o)
def pilot(K,fn,kind,hands=None,look=(0,0)):
    """pilot in the open cockpit: white helmet, dark visor, oxygen mask"""
    y,z=K.seat;zz=z-.62;h=hands or (lambda t:{'r':((-.05,-.34,.98),(0,-1,.35),(1,0,0)),'l':((.26,-.30,.96),(0,-1,.1),(0,0,-1))})
    sit(0,y+.25,zz+.18,0,1,jawan,fn,hands=h,uni='air',hat='hair');H=Kit('fh');w=shade('fhw',(.74,.75,.72),.35);v=shade('fhv',(.012,.014,.02),.08,.4);m=shade('fhm',(.05,.055,.05),.6)
    H.loft([(-.17,.03,.05,.03),(-.135,.105,.115,.03),(-.05,.148,.155,.03),(.05,.150,.158,.035),(.13,.105,.12,.03),(.165,.02,.03,.03)],w,24);H.loft([(-.185,.03,.03,.045),(-.165,.095,.060,.045),(-.11,.137,.075,.05),(-.03,.154,.062,.055)],v,20);H.loft([(-.245,.035,.035,-.075),(-.21,.055,.055,-.07),(-.13,.075,.075,-.05)],m,14);H.cyl(.018,(0,-.23,-.10),(.10,-.18,-.42),m,8)
    held(H.e,lambda t:fn(t)@Matrix.Translation((0,y+.13+.012*math.sin(t*11),zz+.18+.80))@Matrix.Rotation(rad(look[1]+5*math.sin(t*1.7)),4,'Z')@Matrix.Rotation(rad(8+2*math.sin(t*5)),4,'X'))
HI=dict(plain=300,hills=330,sea=300,desert=300,snow=420,flood=300,jungle=330)
def fly_(kind,k=0,fire=False,smoke=False):
    """one fighter high up; k = how badly it shakes"""
    sky(SKY);z=HI.get(WORLD,330);J,fn=fpath(75,z,k);K=fjet(kind);held(K.e,fn)
    if fire or smoke:trail_(J,(1.15 if kind=='twin' else .42 if kind=='jag' else 0,6.2,.15),fire=fire,size=1.15)
    B=lambda t:(0,-75*t,z);cams(a=ride(B,(12,-17,5),(9.5,-14.5,3.2),(0,1,0),(0,.5,0)),b=ride(B,(10.5 if fire or smoke else -10,20,6.5),(8.5 if fire or smoke else -7.5,17,5),(0,-6,0),(0,-6,0)),c=ride(B,(15,6,1),(13,1,.4),(0,0,.2),(0,-.5,.2)),lens=17,floor=None,base=B);end()
def city_(kind,smoke=True):
    """the plane comes low towards a town full of people"""
    sky(SKY);r=np.random.default_rng(8);J,fn=fpath(38,34,.25,y=20)
    for i in range(84):
        x=(-1)**i*r.uniform(4,52);y=-150+175*(i//2)/42;Q=pukka(r.uniform(7,11),r.uniform(7,9),1+int(r.random()*2.6),HOUSE[i%4],roof='flat');put(Q,x,y,r.integers(0,4)*90+r.uniform(-6,6))
    K=fjet(kind,fire=False);held(K.e,fn)
    if smoke:trail_(J,(0,6.2,.15),fire=False,size=.9)
    B=lambda t:(0,20-38*t,34);cams(a=ride(B,(9,19,11),(7,17,9.5),(0,-9,-5),(0,-10,-5.5)),b=ride(B,(13,-15,-4),(10.5,-13,-3),(0,1,.5),(0,1,.5)),lens=16,floor=1.,base=B);end()
def gale_(kind):
    """the glass roof of the cockpit flies off and the pilot sits in the storm of wind"""
    sky(SKY);z=HI.get(WORLD,330);J,fn=fpath(75,z,.22);K=fjet(kind,canopy=False);held(K.e,fn);pilot(K,fn,kind);y,q=K.seat;C=Kit('cano');g=shade('glass2',(.55,.70,.80),.05,.2);C.loft([(-.75,.37,.40,.0),(0,.41,.50,.02),(.9,.32,.36,.0),(1.7,.06,.08,-.04)],g,20)
    T0=D*.10;held(C.e,lambda t:fn(t)@(Matrix.Translation((0,y,q+.10)) if t<T0 else Matrix.Translation((.5*(t-T0)*3,y+34*(t-T0)**2+3*(t-T0),q+.10+7*(t-T0)))@Matrix.Rotation(-(t-T0)*6,4,'X')))
    r=np.random.default_rng(2);m=shade('bitg',(.70,.80,.85),.1)
    for i in range(26):
        Q=Kit('bit%d'%i);Q.box((0,0,0),(.05,.035,.008),m);o=Q.e;p0=np.array((r.uniform(-.3,.3),y+r.uniform(-.6,.6),q+.35));v=np.array((r.uniform(-2,2),r.uniform(14,26),r.uniform(1,5)));ph=r.uniform(0,1.4);held(o,lambda t,p0=p0,v=v,ph=ph:fn(t)@Matrix.Translation(tuple(p0+v*((t+ph)%1.4)))@Matrix.Rotation(t*17+ph,4,'X'))
    B=lambda t:J(t);cams(a=ride(B,(1.9,y-3.0,q+1.25),(1.45,y-2.5,q+1.0),(0,y+.2,q+.35),(0,y+.2,q+.38)),b=ride(B,(-1.5,y+2.6,q+1.5),(-1.15,y+2.2,q+1.25),(0,y-1.6,q+.1),(0,y-1.6,q+.15)),c=ride(B,(4.4,y-6.5,q+2.4),(3.6,y-5.4,q+2.0),(0,y+1,q),(0,y+1,q)),lens=17,shake=.02,floor=None,base=B);end()
def alarm_(k=.5,red=True):
    """inside a fighter cockpit: warning lights blink, the horizon tips over"""
    sky(SKY);z=HI.get(WORLD,330);J,fn=fpath(75,z,k);K=Kit('ck1');d=shade('ckd',(.075,.08,.085),.7);g=shade('ckg',(.22,.24,.22),.6);s_=glow('ckscr',(.12,.75,.40),1.3);R=[glow('red%d'%i,(1,.05,.02),6) for i in(0,1)];n=glow('ckw',(.75,.95,.80),1.6)
    K.box((0,-.86,.62),(1.0,.22,.46),d,.05);K.box((0,-.95,.90),(.86,.30,.12),d,.05);K.box((0,-.2,-.05),(1.0,2.2,.08),d);[K.box((s*.52,-.1,.40),(.14,1.7,.50),d,.04) for s in(-1,1)]
    for x in(-.31,0,.31):K.box((x,-.745,.60),(.25,.02,.25),g,.01);K.box((x,-.733,.60),(.20,.01,.20),s_ if x else shade('hsi',(.02,.05,.10),.3));K.box((x,-.727,.60+.04*(x==0)),(.13,.006,.012),n)
    for i in range(12):K.box((-.36+.0655*i,-.745,.785),(.052,.02,.035),(R[i%2] if red else n) if i%3!=1 else g)
    for s in(-1,1):K.cyl(.008,(s*.13,-.93,.95),(s*.13,-.98,1.22),g,8);K.cyl(.028,(s*.40,-1.02,.92),(s*.24,-.60,1.52),g,10);K.cyl(.028,(s*.24,-.60,1.52),(s*.20,.5,1.62),g,10);K.cyl(.02,(s*.56,-1.0,.86),(s*.52,.7,.86),g,10)
    K.box((0,-.955,1.09),(.26,.006,.26),shade('hud',(.20,.45,.32),.05));K.cyl(.028,(-.24,-.60,1.52),(.24,-.60,1.52),g,10);held(K.e,fn);bpy.data.materials['hud'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.16
    if red:
        for i,m in enumerate(R):
            e=[q for q in m.node_tree.nodes if 'Emission Strength' in q.inputs or 'Strength' in q.inputs][0];s=e.inputs['Emission Strength'] if 'Emission Strength' in e.inputs else e.inputs['Strength']
            for f in range(1,N+6,5):s.default_value=9 if (f//5+i)%2 else .3;s.keyframe_insert('default_value',frame=f)
    class S:seat=(.02,.62)
    if ANG in('b','c'):pilot(S,fn,'',hands=lambda t:{'r':((-.06,-.40+.03*math.sin(t*4.1),.98),(0,-1,.35),(1,0,0)),'l':((.10,-.40+.03*math.sin(t*4.1),.96),(0,-1,.35),(-1,0,0)) if k>.3 else ((.34,-.32,.92),(0,-1,.1),(0,0,-1))});st=Kit('stk');st.cyl(.02,(0,-.40,-.02),(0,-.42,.42),d,10);st.box((0,-.42,.46),(.05,.06,.12),d,.02);held(st.e,fn);se=Kit('sea');se.box((0,.46,.62),(.46,.12,1.0),d,.05);held(se.e,fn)
    for e_,p in((7,(0,.05,1.5)),(5,(.1,-.55,.95))):l=lamp((0,0,0),e_,(1,.55,.45) if red else (.85,.95,1),.25);l.parent=K.e;l.location=p
    B=lambda t:J(t);cams(a=ride(B,(-.10,.42,1.30),(-.06,.34,1.27),(.04,-1.5,.80),(.02,-1.5,.82)),b=ride(B,(.10,-1.35,1.30),(.05,-1.45,1.28),(0,.2,1.02),(0,.2,1.03)),lens=14,floor=None,shake=.008,base=B);end(.3)
def hose_(kind='twin',tanker='twin',cut=False,link=True):
    """refuelling in the air: the hose from one plane to the other; cut = the hose is torn and whips about"""
    sky(SKY);z=HI.get(WORLD,330);J,fn=fpath(70,z,.32 if cut else .05);A=fjet(kind);held(A.e,fn);tz=9.;ty=-(30 if tanker=='jet' else 24);TP=lambda t:(0,ty-70*t,z+tz+.3*math.sin(t*.9))
    T=transport('jet') if tanker=='jet' else fjet('twin');held(T.e,lambda t:Matrix.Translation(TP(t))@Matrix.Rotation(rad(1.5*math.sin(t)),4,'Y'));pr=np.array((.95,-7.4,1.5));P=Kit('probe');k=shade('chass',(.03,.03,.032),.6);P.cyl(.05,(.55,-6.0,.8),tuple(pr),shade('fhw',(.74,.75,.72),.35),10);held(P.e,fn)
    a=np.array((0,14.*1.45,1.0) if tanker=='jet' else (0,2.0,-1.0));n=22;seg=[cyl(.055,(0,0,0),(0,0,1),k,8) for _ in range(n)]
    for o in seg:o.rotation_mode='QUATERNION'
    dr=Kit('drogue');dr.loft([(-.05,.10,.10,0),(.25,.20,.20,0),(.55,.33,.33,0)],shade('drg',(.55,.55,.52),.6),18,cap=False);dr.e.rotation_mode='QUATERNION'
    for f in range(-1,N+3,2):
        t=max(f,0)/FPS;s=np.array(TP(t))+a;e=np.array(fn(t)@Vector(pr));V=np.linspace(0,1,n+1)[:,None]
        if cut:e=s+(3.2*math.sin(t*6),10+2*math.sin(t*4),-3+3*math.sin(t*7.3))
        L=s+(e-s)*V+np.array((0,0,-1.5))*np.sin(np.pi*V)+(np.array((1.,0,1.))*np.sin(V*9-t*16)*V*1.1 if cut else 0)
        for i,o in enumerate(seg):q=Vector(L[i+1]-L[i]);o.location=L[i];o.scale=(1,1,q.length);o.rotation_quaternion=Vector((0,0,1)).rotation_difference(q);[o.keyframe_insert(w,frame=f) for w in('location','scale','rotation_quaternion')]
        q=np.array(fn(t)@Vector(pr)) if cut else e;dr.e.location=q;dr.e.keyframe_insert('location',frame=f)
    B=lambda t:(0,-70*t,z);cams(a=ride(B,(17,8,9),(14,4,8),(0,-13,5),(0,-13,5)),b=ride(B,(-6.5,6,5.5),(-5,4.5,4.6),(1,-16,5),(1,-16,5)),c=ride(B,(12,-26,6),(9,-23,5),(0,-6,3),(0,-6,3)),lens=16,floor=None,base=B);end()
def touch_(kind,chute_=True,smoke=False):
    """one fighter comes in and lands on the long runway; fire engines wait"""
    sky(SKY);strip();h=1.55;JZ=lambda t:h+max(0,D*.42-t)*4.;Y=lambda t:120-60*t+4.2*t*t;K=fjet(kind,fire=False);held(K.e,lambda t:Matrix.Translation((0,Y(t),JZ(t)))@Matrix.Rotation(-rad(7*max(0,min(1,(D*.62-t)/.8))),4,'X'));k=shade('chass',(.03,.03,.032),.6)
    for x,y in((-1.3,1.2),(1.3,1.2),(0,-4.2)):K.cyl(.05,(x*.8,y,-.2),(x,y,-1.0),k,8);K.cyl(.34,(x-.11,y,-1.12),(x+.11,y,-1.12),k,20)
    if chute_:
        C=chute((.62,.20,.03));held(C.e,lambda t:Matrix.Translation((.3*math.sin(t*5),Y(t)+17,JZ(t)+1.4+.25*math.sin(t*4)))@Matrix.Rotation(rad(90),4,'X')@Matrix.Scale(.42 if t>D*.52 else .02,4))
        for s in(-1,1):o=cyl(.02,(0,0,0),(s*1.0,10,1.1),k,6);held(o,lambda t:Matrix.Translation((0,Y(t)+7,JZ(t)+.4)) if t>D*.52 else Matrix.Translation((0,0,-50)))
    if smoke:trail_(lambda t:(0,Y(t),JZ(t)),(0,6.6,.2),fire=smoke=='fire',size=.8)
    for i,(x,y) in enumerate(((16,14),(16.5,2),(-17,8))):put(truck((.42,.03,.02),(.42,.03,.02)),x,y,(-90 if x>0 else 90)+15);jawan(idle(i),still(x*.84,y-3,-90 if x>0 else 90),uni='air',hat='helmet')
    if SKY=='night':[cyl(.12,(s*11.4,y,.1),(s*11.4,y,.35),glow('rwl',(1,.85,.55),18),8) for s in(-1,1) for y in range(-60,200,14)]
    B=lambda t:(0,Y(t),h);cams(a=ride(B,(14,-24,1.6),(10,-19,1.2),(0,2,1),(0,2,1)),b=ride(B,(-13,26,6),(-9.5,22,4.6),(0,-6,0),(0,-6,0)),lens=17,floor=.8,base=B);end(.2)
def flipjet():
    """a Jaguar lies upside down beside the runway; foam, a fire engine, one pilot runs to the cockpit"""
    sky(SKY);strip();K=fjet('jag',fire=False);K.e.rotation_mode='XYZ';K.e.location=(3.5,-2,1.35);K.e.rotation_euler=(rad(4),rad(172),rad(24));puff_smoke(5.6,3.6,.6,16,1.3,2.6,(1.4,.4),fire=False);w=soft('foam',(.93,.94,.95),1.4,.12,.5);r=np.random.default_rng(1)
    for i in range(60):o=bpy.data.objects.new('fo',smoke_shapes(w,'f')[i%5]);sc.collection.objects.link(o);s=r.uniform(.25,.7);o.location=(3.5+r.normal(0,3.0),r.normal(1,3.6),.16);o.scale=(s*1.5,s*1.5,s*.5)
    put(truck((.42,.03,.02),(.42,.03,.02)),-6.5,8,35);put(truck((.42,.03,.02),(.42,.03,.02)),12,10,-30);jawan(run_(2.6),march(-1.6,-10,-160,2.0),uni='air',hat='helmet')
    for i,(x,y,a) in enumerate(((-2.0,3.6,70),(-2.6,1.8,80),(8.4,6.0,-60))):jawan(idle(i,(6,0)),still(x,y,a),uni='khaki',hat='helmet')
    air();cams(a=[(0,(-10,-15,9.5),(2.6,-.5,.8)),(4,(-7.5,-13,7.5),(2.6,-.5,.8))],b=[(0,(13,-14,6.5),(2.5,0,.8)),(4,(10,-12.5,5.0),(2.5,-.5,.9))],lens=17,shake=.02,floor=1.);end()
def ambush():
    """a lone army lorry is fired at from the ridge; the men answer from behind it"""
    sky(SKY);put(truck(),0,0,8);r=np.random.default_rng(3);S=((-30,-46,13),(-14,-58,16),(16,-52,14))
    for i,(x,y,z) in enumerate(S):
        zz=gz(x,y)+1.6;flash(x,y,zz,[.2+.37*i+.55*j for j in range(12)],2600,size=.25);tracers(9,(x,y,zz),(r.uniform(-2,2),-2,1.6),1.6,seed=i,speed=150)
    for x,y,a in((2.4,2.6,-10),(-2.3,3.0,8),(3.9,4.6,-14)):kneel(x,y,a)
    puff_smoke(-5,-7,0,10,.9,1.8,(.8,.2),(.30,.27,.22),fire=False);air();cams(a=[(0,(6.5,13,4.6),(-1,-8,1.6)),(4,(4.6,10.5,3.2),(-1.5,-9,1.8))],b=[(0,(-7.5,-6.5,2.0),(1.2,2,1.3)),(4,(-6.4,-5,1.8),(1.2,2.4,1.2))],lens=17,shake=.03,floor=.8);end(.1)
def flightfire():
    """propeller plane with one engine on fire"""
    trail_(lambda t:(0,-60*t,400+2*math.sin(t)),(-5.4,-.6,2.2),fire=True,size=1.5);os.environ['KIND']='prop';flight()
def ditch():
    """a helicopter sits on the water on its inflated floats, a rubber boat comes for the crew"""
    sky(SKY);h=chopper();fn=lambda t:Matrix.Translation((0,0,1.12+.13*math.sin(t*1.25)))@Matrix.Rotation(rad(24),4,'Z')@Matrix.Rotation(.035*math.sin(t*1.25+1),4,'X')@Matrix.Rotation(.05*math.sin(t*1.05),4,'Y');held(h,fn)
    F=Kit('floats');m=shade('floatm',(.80,.20,.015),.5)
    for q in(-1,1):
        for y in(-1.55,.95):F.loft([(y-.95,.12,.12,-1.02,q*1.12),(y-.7,.40,.40,-1.02,q*1.12),(y+.7,.40,.40,-1.02,q*1.12),(y+.95,.12,.12,-1.02,q*1.12)],m,18)
    held(F.e,fn);B=rboat((.05,.055,.05));bn=lambda t:Matrix.Translation((-5.2-7*max(0,1-t/D/.75),-1.2-9*max(0,1-t/D/.75),.10*math.sin(t*1.7)))@Matrix.Rotation(rad(150),4,'Z')@Matrix.Rotation(.05*math.sin(t*1.9),4,'X');held(B.e,bn);wake(B)
    for i,(a,b) in enumerate(((-.45,-.9),(.45,-.6),(0,1.4))):lifejacket(sit(a,b,.46,0,i,jawan,bn,uni='navy',hat='helmet'))
    W=warship(110,'');put(W,-48,95,64,0)
    air();cams(a=[(0,(11,-15,6.5),(-.5,0,1.0)),(4,(8,-13,4.6),(-.8,0,1.0))],b=[(0,(-10,11,5),(0,0,1.0)),(4,(-8,10,3.6),(-.6,0,1.0))],lens=18,floor=1.4,shake=.03);end()
def dsrv():
    """deep under water: a yellow rescue submarine settles on the hatch of a big submarine lying on the sea bed"""
    sky('night');z=60.;K=Kit('uw');w=glow('uwall',(.004,.030,.055),1.0);bed=dirty('ubed',(.10,.14,.13),.95,.9);h=dirty('subh',(.035,.040,.045),.6,.3);r=np.random.default_rng(6)
    K.ball((0,0,8),(56,56,50),w);n=30;vs=[(-54+108*i/n,-54+108*j/n,.35*math.sin(i*.9)*math.cos(j*.7)+.12*r.normal()) for j in range(n+1) for i in range(n+1)];K.add(mesh('bed',vs,[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],bed))
    K.loft([(-24,.3,.3,3.2),(-22.5,2.1,2.1,3.1),(-19,3.1,3.1,3.1),(12,3.1,3.1,3.1),(20,1.6,1.6,3.3),(24,.3,.3,3.5)],h,30);K.box((0,-1,6.15),(1.9,26,.25),h,.1);K.loft([(-9.5,.15,1.9,7.7),(-8.6,.75,2.0,7.7),(-4.6,.85,2.0,7.7),(-3.2,.15,1.9,7.7)],h,20);[K.cyl(.10,(0,-7+k*.8,9.4),(0,-7+k*.8,10.6+.5*k),h,8) for k in range(3)];K.box((0,-7,8.0),(6,1.3,.14),h,.05)
    K.cyl(.85,(0,4,6.2),(0,4,6.5),shade('hatch',(.75,.75,.72),.5),24);K.cyl(1.15,(0,4,6.26),(0,4,6.30),shade('hatch2',(.70,.10,.02),.5),24)
    for i in range(60):x,y=r.uniform(-22,22),r.uniform(-24,24);K.ball((x,y,.1),(r.uniform(.1,.7),r.uniform(.1,.6),r.uniform(.08,.35)),bed)
    put(K,0,0,0,z);S=Kit('mini');y_=shade('miny',(.80,.42,.01),.45);d=shade('mind',(.04,.045,.05),.5,.3);wh=shade('minw',(.78,.78,.76),.5)
    S.loft([(-4.6,.25,.25,0),(-4.3,.85,.85,0),(-3.4,1.2,1.2,0),(3.0,1.2,1.2,0),(4.2,.8,.8,0),(4.9,.2,.2,0)],y_,28);S.ball((0,-4.0,.1),(.86,.86,.80),shade('glass',(.02,.03,.045),.06,.3));S.cyl(.62,(0,.0,-1.05),(0,.0,-1.75),wh,24);S.cyl(.82,(0,0,-1.72),(0,0,-1.95),d,24)
    for s in(-1,1):S.cyl(.16,(s*1.15,-3.2,-.9),(s*1.15,3.2,-.9),d,10);S.cyl(.42,(s*1.45,2.6,.2),(s*1.45,3.3,.2),d,18);S.box((s*1.25,.2,.55),(.12,3.4,.7),wh,.05);S.ball((s*.55,-4.55,-.55),(.12,.12,.12),glow('dlamp',(1,.95,.8),30))
    S.box((0,4.3,.0),(3.0,.9,.08),d,.03);S.box((0,4.3,0),(.08,.9,3.0),d,.03);S.box((0,.6,1.35),(.9,2.6,.45),wh,.1);S.cyl(.03,(0,2.4,1.2),(.5,14,20),shade('ropel',(.50,.38,.20),.9),6)
    p=lambda t:Vector((.9*(1-min(1,t/3.4))**2+.03*math.sin(t*1.1),4+1.8*(1-min(1,t/3.4))**2,z+8.45+2.4*(1-min(1,t/3.4))**1.6));fn=lambda t:Matrix.Translation(p(t))@Matrix.Rotation(rad(3)*math.sin(t*.8),4,'Y');held(S.e,fn)
    for s in(-1,1):
        l=lamp((0,0,0),900,(.85,.97,1),.15,'SPOT',angle=1.1);held(l,lambda t,s=s:(lambda q,g:Matrix.Translation(q)@(q-g).to_track_quat('Z','Y').to_matrix().to_4x4())(fn(t)@Vector((s*.55,-4.7,-.6)),Vector((s*.6,-6.5,z+6.2))))
    b=soft('bub',(.75,.92,1),.35,0)
    for q in range(26):
        o=Kit('bb');s=.03+.05*r.random();o.ball((0,0,0),(s,s,s*.8),b);p0=r.uniform(0,5);dx,dy=r.uniform(-1.2,1.2),r.uniform(-1,3);held(o.e,lambda t,p0=p0,dx=dx,dy=dy,q=q:Matrix.Translation((dx+.1*math.sin(t*4+q),4+dy,z+7+((t*1.1+p0)%5)*1.5)))
    lamp((0,-4,z+22),16000,(.18,.55,.75),8.);lamp((-12,-8,z+9),2600,(.20,.60,.75),4.);cams(a=[(0,(11,-9,z+11.5),(0,1.5,z+7.6)),(4,(9,-7.4,z+10.4),(0,2,z+7.4))],b=[(0,(-5.4,-2.6,z+7.4),(.2,3.4,z+8.0)),(4,(-4.8,-1.9,z+7.2),(.1,3.8,z+7.7))],c=[(0,(-19,-24,z+13),(0,0,z+5)),(4,(-16,-22,z+12),(0,0,z+5))],lens=17,shake=.02);end()
def pod_():
    """crew module of a space ship: white cone, dark heat shield below"""
    K=Kit('pod');w=dirty('podw',(.66,.65,.62),.55,1.1);d=dirty('podd',(.06,.045,.035),.9,1.5);g=shade('glass',(.02,.03,.045),.06,.3);n=36
    pr=[(0,-1.0),(.9,-.93),(1.5,-.72),(1.72,-.42),(1.70,-.30),(1.05,1.15),(.98,1.28),(.60,1.42),(.58,1.62),(0,1.66)];vs=[(a*math.cos(2*math.pi*j/n),a*math.sin(2*math.pi*j/n),b) for a,b in pr for j in range(n)];o=mesh('podm',vs,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(pr)-1) for j in range(n)],w);o.data.materials.append(d);o.data.set_sharp_from_angle(angle=.6)
    for p in o.data.polygons:
        if p.center.z<-.33:p.material_index=1
    K.add(o)
    for a in(-90,30,150):c,s=math.cos(rad(a)),math.sin(rad(a));K.ball((1.33*c,1.33*s,.52),(.20,.20,.22),g)
    c,s=math.cos(rad(-20)),math.sin(rad(-20));K.box((1.37*c,1.37*s,.35),(.10,.85,.95),shade('podl',(.40,.40,.39),.5),.03,(0,rad(-24),rad(-20)));return K
def capsule():
    """a crew module floats on the sea inside an orange ring, navy divers around it"""
    sky(SKY);K=pod_();fn=lambda t:Matrix.Translation((0,0,.62+.13*math.sin(t*1.25)))@Matrix.Rotation(.05*math.sin(t*1.1+1),4,'X')@Matrix.Rotation(.06*math.sin(t*1.3),4,'Y');held(K.e,fn);o=shade('floatm',(.80,.20,.015),.5);R=Kit('ring');n=26
    for i in range(n):a,b=2*math.pi*i/n,2*math.pi*(i+1.08)/n;R.cyl(.42,(2.15*math.cos(a),2.15*math.sin(a),-.35),(2.15*math.cos(b),2.15*math.sin(b),-.35),o,14)
    for a in range(0,360,60):R.cyl(.03,(2.15*math.cos(rad(a)),2.15*math.sin(rad(a)),.05),(1.35*math.cos(rad(a)),1.35*math.sin(rad(a)),.5),shade('dark',(.05,.035,.02),.8),6)
    held(R.e,fn);dv=lambda p,r,**k:Man(p,r,kit=dict(plain=(.02,.022,.026),legs=(.02,.022,.026),hatcol=(.60,.45,.04),boot=(.03,.03,.03),tone=.5),hat='helmet',**k)
    for i,a in enumerate((205,335)):
        rt=lambda t,a=a:fn(t)@Matrix.Rotation(rad(a),4,'Z')@Matrix.Translation((0,-2.12,.05));dv(lambda t,i=i:dict(lean=16,head=(6,5*math.sin(t+i)),hands={'r':((-.20,-.62-.02*math.sin(t*2),1.22+.05*math.sin(t*1.7+i)),(0,-1,.2),(0,0,-1)),'l':((.22,-.60,1.05),(0,-1,.1),(0,0,-1))},feet={'l':(.16,.02,0,0,8),'r':(-.16,.05,0,0,-8)}),lambda t,rt=rt:rt(t)@Matrix.Rotation(math.pi,4,'Z'))
    B=rboat((.05,.055,.05));bn=lambda t:Matrix.Translation((-5.4-5*max(0,1-t/D/.75),-2.4-7*max(0,1-t/D/.75),.10*math.sin(t*1.7)))@Matrix.Rotation(rad(150),4,'Z')@Matrix.Rotation(.05*math.sin(t*1.9),4,'X');held(B.e,bn);wake(B)
    for i,(a,b) in enumerate(((-.45,-.9),(.45,-.6),(0,1.4))):lifejacket(sit(a,b,.46,0,i,jawan,bn,uni='navy',hat='helmet'))
    W=warship(110,'');put(W,-48,95,64,0);air();cams(a=[(0,(8.5,-11,4.6),(-.6,0,1.0)),(4,(6.6,-9.6,3.4),(-.6,0,1.0))],b=[(0,(-7.4,8.4,3.6),(-.3,-.4,1.0)),(4,(-6.0,7.8,2.8),(-.3,-.4,1.0))],c=[(0,(5,-6,15),(-1.6,-.6,0)),(4,(4,-5,17),(-1.4,-.4,0))],lens=18,floor=1.3,shake=.03);end()
def chutepod():
    """the crew module comes down to the sea under two big parachutes"""
    sky(SKY);pos=lambda t:Vector((0,0,17-3.1*t));K=pod_();sw=lambda t:Matrix.Translation(pos(t))@Matrix.Rotation(.06*math.sin(t*1.1),4,'Y')@Matrix.Rotation(.05*math.sin(t*.9+1),4,'X');held(K.e,sw);o=shade('cho',(.80,.22,.02),.8);w=shade('chw',(.80,.79,.76),.8);ln=shade('chass',(.03,.03,.032),.6);n=24;R=7
    for s in(-1,1):
        H=Kit('bigch');top=Vector((s*5.6,0,21))
        for j in range(n):
            vs=[]
            for q in(j,j+1):
                a=2*math.pi*q/n
                for k in range(8):u=k/7*1.45;rr=5.2*math.sin(u)+.05;vs.append((top.x+rr*math.cos(a),rr*math.sin(a),top.z+4.6*math.cos(u)-.25*(q%2)*(k==7)))
            H.add(mesh('gore',vs,[[k,k+1,8+k+1,8+k] for k in range(7)],o if j%2 else w))
        for j in range(0,n,2):a=2*math.pi*j/n;rr=5.2*math.sin(1.45);H.cyl(.018,(top.x+rr*math.cos(a),rr*math.sin(a),top.z+4.6*math.cos(1.45)),(s*.2,0,3.2),ln,4)
        H.cyl(.05,(s*.2,0,3.2),(s*.3,0,1.6),ln,6);held(H.e,sw)
    W=warship(110,'');put(W,-70,120,64,0);air();cams(a=[(0,(15,-27,9),(0,0,23)),(4,(13,-25,6),(0,0,14))],b=[(0,(-6,-10,20.5),(0,0,19.5)),(4,(-6,-10,8.5),(0,0,7.5))],lens=16,live=True,floor=1.4,shake=.02);end()
def barque():
    """a three-masted white sail training ship under full sail"""
    sky(SKY);bad=SKY in('storm','blue','night','rain');L=46;K=Kit('barq');K.L=L;K.B=8.;w=shade('bqw',(.78,.79,.78),.35);bl=shade('bqb',(.02,.08,.30),.4);hullmesh(K,L,8.4,3.0,w,bl,n=40);dk=dirty('wood2',(.40,.20,.08),.5);s_=shade('sail2',(.80,.78,.72),.85);m=shade('mast',(.70,.62,.42),.5);ln=shade('chass',(.03,.03,.032),.6)
    K.box((0,2,3.05),(6.6,L*.80,.12),dk,.02);K.box((0,13,4.0),(4.6,9,2.0),w,.2);K.box((0,-3,3.8),(3.6,8,1.5),w,.2);K.box((0,11.5,5.6),(3.6,4,1.4),w,.2);K.box((0,9.45,5.7),(3.2,.1,.7),shade('glass',(.02,.03,.045),.06,.3));K.cyl(.22,(0,-L*.47,4.4),(0,-L*.47-9,7.0),m,12)
    M_=[(-13,30),(0,32),(12,27)]
    for y,h in M_:
        K.cyl(.28,(0,y,3),(0,y,h),m,14,.10)
        for s in(-1,1):
            for q in(-1.6,0,1.6):K.cyl(.025,(s*3.9,y+1+q,3.3),(0,y,h*.72),ln,4)
    def sheet(pts,bulge,mm=s_,n=8):
        a,b,c,d=[np.array(p,float) for p in pts];vs=[]
        for i in range(n+1):
            for j in range(n+1):u,v=i/n,j/n;p=(a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v;vs.append(tuple(p+np.array(bulge)*math.sin(math.pi*u)**.7*math.sin(math.pi*min(1,v*.62+.0))))
        K.add(mesh('sq',vs,[[i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j] for i in range(n) for j in range(n)],mm))
    for y,h in M_[:2]:
        zs=np.linspace(h*.955,8.2,6);wd=np.linspace(2.6,6.6,6)
        for i in range(6):K.cyl(.09,(-wd[i],y-.35,zs[i]),(wd[i],y-.35,zs[i]),m,8)
        for i in range(5):sheet(((-wd[i]*.94,y-.4,zs[i]-.1),(wd[i]*.94,y-.4,zs[i]-.1),(wd[i+1]*.97,y-.4,zs[i+1]+.25),(-wd[i+1]*.97,y-.4,zs[i+1]+.25)),(0,-1.5,0))
    y,h=M_[2];sheet(((0,y+.3,h*.80),(0,y+7.5,h*.86),(0,y+10,8.0),(0,y+.3,7.4)),(.9,0,0));K.cyl(.10,(0,y+.3,7.3),(0,y+10.4,7.9),m,8)
    for k,(a,b) in enumerate(((5.4,27),(8.2,22.5))):yy=-L*.47-(8.6 if k==0 else 4);sheet(((0,-13.4,b),(0,-13.4,b-.05),(0,-14.6,7.6-.4*k),(0,yy,7.2-k*.9)),(1.0,0,0))
    for (y0,h0),(y1,h1) in zip(M_,M_[1:]):sheet(((0,y0+.4,h0*.70),(0,y0+.5,h0*.70-.05),(0,y1-1.2,10.5),(0,y0+2.2,9.2)),(.8,0,0))
    fl=[shade('fl%d'%i,c,.8) for i,c in enumerate(((.80,.24,.02),(.8,.8,.78),(.03,.28,.04)))];[K.box((0,24.2,8.2-.42*i),(.04,2.0,.42),fl[i]) for i in range(3)];K.cyl(.05,(0,23.2,3.4),(0,23.2,8.6),m,8)
    v=3.4;fn=lambda t:Matrix.Translation((0,-v*t,(.8 if bad else .22)*math.sin(t*1.1)-.1))@Matrix.Rotation((.10 if bad else .02)*math.sin(t*1.1+1),4,'X')@Matrix.Rotation(-.07+(.08 if bad else .02)*math.sin(t*.9),4,'Y');held(K.e,fn);wake(K)
    for i,(x,y,z,a) in enumerate(((2.6,-6,3.1,60),(2.7,-9,3.1,80),(-2.6,5,3.1,-70),(1.6,17,5.05,20),(-.8,8.2,3.1,0),(2.4,-15,3.1,40))):jawan(idle(i),lambda t,x=x,y=y,z=z,a=a:fn(t)@Matrix.Translation((x,y,z))@Matrix.Rotation(rad(a),4,'Z'),uni='navy',hat='cap')
    b=lambda t:(0,-v*t,0);air();cams(a=ride(b,(46,-60,10),(41,-54,8.5),(0,-2,13),(0,-2,13)),b=ride(b,(-9,-37,6),(-7.4,-35,5.4),(0,-4,14),(0,-4,14)),c=ride(b,(30,34,34),(25,32,31),(0,-2,9),(0,-2,9)),lens=17,base=b,floor=1.5,shake=.03 if bad else .015);end(.05)
def climb_(M_,tail,t0,acc,seed=4,big=1.,ground=0.):
    """a rocket that stands until t0 and then rises: fire, light and smoke on the ground"""
    h=lambda t:.5*acc*max(0,t-t0)**2+1.2*max(0,t-t0);held(M_.e,lambda t:Matrix.Translation((0,0,h(t))),step=1);r=np.random.default_rng(seed);P=smoke_shapes(soft('trail',(.60,.58,.55),.60,.02 if SKY in('night','blue') else .10))
    for i in range(110):
        low=i<64;tb=t0-.12+(i*.022 if low else (i-64)*.055);a=r.uniform(0,2*math.pi);dr=Vector((math.cos(a),math.sin(a),.10))*r.uniform(5,11)*big**.8 if low else Vector((r.normal(0,.5),r.normal(0,.5),.3));p=Vector((0,0,ground+.5)) if low else Vector((r.normal(0,.2),r.normal(0,.2),max(ground+.5,tail+h(tb)-2.)))
        o=bpy.data.objects.new('tr',P[i%len(P)]);sc.collection.objects.link(o);g=r.uniform(.8,1.4)*big**.75*(.62 if low else .8)
        for f in range(1,N+4,3):
            u=(f-1)/FPS-tb;s=.001 if u<=0 else g*(.5+2.1*min(u,3)**.6)*(1.25 if low else .8);q=p+dr*(1-math.exp(-1.1*max(u,0)))/1.1*1.3;q.z=max(q.z,ground+s*.55);o.location=q;o.scale=(s,)*3;o.rotation_euler=(i,i*.7,i*1.3+.25*max(u,0));o.keyframe_insert('location',frame=f);o.keyframe_insert('scale',frame=f);o.keyframe_insert('rotation_euler',frame=f)
        linear(o)
    F=Kit('jetf');fm=glow('msf2',(1,.42,.10),14);F.loft([(0,.30*big,.30*big,0),(1.2*big,.42*big,.42*big,0),(4.2*big,.26*big,.26*big,0),(6.4*big,.02,.02,0)],fm,14)
    held(F.e,lambda t:Matrix.Translation((0,0,tail+h(t)))@Matrix.Rotation(rad(-90),4,'X')@Matrix.Scale(.001 if t<t0 else 1+.07*math.sin(t*60),4),step=1);L_=lamp((0,0,0),1,(1,.55,.22),1.2)
    for f in range(1,N+3):
        t=(f-1)/FPS;L_.location=(0,0,max(ground+1.2,tail+h(t)-3));L_.data.energy=0 if t<t0 else 26000*big;L_.keyframe_insert('location',frame=f);L_.data.keyframe_insert('energy',frame=f)
    return h
def raillaunch():
    """a missile leaves its canister on a railway wagon"""
    sky(SKY);T=Kit('trn');g=dirty('trg',(.10,.125,.065),.7,.4);d=shade('trd',(.03,.03,.032),.6,.4);st=shade('rails',(.35,.33,.31),.35,.8);sl=dirty('slp',(.30,.28,.25),.9,2.);bal=dirty('blst',(.24,.22,.20),.95,5.)
    T.pris([(-160,-.3),(-160,.30),(160,.30),(160,-.3)],3.6,bal,.1);[T.box((0,y,.33),(2.6,.25,.16),sl) for y in np.arange(-60,60,.7)];[T.box((s*.80,0,.48),(.08,320,.15),st) for s in(-1,1)]
    def wag(y,L,kind):
        T.box((0,y,1.35),(2.8,L,.35),d,.05)
        for q in(-1,1):
            for e in(-.9,.9):[T.cyl(.44,(s*.80-.06,y+q*(L/2-2)+e,.98),(s*.80+.06,y+q*(L/2-2)+e,.98),d,20) for s in(-1,1)]
        if kind=='box':
            T.box((0,y,2.9),(2.9,L-.4,2.8),g,.12);[T.box((s*1.47,y+k,2.9),(.06,.12,2.6),d) for s in(-1,1) for k in np.arange(-L/2+1,L/2-.6,1.5)]
        elif kind=='loco':
            T.box((0,y+.6,2.9),(2.8,L-2.4,2.8),g,.25);T.box((0,y-L/2+1.0,2.3),(2.7,1.6,1.7),g,.2);T.box((0,y-L/2+1.85,3.7),(2.3,.12,.7),shade('glass',(.02,.03,.045),.06,.3));T.box((0,y,2.1),(2.84,L-2.6,.22),shade('trs',(.70,.45,.05),.6))
    wag(-34,17,'loco');wag(-17,15,'box');wag(17.5,15,'box');wag(33.5,15,'box');wag(0,17,'flat')
    can=dirty('can',(.13,.155,.085),.6,.5);T.cyl(1.02,(0,0,1.6),(0,0,14.0),can,30);[T.cyl(1.10,(0,0,z),(0,0,z+.22),d,30) for z in(1.7,4.6,7.6,10.6,13.7)];[T.box((s*1.0,3.4,3.6),(.24,.24,6.4),d,.03,(rad(38),0,0)) for s in(-1,1)];T.box((0,6.3,1.9),(2.4,3.2,.9),g,.1);[T.box((s*2.0,q*7,1.1),(1.4,.3,.3),d) for s in(-1,1) for q in(-1,1)];[T.cyl(.10,(s*2.6,q*7,1.1),(s*2.6,q*7,.0),d,8) for s in(-1,1) for q in(-1,1)];put(T,0,0,0,0)
    M_=Kit('agni');w=shade('agw',(.72,.72,.70),.5);k=shade('agk',(.04,.04,.045),.5);M_.cyl(.60,(0,0,3.),(0,0,11.4),w,26);[M_.cyl(.61,(0,0,z),(0,0,z+.35),k,26) for z in(3.1,6.6,9.6)];M_.cyl(.60,(0,0,11.4),(0,0,13.5),k,26,.05)
    climb_(M_,3.0,min(.8,D*.25),9.,big=1.,ground=1.4);air()
    cams(a=[(0,(23,-30,4.6),(0,-2,9)),(4,(20,-27,4.0),(0,0,19))],b=[(0,(-9,-15,3.0),(0,0,11)),(4,(-8.4,-14,2.8),(0,0,26))],c=[(0,(-44,30,17),(0,-2,8)),(4,(-41,27,16),(0,0,17))],lens=16,live=True,floor=1.2,shake=.05);end(.1)
def rocket():
    """a tall white rocket with a crew capsule on top lifts off"""
    sky(SKY);T=Kit('pad');g=dirty('padg',(.30,.30,.29),.9,1.);st=shade('padst',(.30,.31,.33),.5,.4);T.box((0,0,.8),(26,26,1.8),g,.2)
    for z in np.arange(1.7,46,5.2):
        for a,b in((8,-2),(8,2),(12,-2),(12,2)):T.cyl(.14,(a,b,z),(a,b,z+5.2),st,6)
        for a in(-2,2):T.cyl(.09,(8,a,z),(12,a,z+5.2),st,6)
        T.cyl(.09,(8,-2,z),(8,2,z+5.2),st,6);T.box((10,0,z),(4.2,4.2,.10),st)
    T.box((5.4,0,42),(6,1.2,2.2),shade('arm',(.75,.75,.74),.5),.1);put(T,0,0,0,0);R=Kit('rkt');w=shade('rkw',(.80,.80,.79),.4);k=shade('rkk',(.03,.03,.035),.5);q=40
    R.cyl(1.83,(0,0,4),(0,0,30),w,q);R.cyl(1.84,(0,0,30),(0,0,32.4),k,q);R.cyl(1.83,(0,0,32.4),(0,0,40),w,q);R.cyl(1.9,(0,0,40),(0,0,43),w,q);R.cyl(1.95,(0,0,43),(0,0,46.4),w,q,1.0);R.cyl(1.0,(0,0,46.4),(0,0,47.4),k,q,.3);[R.cyl(.45,(.95*math.cos(a),.95*math.sin(a),3.0),(.95*math.cos(a),.95*math.sin(a),4.1),k,14,.3) for a in np.linspace(0,2*math.pi,9)[:8]];[R.box((1.95*math.cos(a),1.95*math.sin(a),29),(.6,.15,1.6),k,0,(0,0,a)) for a in(.8,2.4,3.9,5.5)]
    climb_(R,3.2,min(.8,D*.25),5.,big=3.0,ground=1.6);air()
    if SKY in('night','blue'):[lamp((x,y,3),14000,(1,.95,.85),2.) for x,y in((-20,-22),(20,-24))]
    cams(a=[(0,(44,-64,5),(1,0,25)),(4,(40,-60,4.6),(1,0,36))],b=[(0,(-30,-46,3.4),(1,0,26)),(4,(-28,-44,3.4),(1,0,38))],lens=15,live=True,floor=1.2,shake=.05);end(.1)
def station():
    """a space station with long solar wings above the blue earth; a small white ship comes near"""
    sky('night');z=900.;K=Kit('spc');K.ball((0,0,0),(700,700,700),glow('spcw',(.0004,.0006,.0012),1.),40,24).visible_shadow=False;r=np.random.default_rng(3);sm=glow('star',(1,1,1),5)
    for i in range(420):
        d=r.normal(size=3);d/=np.linalg.norm(d)
        if d[2]<-.35:continue
        K.ball(tuple(d*640),(.55+.9*r.random()**3,)*3,sm,6,4)
    e=mat('earth',(.02,.09,.22),.7);nt=e.node_tree;n=nt.nodes;L=nt.links;g=n.new('ShaderNodeNewGeometry');b=n['Principled BSDF']
    def noi(s,d):t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=d;t.inputs['Roughness'].default_value=.66;L.new(g.outputs['Position'],t.inputs['Vector']);return t.outputs[0]
    def ramp(o,a,b_,ca,cb):q=n.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=a;E[0].color=(*ca,1);E[1].position=b_;E[1].color=(*cb,1);L.new(o,q.inputs[0]);return q.outputs[0]
    land=ramp(noi(.0085,8),.50,.54,(.010,.055,.16),(.13,.13,.06));cl=ramp(noi(.017,11),.50,.66,(0,0,0),(1,1,1));mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L.new(cl,mx.inputs[0]);L.new(land,mx.inputs[6]);mx.inputs[7].default_value=(.75,.78,.82,1);L.new(mx.outputs[2],b.inputs['Base Color']);L.new(mx.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.1
    E_=Kit('ear');E_.ball((0,60,-560),(470,470,470),e,160,90);hz=soft('halo',(.20,.50,1.),.05,.5);put(E_,0,0,0,z)
    S=Kit('iss');w=dirty('isw',(.68,.67,.64),.45,1.2);m=shade('ism',(.50,.50,.52),.35,.6);p=shade('isp',(.035,.045,.16),.25,.4);go=shade('isg',(.55,.30,.05),.35,.5);wh=shade('isr',(.80,.80,.80),.6)
    for s in(-1,1):
        for a in(-1,1):S.cyl(.10,(-46,s*1.0,a*1.0),(46,s*1.0,a*1.0),m,6)
    for x in np.arange(-46,46,2.3):S.cyl(.06,(x,-1,-1),(x+2.3,-1,1),m,5);S.cyl(.06,(x,1,-1),(x+2.3,1,1),m,5);S.cyl(.06,(x,-1,1),(x+2.3,1,1),m,5)
    for x in(-44,-31,31,44):
        for s in(-1,1):
            S.box((x,s*18.5,0),(5.4,33,.06),p);S.cyl(.12,(x,s*1.5,0),(x,s*35,0),go,6);[S.box((x,s*(3+k*2.05),.05),(5.4,.10,.05),go) for k in range(16)]
    for x in(-14,-10,10,14):S.box((x,10,-1),(3.0,16,.08),wh)
    tube=lambda a,b,R=2.1:S.cyl(R,a,b,w,28)
    tube((0,-17,-3.2),(0,-8.6,-3.2));tube((0,-8,-3.2),(0,1,-3.2));tube((0,1.6,-3.2),(0,12,-3.2));tube((0,12.6,-3.2),(0,24,-3.2),1.9);tube((-10.5,-12,-3.2),(-2.3,-12,-3.2));tube((2.3,-12,-3.2),(9,-12,-3.2));[S.cyl(1.5,(0,y,-3.2),(0,y+.7,-3.2),m,24) for y in(-8.65,.95,11.95)];S.box((0,0,-1.4),(3,4,1.6),m,.1);[S.box((s*7,20,-3.2),(10,2.6,.05),p) for s in(-1,1)]
    c=lambda t:(0,0,z);held(S.e,lambda t:Matrix.Translation(c(t))@Matrix.Rotation(rad(24+1.2*t),4,'Z')@Matrix.Rotation(rad(8),4,'Y'))
    C=Kit('drg');C.cyl(1.9,(0,2.6,0),(0,-.4,0),w,30);C.cyl(1.9,(0,-.4,0),(0,-3.6,0),w,30,1.05);C.cyl(1.05,(0,-3.6,0),(0,-4.1,0),m,24,.7);C.cyl(1.88,(0,2.6,0),(0,5.6,0),shade('isk',(.03,.03,.035),.4),30);[C.box((s*1.2,-1.8,1.0),(.5,.7,.3),shade('glass',(.02,.03,.045),.06,.3),.05) for s in(-1,1)]
    pt=lambda t:Vector((-9+.7*t,-44+2.1*t,z-9+.5*t));held(C.e,lambda t:Matrix.Translation(pt(t))@Matrix.Rotation(rad(166),4,'Z')@Matrix.Rotation(rad(-8),4,'X'))
    l=lamp((-120,-160,z+150),0,(1,.97,.92),1.,'SUN') if 0 else None;s=bpy.data.lights.new('sunsp','SUN');s.energy=4.2;s.angle=.01;s.color=(1,.97,.92);so=bpy.data.objects.new('sunsp',s);sc.collection.objects.link(so);so.rotation_euler=(rad(48),0,rad(-38));so.location=(0,0,z)
    K.e.location=(0,0,z)
    for o in list(S.e.children)+list(C.e.children):o.visible_shadow=False
    q=bpy.data.materials['spcw'].node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(0,0,0,1);q.inputs['Specular IOR Level'].default_value=0
    cams(a=[(0,(34,-84,z+30),(0,0,z-8)),(4,(27,-78,z+27),(0,0,z-8))],b=[(0,(-22,-64,z-1),(-4,-24,z-6)),(4,(-19,-60,z-1),(-4,-22,z-6))],c=[(0,(-70,-60,z+46),(0,0,z-14)),(4,(-62,-60,z+42),(0,0,z-14))],lens=20,floor=-1e6,shake=0);sc.camera.data.clip_end=4000;end(-.2)
def freefall():
    """three jumpers fall through the high sky before their parachutes open"""
    sky(SKY);z=420.;K=Kit('ffl');B=lambda t:Vector((0,0,z-9*t));rg=np.random.default_rng(2)
    for i,(x,y,h,a) in enumerate(((0,0,0,0),(2.5,2.2,.7,40),(-2.3,2.8,-.6,-35))):
        q=i*1.7;f=lambda t,x=x,y=y,h=h,a=a,q=q:Matrix.Translation(B(t)+Vector((x+.12*math.sin(t*1.1+q),y,h+.14*math.sin(t*1.5+q))))@Matrix.Rotation(rad(a+4*math.sin(t*.7+q)),4,'Z')@Matrix.Rotation(rad(78),4,'X')@Matrix.Translation((0,0,-1.1))
        jw=lambda t,q=q:.03*math.sin(t*17+q);jawan(lambda t,jw=jw:dict(lean=-8,head=(-34,3*math.sin(t+q)),hands={'l':((.62,-.02+jw(t),1.62),(.3,.2,1),(0,-1,0)),'r':((-.62,-.02-jw(t),1.62),(-.3,.2,1),(0,-1,0))},feet={'l':(.30,.42+jw(t),.12,30,0),'r':(-.30,.42-jw(t),.12,30,0)}),f,hat='helmet')
        P=Kit('pack');P.box((0,.24,1.22),(.40,.24,.56),shade('pk',(.07,.08,.045),.85),.07);held(P.e,f)
    b=lambda t:tuple(B(t)-Vector((0,0,z)));p=lambda t,o:tuple(B(t)+Vector(o))
    cams(a=[(0,p(0,(4.4,-6.8,2.3)),p(0,(0,1,0))),(D,p(D,(3.4,-5.9,1.8)),p(D,(0,1,0)))],b=[(0,p(0,(-3.6,-3.6,5.6)),p(0,(0,1.2,0))),(D,p(D,(-3.0,-3.0,6.4)),p(D,(0,1.2,0)))],lens=18,base=b,floor=-1e6,shake=.03);end()
def cordon():
    """soldiers kneel behind sand bags and a jeep around a lonely house, shots come from its window"""
    sky(SKY);night=SKY in('night','blue');H=pukka(9,7,2,(.42,.38,.33),1 if night else 0);put(H,0,9,8);put(jeep(gun=True) if WORLD!='desert' else jeep(TAN[0],gun=True),-5.2,-2.2,24)
    for x,y,a in((-1.6,-3.6,0),(3.4,-2.6,-12)):sandbags(x,y,a)
    for x,y,a in((-2.2,-4.5,176),(-1.1,-4.6,184),(3.1,-3.5,196),(4.3,-3.2,202),(-7.2,-3.4,150),(8.6,3.4,250)):kneel(x,y,a,uni='army',hat='helmet')
    armed(idle(2),at(-4.0,-5.2,gz(-4.0,-5.2),170),hold='aim',uni='army',hat='helmet')
    flash(-1.7,5.2,1.9,[.5,.62,.74,1.9,2.02,2.9,3.0],5200);flash(1.6,5.4,4.9,[1.2,1.32,2.4,2.52],4200);tracers(7,(-1.7,5.0,1.9),(1.5,-14,1.4),1.6,T0=.5)
    puff_smoke(3.6,8,3.4,14,.8,1.6,(.8,.2),(.20,.19,.18),fire=False)
    if night:lamp((-6.4,-4.6,3.4),900,(1,.80,.55),.4);lamp((7,-7,6),1500,(.55,.70,1),1.5)
    air();cams(a=[(0,(3.0,-13.5,3.6),(-.2,6,2.0)),(4,(1.6,-12.0,3.1),(-.2,6,2.0))],b=[(0,(-9.4,-8.2,2.3),(-1.4,1.0,1.5)),(4,(-8.0,-7.8,2.1),(-1.2,1.6,1.6))],c=[(0,(12,-15,13),(0,4,0)),(4,(9,-15,13),(0,4,0))],lens=17,floor=.8,shake=.03);end(.1)
FT={}
for _k,_v in FK.items():
    FT.update({_k+'fly':(lambda v=_v:fly_(v)),_k+'shake':(lambda v=_v:fly_(v,1.)),_k+'fire':(lambda v=_v:fly_(v,.12,True,True)),_k+'smoke':(lambda v=_v:fly_(v,.10,False,True)),_k+'city':(lambda v=_v:city_(v)),_k+'gale':(lambda v=_v:gale_(v)),_k+'land':(lambda v=_v:touch_(v)),_k+'landfire':(lambda v=_v:touch_(v,False,'fire'))})
FT.update(cordon=cordon,loadtank=lambda:loadplane('tank'),loadtruck=lambda:loadplane('truck'),freefall=freefall,dsrv=dsrv,capsule=capsule,chutepod=chutepod,barque=barque,raillaunch=raillaunch,rocket=rocket,station=station,ditch=ditch,flightfire=flightfire,alarm=lambda:alarm_(.6),fcockpit=lambda:alarm_(.08,False),refuel=lambda:hose_('twin','jet'),buddy=lambda:hose_('twin','twin'),hosecut=lambda:hose_('twin','twin',True),flipjet=flipjet,ambush=ambush)
ACT=dict(FT,patient=patient,childward=childward,dive=dive,airship=airship,cycles=cycles,newcarrier=newcarrier,tunnel=tunnel,carrier=carrier,skijump=skijump,swim=swim,bike=bikes,riders=riders,loadplane=loadplane,locust=locust,climbers=climbers,summit=summit,stitched=stitched,tilt=tilt,zodiac=zodiac,boarders=boarders,tankriver=tankriver,listing=listing,spray=spray,rig=rig,engine=engine,supply=supply,skiff=skiff,drift=drift,cargo=cargo,lostcar=lostcar,carhelp=carhelp,wildfire=wildfire,bambi=bambi,plough=plough,control=control,citadel=citadel,incabin=incabin,childlift=childlift,rescued=rescued,lookout=lookout,barge=barge,digout=digout,langar=langar,stranded=stranded,checkup=checkup,street=street,cockpit=cockpit,lower=lower,ward=ward,scramble=scramble,tarini=tarini,fishboat=fishboat,fishaid=fishaid,fishnavy=fishaid,fireship=fireship,firehose=firehose,shipwinch=shipwinch,overboard=overboard,ropeway=ropeway,snowcars=snowcars,paradrop=paradrop,ferry=ferry,landj=landj,airlift=airlift,heliland=heliland,oil=oil,mboats=mboats,launch=launch,shiphit=shiphit,line=lineup,show=show,tanks=tanks,post=post,jets=jets,burning=burning,bombed=bombed,repair=repair,hide=hide,takeoff=takeoff,land=land,board=board,flight=flight,flood=flood,winch=winch,thanks=thanks,boat=boat,hospital=hospital,gorge=gorge,bridge=bridge,cross=cross,ship=ship,hijack=hijack,drop=drop,raid=raid,custody=custody,yacht=yacht,wreck=wreck,patrol=patrol,pickup=pickup,shipheli=shipheli,cliffman=cliffman,rope=rope,cliffup=cliffup,pull=pull,cliffheli=cliffheli,march=march2,convoy=convoy,brief=brief,salute=salute2,flag=flag2,choppers=choppers,smoke=smoke,people=people,flightj=flightj,village=village2)
if __name__=='__main__':
    t=time.time();ACT[ACTION]();sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]),compress=True);print('BUILT',BLOCK,round(time.time()-t,1),flush=True)
