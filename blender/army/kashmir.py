"""Snowbound Kashmir village: houses, pines, waist-deep march, stretcher column, road clearing, ambulance, hospital. Built through film.py (blocks named k_...)."""
from film import *
SNW=(.86,.89,.93)
def box(n,c,s,m,par=None,rot=0):
    v=[((i&1)*2-1,((i>>1)&1)*2-1,(i>>2)*2-1) for i in range(8)];o=mesh(n,[(c[0]+a*s[0]/2,c[1]+b*s[1]/2,c[2]+d*s[2]/2) for a,b,d in v],[[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]],m,smooth=False)
    if par:o.parent=par
    return o
def glow(name,col,e):
    m=bpy.data.materials.get(name)
    if not m:m=mat(name,col,.4);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=e;m.cycles.emission_sampling='NONE'
    return m
def snowslab(par,pts,th):
    """soft lumpy snow lying on a roof plane: pts = 4 corners"""
    a,b,c,d_=[np.array(p,float) for p in pts];n=np.cross(b-a,d_-a);n/=np.linalg.norm(n);n*=np.sign(n[2]) or 1;U,V=26,16;vs=[]
    for i in range(U+1):
        for j in range(V+1):
            u,v=i/U,j/V;p=(a*(1-u)+b*u)*(1-v)+(d_*(1-u)+c*u)*v;k=(min(u,1-u,.12)/.12)**.5*(min(v,1-v,.12)/.12)**.5;vs.append(p+n*(th*k*(1+.35*float(fbm(np.array(p[0]*1.2),np.array(p[1]*1.2),np.array(p[2]),3)))+.01))
    o=mesh('snowroof',vs,[[i*(V+1)+j,(i+1)*(V+1)+j,(i+1)*(V+1)+j+1,i*(V+1)+j+1] for i in range(U) for j in range(V)],SN);o.parent=par
def house(x,y,a,w=6.5,dp=5.2,fl=2,lit=.6,wall=(.30,.13,.08)):
    e=empty('house');m=mat('brick%d'%int(wall[0]*100),wall,.85);wd=mat('timber',(.16,.085,.045),.7);tin=mat('tin',(.20,.24,.25),.4,.7);h=2.6*fl;R=2.6
    box('w',(0,0,h/2),(w,dp,h),m,e)
    for z in range(fl+1):box('b',(0,0,z*2.6),(w+.16,dp+.16,.2),wd,e)
    for sx in(-1,1):
        for sy in(-1,1):box('p',(sx*w/2,sy*dp/2,h/2),(.24,.24,h),wd,e)
    ov=.55;mesh('gab',[(-w/2,-dp/2,h),(-w/2,dp/2,h),(-w/2,0,h+R),(w/2,-dp/2,h),(w/2,dp/2,h),(w/2,0,h+R)],[[0,1,2],[3,5,4]],wd,smooth=False).parent=e
    k=R/(dp/2)
    for s in(-1,1):
        q=[(-w/2-ov,s*(dp/2+ov),h-ov*k),(w/2+ov,s*(dp/2+ov),h-ov*k),(w/2+ov,0,h+R),(-w/2-ov,0,h+R)];mesh('roof',q,[[0,1,2,3]],tin,smooth=False).parent=e;snowslab(e,q,.34)
    n=max(2,int(w/1.9))
    for z in range(fl):
        for i in range(n):
            for s in(-1,1):
                xx=(i-(n-1)/2)*w/n;on=rng.random()<lit;door=z==0 and i==n//2 and s==-1;hh=1.9 if door else 1.15;zz=.98 if door else z*2.6+1.45
                box('f',(xx,s*(dp/2+.03),zz),(1.0,.10,hh+.18),wd,e);box('g',(xx,s*(dp/2+.07),zz),(.78,.05,hh),wd if door else glow('win',(1,.55,.20),2.6) if on else mat('dark',(.02,.025,.035),.1),e)
                if not door:
                    for q in(-.13,.13):box('mu',(xx+q,s*(dp/2+.105),zz),(.035,.02,hh),wd,e)
                    box('mh',(xx,s*(dp/2+.105),zz+.15),(.78,.02,.035),wd,e)
    e.location=(x,y,gz(x,y)-.35);e.rotation_mode='XYZ';e.rotation_euler=(0,0,math.radians(a));return e
