"""Worlds other than snow: ground shape, ground look, far hills, plants and water. scene.py calls field(name) and build(scene)."""
import numpy as np,math
from noise3 import fbm
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
WATER=('sea','flood','valley')      # valley: a river between high mountains, no palms (Himalaya)
def field(e):
    """ground(x,y) near the action, peaks(x,y) = height added far away (metres)"""
    from scene import CFG;fx=CFG.get('flatx',0)      # flatx: level strip along y for runways, tanks and roads
    flat=lambda x,y,h,r=7.:h*ss(r,r*3.2,np.hypot(x,y))*(1 if not fx else ss(fx,fx*2.6,np.abs(x)))
    def desert(x,y,fine=True):
        w=x+9*fbm(x/60,y/60,0*x+3,3);d=np.clip(fbm(w/52,y/90,0*x+1.5,3,.4,True),0,1)**2.2
        return flat(x,y,7.5*d+1.2*fbm(x/25,y/25,0*x+4,3))+(.05*fbm(x/1.6,y/1.6,0*x+2,3) if fine else 0)
    def plain(x,y,fine=True):return flat(x,y,.9*fbm(x/50,y/50,0*x+4,3))+(.05*fbm(x/1.1,y/1.1,0*x+2,3) if fine else 0)
    def hills(x,y,fine=True):
        h=flat(x,y,5.5*fbm(x/70,y/70,0*x+1,4)+1.3*fbm(x/14,y/14,0*x+4,4),6.);return h+(.07*fbm(x/.9,y/.9,0*x+2,4) if fine else 0)
    def rock(x,y,fine=True):
        h=flat(x,y,6*fbm(x/55,y/55,0*x+1,4)+2.6*np.clip(fbm(x/13,y/13,0*x+7,4,.5,True),0,1)**1.5,5.);return h+(.16*np.abs(fbm(x/1.2,y/1.2,0*x+2,4)) if fine else 0)
    def city(x,y,fine=True):return 0*x+(.015*fbm(x/2.,y/2.,0*x+2,3) if fine else 0)
    def water(x,y,fine=True):return 0.*x
    def cliff(x,y,fine=True):      # steep hill face with a small ledge at the origin, valley 210 m below
        r=np.hypot(x,y);u=y+3.5*fbm(x/26,y/40,0*x+3,4);h=3.*np.clip(u,-70,62)+5*fbm(x/19,y/19,0*x+5,4)*ss(3,16,r)+1.5*np.abs(fbm(x/4.5,y/3,0*x+8,4))*ss(1.5,6,r);led=ss(1.55,.75,np.hypot(x/1.5,y));h=h*(1-led)+led*(.04*fbm(x*2,y*2,0*x,2));h=h+(.10*fbm(x/.7,y/.5,0*x+2,3)*ss(1.,3,r) if fine else 0)
        k=ss(90,325,r);return np.where(r>329,0,h*(1-k)-210*k)
    if e=='cliff':
        def cp(x,y):
            r=np.hypot(x,y);wx=x+90*fbm(x/500,y/500,0*x+9,3);return np.where(r>329,-210+ss(700,2600,r)*(60+420*np.clip(fbm(wx/900,y/900,0*x+2.7,5,.5,True),0,1)**1.3)+9*fbm(x/90,y/90,0*x+1,3),0)
        return cliff,cp
    G=dict(desert=desert,plain=plain,hills=hills,rock=rock,jungle=hills,city=city,sea=water,flood=water,valley=water)[e]
    amp=dict(desert=0,plain=0,hills=.75,rock=1.05,jungle=.30,city=0,sea=0,flood=.22,valley=.95)[e]
    def peaks(x,y):
        r=np.hypot(x,y);m=ss(90,900,r) if e!='valley' else ss(232,820,r)-.004      # valley: the slopes rise out of the water
        if not amp:return m*(26*np.clip(fbm(x/420,y/420,0*x+3,4,.45,True),0,1)**2 if e=='desert' else 0*x)
        valley=np.exp(-((x-60)/260.)**2)*ss(0,200,y)*.6;wx=x+90*fbm(x/500,y/500,0*x+9,3);wy=y+90*fbm(x/500,y/500,0*x+13,3)
        big=np.clip(fbm(wx/1500,wy/1500,0*x+2.7,4,.5,True),0,1);rid=np.clip(fbm(wx/520,wy/520,0*x+5.1,7,.46,True),0,1)
        return amp*m*(1-valley)*(50+560*big**1.3+330*rid*(.35+big)+130*fbm(x/900,y/900,0*x+.4,2))*(1+.45*ss(900,3000,r))
    return G,peaks
