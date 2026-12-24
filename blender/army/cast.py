"""Generic soldier acting: every pose is a function of time returning targets in the actor's own space (x left, -y forward, z up)."""
from scene import *
from mathutils import Quaternion
ident=lambda t:Matrix.Identity(4)
class Man:
    def __init__(M,pose,root,cloth=False,step=2,frames=None,curl=1.0,**kw):
        """pose(t)->dict; root(t)->4x4 world matrix of the actor's feet"""
        M.S=S=human.Soldier(cloth=cloth,**kw);M.rig=rig=S.rig;M.pose=pose;M.root=root;pb=rig.pose.bones;M.t={k:empty(k) for k in('hl','hr','fl','fr','el','er','kl','kr')}
        for b in pb:b.rotation_mode='QUATERNION'
        for s,h,f,e,k in(('Left','hl','fl','el','kl'),('Right','hr','fr','er','kr')):
            for bone,tg,pole in((s+'ForeArm',h,e),(s+'Leg',f,k)):
                c=pb[P+bone].constraints.new('IK');c.target=M.t[tg];c.pole_target=M.t[pole];c.chain_count=2;c.pole_angle=Actor.pole(M,bone);c.iterations=50
            for bone,tg in((s+'Hand',h),(s+'Foot',f)):
                c=pb[P+bone].constraints.new('COPY_ROTATION');c.target=M.t[tg]
        Actor.fingers(M)
        if curl!=1:
            for b in pb:
                if any(q in b.name for q in('Index','Middle','Ring','Pinky','Thumb')): b.rotation_quaternion=Quaternion().slerp(b.rotation_quaternion,curl)
        M.tools=[]
        for f in range((1-PRE if cloth is True else -1),(frames or N)+3,step): M.key(f)
    def key(M,f):
        S=M.S;rig=M.rig;b=float(ss(1-PRE,1-PRE+22,f)) if S.cloth_live else 1.0;t=max(f-1,0)/FPS;K=dict(hip=(0,0,0),lean=0,twist=0,roll=0,head=(0,0),hands={},feet={},side=0);K.update(M.pose(t));A=M.root(t);R=A.to_3x3()
        W=lambda p:A@Vector(p);rad=math.radians;lean,tw,ro=rad(K['lean'])*b,rad(K['twist'])*b,rad(K['roll'])*b
        X=lambda a:Matrix.Rotation(a,3,'X');Z=lambda a:Matrix.Rotation(a,3,'Z');Y=lambda a:Matrix.Rotation(a,3,'Y')
        rest=S.rest[P+'Hips'];hp=rest.translation;hip=np.array(K['hip'],float)*b
        pelv=R@Z(tw*.25)@Y(ro)@X(lean*.45);m=(pelv@rest.to_3x3()).to_4x4();m.translation=W((hip[0],hip[1]+.10*math.sin(lean),hp.z+hip[2]))
        pb=rig.pose.bones;h=pb[P+'Hips'];h.matrix_basis=rest.inverted()@m
        for q in('location','rotation_quaternion'):h.keyframe_insert(q,frame=f)
        def rot(bone,m3):
            r=S.rest[P+bone].to_3x3();q=pb[P+bone];q.rotation_quaternion=(r.inverted()@m3@r).to_quaternion();q.keyframe_insert('rotation_quaternion',frame=f)
        for n,a,w in(('Spine',.18,.2),('Spine1',.2,.25),('Spine2',.17,.3)):rot(n,Z(tw*w)@X(lean*a))
        hd=[rad(q)*b for q in K['head']];rot('Neck',X(hd[0]*.4)@Z(hd[1]*.4));rot('Head',X(hd[0]*.6)@Z(hd[1]*.6))
        for s,k,sg in(('Left','l',1),('Right','r',-1)):
            hr=S.rest[P+s+'Hand'];T=M.t['h'+k];g=K['hands'].get(k)
            p0=np.array((sg*.27,-.06+hip[1],.83+hip[2]));fd,nn=(sg*.05,-.15,-1),(-sg,0.,-.05)
            if g is not None: p0=np.array(g[0],float);fd,nn=g[1],g[2]
            Q=S.bonemat(s+'Hand',Vector(fd).normalized(),Vector(nn).normalized(),getattr(M,'fd'+s),getattr(M,'pal'+s))
            p=p0*b+np.array(hr.translation)*(1-b);T.location=W(p);T.rotation_quaternion=(R@hr.to_3x3()).to_quaternion().slerp((R@Q).to_quaternion(),b);el=(K.get('elbow') or {}).get(k,(sg*.75,.55,.75));M.t['e'+k].location=W(el)
            fr=S.rest[P+s+'Foot'];q=K['feet'].get(k,(sg*.11,0,0,0,0));T2=M.t['f'+k];T2.location=W((q[0]*b+fr.translation.x*(1-b),fr.translation.y+q[1]*b,fr.translation.z+q[2]*b));T2.rotation_quaternion=(R@Z(sg*rad(12)*b+rad(q[4]))@X(rad(q[3])*b)@fr.to_3x3()).to_quaternion()
            kn=(K.get('knee') or {}).get(k,(sg*.30,-2.2,.6));M.t['k'+k].location=W(kn)
            for o in(T,T2):o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
            for o in(M.t['e'+k],M.t['k'+k]):o.keyframe_insert('location',frame=f)