PINE=[]
def pine(x,y,h):
    if not PINE:
        gm=mat('pine',(.018,.040,.022),.9);tr=mat('trunk',(.09,.055,.035),.9)
        for k in range(4):
            vs=[];fs=[];mi=[]
            def cone(z,r,hh,seed,off,mt,nn=22):
                b=len(vs);vs.append((0,0,z+hh))
                for q in(.5,1.):
                    for i in range(nn):
                        t=2*math.pi*i/nn;rr=r*q*(1+.30*((i%2)*2-1)*q+.18*rng.normal());vs.append((rr*math.cos(t),rr*math.sin(t),z+hh*(1-q**.8)-.10*r*((i%2)*2-1)*q+off))
                for i in range(nn):
                    j=(i+1)%nn;fs.append([b,b+1+i,b+1+j]);fs.append([b+1+i,b+1+nn+i,b+1+nn+j,b+1+j]);mi.extend([mt,mt])
            for i in range(8):
                z=.10+.11*i;r=.20*(1-i/8.6);cone(z,r,.20*(1-i/14),i,0,0);cone(z+.012,r*.82,.20*(1-i/14),i,.004,1)
            b=len(vs)
            for z in(-.05,.3):
                for i in range(8):vs.append((.018*math.cos(i*.785),.018*math.sin(i*.785),z))
            for i in range(8):fs.append([b+i,b+(i+1)%8,b+8+(i+1)%8,b+8+i]);mi.append(2)
            o=mesh('pine',vs,fs,gm,smooth=False);me=o.data;me.materials.append(SN);me.materials.append(tr);me.polygons.foreach_set('material_index',mi);bpy.data.objects.remove(o);PINE.append(me)
    o=bpy.data.objects.new('pine',PINE[rng.integers(4)]);sc.collection.objects.link(o);o.location=(x,y,gz(x,y)-.1);s=h*rng.uniform(.9,1.1);o.scale=(s*1.05,s*1.05,h);o.rotation_euler=(rng.normal(0,.02),rng.normal(0,.02),rng.uniform(0,6.3))
def forest(n,keep,x0=(-60,60),y0=(-10,95)):
    k=0
    while k<n:
        x,y=rng.uniform(*x0),rng.uniform(*y0)
        if not keep(x,y):pine(x,y,rng.uniform(6,13));k+=1
CIV=[(.20,.12,.07),(.10,.10,.12),(.24,.20,.15),(.09,.13,.17)]
def civ(pose,root,i=0,**k):
    m=Man(pose,root,suitcol=CIV[i%4],goggles=False,trouser=(.05,.05,.06),cap=((.30,.26,.20),(.12,.10,.10))[i%2],**k)
    for o in m.S.objs:      # villagers wear no flag patch
        a=o.data.attributes.get('armc') if o.type=='MESH' else None
        if a:a.data.foreach_set('vector',np.full(len(a.data)*3,9.,np.float32))
    return m
def village(lit=.7):
    for q in((-9,9,12),(8.5,13,-16),(-11,24,28),(10,29,-8),(-3,40,4),(-24,15,40),(24,20,-30),(19,43,14),(-20,40,-12)):house(*q,lit=lit,wall=((.30,.13,.08),(.26,.20,.13),(.17,.10,.07))[int(abs(q[0]))%3])
    forest(120,lambda x,y:abs(x)<30 and y<50 or abs(x)<5)
