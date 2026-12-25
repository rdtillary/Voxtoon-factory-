"""Vehicles, ships, aircraft, buildings, smoke. Every prop is an empty with its parts as children, nose towards -Y, metres."""
from film import *
rad=math.radians
def shade(name,col,rough=.6,metal=0):return bpy.data.materials.get(name) or mat(name,col,rough,metal)
def dirty(name,col,rough=.75,sc_=1.7):
    """paint with dust and wear"""
    m=bpy.data.materials.get(name)
    if m:return m
    m=mat(name,col,rough);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];at=n.new('ShaderNodeAttribute');at.attribute_name='rest';t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc_;t.inputs['Detail'].default_value=6;t.inputs['Roughness'].default_value=.65;L.new(at.outputs['Vector'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=.36;e[0].color=(*[c*.55 for c in col],1);e[1].position=.68;e[1].color=(*[min(1,c*1.25+.02) for c in col],1);L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);return m
def glow(name,col,e):
    m=bpy.data.materials.get(name)
    if not m:m=mat(name,col,.4);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=e;m.cycles.emission_sampling='NONE'
    return m
class Kit:
    """collects parts under one empty"""
    def __init__(K,name):K.e=empty(name)
    def add(K,o):o.parent=K.e;return o
    def box(K,c,s,m,bev=0,rot=None):
        v=[(a*s[0]/2,b*s[1]/2,d*s[2]/2) for d in(-1,1) for b in(-1,1) for a in(-1,1)];o=mesh('box',v,[[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]],m,smooth=False);o.location=c
        if rot:o.rotation_euler=rot
        if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
        return K.add(o)
    def cyl(K,r,a,b,m,v=16,r2=None):return K.add(cyl(r,a,b,m,v,r2))
    def ball(K,c,r,m,n=16,k=9):
        """ellipsoid, r = three radii"""
        vs=[(c[0]+r[0]*math.sin(math.pi*i/k)*math.cos(2*math.pi*j/n),c[1]+r[1]*math.sin(math.pi*i/k)*math.sin(2*math.pi*j/n),c[2]+r[2]*math.cos(math.pi*i/k)) for i in range(k+1) for j in range(n)];return K.add(mesh('ball',vs,[[i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n] for i in range(k) for j in range(n)],m))
    def pris(K,prof,w,m,bev=.03,x=0,w2=None):
        """side outline (y,z) pulled to width w; w2 = width per point"""
        k=len(prof);W=w2 or [w]*k;o=mesh('pris',[(x+s*W[i]/2,y,z) for s in(-1,1) for i,(y,z) in enumerate(prof)],[list(range(k)),list(range(k,2*k))[::-1]]+[[i,i+k,(i+1)%k+k,(i+1)%k] for i in range(k)],m,smooth=False)
        if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
        return K.add(o)
    def loft(K,sec,m,n=28,p=1.,sub=1,cap=True):
        """sections (y, half width, half height, centre z[, centre x])"""
        vs=[]
        for s in sec:
            y,w,h,z=s[:4];x=s[4] if len(s)>4 else 0
            for t in np.linspace(0,2*np.pi,n,endpoint=False):c,d=math.cos(t),math.sin(t);vs.append((x+w*abs(c)**p*np.sign(c),y,z+h*abs(d)**p*np.sign(d)))
        f=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(sec)-1) for j in range(n)]
        if cap:f+=[list(range(n))[::-1],[(len(sec)-1)*n+j for j in range(n)]]
        o=mesh('loft',vs,f,m)
        if sub:q=o.modifiers.new('s','SUBSURF');q.levels=0;q.render_levels=sub
        return K.add(o)
    def wing(K,root,tip,cr,ct,sweep_t,m,th=.12):
        """root/tip = leading edge points, chords cr/ct along +Y"""
        a,b=np.array(root,float),np.array(tip,float);P=[(0,0),(.08,.5),(.3,.62),(.7,.3),(1,0),(.7,-.2),(.3,-.38),(.08,-.32)];vs=[]
        up=np.cross((b-a)/np.linalg.norm(b-a),(0,1,0));up=up/np.linalg.norm(up)*(1 if up[2]>=0 else -1)
        for q,c in((a,cr),(b,ct)):
            for u,h in P:vs.append(q+np.array([0,u*c,0])+up*h*th*c)
        k=len(P);o=mesh('wing',vs,[[i,(i+1)%k,(i+1)%k+k,i+k] for i in range(k)]+[list(range(k))[::-1],list(range(k,2*k))],m);o.data.set_sharp_from_angle(angle=.7);return K.add(o)
    def spin(K,at,axis,blades,length,w,m,rate):
        """turning rotor or propeller"""
        h=empty('rot');h.parent=K.e;h.location=at;h.rotation_mode='XYZ'
        for i in range(blades):
            a=2*math.pi*i/blades
            if axis=='z':o=mesh('bl',[(-w/2,0,0),(w/2,0,.02),(w/2,length,.1),(-w/2,length,.08)],[[0,1,2,3]],m);o.rotation_euler=(0,0,a)
            elif axis=='y':o=mesh('bl',[(-w/2,0,0),(w/2,.03,0),(w/2,.03,length),(-w/2,0,length)],[[0,1,2,3]],m);o.rotation_euler=(0,a,0)
            else:o=mesh('bl',[(0,-w/2,0),(.03,w/2,0),(.03,w/2,length),(0,-w/2,length)],[[0,1,2,3]],m);o.rotation_euler=(a,0,0)
            o.parent=h
        i='xyz'.index(axis)
        for f in(-1,N+3):r=[0,0,0];r[i]=f*rate;h.rotation_euler=r;h.keyframe_insert('rotation_euler',frame=f)
        linear(h);return h
def linear(o):
    for fc in human.fcurves(o):
        for k in fc.keyframe_points:k.interpolation='LINEAR'
def put(K,x,y,yaw=0,z=None):e=K.e if isinstance(K,Kit) else K;e.rotation_mode='XYZ';e.location=(x,y,gz(x,y) if z is None else z);e.rotation_euler=(0,0,rad(yaw));return e
def drive(K,x,y,yaw,v,z=None,t0=0,dz=0,rock=0):
    """moves forward (nose direction) over the ground"""
    e=K.e if isinstance(K,Kit) else K;a=rad(yaw);d=(math.sin(a),-math.cos(a))
    def fn(t):
        px,py=x+d[0]*v*(t-t0),y+d[1]*v*(t-t0)
        if z is None:zf,zb=gz(px+d[0]*2,py+d[1]*2),gz(px-d[0]*2,py-d[1]*2);h=(zf+zb)/2+dz;pt=math.atan2(zf-zb,4)
        else:h=z+dz;pt=0
        return Matrix.Translation((px,py,h))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(-pt+rock*math.sin(t*1.3+x),4,'X')@Matrix.Rotation(rock*.8*math.sin(t*1.0+y),4,'Y')
    held(e,fn);return e