def held(obj,fn,frames=None,step=2):
    obj.rotation_mode='QUATERNION';prev=None
    for f in range(-1,(frames or N)+3,step):
        m=fn(max(f-1,0)/FPS);q=m.to_quaternion()
        if prev and q.dot(prev)<0:q.negate()
        prev=q;obj.location=m.translation;obj.rotation_quaternion=q;obj.keyframe_insert('location',frame=f);obj.keyframe_insert('rotation_quaternion',frame=f)
gz=lambda x,y:float(ground(np.array(float(x)),np.array(float(y))))
def still(x,y,yaw,dz=0): m=Matrix.Translation((x,y,gz(x,y)+dz))@Matrix.Rotation(math.radians(yaw),4,'Z');return lambda t:m
def march(x,y,yaw,v,t0=0):
    a=math.radians(yaw);d=(math.sin(a),-math.cos(a))
    def r(t):
        px,py=x+d[0]*v*t,y+d[1]*v*t;z=np.mean([gz(px+i*.35*d[0],py+i*.35*d[1]) for i in(-1,0,1)]);return Matrix.Translation((px,py,z))@Matrix.Rotation(a,4,'Z')
    return r
def walk(v=1.0,T=1.15,ph=0,lean=12,hands=None,swing=1,head=(-6,0)):
    s=v*T
    def pose(t):
        u=(t/T+ph)%1;F={}
        for k,sg,o in(('l',1,0),('r',-1,.5)):
            p=(u+o)%1
            if p<.62: y=-s*(.31-p);z=.0;pit=max(0,(p-.45)/.17)*28;z=.045*max(0,(p-.45)/.17)
            else:
                q=(p-.62)/.38;e=q*q*(3-2*q);y=s*(.31-.62*e);z=.045*(1-q)+.15*math.sin(math.pi*q);pit=28*(1-q)-14*math.sin(math.pi*q*q)
            F[k]=(sg*.10,y,z,pit,0)
        H=hands(t) if hands else {}
        if not hands:
            for k,sg,o in(('l',1,.5),('r',-1,0)):
                a=math.sin(2*math.pi*(u+o)+.6)*swing;H[k]=((sg*.30,-.10-.20*a,.86+.05*abs(a)),(sg*.05,-.35-.3*a,-1),(-sg,0,0))
        return dict(hip=(.02*math.sin(2*math.pi*u),0,-.055+.022*math.cos(4*math.pi*u)),lean=lean,twist=7*math.sin(2*math.pi*u)*swing,roll=2*math.cos(2*math.pi*u),feet=F,hands=H,head=head)
    return pose
# ---- props
def cyl(r,a,b,m,v=14,r2=None,name='cyl'):
    a,b=Vector(a),Vector(b);d=b-a;q=d.to_track_quat('Z','Y').to_matrix();vs=[];fs=[]
    for j in range(v):
        t=2*math.pi*j/v;c=Vector((math.cos(t),math.sin(t),0));vs+= [tuple(a+q@(c*r)),tuple(b+q@(c*(r2 if r2 is not None else r)))]
    for j in range(v):k=(j+1)%v;fs.append([j*2,k*2,k*2+1,j*2+1])
    fs+=[[j*2 for j in range(v)][::-1],[j*2+1 for j in range(v)]];o=mesh(name,vs,fs,m)
    try:o.data.set_sharp_from_angle(angle=.7)
    except Exception:pass
    return o