#            two ground colours, steep rock, far colour low / high, bump
LOOK=dict(desert=((.62,.43,.25),(.50,.33,.18),(.46,.30,.17),(.60,.42,.25),(.50,.35,.21),.10),plain=((.13,.15,.045),(.30,.23,.12),(.24,.18,.11),(.12,.15,.06),(.12,.15,.06),.05),
  hills=((.085,.125,.035),(.20,.17,.09),(.21,.18,.145),(.05,.085,.030),(.24,.22,.19),.07),rock=((.27,.235,.195),(.36,.31,.25),(.20,.18,.16),(.25,.215,.18),(.80,.83,.88),.22),
  cliff=((.36,.29,.215),(.20,.19,.10),(.33,.275,.215),(.050,.085,.028),(.10,.12,.05),.20),
  jungle=((.055,.075,.022),(.14,.095,.050),(.15,.11,.07),(.030,.060,.018),(.045,.080,.028),.06),city=((.23,.22,.21),(.30,.285,.265),(.3,.3,.3),(.2,.2,.2),(.2,.2,.2),.02),
  valley=((.1,.1,.05),(.1,.1,.05),(.2,.17,.14),(.045,.075,.030),(.21,.19,.16),.05),flood=((.1,.1,.05),(.1,.1,.05),(.2,.15,.1),(.030,.065,.020),(.060,.090,.035),.05),sea=((0,0,0),(0,0,0),(0,0,0),(0,0,0),(0,0,0),0))
def groundmat(M,name,a,b,steep,bump,size,dist):
    m=M.mat(name,a,.95);nt=m.node_tree;n=nt.nodes;L=nt.links;p=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');p.inputs['Specular IOR Level'].default_value=.15
    t1=M.lookup(n,L,g,size*7.3);t2=M.lookup(n,L,g,size,.4);t3=M.lookup(n,L,g,size*.21,.9)
    def mix(f,x,y):
        q=n.new('ShaderNodeMix');q.data_type='RGBA'
        if isinstance(f,float):q.inputs[0].default_value=f
        else:L.new(f,q.inputs[0])
        for i,v in((6,x),(7,y)):
            if isinstance(v,tuple):q.inputs[i].default_value=(*v,1)
            else:L.new(v,q.inputs[i])
        return q.outputs[2]
    def rng(o,lo,hi,c=0.,d=1.):
        q=n.new('ShaderNodeMapRange')
        for i,v in enumerate((lo,hi,c,d),1):q.inputs[i].default_value=v
        L.new(o,q.inputs[0]);return q.outputs[0]
    def math_(op,x,y):
        q=n.new('ShaderNodeMath');q.operation=op;L.new(x,q.inputs[0])
        if isinstance(y,float):q.inputs[1].default_value=y
        else:L.new(y,q.inputs[1])
        return q.outputs[0]
    k=math_('ADD',math_('MULTIPLY',t1.outputs[0],.6),math_('MULTIPLY',t2.outputs[0],.4));c=mix(rng(k,.42,.58),a,b);s=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0]);c=mix(rng(math_('ADD',s.outputs[2],math_('MULTIPLY',t2.outputs[0],.2)),.92,.80),c,steep)
    dk=n.new('ShaderNodeMix');dk.data_type='RGBA';dk.blend_type='MULTIPLY';dk.inputs[0].default_value=1;L.new(c,dk.inputs[6]);v=rng(t3.outputs[0],.2,.8,.62,1.25);cb=n.new('ShaderNodeCombineColor');[L.new(v,cb.inputs[i]) for i in range(3)];L.new(cb.outputs[0],dk.inputs[7]);L.new(dk.outputs[2],p.inputs['Base Color'])
    u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=bump;u.inputs['Strength'].default_value=.9;L.new(math_('ADD',t2.outputs[0],math_('MULTIPLY',t3.outputs[0],.35)),u.inputs['Height']);last=u
    if name=='desert':     # wind ripples
        mp=n.new('ShaderNodeMapping');L.new(g.outputs['Position'],mp.inputs[0]);w=n.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=2.1;w.inputs['Distortion'].default_value=5.5;w.inputs['Detail'].default_value=1.5;w.inputs['Detail Scale'].default_value=.6;L.new(mp.outputs[0],w.inputs['Vector']);r=n.new('ShaderNodeBump');r.inputs['Distance'].default_value=.028;r.inputs['Strength'].default_value=.7;L.new(w.outputs[1],r.inputs['Height']);L.new(u.outputs[0],r.inputs['Normal']);last=r
    L.new(last.outputs[0],p.inputs['Normal']);M.haze(m,dist);return m