OL=(.085,.095,.045);SAND=(.40,.31,.18);GREY=(.33,.37,.40)
def tank(col=SAND,turret=0,gun=3):
    """1970s main battle tank"""
    K=Kit('tank');b=dirty('tankp%d'%int(col[0]*100),col);k=shade('track',(.035,.033,.03),.9);w=dirty('wheel%d'%int(col[0]*100),tuple(c*.8 for c in col))
    K.pris([(-3.2,.95),(-2.35,1.42),(2.9,1.42),(3.15,1.0),(2.8,.50),(-2.6,.45)],2.0,b,.04)
    for s in(-1,1):
        K.pris([(-3.35,1.05),(-3.2,1.38),(3.0,1.38),(3.2,1.15),(3.0,1.10),(-3.0,1.10)],.68,b,.02,x=s*1.32)
        pts=[(-3.05,.72),(-2.95,1.0),(2.75,1.0),(3.0,.75),(2.35,.12),(-2.35,.12)];o=K.pris(pts,.54,k,.10,x=s*1.32)
        for i in range(5):y=-2.0+i*1.02;K.cyl(.40,(s*1.02,y,.47),(s*1.63,y,.47),w,24);K.cyl(.14,(s*1.60,y,.47),(s*1.67,y,.47),k,12)
        for y,z in((-2.85,.72),(2.80,.72)):K.cyl(.26,(s*1.04,y,z),(s*1.62,y,z),w,18)
        for i in range(24):K.box((s*1.32,-2.3+i*.2,.075),(.58,.10,.06),k)
        K.box((s*1.35,.6,1.50),(.5,1.5,.22),b,.03);K.box((s*1.35,-1.5,1.48),(.45,.9,.18),b,.03)
    T=empty('tur');T.parent=K.e;T.location=(0,-.35,1.42);T.rotation_euler=(0,0,rad(turret));T2=Kit('t2');T2.e.parent=T
    T2.loft([(-1.45,.35,.16,.30),(-1.2,.85,.30,.32),(-.5,1.12,.40,.36),(.4,1.10,.40,.38),(1.1,.75,.32,.36),(1.35,.35,.2,.36)],b,24,.85);T2.cyl(.33,(-.45,.15,.72),(-.45,.15,.92),b,20);T2.cyl(.30,(.45,.20,.70),(.45,.20,.84),b,20);G=empty('gun');G.parent=T2.e;G.location=(0,-1.3,.34);G.rotation_euler=(rad(-gun),0,0)
    for o in(cyl(.10,(0,0,0),(0,-3.2,0),b,14,.075),cyl(.105,(0,-3.1,0),(0,-3.5,0),b,14),cyl(.17,(0,.1,0),(0,-.5,0),b,14,.12)):o.parent=G
    T2.cyl(.012,(.7,.8,.6),(.85,1.1,2.7),k,6);T2.box((0,1.45,.35),(1.4,.45,.4),b,.05);K.gun=G;return K
def truck(col=OL,canvas=(.11,.115,.06)):
    """army lorry"""
    K=Kit('truck');b=dirty('truckp',col);c=dirty('canvas',canvas,.95);k=shade('tyre',(.018,.018,.019),.9);g=shade('glass',(.02,.03,.045),.06,.3);d=shade('chass',(.03,.03,.032),.6)
    K.pris([(-3.6,.95),(-3.62,1.75),(-3.35,2.75),(-1.75,2.80),(-1.75,.95)],2.35,b,.08);K.pris([(-3.64,1.85),(-3.42,2.60),(-3.38,2.58),(-3.58,1.83)],2.05,g,.01)
    for s in(-1,1):K.box((s*1.18,-2.6,2.15),(.02,1.0,.65),g);K.box((s*.85,-3.66,1.20),(.32,.08,.24),glow('headl',(1,.92,.75),6));K.box((s*1.35,-3.2,2.25),(.18,.05,.36),d,.02);K.pris([(-1.55,1.35),(-1.55,1.95),(3.3,1.95),(3.3,1.35)],.05,b,.01,x=s*1.17)
    K.box((0,-3.68,.85),(2.4,.2,.28),d,.03);K.box((0,-3.65,1.45),(1.3,.05,.45),d);K.box((0,.85,1.28),(2.4,4.95,.16),b);K.box((0,0,.85),(1.0,6.6,.22),d);vs=[];Y=np.linspace(-1.6,3.35,12)
    for i,y in enumerate(Y):
        for t in np.linspace(0,np.pi,19):vs.append((1.20*math.copysign(abs(math.cos(t))**.38,math.cos(t)),y,1.92+1.18*math.sin(t)**.45*(1-.025*(i%2))))
    K.add(mesh('canv',vs,[[i*19+j,i*19+j+1,(i+1)*19+j+1,(i+1)*19+j] for i in range(11) for j in range(18)]+[list(range(19))],c))
    for s in(-1,1):
        for y in(-2.75,1.25,2.45):K.cyl(.52,(s*.82,y,.52),(s*1.16,y,.52),k,28);K.cyl(.26,(s*1.10,y,.52),(s*1.18,y,.52),b,16)
        K.box((s*1.0,-2.75,1.08),(.42,1.35,.08),b,.03)
    return K
def jeep(col=OL,gun=False):
    K=Kit('jeep');b=dirty('truckp',col);k=shade('tyre',(.018,.018,.019),.9);d=shade('chass',(.03,.03,.032),.6)
    K.pris([(-1.65,.55),(-1.65,1.0),(-.45,1.08),(-.45,.62),(.15,.62),(.2,.95),(1.5,.95),(1.5,.5)],1.35,b,.03);K.box((0,-1.68,.78),(1.0,.05,.4),d)
    for s in(-1,1):
        K.box((s*.72,-1.15,.95),(.34,.85,.05),b,.02);K.box((s*.50,-1.70,.85),(.17,.05,.17),glow('headl',(1,.92,.75),6))
        for y in(-1.12,1.05):K.cyl(.37,(s*.55,y,.37),(s*.78,y,.37),k,24);K.cyl(.18,(s*.74,y,.37),(s*.80,y,.37),b,14)
    K.box((0,-.42,1.32),(1.3,.03,.45),shade('glass',(.02,.03,.045),.06,.3),0,(-.2,0,0));K.box((0,.35,.85),(1.2,.45,.12),d,.03)
    if gun:K.cyl(.035,(0,.75,.9),(0,.75,1.45),d);K.cyl(.075,(0,1.6,1.52),(0,-1.7,1.52),dirty('rcl',(.06,.065,.04)),16);K.cyl(.12,(0,1.55,1.52),(0,1.9,1.52),d,16,.17);K.box((.12,.4,1.60),(.08,.3,.08),d)
    return K
def rboat(col=(.05,.05,.05)):
    """inflatable rescue boat with outboard motor"""
    K=Kit('boat');m=dirty('rubber',col,.55);P=[(-.75,2.0),(-.78,.8),(-.76,-.6),(-.60,-1.6),(-.25,-2.25),(0,-2.35),(.25,-2.25),(.60,-1.6),(.76,-.6),(.78,.8),(.75,2.0)];vs=[];n=14;P=[(np.interp(i/40*10,range(11),[p[0] for p in P]),np.interp(i/40*10,range(11),[p[1] for p in P])) for i in range(41)]
    for i,(x,y) in enumerate(P):
        a,b=np.array(P[max(i-1,0)]),np.array(P[min(i+1,40)]);d=(b-a)/np.linalg.norm(b-a);q=np.array([d[1],-d[0]]);r=.235*(1 if 1<i<39 else .75);up=.22+.18*max(0,-(y+1.2))
        for t in np.linspace(0,2*np.pi,n,endpoint=False):vs.append((x+q[0]*r*math.cos(t),y+q[1]*r*math.cos(t),up+r*math.sin(t)))
    K.add(mesh('tube',vs,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(40) for j in range(n)]+[list(range(n)),list(range(40*n,41*n))],m));K.box((0,0,.12),(1.4,3.9,.06),shade('deckb',(.12,.12,.11),.8));K.box((0,1.95,.36),(1.35,.08,.5),shade('chass',(.03,.03,.032),.6))
    K.box((0,2.15,.75),(.34,.42,.45),shade('motor',(.03,.03,.035),.35),.08);K.box((0,2.18,.2),(.12,.2,.8),shade('chass',(.03,.03,.032),.6))
    for y in(-1.0,.3):K.box((0,y,.42),(1.35,.26,.05),shade('deckb',(.12,.12,.11),.8))
    return K
def lifejacket(m,col=(.85,.16,.01)):
    """orange jacket over a person made with kit clothes"""
    S=m.S;v=mat('life',col,.7);o,u,x=S.shell('life',lambda c,a:a<.0 and S.H*.60<c[2]<S.H*.81 and abs(c[0])<.19,lambda p,a:.062,v,3);S.sub(o,1);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.03;t.offset=1;S.objs.append(o);return m