def join(obs,name):
    e=empty(name)
    for o in obs:o.parent=e
    return e
def flag(x,y,z,h=4.2,w=1.8,wind=1.0,yaw=0):
    pole=cyl(.022,(x,y,z-.4),(x,y,z+h),mat('pole',(.6,.61,.63),.35,1));cap_=cyl(.05,(x,y,z+h),(x,y,z+h+.06),steel);nx,ny=46,30;H=w*2/3
    vs=[(i/(nx-1)*w,0,-j/(ny-1)*H) for j in range(ny) for i in range(nx)];fs=[[j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i] for j in range(ny-1) for i in range(nx-1)]
    m=mat('tiranga',rough=.7);nt=m.node_tree;n=nt.nodes;L=nt.links;at=n.new('ShaderNodeAttribute');at.attribute_name='rest';se=n.new('ShaderNodeSeparateXYZ');L.new(at.outputs['Vector'],se.inputs[0])
    im=bpy.data.images.new('tir',900,600);yy,xx=np.mgrid[0:600,0:900];px=np.ones((600,900,4),np.float32);px[yy>=400]=(.95,.34,.05,1);px[(yy<400)&(yy>=200)]=(.95,.95,.95,1);px[yy<200]=(.015,.25,.035,1)
    dx,dy=xx-450,yy-300;r=np.hypot(dx,dy);an=np.arctan2(dy,dx);ch=((r<92)&(r>82))|(r<16)|((r<84)&(np.abs(((an*24/(2*np.pi)+.5)%1)-.5)*r*2*np.pi/24<1.9*(1.4-r/110)));px[ch]=(.0,.0,.25,1);im.pixels.foreach_set(px.ravel());im.pack()
    t=n.new('ShaderNodeTexImage');t.image=im;c=n.new('ShaderNodeMapping');c.inputs['Scale'].default_value=(1/w,1,1/H);c.inputs['Location'].default_value=(0,0,1);L.new(at.outputs['Vector'],c.inputs[0]);s2=n.new('ShaderNodeSeparateXYZ');L.new(c.outputs[0],s2.inputs[0]);co_=n.new('ShaderNodeCombineXYZ');L.new(s2.outputs[0],co_.inputs[0]);L.new(s2.outputs[2],co_.inputs[1]);L.new(co_.outputs[0],t.inputs[0]);L.new(t.outputs[0],n['Principled BSDF'].inputs['Base Color'])
    b=n['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=0
    o=mesh('tiranga',vs,fs,m);o.location=(x+.02,y,z+h-.08);o.rotation_euler=(0,0,yaw);o.shape_key_add(name='b');base=np.array(vs);V=[]
    K=24    # looping flutter, 24 shapes
    for k in range(K):
        ph=2*math.pi*k/K;u=base[:,0]/w;a=u**.8*wind;q=base.copy();q[:,1]=a*(.17*np.sin(7.5*u-ph+base[:,2]*1.3)+.07*np.sin(14*u-2*ph+base[:,2]*3.1));q[:,2]+=a*(.05*np.sin(6*u-ph))-.10*u**2;q[:,0]*=1-.05*wind;sk=o.shape_key_add(name=f'k{k}',from_mix=False);sk.data.foreach_set('co',q.astype(np.float32).ravel());V.append(sk)
    per=1.15;n_=int(N/FPS/per*K)+3
    for s in range(-1,n_):
        f=1+s*per*FPS/K;sk=V[s%K]
        for ff,val in((f-per*FPS/K,0),(f,1),(f+per*FPS/K,0)): sk.value=val;sk.keyframe_insert('value',frame=ff)
    for fc in human.fcurves(o.data.shape_keys):
        for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    return o
def snowfall(count=2600,box=9,center=(0,0,3),vel=(-2.6,.6,-.15),size=(.004,.011),seed=1,h=8,sec=None):
    """drifting flakes that wrap by tiling copies along the wind"""
    flk=bpy.data.materials.get('flake') or mat('flake',(1,1,1),.6);flk.cycles.emission_sampling='NONE';b=flk.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.8,.9,1,1);b.inputs['Emission Strength'].default_value=CFG.get('flake',.25)
    r2=np.random.default_rng(seed);t=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])/1.7;pos=np.c_[r2.uniform(-box,box,count),r2.uniform(-box,box,count),r2.uniform(-h/2,h/2,count)];sz=r2.uniform(*size,count)
    v=(pos[:,None]+t[None]*sz[:,None,None]).reshape(-1,3);i=np.arange(count)[:,None]*4;q=np.concatenate([i+np.array([[0,1,2]]),i+np.array([[0,3,1]]),i+np.array([[0,2,3]]),i+np.array([[1,3,2]])]);o0=fastmesh('flakes',v,q,flk);T=N/FPS;L=abs(vel[0])*T;copies=int(math.ceil(L/(2*box)))+1;sg=-1 if vel[0]>0 else 1
    for c in range(copies):
        o=o0 if c==0 else bpy.data.objects.new('flakes',o0.data)
        if c:sc.collection.objects.link(o)
        for f,u in((1,0),(N,1)):o.location=(center[0]+sg*c*2*box+vel[0]*T*u,center[1]+vel[1]*T*(u-.5),center[2]+vel[2]*T*(u-.5));o.keyframe_insert('location',frame=f)
        for fc in human.fcurves(o):
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
# ---- light
def sky(kind='day'):
    P_={'day':((.56,.68,.84),(.27,.45,.72),(.045,.13,.36),(.8,.85,.92),.75,(-.70,-.18,.52),4.6,(1,.90,.76)),
        'dawn':((.95,.55,.32),(.42,.42,.58),(.06,.12,.32),(1,.62,.42),.55,(-.72,.10,.40),4.0,(1,.62,.34)),
        'blue':((.16,.25,.42),(.08,.15,.32),(.02,.05,.15),(.25,.33,.48),.42,(-.55,.55,.30),.55,(.6,.75,1)),
        'night':((.045,.075,.14),(.020,.038,.085),(.004,.010,.028),(.05,.075,.12),.55,(-.50,-.22,.60),.75,(.62,.76,1)),
        'dusty':((.86,.74,.56),(.62,.66,.70),(.16,.30,.52),(.92,.88,.80),.72,(-.62,-.30,.55),4.4,(1,.88,.70)),
        'rain':((.50,.54,.57),(.42,.46,.50),(.30,.34,.39),(.58,.61,.64),.62,(-.4,-.3,.8),.5,(.9,.95,1)),
        'storm':((.55,.60,.66),(.50,.55,.62),(.42,.48,.56),(.62,.66,.72),.62,(-.60,-.2,.6),.8,(.9,.95,1))}[kind]
    w=bpy.data.worlds.new('w');sc.world=w;nt=w.node_tree
    if nt is None:w.use_nodes=True;nt=w.node_tree
    n=nt.nodes;L=nt.links;bg=n['Background'];g=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],s.inputs[0]);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=0;e[0].color=(*P_[0],1);e[1].position=.6;e[1].color=(*P_[2],1);x=e.new(.16);x.color=(*P_[1],1);L.new(s.outputs[2],r.inputs[0])
    c=n.new('ShaderNodeTexNoise');c.inputs['Scale'].default_value=2.2;c.inputs['Detail'].default_value=7;c.inputs['Distortion'].default_value=.5;mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1.6,5);L.new(g.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],c.inputs['Vector'])
    cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.50;cr.color_ramp.elements[1].position=.78;L.new(c.outputs[0],cr.inputs[0]);m=n.new('ShaderNodeMix');m.data_type='RGBA';L.new(cr.outputs[0],m.inputs[0]);L.new(r.outputs[0],m.inputs[6]);m.inputs[7].default_value=(*P_[3],1);out=m.outputs[2]
    if kind=='night':
        v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=210;L.new(g.outputs['Generated'],v.inputs['Vector']);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=.05;k.inputs[2].default_value=.0;k.inputs[3].default_value=0;k.inputs[4].default_value=1.3;L.new(v.outputs[0],k.inputs[0]);a=n.new('ShaderNodeMix');a.data_type='RGBA';a.blend_type='ADD';a.inputs[0].default_value=1;L.new(out,a.inputs[6]);L.new(k.outputs[0],a.inputs[7]);out=a.outputs[2]
    L.new(out,bg.inputs[0]);bg.inputs[1].default_value=P_[4]
    l=bpy.data.lights.new('sun','SUN');l.energy=P_[6];l.angle=.012 if kind in('day','dawn','dusty') else .12;l.color=P_[7];o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o);o.rotation_euler=Vector(P_[5]).to_track_quat('Z','Y').to_euler()
    hz={'day':(HAZE,.75),'dawn':((.74,.60,.58),.55),'blue':((.10,.17,.30),.5),'night':((.018,.034,.07),.5),'storm':((.56,.60,.66),.62),'dusty':((.80,.68,.52),.62),'rain':((.47,.51,.54),.60)}[kind];HZ[:]=hz
    for k in[m.name for m in bpy.data.materials if m.get('hz')]:
        for q in bpy.data.materials[k].node_tree.nodes:
            if q.type=='EMISSION':q.inputs[0].default_value=(*hz[0],1);q.inputs[1].default_value=hz[1]
            if q.type=='MATH' and q.operation=='DIVIDE' and kind=='storm':q.inputs[1].default_value=-14 if k!='peak' else -30
            if q.type=='MATH' and q.operation=='DIVIDE' and kind=='rain':q.inputs[1].default_value=max(q.inputs[1].default_value,-420)
    return o