def k_village():
    sky('blue');village(.75);snowfall(6000,14,(0,-4,5),(-2.2,.6,-1.5),(.005,.014),2,3)
    for i,(x,y) in enumerate(((-9,6),(8.5,9.6))):lamp((x,y-.6,gz(x,y)+1.6),90,(1,.55,.22),.4)
    drone(scale([(0,(9,-46,21),(0,14,3)),(1.8,(3,-22,8.5),(0,18,3)),(3.2,(-.6,-5,3.0),(.5,24,3)),(5,(.4,9,2.4),(-.5,40,3.2))]),lens=16,floor=1.2);finish(.75)
def k_village2():
    """blizzard over the buried road: only the roofs, poles and a stuck car show"""
    sky('storm');village(.5);wood=mat('timber',(.16,.085,.045),.7)
    for i in range(7):y=-14+i*9;cyl(.09,(3.4,y,gz(3.4,y)-1),(3.4,y,gz(3.4,y)+4.6),wood,10);cyl(.05,(2.6,y,gz(3.4,y)+4.2),(4.2,y,gz(3.4,y)+4.2),wood,8)
    a=ambulance_car();a.location=(-.9,2.5,gz(-.9,2.5)-.62);a.rotation_mode='XYZ';a.rotation_euler=(.05,-.06,.5);snowfall(7500,9,(0,0,2),(-9,2,-1.6),(.004,.012),2,4)
    drone(scale([(0,(6,-15,5.5),(-.5,3,.6)),(1.4,(2.2,-4.5,1.3),(-.9,2.6,.5)),(2.8,(-3.6,-1.4,1.5),(-.4,4,.7)),(4.4,(-3.0,3.0,6.5),(1.2,20,1))]),lens=17,shake=.04);finish(.5)
def ambulance_car():
    e=empty('car');p=mat('carp',(.30,.03,.03),.35);gl=mat('hglass',(.02,.03,.045),.06,.3)
    def pris(n,prof,w,m,bev):
        k=len(prof);o=mesh(n,[(s*w/2,y,z) for s in(-1,1) for y,z in prof],[list(range(k)),list(range(k,2*k))[::-1]]+[[i,i+k,(i+1)%k+k,(i+1)%k] for i in range(k)],m,smooth=False);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4;o.parent=e
    pris('low',[(-1.9,.35),(-1.9,.85),(-.9,1.0),(1.5,1.0),(1.9,.8),(1.9,.35)],1.6,p,.10);pris('top',[(-.75,.98),(-.2,1.5),(1.0,1.52),(1.55,.98)],1.42,gl,.06);pris('rf',[(-.22,1.48),(-.18,1.55),(1.0,1.57),(1.05,1.48)],1.38,p,.03)
    snowslab(e,[(-.72,-.3,1.54),(.72,-.3,1.54),(.72,1.15,1.54),(-.72,1.15,1.54)],.30);snowslab(e,[(-.8,-1.95,.86),(.8,-1.95,.86),(.8,-.85,1.0),(-.8,-.85,1.0)],.22);return e