def hullmesh(K,L,B,D,m,red,fl=1.25,n=40):
    """ship hull: sheer, flare at the bow, square stern; deck at z=D midships, waterline z=0"""
    vs=[];R=9;f=[]
    for i in range(n+1):
        u=i/n;y=-L/2+L*u;w=B/2*(min(1,u/.38)**.62 if u<.38 else 1-.10*ss(.75,1,u));dz=D*(1+.55*max(0,(.45-u)/.45)**1.7)
        for j in range(R):q=j/(R-1);z=-2.5+(dz+2.5)*q;k=(.45+.55*q**.8) if u<.38 else (.80+.20*min(1,q*2.5));bow=-(L*.055)*max(0,1-u/.12)*q;vs+=[(-w*k,y+bow,z),(w*k,y+bow,z)]
    for i in range(n):
        for j in range(R-1):a=i*R*2+j*2;b=a+R*2;f+=[[a,a+2,b+2,b],[a+1,b+1,b+3,a+3]]
        a=i*R*2+(R-1)*2;f.append([a,a+1,a+2*R+1,a+2*R])
    a=n*R*2;f.append([a+2*j for j in range(R)]+[a+2*j+1 for j in range(R)][::-1]);o=mesh('hull',vs,f,m);o.data.set_sharp_from_angle(angle=.6);o.data.materials.append(red)
    for p in o.data.polygons:
        if p.center.z<.35 and abs(p.normal.z)<.9:p.material_index=1
    return K.add(o)
def warship(L=150,number='D63',cg=False):
    """grey destroyer with helicopter deck"""
    K=Kit('ship');g=dirty('cgw',(.62,.63,.62),.5,.09) if cg else dirty('navy',GREY,.55,.09);dk=dirty('deck',(.11,.12,.125),.85);k=shade('chass',(.03,.03,.032),.6);w=shade('glass',(.02,.03,.045),.06,.3);B=L*.108;D=L*.045;hullmesh(K,L,B,D,g,shade('antif',(.10,.02,.018),.7));q=L/150
    K.pris([(-32*q,D),(-28*q,D+7*q),(-8*q,D+8*q),(-6*q,D)],B*.86,g,.2,w2=[B*.86,B*.62,B*.62,B*.86]);K.pris([(-27*q,D+6.5*q),(-24*q,D+11*q),(-12*q,D+11*q),(-10*q,D+6.5*q)],B*.6,g,.15,w2=[B*.62,B*.46,B*.46,B*.62]);K.box((0,-25.9*q,D+8.8*q),(B*.5,.5,1.1*q),w,0,(rad(-32),0,0))
    K.pris([(-6*q,D),(-5*q,D+4.5*q),(30*q,D+4.5*q),(31*q,D)],B*.80,g,.2,w2=[B*.84,B*.68,B*.68,B*.84]);K.pris([(3*q,D+4.4*q),(5*q,D+11*q),(12*q,D+11*q),(14*q,D+4.4*q)],B*.4,g,.2,w2=[B*.46,B*.3,B*.3,B*.46]);K.pris([(31*q,D),(31*q,D+6.5*q),(46*q,D+6.5*q),(46*q,D)],B*.78,g,.2)
    K.cyl(1.3*q,(0,-16*q,D+10*q),(0,-15*q,D+25*q),g,10,.35*q);K.box((0,-16*q,D+17*q),(5*q,.5*q,.4*q),g);K.box((0,-15.6*q,D+21*q),(3.4*q,.4*q,.3*q),g);K.box((0,-17*q,D+14*q),(3*q,1*q,2.2*q),dk,.1);K.cyl(1.7*q,(0,24*q,D+4*q),(0,24*q,D+8*q),g,18);K.box((0,24*q,D+9*q),(6*q,.6*q,2.2*q),g,.1)
    K.loft([(-57*q,1.4*q,1.0*q,D+3.3*q),(-54*q,2.1*q,1.6*q,D+3.5*q),(-51*q,1.6*q,1.3*q,D+3.3*q)],g,16);K.cyl(.22*q,(0,-57*q,D+3.8*q),(0,-64*q,D+4.6*q),g,10);K.box((0,L*.415,D+.02),(B*.80,L*.15,.12),dk)
    for t in np.linspace(0,2*np.pi,40,endpoint=False):o=K.box((4.2*q*math.cos(t),L*.415+4.2*q*math.sin(t),D+.10),(.7*q,.22*q,.04),shade('wline',(.8,.8,.8),.7),0,(0,0,t+math.pi/2))
    for s in(-1,1):
        for i in range(60):y=-L*.40+i*L*.0145;ww=B/2*(min(1,((y+L/2)/L)/.38)**.62 if (y+L/2)/L<.38 else 1)*.99;zz=D*(1+.55*max(0,(.45-(y+L/2)/L)/.45)**1.7);K.cyl(.035,(s*ww,y,zz),(s*ww,y,zz+1.1),g,5)
        K.box((s*B*.36,18*q,D+5.6*q),(1.6*q,6*q,1.5*q),shade('rib',(.55,.12,.02),.6),.3)
    cu=bpy.data.curves.new('no','FONT');cu.body=number;cu.size=4.6*q;cu.align_x='CENTER'
    for s in(-1,1):o=bpy.data.objects.new('no',cu);sc.collection.objects.link(o);o.location=(s*(B*.455),-L*.30,D*.42);o.rotation_euler=(rad(90),0,rad(90*s));o.scale=(1,1,1);K.add(o)
    cu.materials.append(shade('wline',(.8,.8,.8),.7));cu.extrude=.6;flag(0,0,0,6,3).parent if 0 else None;K.D=D;K.L=L;K.B=B;return K
def merchant(L=180,col=(.16,.03,.025),cranes=True):
    K=Kit('mv');h=dirty('mvh',col,.7,.12);w=dirty('mvw',(.55,.53,.47),.6,.2);d=dirty('mvd',(.18,.09,.06),.85);B=L*.16;D=L*.055;hullmesh(K,L,B,D,h,shade('antif2',(.05,.012,.01),.8))
    K.box((0,L*.40,D+8),(B*.86,L*.09,16),w,.2);K.box((0,L*.385,D+17.2),(B*1.0,L*.05,3),w,.2);K.box((0,L*.359,D+17.6),(B*.92,.3,1.2),shade('glass',(.02,.03,.045),.06,.3))
    for i in range(5):
        for x in np.linspace(-B*.34,B*.34,7):K.box((x,L*.354,D+2.5+i*2.8),(1.1,.2,1.1),shade('glass',(.02,.03,.045),.06,.3))
    K.cyl(2.6,(0,L*.46,D+10),(0,L*.465,D+23),h,18)
    for i in range(5):K.box((0,-L*.33+i*L*.13,D+1.2),(B*(.62 if i else .32),L*.095,2.0),d,.2);cranes and K.cyl(.45,(0,-L*.265+i*L*.13,D),(0,-L*.265+i*L*.13,D+15),w,10);cranes and K.cyl(.3,(0,-L*.265+i*L*.13,D+4),(B*.22,-L*.32+i*L*.13,D+14),w,8)
    K.D=D;K.L=L;K.B=B;return K