def lamp(loc,e,col=(1,.85,.6),size=.05,typ='POINT',parent=None,rot=None,angle=.7):
    l=bpy.data.lights.new('lamp',typ);l.energy=e;l.color=col;l.shadow_soft_size=size
    if typ=='SPOT':l.spot_size=angle;l.spot_blend=.5
    o=bpy.data.objects.new('lamp',l);sc.collection.objects.link(o);o.location=loc
    if rot:o.rotation_euler=rot
    if parent:o.parent=parent
    return o
# ---- FPV drone camera
LENS_={}
def drone(keys,lens=20,shake=.016,bankk=.028,floor=.55,maxbank=.45,clip=None):
    """keys: (seconds, position, look-at[, extra roll])"""
    T=np.array([k[0] for k in keys],float);cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_mode='QUATERNION';cam.lens=lens*LENS_.get('k',1.3);cam.sensor_fit='HORIZONTAL';cam.sensor_width=20;cam.clip_end=30000;cam.clip_start=.03
    def sp(j,t):
        A=np.array([k[j] for k in keys],float);t=float(np.clip(t,T[0],T[-1]));i=int(np.clip(np.searchsorted(T,t)-1,0,len(T)-2));d=np.gradient(A,T,axis=0) if len(T)>2 else np.repeat((A[1:]-A[:1])/(T[1]-T[0]),2,0);h=T[i+1]-T[i];u=(t-T[i])/h
        return (2*u**3-3*u**2+1)*A[i]+(u**3-2*u**2+u)*h*d[i]+(-2*u**3+3*u**2)*A[i+1]+(u**3-u**2)*h*d[i+1]
    pv=None
    for f in range(0,N+2):
        t=max(f-1,0)/FPS;p=sp(1,t);q=sp(2,t);a=(sp(1,t+.08)-2*p+sp(1,t-.08))/.0064 if T[0]+.08<t<T[-1]-.08 else np.zeros(3)
        if floor is not None:p[2]=max(p[2],float(ground(np.array(p[0]),np.array(p[1])))+(float(peaks(np.array(p[0]),np.array(p[1]))) if np.hypot(*p[:2])>100 else 0)+floor)
        rq=Vector(q-p).to_track_quat('-Z','Y');bank=float(np.clip(-np.dot(a,rq@Vector((1,0,0)))*bankk,-maxbank,maxbank));j=np.array([float(fbm(np.array(t*2.1),np.array(k*7.),np.array(.5),3)) for k in range(3)])*shake
        r=rq@Euler((j[0],j[1],bank+j[2])).to_quaternion()
        if pv and r.dot(pv)<0:r.negate()
        pv=r;co.location=p;co.rotation_quaternion=r;co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_quaternion',frame=f)
    K=np.array([sp(1,t) for t in np.arange(0,T[-1]+.01,.04)])   # clear ice blocks the drone would fly into
    for o in bpy.data.objects:
        if o.data and o.data.name.startswith('blk') and np.linalg.norm(K-np.array(o.location),axis=1).min()<1.6+1.3*max(o.scale):o.hide_render=True
    return co