def k_window():
    """good news at sunrise: soldiers and villagers cheer outside the hospital"""
    sky('dawn');e=house(0,16,0,w=22,dp=9,fl=3,lit=.5,wall=(.42,.40,.36));wh=mat('white',(.8,.8,.8),.5);r_=glow('redx',(1,.04,.03),1.5);z=8.6;box('pl',(0,-4.75,z),(2.0,.08,2.0),wh,e);box('x1',(0,-4.82,z),(.45,.06,1.5),r_,e);box('x2',(0,-4.82,z),(1.5,.06,.45),r_,e)
    for i,(x,y,q) in enumerate(((-1.0,4.6,-10),(.3,4.9,6),(1.6,4.5,16),(-2.4,5.2,-20),(2.9,5.3,22),(-.4,6.2,0),(1.1,6.3,-6))):
        up=lambda t,i=i:{'r':((-.30,-.16,1.98+.06*math.sin(t*8+i)),(-.1,-.1,1),(0,-1,0)),**({'l':((.30,-.16,1.96+.06*math.sin(t*8+i+.6)),(.1,-.1,1),(0,-1,0))} if i%3!=1 else {})}
        (civ if i in(2,5) else Man)(lambda t,i=i,up=up:dict(lean=-3,head=(12+4*math.sin(t*4+i),6*math.sin(t*2+i)),hands=up(t)),still(x,y,q),curl=.7,**(dict(i=i) if i in(2,5) else dict(suitcol=(WHITE,OLIVE,BEIGE)[i%3])))
    forest(60,lambda x,y:abs(x)<17 and y<26 or abs(x)<7);snowfall(2500,8,(0,0,3),(-1.5,.4,-.7),(.004,.010),2,3)
    drone(scale([(0,(-4.6,-2.6,1.0),(0,5,1.6)),(1.4,(-.5,-.4,1.3),(.2,6,1.8)),(2.8,(3.4,-3,3.0),(.2,8,3)),(4.2,(6,-11,9),(0,13,5))]),lens=17);finish(.1)
def k_night():
    """one house with a lit window, the drone swings round to it"""
    sky('night');house(0,6,0,lit=1.0);house(-13,14,20,lit=.3);house(13,17,-20,lit=.4);forest(70,lambda x,y:math.hypot(x,y-8)<13 or abs(x)<6 and y<8)
    lamp((0,2.4,gz(0,2.4)+1.5),160,(1,.52,.2),.5);civ(lambda t:dict(lean=3,head=(6,8+4*math.sin(t)),hands={'r':((-.12,-.13,1.56),(.5,-.1,.9),(.6,.6,0)),'l':((.20,-.12,1.02),(-.3,-.3,-.5),(0,1,0))},elbow={'r':(-.6,-.25,1.2)}),still(.9,1.9,-12),0,curl=.9)
    snowfall(6500,10,(0,-2,3),(-3,.8,-1.4),(.004,.010),2,3);drone(scale([(0,(-9,-9,5.0),(0,4,2.6)),(1.6,(-3.4,-3.6,1.9),(.6,2.4,1.6)),(3.2,(1.3,-.9,1.62),(.85,2,1.55))]),lens=18,shake=.02);finish(.75)
def deep(r,d):return lambda t:Matrix.Translation((0,0,-d))@r(t)
def k_march():
    sky('storm');v=.75
    for i in range(6):
        x=.5*math.sin(i*1.9);r=deep(march(x,i*1.7-2,0,v),.42);Man(walk(v,1.3,i*.37,19,head=(-8,0)),r,suitcol=(WHITE,OLIVE,WHITE,BEIGE,WHITE,OLIVE)[i],pack=i!=1)
    forest(110,lambda x,y:abs(x)<4.5 or y<-14,(-45,45),(-14,80));snowfall(6000,9,(0,-2,2),(-6,1.5,-1.4),(.004,.011),2,5)
    drone(scale([(0,(6,-12,3.6),(0,0,1.0)),(1.4,(2.4,-7.4,1.1),(0,-1.2,.95)),(2.8,(-1.9,-4.2,1.2),(0,1,.9)),(4.2,(-3.2,.6,3.4),(0,7,.6))]),lens=17);finish(.5)