def farmat(M,lo,hi,snowline):
    m=M.rockmat();m.name='farhill';nt=m.node_tree;n=nt.nodes;L=nt.links;p=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);t=M.lookup(n,L,g,300.,.2);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=260;L.new(t.outputs[0],a.inputs[0]);L.new(s.outputs[2],a.inputs[2])
    r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=snowline;r.inputs[2].default_value=snowline+150;L.new(a.outputs[0],r.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';L.new(r.outputs[0],x.inputs[0]);x.inputs[6].default_value=(*lo,1);x.inputs[7].default_value=(*hi,1);t2=M.lookup(n,L,g,60.,.6);d=n.new('ShaderNodeMix');d.data_type='RGBA';d.blend_type='MULTIPLY';d.inputs[0].default_value=.8;q=n.new('ShaderNodeMapRange');q.inputs[1].default_value=.25;q.inputs[2].default_value=.75;q.inputs[3].default_value=.45;q.inputs[4].default_value=1.4;L.new(t2.outputs[0],q.inputs[0]);cb=n.new('ShaderNodeCombineColor');[L.new(q.outputs[0],cb.inputs[i]) for i in range(3)];L.new(x.outputs[2],d.inputs[6]);L.new(cb.outputs[0],d.inputs[7])
    for l in list(p.inputs['Base Color'].links):L.remove(l)
    L.new(d.outputs[2],p.inputs['Base Color']);M.haze(m,3600);return m
# ---------------------------------------------------------------- plants: a few shapes, many copies
def leafmat(M,name,col,back=.35):
    m=M.mat(name,col,.6);p=m.node_tree.nodes['Principled BSDF'];n=m.node_tree.nodes;L=m.node_tree.links;p.inputs['Specular IOR Level'].default_value=.25
    oi=n.new('ShaderNodeObjectInfo');h=n.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*col,1);r=n.new('ShaderNodeMapRange');r.inputs[3].default_value=.6;r.inputs[4].default_value=1.35;L.new(oi.outputs['Random'],r.inputs[0]);L.new(r.outputs[0],h.inputs['Value']);r2=n.new('ShaderNodeMapRange');r2.inputs[3].default_value=.47;r2.inputs[4].default_value=.53;L.new(oi.outputs['Random'],r2.inputs[0]);L.new(r2.outputs[0],h.inputs['Hue']);L.new(h.outputs[0],p.inputs['Base Color']);M.haze(m,1500);return m