def trawler(L=16,col=(.03,.16,.30)):
    """wooden Indian fishing boat: painted hull, cabin at the back, mast, nets and boxes"""
    K=Kit('trawl');B=L*.30;D=L*.105;h=dirty('trh%d'%int(col[2]*100),col,.7,.5);w=dirty('trw',(.55,.50,.38),.7,.6);d=dirty('trd',(.20,.12,.065),.85,.8);r=shade('trr',(.50,.07,.03),.6);k=shade('chass',(.03,.03,.032),.6);hullmesh(K,L,B,D,h,shade('antif3',(.10,.03,.02),.8),n=30);K.box((0,L*.27,D+1.05),(B*.62,L*.24,2.1),w,.06);K.box((0,L*.26,D+2.18),(B*.74,L*.30,.14),r,.03)
    for x in(-.28,0,.28):K.box((x*B*.7,L*.147,D+1.45),(.55,.06,.6),shade('glass',(.02,.03,.045),.06,.3))
    for s in(-1,1):K.box((s*B*.312,L*.27,D+1.45),(.06,1.2,.6),shade('glass',(.02,.03,.045),.06,.3))
    for s in(-1,1):
        for i in range(12):
            y=-L*.42+i*L*.076;u=(y+L/2)/L;ww=B/2*(min(1,u/.38)**.62 if u<.38 else 1)*.95;z=D*(1+.55*max(0,(.45-u)/.45)**1.7);K.cyl(.035,(s*ww,y,z),(s*ww,y,z+.62),w,6)
            if i<11:y2=y+L*.076;u=(y2+L/2)/L;w2=B/2*(min(1,u/.38)**.62 if u<.38 else 1)*.95;z2=D*(1+.55*max(0,(.45-u)/.45)**1.7);K.cyl(.04,(s*ww,y,z+.62),(s*w2,y2,z2+.62),w,6)
    K.cyl(.07,(0,L*.10,D),(0,L*.10,D+5.6),w,10,.04);K.cyl(.05,(0,L*.10,D+1.6),(0,-L*.22,D+4.2),w,8);K.cyl(.015,(0,L*.10,D+5.5),(0,-L*.46,D+1.6),k,5);K.cyl(.015,(0,L*.10,D+5.5),(0,L*.40,D+2.3),k,5)
    for i,(x,y) in enumerate(((-.9,-.6),(-.3,-.7),(.9,.2))):K.box((x,y,D+.2),(.52,.8,.4),shade(('bxb','bxy')[i%2],((.04,.16,.35),(.55,.36,.03))[i%2],.6),.03)
    K.ball((1.0,-1.6,D+.22),(.65,.8,.35),dirty('net',(.05,.22,.16),.95,3.));K.D=D;K.L=L;K.B=B;return K
def missileboat(number='K89'):
    """small fast attack boat, two missile tubes on each side; K.tubes = nose of every tube"""
    L=38.6;K=Kit('mb');g=dirty('navy',GREY,.55,.09);dk=dirty('deck',(.11,.12,.125),.85);k=shade('chass',(.03,.03,.032),.6);w=shade('glass',(.02,.03,.045),.06,.3);B=7.6;D=2.5;hullmesh(K,L,B,D,g,shade('antif',(.10,.02,.018),.7))
    K.pris([(-8.5,D),(-7.2,D+2.5),(6,D+2.3),(8,D)],3.6,g,.12,w2=[3.6,3.0,3.0,3.6]);K.box((0,-7.75,D+1.75),(2.5,.3,.55),w,0,(rad(-28),0,0));K.box((0,-5.4,D+3.1),(2.2,2.4,1.1),g,.08)
    K.cyl(.16,(0,-3,D+2),(0,-2.4,D+9),g,8,.07);[K.box((0,-2.8,D+z),(b,.10,.08),g) for z,b in((5.6,2.2),(7.4,1.4))];K.box((0,-2.9,D+6.4),(2.0,.4,.7),k,.05);K.cyl(.75,(0,4.2,D+2),(0,4.2,D+4),g,14);K.ball((0,4.2,D+4.3),(.95,.95,.85),g)
    for y in(-13.2,14.6):K.cyl(.85,(0,y,D+.3),(0,y,D+1.0),g,16);K.ball((0,y,D+1.1),(.95,1.1,.75),g);[K.cyl(.05,(s*.22,y+(-.6 if y<0 else .6),D+1.35),(s*.22,y+(-2.3 if y<0 else 2.3),D+1.75),k,8) for s in(-1,1)]
    K.tubes=[]
    for s in(-1,1):
        for y0 in(-2.2,7.4):
            a=(s*2.75,y0-3.6,D+2.55);b=(s*2.55,y0+3.4,D+1.45);K.cyl(.98,b,a,g,18);K.cyl(1.05,(a[0],a[1]+.25,a[2]-.04),a,g,18);K.cyl(.86,(a[0],a[1]-.02,a[2]),(a[0],a[1]-.05,a[2]+.01),k,18);K.box((s*2.7,y0-1.2,D+.75),(1.3,.35,1.5),g,.05);K.box((s*2.6,y0+2.2,D+.4),(1.3,.35,.9),g,.05);K.tubes.append(a)
    for s in(-1,1):
        for i in range(22):y=-L*.40+i*1.45;u=(y+L/2)/L;ww=B/2*(min(1,u/.38)**.62 if u<.38 else 1)*.97;zz=D*(1+.55*max(0,(.45-u)/.45)**1.7);K.cyl(.02,(s*ww,y,zz),(s*ww,y,zz+.9),g,5)
        for z in(.5,.9):K.cyl(.012,(s*B*.48,-2,D+z),(s*B*.48,L*.42,D+z),g,5)
    K.D=D;K.L=L;K.B=B;return K
def missile():
    """winged cruise missile, nose at -y"""
    K=Kit('ms');w=dirty('msl',(.50,.50,.47),.45,.15);r=shade('msn',(.35,.05,.03),.4);K.loft([(-3.2,.02,.02,0),(-2.9,.22,.22,0),(-2.3,.36,.36,0),(2.4,.38,.38,0),(3.0,.26,.26,0)],w,18)
    for s in(-1,1):K.box((s*.85,.4,0),(1.2,1.5,.05),w)
    for a in(90,215,325):K.box((.62*math.cos(rad(a)),2.4,.62*math.sin(rad(a))),(.06,.9,.7),w,0,(0,rad(90-a),0))
    K.cyl(.24,(0,.6,-.5),(0,2.9,-.62),w,12);f=glow('msf',(1,.36,.07),9);K.loft([(2.9,.24,.24,-.1),(3.6,.34,.34,-.1),(5.2,.2,.2,-.1),(6.6,.02,.02,-.1)],f,12);return K
def jet(col=(.30,.33,.33),enemy=False):
    """Hunter style single seat fighter"""
    K=Kit('jet');b=dirty('jetp',col,.45,.5);g=shade('glass',(.02,.03,.045),.06,.3);K.loft([(-6.9,.06,.06,-.1),(-6.2,.34,.34,-.05),(-4.6,.62,.68,.0),(-2.5,.72,.80,.05),(0,.78,.82,.05),(3,.72,.74,.05),(5.5,.55,.58,.1),(6.8,.42,.44,.12)],b);K.loft([(-4.7,.06,.06,.62),(-4.0,.34,.36,.68),(-3.1,.38,.42,.70),(-2.2,.24,.24,.72),(-1.2,.05,.05,.74)],g,18);K.cyl(.36,(0,6.7,.12),(0,7.0,.12),glow('burn',(1,.35,.08),5),20)
    for s in(-1,1):K.wing((s*.6,-1.9,0),(s*5.1,2.0,-.05),3.6,1.5,0,b,.09);K.wing((s*.2,4.7,1.0),(s*1.9,6.1,1.05),1.5,.8,0,b,.08);K.loft([(-3.0,.10,.32,.0,s*.78),(-1.2,.30,.42,.0,s*.95),(.5,.2,.3,0,s*.9)],b,16);K.cyl(.13,(s*2.6,-.9,-.42),(s*2.6,1.6,-.42),b,12,.09)
    o=K.wing((0,3.6,.6),(0,6.3,2.9),2.9,1.1,0,b,.09)
    for s in(-1,1):
        for r,c in(((.42,(.02,.22,.07)),(.26,(.9,.9,.9))) if enemy else ((.42,(.85,.22,.03)),(.28,(.9,.9,.9)),(.14,(.02,.25,.04)))):K.add(mesh('rd',[(s*3.6+r*math.cos(t),1.6+r*math.sin(t),.12+.01*(.5-r)) for t in np.linspace(0,2*np.pi,24,endpoint=False)],[list(range(24))],shade('rd%d%d'%(int(r*100),enemy),c,.5)))
    return K