def carry(v=.62,sink=.38,n=14):
    w=.31;base=deep(march(0,1.5,0,v),sink)
    for i,dy in enumerate((-1.35,1.35)):
        g={'l':((w,-.02,.83),(0,-.3,-1),(-1,0,0)),'r':((-w,-.02,.83),(0,-.3,-1),(1,0,0))};Man(walk(v,1.3,i*.5,13,hands=lambda t,g=g:g,head=(-6,0)),deep(march(0,1.5+dy,0,v),sink),suitcol=(WHITE,OLIVE)[i])
    for i in range(n):
        s=(-1,1)[i%2];k=i//2;c=i%5==3;f=civ if c else Man;kw=dict(i=i) if c else dict(suitcol=(WHITE,OLIVE,BEIGE)[i%3]);f(walk(v,1.3,.21*i,14,head=(-5,-s*12)),deep(march(s*(1.15+.35*(k%2)),-1.9+k*1.45+.3*s,0,v),sink),**kw)
    e=empty('st');z0=.80;rail=mat('rail',(.55,.56,.58),.35,1);bl=mat('bl',(.36,.05,.07),.8)
    for s in(-1,1):cyl(.018,(s*w,-1.45,z0),(s*w,1.45,z0),rail).parent=e
    mesh('bed',[(x*w,y,z0-.05*(1-x*x)) for y in np.linspace(-1.02,1.02,12) for x in np.linspace(-1,1,9)],[[j*9+i,j*9+i+1,j*9+i+10,j*9+i+9] for j in range(11) for i in range(8)],mat('canvas',(.12,.15,.07),.8)).parent=e
    vs=[]
    for y in np.linspace(-.99,.98,46):
        end=min(1,((y+.99)/.10+.02))**.5*min(1,((.98-y)/.08+.02))**.5;r=.235*(1-.2*ss(.1,.95,y))*(1+.02*math.sin(y*34));hg=(.21+.12*math.exp(-((y+.06)/.24)**2)+.04*math.exp(-((y-.86)/.08)**2)+.05*math.exp(-((y+.80)/.12)**2))*end
        for a in np.linspace(0,np.pi,21):vs.append((r*math.cos(a)*1.15,y,z0-.03+hg*math.sin(a)**.8*(1+.10*float(fbm(np.array(y*4.),np.array(a*2),np.array(0.),3)))))
    mesh('blanket',vs,[[j*21+i,j*21+i+1,j*21+i+22,j*21+i+21] for j in range(45) for i in range(20)],bl).parent=e   # fully wrapped against the snow
    held(e,lambda t:base(t)@Matrix.Translation((0,0,-.02+.018*math.cos(4*math.pi*t/1.3))));return base
def k_carry():
    """opening / main shot: the stretcher column in deep snow"""
    sky('storm');carry();forest(120,lambda x,y:abs(x)<6 or y<-16,(-45,45),(-16,80));snowfall(6500,8,(0,-2,2),(-4,1,-1.6),(.004,.011),2,4)
    drone(scale([(0,(5.5,-10,2.6),(0,0,.8)),(1.5,(1.5,-5.4,1.15),(0,-.4,.6)),(3,(-.35,-4.6,1.75),(0,-.6,.45)),(4.6,(-3.4,-1.5,3.6),(0,1.5,.2)),(6,(-2,-9,8.5),(0,1,0))]),lens=17);finish(.5)
def k_carrytop():
    """straight down, then along the column"""
    sky('storm');carry(n=22);forest(130,lambda x,y:abs(x)<4.2,(-32,32),(-18,60));snowfall(6500,9,(0,0,5),(-3,.8,-1.7),(.005,.012),2,3)
    drone(scale([(0,(1.5,1,21),(0,3,0)),(2,(.8,-1.5,10),(0,3,0)),(4,(2.6,-6.0,1.7),(0,.5,.6))]),lens=17,floor=1.);finish(.5)
def k_clear():
    """soldiers dig a lane through the village snow"""
    sky('day');village(.35);L=[((-1.0,.4),35,'dig',0,1.8,WHITE),((1.1,1.6),-50,'dig',.45,1.9,OLIVE),((-1.3,3.8),40,'dig',.2,2.0,BEIGE),((1.2,5.4),-35,'dig',.7,1.8,WHITE),((-1.1,8.2),30,'dig',.55,1.9,OLIVE),((1.3,10.2),-40,'dig',.1,2.0,WHITE)];diggers(L,{})
    snowfall(3500,9,(0,0,3),(-2,.6,-1.2));drone(scale([(0,(0,-16,7),(0,6,1)),(1.5,(.2,-4.6,1.35),(0,3,.8)),(3,(-.1,2.3,1.5),(.1,10,.9)),(4.4,(.4,9,4.6),(0,24,2))]),lens=16);finish()