class Mesh:
    def __init__(s):s.v=[];s.f=[];s.m=[]
    def tube(s,pts,rad,k=7,mi=1):
        pts=np.array(pts,float);b=len(s.v)
        for i,p in enumerate(pts):
            d=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d)+1e-9;u=np.cross(d,(0.3,1,.1));u/=np.linalg.norm(u);w=np.cross(d,u);r=rad[i] if hasattr(rad,'__len__') else rad
            for j in range(k):a=2*math.pi*j/k;s.v.append(p+r*(u*math.cos(a)+w*math.sin(a)))
        for i in range(len(pts)-1):
            for j in range(k):s.f.append([b+i*k+j,b+i*k+(j+1)%k,b+(i+1)*k+(j+1)%k,b+(i+1)*k+j]);s.m.append(mi)
    def leaf(s,c,d,n,l,w,mi=0):
        c,d,n=[np.array(q,float) for q in(c,d,n)];t=np.cross(d,n);t/=np.linalg.norm(t)+1e-9;b=len(s.v);s.v+=[c,c+d*l*.45+t*w,c+d*l,c+d*l*.45-t*w];s.f.append([b,b+1,b+2,b+3]);s.m.append(mi)
    def make(s,M,name,mats):
        o=M.mesh(name,s.v,s.f,mats[0],smooth=False);me=o.data;[me.materials.append(q) for q in mats[1:]];me.polygons.foreach_set('material_index',s.m);M.bpy.data.objects.remove(o);return me
def unit(r):v=r.normal(size=3);return v/np.linalg.norm(v)
def broadleaf(M,r,mats,n=2600,flat=.75):
    """tree one metre high: branches with leaf clumps"""
    q=Mesh();tr=[(0,0,-.05)];[tr.append((tr[-1][0]+r.normal(0,.015),tr[-1][1]+r.normal(0,.015),z)) for z in(.12,.25,.38,.5)];q.tube(tr,[.032,.026,.022,.018,.012],8);C=[]
    for i in range(11):
        b=np.array(tr[r.integers(2,5)]);a=r.uniform(0,6.3);e=b+np.array([math.cos(a)*r.uniform(.12,.30),math.sin(a)*r.uniform(.12,.30),r.uniform(.12,.42)]);q.tube([b,(b+e)/2+r.normal(0,.02,3),e],[.012,.008,.004],5);C.append((e,r.uniform(.10,.17)))
    C.append((np.array([0,0,.80]),.17))
    for i in range(n):
        c,s=C[r.integers(len(C))];u=unit(r);u[2]*=flat;p=c+u*s*r.uniform(.55,1.05);d=unit(r)+u*.7;d/=np.linalg.norm(d);q.leaf(p,d,unit(r),r.uniform(.022,.042),r.uniform(.007,.013))
    return q.make(M,'tree',mats)
def palm(M,r,mats):
    q=Mesh();ln=r.normal(0,.07,2);tr=[(ln[0]*z*z,ln[1]*z*z,z-.02) for z in np.linspace(0,.80,9)];q.tube(tr,[.022]+[.014]*7+[.017],8);top=np.array(tr[-1])
    for i in range(19):
        a=i*2.4+r.normal(0,.1);up=r.uniform(-.25,1.0);dr=np.array([math.cos(a),math.sin(a),0]);P=[top+dr*.33*s+np.array([0,0,.20*up*s-.26*s*s*(1.1-.35*up)]) for s in np.linspace(0,1,9)];q.tube(P,[.004]*8+[.001],4,0)
        for j in range(1,9):
            for h in(0,.5):
                p=P[j]*(1-h)+P[j-1]*h;t=np.cross(dr,(0,0,1));L_=.105*math.sin(math.pi*min(1,(j-h)/9+.12))**.7
                for s in(-1,1):d=t*s*.85+dr*.45+np.array([0,0,-.45]);q.leaf(p,d/np.linalg.norm(d),(0,0,1),L_,.007)
    return q.make(M,'palm',mats)