def transport(kind='prop',col=(.24,.27,.29),s=1.):
    """four engined cargo plane; prop = C-130 size, jet = Il-76 / C-17 size"""
    K=Kit('plane');b=dirty('trp'+kind,col,.5,.22);g=shade('glass',(.02,.03,.045),.06,.3);k=shade('chass',(.03,.03,.032),.6);j=kind=='jet';L=1.45 if j else 1.;R=2.15*L
    K.loft([(-14.8*L,.15,.15,-.5),(-14*L,.9*L,.8*L,-.3),(-12*L,1.75*L,1.75*L,.0),(-9*L,R,R,.1),(4*L,R,R,.1),(8*L,1.75*L,1.6*L,.6*L),(13*L,.7*L,.75*L,1.5*L),(15*L,.2,.3,1.9*L)],b);K.box((0,-12.9*L,.95*L),(2.2*L,1.1*L,.55*L),g,.1,(rad(-38),0,0))
    for q in(-1,1):
        K.wing((q*1.2,-3.6*L,2.1*L),(q*20*L,(-1.2 if not j else 4.5)*L,(2.6 if not j else .9)*L),4.9*L,2.0*L,0,b,.13);tz=(6.9 if not j else 8.4)*L if j else 2.1;K.wing((q*.3,12.0*L if not j else 14.2*L,2.2 if not j else 8.3*L),(q*7.6*L,(13.4 if not j else 16.6)*L,2.3 if not j else 8.1*L),3.2*L,1.5*L,0,b,.10)
        for x in(5.4*L,10.6*L):
            y=(-5.2 if not j else -3.6+x*.17)*L;z=(2.0 if not j else 1.05)*L
            if j:K.loft([(y-1.9*L,.75*L,.75*L,z,q*x),(y-1.2*L,.88*L,.88*L,z,q*x),(y+1.5*L,.70*L,.70*L,z,q*x),(y+2.4*L,.4*L,.4*L,z,q*x)],b,20);K.cyl(.72*L,(q*x,y-1.93*L,z),(q*x,y-1.7*L,z),k,24);K.box((q*x,y+1.0*L,z+.9*L),(.2,2.2*L,.9*L),b)
            else:K.loft([(y-.4,.3,.3,z,q*x),(y,.55,.62,z,q*x),(y+3,.55,.6,z,q*x),(y+5,.2,.25,z+.1,q*x)],b,18);K.spin((q*x,y-.42,z),'y',4,2.05,.32,k,.83)
        K.loft([(-3*L,.2,.3,-1.7*L,q*1.9*L),(-1.5*L,.75*L,.7*L,-1.6*L,q*1.9*L),(2.5*L,.75*L,.7*L,-1.6*L,q*1.9*L),(4.5*L,.2,.3,-1.4*L,q*1.9*L)],b,16)
        for y in(-1*L,1*L):K.cyl(.62*L,(q*1.75*L,y,-2.35*L),(q*2.25*L,y,-2.35*L),k,22)
        K.cyl(.45*L,(q*.12,-11.2*L,-2.5*L),(q*.5,-11.2*L,-2.5*L),k,18)
    K.cyl(.12,(0,-11.2*L,-1.4*L),(0,-11.2*L,-2.4*L),k);K.wing((0,8.6*L,1.6*L),(0,13.4*L if not j else 14.6*L,(8.3 if not j else 8.5)*L),6.2*L,2.8*L,0,b,.10)
    for q in(-1,1):K.add(mesh('ln',[(q*.35,-14*L,-.9*L),(q*.6,-14*L,-.9*L),(q*.6,-14*L,-.7*L),(q*.35,-14*L,-.7*L)],[[0,1,2,3]],glow('landl',(1,.95,.85),30)))
    K.ground=2.97*L;return K
def chute(col=(.16,.19,.10)):
    """open parachute with a hanging paratrooper; origin at the man's feet"""
    K=Kit('chute');m=dirty('chutem',col,.8);vs=[];N_,M=48,10;R=3.4
    for i in range(M+1):
        for j in range(N_):a=2*math.pi*j/N_;t=i/M*1.45;g=1+.05*abs(math.sin(a*12))*(i/M);vs.append((R*g*math.sin(t)*math.cos(a),R*g*math.sin(t)*math.sin(a),7.6+R*.72*math.cos(t)*g))
    K.add(mesh('canopy',vs,[[i*N_+j,(i+1)*N_+j,(i+1)*N_+(j+1)%N_,i*N_+(j+1)%N_] for i in range(M) for j in range(N_)],m));k=shade('chass',(.03,.03,.032),.6)
    for j in range(0,24):a=2*math.pi*j/24;K.cyl(.008,(R*1.0*math.cos(a),R*1.0*math.sin(a),7.95),(.18*np.sign(math.cos(a)),0,1.55),k,4)
    return K
def sailboat(broken=False,white=False):
    """32 foot wooden yacht; white = modern naval sail boat"""
    K=Kit('yacht');w=dirty('wood2',(.40,.20,.08),.5) if not white else shade('ydeck',(.60,.60,.58),.5);h=dirty('yh',(.55,.10,.05),.45) if not white else shade('yhw',(.70,.72,.74),.35);s_=shade('sail',(.72,.68,.58) if not white else (.82,.83,.84),.85);r=shade('wline',(.8,.8,.8),.7);hullmesh(K,9.8,3.1,.95,h,shade('antif',(.10,.02,.018) if not white else (.02,.06,.20),.7),n=24);K.pris([(-1.6,.9),(-1.3,1.45),(1.6,1.45),(1.9,.9)],1.6,w,.08);K.cyl(.05,(0,-4.9,1.45),(0,-6.6,1.75),w,10);K.box((0,3.0,1.0),(1.4,1.6,.08),shade('dark',(.05,.035,.02),.8))
    if broken:
        K.cyl(.075,(0,-.9,1.4),(.05,-.85,3.0),w,10);K.cyl(.07,(.05,-.85,2.9),(2.6,1.6,.25),w,10);K.cyl(.05,(.4,2.6,1.0),(-2.4,4.6,.1),w,10);vs=[];
        for i in range(15):
            for j in range(9):u,v=i/14,j/8;vs.append((.5+2.3*u,-.4+2.6*u+1.6*v,1.45-1.25*u*(.5+.5*v)-.30*v+.10*math.sin(u*9+v*5)))
        K.add(mesh('sailx',vs,[[i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j] for i in range(14) for j in range(8)],s_))
        for a,b in(((0,-6.4,1.7),(.05,-.85,3.0)),((.05,-.85,3.0),(-1.4,1.5,.95)),((2.6,1.6,.25),(.6,3.5,.95))):K.cyl(.012,a,b,shade('chass',(.03,.03,.032),.6),5)
    else:
        for y,H_ in((-.9,10.5),(2.8,7.6)):K.cyl(.075,(0,y,1.0),(0,y,H_),w,10);vs=[(.02+.5*math.sin(u*2.6)*math.sin((1-v)*3)*.8,y+.1+(1-v)*(2.9 if y<0 else 1.7)*u,1.9+(H_-2.4)*v) for v in np.linspace(0,1,12) for u in np.linspace(0,1,9)];K.add(mesh('sail',vs,[[i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j] for i in range(11) for j in range(8)],s_))
    return K