def ambulance():
    e=empty('amb');b=mat('ambody',(.10,.13,.06),.45);wh=mat('white',(.8,.8,.8),.5);rd_=mat('cross',(.6,.02,.02),.5);gl=mat('hglass',(.02,.03,.045),.06,.3);ty=mat('tyre',(.015,.015,.016),.9);bk=mat('hd',(.03,.03,.032),.5)
    def pris(n,prof,w,m,bev=.07):
        k=len(prof);o=mesh(n,[(s*w/2,y,z) for s in(-1,1) for y,z in prof],[list(range(k)),list(range(k,2*k))[::-1]]+[[i,i+k,(i+1)%k+k,(i+1)%k] for i in range(k)],m,smooth=False);q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;o.parent=e;return o
    pris('cab',[(-2.5,.55),(-2.5,1.12),(-1.75,1.28),(-1.15,2.05),(-.5,2.1),(-.5,.55)],1.95,b);pris('boxb',[(-.5,.55),(-.5,2.45),(2.5,2.45),(2.5,.55)],2.1,b)
    pris('wind',[(-1.78,1.34),(-1.21,2.0),(-1.17,1.98),(-1.72,1.30)],1.7,gl,.01);box('sg',(0,-.86,1.66),(2.0,.5,.52),gl,e)
    for s in(-1,1):
        box('wp',(s*1.055,1.0,1.6),(.02,1.1,1.1),wh,e);box('c1',(s*1.07,1.0,1.6),(.02,.26,.8),rd_,e);box('c2',(s*1.07,1.0,1.6),(.02,.8,.26),rd_,e)
        for y in(-1.75,1.55):
            o=cyl(.42,(s*.78,y,.42),(s*1.04,y,.42),ty,28);o.parent=e;o=cyl(.20,(s*1.0,y,.42),(s*1.06,y,.42),wh,20);o.parent=e
        o=box('hl',(s*.72,-2.55,.93),(.28,.06,.18),glow('head',(1,.93,.78),22),e)
        q=lamp((0,0,0),420,(1,.92,.76),.08,'SPOT',angle=.9);q.parent=e;q.matrix_basis=Matrix.Translation((s*.72,-2.65,.95))@Matrix.Rotation(math.radians(-84),4,'X')
    box('wc',(0,-.55,2.27),(.7,.04,.3),wh,e);box('w1',(0,-.58,2.27),(.24,.03,.08),rd_,e);box('w2',(0,-.58,2.27),(.08,.03,.24),rd_,e);box('bmp',(0,-2.6,.6),(1.9,.16,.2),bk,e);box('gr',(0,-2.53,.9),(1.0,.05,.26),bk,e)
    box('snw',(0,1.0,2.5),(1.95,2.8,.12),SN,e);o=cyl(.09,(0,-.75,2.12),(0,-.75,2.28),glow('blue',(.10,.25,1),18),16);o.parent=e;return e
def k_ambulance():
    sky('blue');v=.8;e=ambulance();held(e,lambda t:march(0,7.2,0,v)(t)@Matrix.Translation((0,0,-.12)));L=[((-1.5,-1.4),25,'dig',0,1.7,WHITE),((1.5,-.4),-35,'dig',.4,1.8,OLIVE),((-1.7,-4.4),35,'dig',.7,1.8,BEIGE),((1.6,-3.6),-25,'dig',.2,1.7,WHITE)];diggers(L,{})
    for i,s in enumerate((-1,1)):Man(walk(v,1.2,i*.5,12),march(s*1.9,6.0+i,0,v),suitcol=(OLIVE,WHITE)[i])
    forest(110,lambda x,y:abs(x)<5.5,(-40,40),(-20,70));snowfall(5500,9,(0,-2,2),(-3,.8,-1.5),(.004,.011),2,4)
    drone(scale([(0,(7,-12,4.2),(0,4,1)),(1.6,(3.0,-6.0,1.3),(0,3,1.2)),(3.2,(-3.4,-1.6,1.4),(0,5,1.3)),(4.6,(-6,-6,6),(0,4,.6))]),lens=17);finish(.6)