def bush(M,r,mats,n=420,dry=False):
    q=Mesh()
    for i in range(14 if dry else 7):
        a=r.uniform(0,6.3);e=np.array([math.cos(a)*r.uniform(.2,.5),math.sin(a)*r.uniform(.2,.5),r.uniform(.35,.8)]);q.tube([(0,0,-.05),e*.5+r.normal(0,.04,3),e],[.014,.008,.003],4)
    for i in range(n):u=unit(r);u[2]=abs(u[2]);p=u*r.uniform(.25,.62)*np.array([1,1,1.15]);d=unit(r)+u;q.leaf(p,d/np.linalg.norm(d),unit(r),r.uniform(.05,.13)*(.5 if dry else 1),r.uniform(.014,.035)*(.4 if dry else 1))
    return q.make(M,'bush',mats)
def grass(M,r,mats,n=46,h=.30):
    q=Mesh()
    for i in range(n):
        a=r.uniform(0,6.3);c=np.array([r.normal(0,.13),r.normal(0,.13),-.02]);l=h*r.uniform(.5,1.2);d=np.array([math.cos(a)*.35,math.sin(a)*.35,1]);t=np.array([-math.sin(a),math.cos(a),0])*.0045;p1=c+d*l*.55;p2=c+np.array([d[0]*1.9,d[1]*1.9,.92])*l;b=len(q.v);q.v+=[c-t,c+t,p1+t*.8,p1-t*.8,p2];q.f+=[[b,b+1,b+2,b+3],[b+3,b+2,b+4]];q.m+=[0,0]
    return q.make(M,'grass',mats)
def stone(M,r,m):
    import bmesh;B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=3,radius=1);V=np.array([w.co for w in B.verts])
    for _ in range(8):d=unit(r);t=V@d;V-=np.maximum(t-r.uniform(.45,.75),0)[:,None]*d
    V+=.07*np.stack([fbm(V[:,0]*2.5+j*9,V[:,1]*2.5,V[:,2]*2.5,4) for j in range(3)],1)
    for w,c in zip(B.verts,V):w.co=c
    me=M.bpy.data.meshes.new('stone');B.to_mesh(me);me.materials.append(m);[setattr(p,'use_smooth',False) for p in me.polygons];return me
def scatter(M,meshes,n,size,keep,rmax=60,near=0.,sink=.03,seed=3,power=1.6,tilt=.05):
    """copies thinning out with distance; keep(x,y) = True where nothing may stand"""
    r=np.random.default_rng(seed);k=0;tries=0
    while k<n and tries<n*30:
        tries+=1;a=r.uniform(0,6.3);d=near+(rmax-near)*r.random()**power;x,y=d*math.cos(a),d*math.sin(a)
        if keep(x,y):continue
        o=M.bpy.data.objects.new('plant',meshes[r.integers(len(meshes))]);M.sc.collection.objects.link(o);s=r.uniform(*size);z=float(M.ground(np.array(x),np.array(y)))+(float(M.peaks(np.array(x),np.array(y))) if d>85 else 0);o.location=(x,y,z-sink*s);o.scale=(s*r.uniform(.85,1.15),s*r.uniform(.85,1.15),s);o.rotation_euler=(r.normal(0,tilt),r.normal(0,tilt),r.uniform(0,6.3));k+=1