HOUSE=((.62,.50,.36),(.50,.58,.56),(.66,.60,.50),(.58,.40,.30))
def pukka(w=8,d=7,fl=1,col=(.62,.50,.36),lit=0,roof='flat',txt=None):
    """plastered Indian house"""
    K=Kit('house');m=dirty('wall%d%d'%(int(col[0]*100),int(col[2]*100)),col,.9);t=dirty('trim',(.42,.38,.33),.85);dk=shade('winb',(.02,.022,.026),.2);H_=3.1*fl;K.box((0,0,H_/2),(w,d,H_),m)
    for z in range(1,fl+1):K.box((0,0,3.1*z),(w+.5,d+.5,.16),t)
    if roof=='flat':
        for s in(-1,1):K.box((s*(w/2+.12),0,H_+.45),(.14,d+.4,.75),m);K.box((0,s*(d/2+.12),H_+.45),(w+.4,.14,.75),m)
        K.cyl(.75,(w*.28,d*.25,H_+.1),(w*.28,d*.25,H_+1.5),shade('tankb',(.02,.02,.022),.5),20)
    else:
        r=dirty('tile',(.36,.10,.05),.85);R=w*.30;o=.7
        for s in(-1,1):
            vs=[];U,V_=40,14
            for i in range(U+1):
                for j in range(V_+1):u,v=i/U,j/V_;vs.append((s*(w/2+o)*(1-v),-(d/2+o)+(d+2*o)*u,H_-.25+(R+.25)*v+.05*abs(math.sin(u*U*math.pi/2))+.035*((v*V_)%1)))
            K.add(mesh('rf',vs,[[i*(V_+1)+j,i*(V_+1)+j+1,(i+1)*(V_+1)+j+1,(i+1)*(V_+1)+j] for i in range(U) for j in range(V_)],r))
        for s in(-1,1):K.add(mesh('gab',[(-w/2,s*d/2,H_),(w/2,s*d/2,H_),(0,s*d/2,H_+R)],[[0,1,2]],m,smooth=False))
    n=max(2,int(w/2.4));k=0
    for z in range(fl):
        for i in range(n):
            for s in(-1,1):x=(i-(n-1)/2)*w/n;door=z==0 and i==n//2 and s<0;on=rng.random()<lit;hh=2.1 if door else 1.25;zz=1.05 if door else 3.1*z+1.65;K.box((x,s*(d/2+.02),zz),(1.15,.10,hh+.16),t);K.box((x,s*(d/2+.05),zz),(.95,.08,hh),shade('doorw',(.10,.22,.24),.6) if door else glow('win',(1,.55,.20),2.6) if on else dk);door or K.box((x,s*(d/2+.10),zz),(.04,.03,hh),t)
        for s in(-1,1):K.box((s*(w/2+.03),0,3.1*z+1.65),(.08,1.1,1.2),dk)
    if txt:
        cu=bpy.data.curves.new('txt','FONT');cu.body=txt;cu.size=2.2;cu.align_x='CENTER';cu.align_y='CENTER';cu.materials.append(shade('paint',(.88,.88,.86),.8));cu.offset=.03;o=bpy.data.objects.new('txt',cu);sc.collection.objects.link(o);o.location=(0,0,H_+.10);K.add(o)
    K.H=H_;return K
def rubble(x,y,R=5,n=160,h=2.4,col=(.36,.33,.30)):
    """collapsed concrete building"""
    m=dirty('conc',col,.95);k=shade('rebar',(.12,.06,.035),.8);r=np.random.default_rng(int(abs(x*7+y*13))+2)
    f=lambda a,b:h*max(0,1-math.hypot((a-x)/R,(b-y)/R)**1.6)
    gx=np.linspace(-R*1.15,R*1.15,60);vs=[(x+a,y+b,gz(x+a,y+b)-.1+f(x+a,y+b)*.85+.28*float(abs(fbm(np.array(a*1.3),np.array(b*1.3),np.array(x),3)))) for b in gx for a in gx];mesh('heap',vs,[[i*60+j,i*60+j+1,(i+1)*60+j+1,(i+1)*60+j] for i in range(59) for j in range(59)],m,smooth=False)
    for i in range(n):
        a=r.uniform(0,6.3);d=R*r.random()**.6;px,py=x+d*math.cos(a),y+d*math.sin(a);big=r.random()<.22;s=(r.uniform(.9,2.4),r.uniform(.6,1.6),r.uniform(.10,.20)) if big else tuple(r.uniform(.10,.55,3));K=Kit('rb');K.box((0,0,0),s,m if r.random()<.85 else dirty('brk',(.36,.15,.09),.95),.02);K.e.location=(px,py,gz(px,py)+f(px,py)+.05);K.e.rotation_mode='XYZ';K.e.rotation_euler=r.normal(0,.45,3) if big else r.uniform(0,6.3,3)
        if big and r.random()<.7:
            for q in range(4):K.cyl(.010,(s[0]/2-.05,-s[1]/3+q*s[1]/4,0),(s[0]/2+r.uniform(.3,.9),-s[1]/3+q*s[1]/4+r.normal(0,.15),r.normal(0,.35)),k,5)
    return f
def bailey(n=10,w=3.8,deck=True):
    """steel panel bridge along Y, n panels of 3.05 m; first panel starts at y=0"""
    K=Kit('bailey');g=dirty('bsteel',(.20,.23,.21),.55);d=dirty('plank',(.22,.17,.11),.9)
    for i in range(n):
        y=i*3.05
        for s in(-1,1):
            for off in(0,.45):
                x=s*(w/2+off)
                for z in(0,1.45):K.box((x,y+1.52,z),(.09,3.05,.10),g)
                for yy in(0,1.52):K.box((x,y+yy+.05,.72),(.07,.07,1.45),g)
                for a,b in((0,.76),(1.52,.76),(1.52,2.28),(3.05,2.28)):K.cyl(.035,(x,y+a,.05 if a in(0,3.05) or a==1.52 else 1.4),(x,y+b,1.42),g,6)
        K.box((0,y+.4,-.12),(w+1.6,.14,.24),g)
        if deck:
            for q in range(9):K.box((0,y+.17+q*.34,.06),(w-.3,.30,.07),d)
    return K
def sandbags(x,y,yaw=0,w=3.2,rows=5,arc=.35):
    m=dirty('sack',(.34,.27,.17),.95);fabric_bump_ok=1;B=bpy.data.meshes.get('sack0')
    if not B:
        vs=[]
        for i in range(13):
            for t in np.linspace(0,2*np.pi,16,endpoint=False):u=(i/12-.5)*2;k=(1-abs(u)**4)**.5*.98+.02;c,s=math.cos(t),math.sin(t);vs.append((u*.27,.15*k*abs(c)**.8*np.sign(c),.075*k*abs(s)**.7*np.sign(s)))
        o=mesh('sack0',vs,[[i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j] for i in range(12) for j in range(16)],m);B=o.data;B.name='sack0';bpy.data.objects.remove(o)
    a=rad(yaw);r=np.random.default_rng(int(abs(x)*10+3))
    for k in range(rows):
        n=int(w/.5)
        for i in range(n):
            u=(i+.5*(k%2)-n/2+.25)*.5;v=arc*(u/(w/2))**2+r.normal(0,.015);px,py=x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a);o=bpy.data.objects.new('sack',B);sc.collection.objects.link(o);o.location=(px,py,gz(x,y)+.06+k*.135);o.rotation_euler=(r.normal(0,.06),r.normal(0,.06),a+2*arc*u/(w/2)**2+r.normal(0,.06))
def rifle(m=None):
    """self loading rifle about 1 m long; barrel along -Y, grip at the origin"""
    K=Kit('rifle');w=shade('rwood',(.16,.07,.03),.5);k=shade('gunm',(.025,.026,.028),.38,.6);K.pris([(-.02,.05),(-.02,-.02),(.10,-.03),(.42,-.10),(.43,.035),(.12,.05)],.042,w,.008);K.box((0,-.13,.035),(.045,.30,.075),k,.006);K.box((0,-.44,.04),(.042,.32,.05),w,.01);K.cyl(.009,(0,-.28,.045),(0,-.82,.045),k,10);K.pris([(-.10,.0),(-.17,.0),(-.23,-.17),(-.15,-.18)],.026,k,.004);K.pris([(.01,-.01),(.05,-.01),(.075,-.11),(.035,-.11)],.03,w,.006);K.box((0,-.72,.085),(.008,.02,.07),k);K.box((0,-.05,.09),(.02,.08,.03),k);return K