def glide(keys,lens=20,shake=.016,floor=.55,maxbank=.45,base=None,live=False,rate=.30):
    """calm drone move for the daily stories. keys as in drone(), but they only describe the route: the part next to the subject is flown at one steady speed,
    as much of it as fits (rate = how fast the picture may change per second). base(t) = what the camera travels with; live = keys follow something fast, so their timing stays"""
    T=np.array([k[0] for k in keys],float);b=(lambda t:np.array(base(t),float)) if base else (lambda t:np.zeros(3));cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_mode='QUATERNION'
    cam.lens=lens*LENS_.get('k',1.3);cam.sensor_fit='HORIZONTAL';cam.sensor_width=20;cam.clip_end=30000;cam.clip_start=.03
    P,Q=(np.array([np.array(k[j],float)-b(k[0]) for k in keys]) for j in(1,2));low=lambda p:float(ground(np.array(p[0]),np.array(p[1])))+(float(peaks(np.array(p[0]),np.array(p[1]))) if np.hypot(*p[:2])>100 else 0)
    def soft(A,s):      # rounds every corner; the ends go on straight
        n=int(s*3)+1;a=np.vstack([A[0]-(A[1]-A[0])*np.arange(n,0,-1)[:,None],A,A[-1]+(A[-1]-A[-2])*np.arange(1,n+1)[:,None]]);w=np.exp(-.5*(np.arange(-n,n+1)/s)**2);w/=w.sum();return np.stack([np.convolve(a[:,i],w,'valid') for i in range(A.shape[1])],1)
    F=np.arange(N+2);tf=np.maximum(F-1,0)/FPS
    if live:p=np.stack([np.interp(tf,T,P[:,i]) for i in range(3)],1);q=np.stack([np.interp(tf,T,Q[:,i]) for i in range(3)],1)
    else:
        u=np.linspace(T[0],T[-1],600);p=soft(np.stack([np.interp(u,T,P[:,i]) for i in range(3)],1),45);q=soft(np.stack([np.interp(u,T,Q[:,i]) for i in range(3)],1),45)
        v=q-p;r=np.linalg.norm(v,axis=1);n=v/r[:,None];h=p[:,2]-np.array([low(x) if base is None else 0 for x in p]);near=np.minimum(r,2.5*np.maximum(h,.4)+2.5) if floor is not None else r      # ground close below runs past faster than the subject
        dc=np.linalg.norm(np.diff(p,axis=0),axis=1)/((near[1:]+near[:-1])/2)+np.arccos(np.clip((n[1:]*n[:-1]).sum(1),-1,1));c=np.r_[0,np.cumsum(dc)];B=rate*N/FPS
        if c[-1]>B:e=min(c[-1],max(B,c[int(np.argmin(r))]+.25*B));g=np.linspace(e-B,e,len(F))      # arrive at the subject and drift a little past it
        else:g=np.linspace(0,c[-1],len(F))
        p=np.stack([np.interp(g,c,p[:,i]) for i in range(3)],1);q=np.stack([np.interp(g,c,q[:,i]) for i in range(3)],1)
    O=np.array([b(t) for t in tf]);p=p+O;q=q+O
    if floor is not None:p[:,2]=np.maximum(p[:,2],[low(x)+floor for x in p])
    p=soft(p,7);q=soft(q,7 if not live else 3);r=np.linalg.norm(q-p,axis=1)[:,None];n=(q-p)/r;m=n;w=6
    while w<4*len(F) and np.degrees(np.arccos(np.clip((m[1:]*m[:-1]).sum(1),-1,1))).max()*FPS>24:m=soft(n,w);m/=np.linalg.norm(m,axis=1)[:,None];w*=1.35      # a jet flashes past: the camera turns early and calmly instead of whipping after it
    q=p+m*r;a=soft(np.gradient(np.gradient(p-O,axis=0),axis=0)*FPS*FPS,10);pv=None
    for f in F:
        t=tf[f];rq=Vector(q[f]-p[f]).to_track_quat('-Z','Y');bank=float(np.clip(-np.dot(a[f],rq@Vector((1,0,0)))*.02,-.07,.07));j=np.array([float(fbm(np.array(t*.5),np.array(k*7.),np.array(.5),2)) for k in range(3)])*shake*.3
        r=rq@Euler((j[0],j[1],bank+j[2])).to_quaternion()
        if pv and r.dot(pv)<0:r.negate()
        pv=r;co.location=p[f];co.rotation_quaternion=r;co.keyframe_insert('location',frame=int(f));co.keyframe_insert('rotation_quaternion',frame=int(f))
    return co
def finish(exposure=-.12):
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=24;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.use_light_tree=False;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    sc.render.use_persistent_data=True;sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45;sc.render.resolution_x=1080;sc.render.resolution_y=1920;sc.render.resolution_percentage=100
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exposure;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94