def build(M):
    e=M.ENV;c=M.CFG;a,b,st,lo,hi,bp=LOOK[e];r=np.random.default_rng(11);R=c.get('clear',4.5);road=c.get('road',0)
    keep=lambda x,y:math.hypot(x,y)<R or (road and abs(x)<road) or (-c.get('lane',2.2)<x<c.get('lane',2.2) and -30<y<c.get('laney',12))
    if e in WATER:water(M,e)
    else:
        xs=M.spaced(.05,.021,420);v,q=M.cached('near_'+e+str(road if c.get('sink') else '')+'_%s'%c.get('flatx',0),lambda:M.grid(xs,xs,lambda x,y:M.ground(x,y)+M.peaks(x,y)-(1.8*ss(road-.3,road-.9,np.abs(x))*(y>-60) if c.get('sink') else 0)));M.fastmesh('ground',v,q,groundmat(M,e,a,b,st,bp,dict(desert=3.,city=5.).get(e,1.6),dict(desert=1500).get(e,2200)))
    if e!='sea':
        fm=farmat(M,lo,hi,dict(rock=560,hills=760,valley=620).get(e,5000)) if e not in('desert','plain','city') else groundmat(M,'far_'+e,a,b,st,1.,60.,1500 if e!='desert' else 1900)
        v,q=M.cached('far_'+e,lambda:M.ring(230 if e in('flood','valley') else 330,7000,300,1100));M.fastmesh('peaks',v,q,fm).visible_shadow=False
    bark=M.mat('bark',(.13,.09,.06),.9);tr=c.get('trees')
    if e in('jungle','hills','plain','flood','valley') and tr!=0:
        g1=leafmat(M,'leaf1',(.045,.105,.020));g2=leafmat(M,'leaf2',(.075,.120,.030));T=[broadleaf(M,r,[g1 if i%2 else g2,bark]) for i in range(4)]
        P=[palm(M,r,[g2,bark]) for _ in range(3)] if e in('flood','jungle') or c.get('palm') else []
        n,sz,rm=dict(jungle=(210,(9,17),75),hills=(150,(5,11),150),plain=(60,(6,11),170),flood=(170,(6,12),150),valley=(90,(6,11),150))[e];n=tr or n
        scatter(M,T,n,sz,(lambda x,y:keep(x,y) or math.hypot(x,y)<c.get('treer',dict(plain=30,hills=20,flood=22,valley=34,jungle=17).get(e,8))),rm,5,seed=4,power=dict(jungle=.9).get(e,.7))
        if P:scatter(M,P,n//3,(8,15),(lambda x,y:keep(x,y) or math.hypot(x,y)<c.get('treer',dict(flood=20,jungle=17).get(e,7))),rm,5,seed=9,power=.8)
    if e in('jungle','hills','plain') :
        g=leafmat(M,'grassm',dict(plain=(.17,.18,.05),hills=(.12,.17,.045),jungle=(.055,.115,.025))[e]);G=[grass(M,r,[g],h=dict(plain=.20,hills=.20,jungle=.36)[e]) for _ in range(5)];gk=lambda x,y:math.hypot(x,y)<c.get('gclear',1.2) or (road and abs(x)<road)
        scatter(M,G,c.get('grass',7000),(.6,1.5),gk,42,.5,seed=5,power=1.25)
    if e in('jungle','hills'):
        gb=leafmat(M,'bushm',(.050,.110,.024));B=[bush(M,r,[gb,bark]) for _ in range(4)];scatter(M,B,420 if e=='jungle' else 130,(.7,1.9),keep,55,3,seed=6,power=.9)
    if e=='cliff':gb=leafmat(M,'bushm',(.060,.110,.028));B=[bush(M,r,[gb,bark]) for _ in range(3)];scatter(M,B,150,(.5,1.4),lambda x,y:math.hypot(x,y)<4 or abs(x)<2.5 and y>0,75,4,seed=6,power=.9)
    if e=='desert':B=[bush(M,r,[leafmat(M,'scrub',(.16,.15,.07)),bark],260,True) for _ in range(3)];scatter(M,B,c.get('scrub',90),(.6,1.5),keep,110,7,seed=6,power=.8)
    if e in('rock','hills'):
        sm=groundmat(M,'stone',tuple(q*1.05 for q in LOOK['rock'][0]),LOOK['rock'][1],LOOK['rock'][2],.05,.8,2200);S_=[stone(M,r,sm) for _ in range(6)];scatter(M,S_,900 if e=='rock' else 160,(.08,.42),lambda x,y:math.hypot(x,y)<1.6,40,1.5,sink=.35,seed=7,power=1.1,tilt=2.);scatter(M,S_,70 if e=='rock' else 14,(.8,2.8),lambda x,y:keep(x,y) or math.hypot(x,y)<R+4,95,7,sink=.4,seed=8,power=.9,tilt=2.)
def water(M,e):
    """sea: real wave simulation; flood: slow brown water"""
    bpy=M.bpy;sea=e=='sea';m=M.mat('water',(.006,.030,.045) if sea else (.15,.105,.060),.07 if sea else .12);n=m.node_tree.nodes;L=m.node_tree.links;p=n['Principled BSDF'];p.inputs['IOR'].default_value=1.33;p.inputs['Specular IOR Level'].default_value=.6 if sea else .5
    H=M.CFG.get('wave',1.0)
    def tile(name,size,res,scale,rep,z,wind,chop,foam):
        me=bpy.data.meshes.new(name);me.materials.append(m);o=bpy.data.objects.new(name,me);M.sc.collection.objects.link(o);q=o.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.repeat_x=q.repeat_y=rep;q.spatial_size=size;q.size=1;q.resolution=q.viewport_resolution=res;q.wave_scale=scale;q.choppiness=chop;q.wind_velocity=wind;q.wave_alignment=.35;q.random_seed=3;q.wave_scale_min=.01
        if foam:q.use_foam=True;q.foam_layer_name='foam';q.foam_coverage=.05 if sea else 0
        sp=1.0 if sea else .45
        for f in(1,M.N):q.time=2+f/M.FPS*sp;q.keyframe_insert('time',frame=f)
        for fc in M.human.fcurves(o):
            for k in fc.keyframe_points:k.interpolation='LINEAR'
        s=size*rep/2;o.location=(-s,-s,z);return o
    if sea:o=tile('sea',130,16,1.5*H,5,-.0,11,.9,True)
    else:o=tile('sea',60,12,.10*H,7,0,5,.5,False)
    # small ripples, moving
    g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');L.new(g.outputs['Position'],mp.inputs[0]);v=mp.inputs['Location']
    for f in(1,M.N):v.default_value=(f/M.FPS*(.5 if sea else 1.3),f/M.FPS*(.35 if sea else -.4),f/M.FPS*.35);v.keyframe_insert('default_value',frame=f)
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2 if sea else 1.5;t.inputs['Detail'].default_value=4;t.inputs['Distortion'].default_value=.6;L.new(mp.outputs[0],t.inputs['Vector']);u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=.10 if sea else .07;u.inputs['Strength'].default_value=.55;L.new(t.outputs[0],u.inputs['Height']);L.new(u.outputs[0],p.inputs['Normal'])
    if sea:
        a=n.new('ShaderNodeAttribute');a.attribute_name='foam';k=n.new('ShaderNodeMath');k.operation='MULTIPLY';fr=n.new('ShaderNodeMapRange');fr.inputs[1].default_value=.10;fr.inputs[2].default_value=.32;L.new(a.outputs['Fac'],fr.inputs[0]);L.new(fr.outputs[0],k.inputs[0]);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.;nz.inputs['Detail'].default_value=5;L.new(g.outputs['Position'],nz.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.62;L.new(nz.outputs[0],r.inputs[0]);L.new(r.outputs[0],k.inputs[1]);cl=n.new('ShaderNodeClamp');L.new(k.outputs[0],cl.inputs[0])
        x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.006,.030,.045,1);x.inputs[7].default_value=(.75,.80,.82,1);L.new(cl.outputs[0],x.inputs[0]);L.new(x.outputs[2],p.inputs['Base Color']);w=n.new('ShaderNodeMapRange');w.inputs[3].default_value=.07;w.inputs[4].default_value=.7;L.new(cl.outputs[0],w.inputs[0]);L.new(w.outputs[0],p.inputs['Roughness'])
    M.haze(m,2600 if sea else 1300)
    s=650 if sea else 420;R=9000;m=M.mat('waterfar',(.030,.060,.080) if sea else (.13,.105,.075),.6);m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.12;M.haze(m,2600 if sea else 1300);q=M.mesh('waterfar',[(x*k,y*k,-.4) for k in(s/2-6,R) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],m,smooth=False)