def soft(name,col,dens,em,edge=.8):
    m=puffmat(name,col,dens,em)
    for q in m.node_tree.nodes:
        if q.type=='MAP_RANGE' and abs(q.inputs[1].default_value-1)<.01:q.inputs[2].default_value=edge*.8
    return m
NIGHT=os.environ.get('SKY')=='night'
def flamemat():
    """see-through flame: yellow core, orange rim"""
    m=soft('flame',(1,.22,.02),.42,.55 if NIGHT else 1.5,1.1);n=m.node_tree.nodes;L=m.node_tree.links;w=n.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.45;c=n.new('ShaderNodeValToRGB');e=c.color_ramp.elements;e[0].position=.0;e[0].color=(1,.30,.02,1);e[1].position=.6;e[1].color=(.85,.045,.001,1);L.new(w.outputs[1],c.inputs[0]);L.new(c.outputs[0],n['Principled BSDF'].inputs['Emission Color']);n['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);return m
def puff_smoke(x,y,z=0,n=26,size=1.6,rise=3.2,drift=(1.2,.4),col=(.045,.042,.04),fire=True,dens=.7,life=6.,seed=1):
    """column of smoke, always already standing at the first frame"""
    pm=bpy.data.materials.get('smk%d'%int(col[0]*1000)) or soft('smk%d'%int(col[0]*1000),col,dens,.03 if col[0]<.2 else .004 if NIGHT else .10);n=int(n*1.7);r=np.random.default_rng(seed);P=smoke_shapes(pm)
    for i in range(n):
        o=bpy.data.objects.new('smk',P[i%len(P)]);sc.collection.objects.link(o);ph=i/n*life;r0=r.uniform(0,6.3,3);sp=r.normal(0,.35,3);dx,dy=r.normal(0,.35,2)*size
        for f in range(-1,N+8,6):
            t=(f/FPS+ph)%life;u=t/life;s=size*(.25+1.6*u**.75)*min(1,(1-u)*5);o.location=(x+dx*(1+u)+drift[0]*t,y+dy*(1+u)+drift[1]*t,z+gz(x,y)+rise*t*(1-.25*u)+s*.3);o.scale=(s,s,s*.9);o.rotation_euler=r0+sp*t
            if t<6/FPS:o.scale=(.001,)*3
            for q in('location','scale','rotation_euler'):o.keyframe_insert(q,frame=f)
        linear(o)
    if fire:      # small tongues that rise, shrink and vanish
        fm=bpy.data.materials.get('flame') or flamemat();FP=smoke_shapes(fm,'fl')
        for i in range(60):
            o=bpy.data.objects.new('flm',FP[i%len(FP)]);sc.collection.objects.link(o);a=r.uniform(0,6.3);d=r.uniform(0,.75)*size;lf=r.uniform(.35,.7);ph=r.random();b=r.uniform(.07,.20)*size;r0=r.uniform(0,6.3)
            for f in range(-1,N+4,2):u=(f/FPS/lf+ph)%1;s=b*min(1,u*6)*(1-u)**.7;s=max(s,.001);o.location=(x+d*math.cos(a)*(1-.4*u)+.12*size*math.sin(u*7+r0),y+d*math.sin(a)*(1-.4*u),z+gz(x,y)+size*(.05+.95*u));o.scale=(s*.75,s*.75,s*1.7);o.rotation_euler=(0,0,r0+u*3);[o.keyframe_insert(q,frame=f) for q in('location','scale','rotation_euler')]
            linear(o)
        l=lamp((x,y,z+gz(x,y)+size*1.2),420*size*size,(1,.45,.14),.6)
        for f in range(1,N+3,3):l.data.energy=420*size*size*(.7+.5*r.random());l.data.keyframe_insert('energy',frame=f)
SHP={}
def smoke_shapes(m,key='s'):
    k=(key,m.name)
    if k in SHP:return SHP[k]
    import bmesh;P=[]
    for i in range(5):
        B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=5,radius=1);V=np.array([w.co for w in B.verts]);d=V*(1+.30*np.abs(fbm(V[:,0]*1.6+i*9,V[:,1]*1.6,V[:,2]*1.6,3))[:,None]+.20*np.abs(fbm(V[:,0]*4+i,V[:,1]*4,V[:,2]*4,3))[:,None]+.13*np.abs(fbm(V[:,0]*10+i,V[:,1]*10,V[:,2]*10,3))[:,None])
        for w,c in zip(B.verts,d):w.co=c
        me=bpy.data.meshes.new('smk');B.to_mesh(me);me.materials.append(m);[setattr(p,'use_smooth',True) for p in me.polygons];P.append(me)
    SHP[k]=P;return P
def flash(x,y,z,times,e=9000,col=(1,.6,.25),size=.7):
    """muzzle or shell flashes at the given seconds"""
    l=lamp((x,y,z),0,col,.3);fm=glow('blast',(1,.55,.18),45);o=bpy.data.objects.new('bl',smoke_shapes(fm,'b')[0]);sc.collection.objects.link(o);o.location=(x,y,z);o.scale=(.001,)*3
    K_=[(1,0)]+[q for t in times for q in((1+t*FPS-1,0),(1+t*FPS,1),(1+t*FPS+2,.6),(1+t*FPS+6,0))]
    for f,v in K_:l.data.energy=e*v;l.data.keyframe_insert('energy',frame=f);s=max(.001,size*v);o.scale=(s,s,s);o.keyframe_insert('scale',frame=f)
def tracers(n,a,b,spread=2.,seed=3,T0=0.,col=(1,.45,.12),speed=140):
    """glowing rounds flying from around a to around b"""
    m=glow('trc',col,60);r=np.random.default_rng(seed);o0=cyl(.03,(0,0,0),(0,0,3.2),m,5);me=o0.data;bpy.data.objects.remove(o0)
    for i in range(n):
        p=np.array(a,float)+r.normal(0,spread,3)*np.array([1,1,.15]);q=np.array(b,float)+r.normal(0,spread*2,3)*np.array([1,1,.3]);d=q-p;L=np.linalg.norm(d);t=T0+r.uniform(0,max(.2,D-T0));o=bpy.data.objects.new('trc',me);sc.collection.objects.link(o);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(d).to_track_quat('Z','Y');f0=1+t*FPS;f1=f0+L/speed*FPS
        for f,l,s in((1,p,0),(f0-1,p,0),(f0,p,1),(f1,q,1),(f1+1,q,0)):o.location=l;o.scale=(max(s,.001),)*3;o.keyframe_insert('location',frame=f);o.keyframe_insert('scale',frame=f)
        linear(o)
def rainfall(n=5000,box_=9,center=(0,0,3)):
    """fast falling drops"""
    m=mat('drop',(.75,.8,.85),.1);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.35;r=np.random.default_rng(4);h=9;p=np.c_[r.uniform(-box_,box_,n),r.uniform(-box_,box_,n),r.uniform(-h/2,h/2,n)];w=.0022;L_=.30;q=np.array([(-w,0,0),(w,0,0),(w+.03,0,L_),(-w+.03,0,L_)]);v=(p[:,None]+q[None]).reshape(-1,3);f=np.arange(n)[:,None]*4+np.arange(4)[None];o0=fastmesh('rain',v,f,m);sp=11.;C=int(math.ceil(sp*N/FPS/h))+1
    for c in range(C):
        o=o0 if c==0 else bpy.data.objects.new('rain',o0.data)
        if c:sc.collection.objects.link(o)
        for fr_,u in((1,0),(N,1)):o.location=(center[0]-1.1*N/FPS*u,center[1],center[2]+c*h-sp*N/FPS*u);o.keyframe_insert('location',frame=fr_)
        linear(o)