def k_hospital():
    """hospital at night: the drone climbs to one warm window"""
    LENS_['k']=1.0;sky('night');e=house(0,16,0,w=22,dp=9,fl=3,lit=.8,wall=(.42,.40,.36));wh=mat('white',(.8,.8,.8),.5);r_=glow('redx',(1,.04,.03),3);z=8.6;box('pl',(0,-4.75,z),(2.0,.08,2.0),wh,e);box('x1',(0,-4.82,z),(.45,.06,1.5),r_,e);box('x2',(0,-4.82,z),(1.5,.06,.45),r_,e)
    a=ambulance();held(a,lambda t:Matrix.Translation((-5.2,7.2,gz(-5.2,7.2)-.05))@Matrix.Rotation(math.radians(-65),4,'Z'))
    for i,(x,y,q) in enumerate(((-.8,7.6,176),(.4,7.9,186),(1.5,7.2,170),(2.8,7.8,190),(-1.9,6.7,168),(3.9,6.9,196),(.9,6.0,180))):
        (civ if i in(2,5) else Man)(lambda t,i=i:dict(lean=0,head=(-10+2*math.sin(t+i),3*math.sin(t*.7+i))),still(x,y,q),**(dict(i=i) if i in(2,5) else dict(suitcol=(WHITE,OLIVE,BEIGE)[i%3])))
    lamp((0,10,gz(0,10)+4),700,(1,.72,.42),1.0);forest(60,lambda x,y:abs(x)<17 and y<26 or abs(x)<6);snowfall(5000,9,(0,2,3),(-1,.3,-1.0),(.004,.010),2,3)
    drone(scale([(0,(-7,-9,1.7),(0,14,3.2)),(1.8,(-2.6,.2,2.2),(0,14,4.0)),(3.6,(1.2,3.6,4.2),(1.2,14,5.6)),(5.4,(2.2,8.4,6.6),(2.4,14,6.7))]),lens=17);finish(.7)
def k_flag():
    """sunrise after the storm: soldiers and villagers together by the flag"""
    sky('dawn');village(.3);flag(0,2,gz(0,2),4.8,2.2,1.0)
    for i,(x,y,a) in enumerate(((-1.2,1.8,-8),(1.2,1.9,8),(-2.3,2.5,-14),(2.4,2.6,14),(-3.3,3.4,-18),(3.4,3.5,18))):
        (civ if i in(2,5) else Man)(lambda t,i=i:dict(lean=-1,head=(1+1.5*math.sin(t*.8+i),3*math.sin(t*.5+i*2))),still(x,y,a),**(dict(i=i) if i in(2,5) else dict(suitcol=(WHITE,OLIVE,WHITE,BEIGE,OLIVE,WHITE)[i])))
    snowfall(2000,8,(0,0,3),(-2,.6,-.6));drone(scale([(0,(-3.4,-3.8,1.1),(0,2,1.8)),(1.8,(.8,-4.4,1.4),(0,2,2.0)),(3.6,(5.4,-8,4.6),(0,4,2.6)),(6.4,(14,-24,17),(0,14,3))]),lens=18);finish(.05)
if __name__=='__main__':
    t=time.time();globals()[BLOCK]();sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]),compress=True);print('BUILT',BLOCK,round(time.time()-t,1),flush=True)