def dustfall(count=1400,box_=9,center=(0,0,2),vel=(2.4,.5,.1),col=(.75,.6,.42)):
    """blowing dust"""
    CFG['flake']=0;snowfall(count,box_,center,vel,(.003,.008),5,6);b=bpy.data.materials['flake'].node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=0
def fjet(kind='twin',canopy=True,fire=True):
    """today's fighters, nose at -y: twin (Su-30, MiG-29), delta (Tejas), bison (MiG-21), jag (Jaguar)"""
    K=Kit('fj');col=dict(twin=(.36,.40,.44),delta=(.33,.36,.39),bison=(.42,.45,.48),jag=(.17,.20,.17))[kind];b=dirty('fj'+kind,col,.45,.5);d=shade('fjdk',(.05,.055,.06),.55);g=shade('glass',(.02,.03,.045),.06,.3);hot=glow('burn',(1,.35,.08),5 if fire else .3)
    def tail(x,y,z,h,lean,c=2.6):K.wing((x,y,z),(x+lean,y+h*.75,z+h),c,c*.42,0,b,.07)
    def stab(x,y,z,w,c):
        for s in(-1,1):K.wing((s*x,y,z),(s*(x+w),y+w*.75,z-.05),c,c*.4,0,b,.07)
    def cockpit(y,z,l=1.,h=1.):
        if canopy:K.loft([(y-1.5*l,.05,.05,z),(y-.9*l,.33,.34*h,z+.08),(y,.40,.50*h,z+.12),(y+.9*l,.32,.36*h,z+.10),(y+1.7*l,.06,.08,z+.06)],g,20)
        else:
            K.loft([(y-1.5*l,.05,.05,z),(y-1.1*l,.27,.27*h,z+.05),(y-.78*l,.35,.36*h,z+.08)],g,20)
            for s in(-1,1):K.cyl(.035,(s*.40,y-.8*l,z+.10),(s*.40,y+1.0*l,z+.10),d,10)
            K.box((0,y+.62,z+.28),(.42,.16,.62),d,.05)
    if kind=='twin':
        K.loft([(-8.6,.04,.04,.15),(-8.0,.22,.22,.15),(-6.6,.52,.56,.25),(-4.6,.66,.80,.35),(-2.2,.78,.78,.35),(1,.95,.55,.30),(4,.60,.36,.30),(6.6,.12,.10,.30)],b);cockpit(-5.0,1.02,1.25,1.15)
        for s in(-1,1):
            K.loft([(-3.2,.44,.50,-.42,s*1.15),(-1,.50,.55,-.35,s*1.15),(3,.56,.56,-.15,s*1.15),(6.2,.50,.50,.0,s*1.15),(7.2,.40,.40,.0,s*1.15)],b,20,.8);K.box((s*1.15,-3.24,-.42),(.72,.06,.78),d);K.cyl(.33,(s*1.15,7.0,0),(s*1.15,7.24,0),hot,20)
            K.wing((s*.55,-5.0,.28),(s*1.9,-1.2,.22),4.8,1.5,0,b,.05);K.wing((s*1.4,-1.6,.18),(s*6.6,2.7,.08),5.2,1.5,0,b,.055);tail(s*1.75,3.3,.25,3.0,s*.35)
            for x in(3.0,4.6):K.cyl(.10,(s*x,.0,-.38),(s*x,3.1,-.38),b,10,.07);K.box((s*x,1.8,-.17),(.08,1.3,.32),b)
        stab(1.7,5.2,.0,2.3,2.2)
    elif kind=='delta':
        K.loft([(-6.6,.04,.04,.0),(-6.0,.22,.22,.0),(-4.7,.48,.52,.1),(-2.6,.62,.72,.15),(0,.70,.74,.10),(3.4,.60,.62,.10),(5.6,.48,.50,.10)],b);cockpit(-3.9,.62,1.,1.1);K.cyl(.38,(0,5.5,.1),(0,5.9,.1),d,20);K.cyl(.32,(0,5.85,.1),(0,5.95,.1),hot,20);tail(0,2.2,.6,2.7,0,3.2)
        for s in(-1,1):K.loft([(-3.0,.20,.40,-.10,s*.72),(-1,.28,.42,-.05,s*.70),(1.5,.15,.3,0,s*.6)],b,16);K.wing((s*.55,-2.7,.12),(s*4.1,3.2,.02),7.2,1.1,0,b,.04);K.cyl(.10,(s*2.6,.4,-.40),(s*2.6,3.4,-.40),b,10,.07);K.box((s*2.6,2.,-.2),(.08,1.2,.36),b)
    elif kind=='bison':
        K.cyl(.03,(0,-8.3,.12),(0,-6.6,.12),d,8);K.loft([(-7.2,.03,.03,.1),(-6.5,.30,.30,.1)],d);K.loft([(-6.6,.46,.46,.1),(-4.5,.58,.60,.12),(-2,.64,.70,.15),(2,.64,.68,.12),(5,.54,.56,.1),(6.3,.46,.46,.1)],b);cockpit(-3.9,.62,.95,.95);K.loft([(-2.6,.24,.24,.72),(0,.26,.26,.72),(3,.12,.12,.68)],b,16);K.cyl(.36,(0,6.2,.1),(0,6.45,.1),hot,20);tail(0,2.6,.6,2.5,0,3.0);stab(.45,4.4,.1,1.6,1.7)
        for s in(-1,1):K.wing((s*.5,-1.0,.05),(s*3.5,3.4,.0),5.0,.5,0,b,.05);K.cyl(.09,(s*2.2,.8,-.36),(s*2.2,3.4,-.36),b,10,.06);K.box((s*2.2,2.1,-.18),(.07,1.,.3),b)
    else:
        K.loft([(-8.0,.04,.04,-.1),(-7.2,.24,.20,-.08),(-5.4,.44,.54,.05),(-3.0,.52,.78,.15),(0,.80,.80,.10),(3,.82,.72,.10),(5.6,.62,.50,.20),(7.6,.16,.14,.32)],b);cockpit(-4.6,.72,1.,.95);tail(0,3.6,.7,2.6,0,3.0);stab(.6,5.4,.15,2.0,1.9)
        for s in(-1,1):K.loft([(-2.4,.24,.40,.18,s*.84),(0,.30,.46,.10,s*.80),(3,.32,.38,-.05,s*.55),(5.0,.30,.30,-.10,s*.42)],b,16,.8);K.box((s*.86,-2.42,.18),(.36,.05,.62),d);K.cyl(.24,(s*.42,4.9,-.10),(s*.42,5.15,-.12),hot,18);K.wing((s*.6,-.9,.78),(s*4.3,2.4,.55),3.4,1.3,0,b,.07);K.loft([(-1.0,.05,.05,.15,s*2.7),(-.2,.26,.26,.15,s*2.7),(2.2,.28,.28,.15,s*2.7),(3.8,.06,.06,.15,s*2.7)],b,14);K.box((s*2.7,1.3,.46),(.09,1.5,.30),b)
    for s in(-1,1):
        x,y,z=dict(twin=(3.9,1.9,.24),delta=(2.4,2.6,.20),bison=(2.1,2.7,.14),jag=(2.9,1.7,.80))[kind]
        for i,(r,c) in enumerate(((.42,(.85,.22,.03)),(.28,(.9,.9,.9)),(.14,(.02,.25,.04)))):K.add(mesh('rd',[(s*x+r*math.cos(t),y+r*math.sin(t),z+.012*i) for t in np.linspace(0,2*np.pi,24,endpoint=False)],[list(range(24))],shade('rd%d'%i,c,.5)))
    K.seat=dict(twin=(-5.0,1.02),delta=(-3.9,.62),bison=(-3.9,.62),jag=(-4.6,.72))[kind];return K
