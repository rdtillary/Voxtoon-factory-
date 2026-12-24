import bpy,sys,os,math,time,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector,Matrix,Euler
from noise3 import fbm,perlin
FPS=30;N=int(os.environ.get('NF',210))
bpy.ops.wm.read_factory_settings(use_empty=True)
import addon_utils;addon_utils.enable('cycles')
import human
from human import mat,mesh,P
sc=bpy.context.scene;sc.render.fps=FPS;sc.frame_start=1;sc.frame_end=N
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------- terrain: glacier shelf with avalanche debris + rescue pit, ringed by peaks
PIT=(0.,0.)
CFG=dict(pit=True,debris=True,build=True,blocks=750)
CFG.update(__import__('json').loads(os.environ.get('CFG','{}')))
def ground(x,y,fine=True):
    r=np.hypot(x,y)
    h=2.2*fbm(x/60,y/60,0*x+1,4)+.5*fbm(x/11,y/11,0*x+4,4)
    deb=ss(-60,-15,y)*0+ss(46,16,np.hypot(x*.8,y-9))      # debris tongue behind the pit
    deb=deb*CFG['debris']
    h=h+deb*(1.0*np.abs(fbm(x/4.2,y/4.2,0*x+8,4))*2.2+ .35*np.abs(fbm(x/1.1,y/1.1,0*x+2,3)))
    h=h+deb*ss(3,20,y)*2.6
    flat=ss(9,4.2,np.hypot(x,y))                         # trampled work area
    h=h*(1-flat)+flat*(.10*fbm(x/1.3,y/1.3,0*x+3,3))
    e=np.hypot(x/1.9,(y)/1.25);hole=ss(1.12,.86,e+.10*fbm(x*1.4,y*1.4,0*x+6,3))*CFG['pit']
    h=h-hole*(.62+.45*ss(-1.2,1.0,y)+.16*fbm(x*2,y*2,0*x,3))
    ring=np.exp(-((np.hypot((x)/2.6,y/2.0)-1.25)/.22)**2)*ss(-.2,.6,y/2.0+.1)*CFG['pit']   # spoil heap behind
    h=h+ring*(.75+.5*fbm(x*1.6,y*1.6,0*x+5,3))
    if fine: h=h+.035*fbm(x*3.2,y*3.2,0*x+2,3)*(1+deb)
    return h
def peaks(x,y):
    r=np.hypot(x,y);m=ss(110,1100,r)
    valley=np.exp(-((x-90)/300.)**2)*ss(0,200,y)*.5
    wx=x+90*fbm(x/500,y/500,0*x+9,3);wy=y+90*fbm(x/500,y/500,0*x+13,3)
    big=np.clip(fbm(wx/1500,wy/1500,0*x+2.7,4,.5,True),0,1);rid=np.clip(fbm(wx/520,wy/520,0*x+5.1,8,.46,True),0,1)
    s=fbm(x/900,y/900,0*x+.4,2)
    return m*(1-valley)*(60+640*big**1.3+330*rid*(.35+big)+150*s)*(1+.55*ss(900,3000,r))
ENV=CFG.get('env')      # other worlds than snow: env.py brings its own ground, far hills and plants
if ENV:
    import env;ground,peaks=env.field(ENV);CFG['build']=False
def grid(xs,ys,f):
    X,Y=np.meshgrid(xs,ys);Z=f(X,Y);v=np.stack([X,Y,Z],-1).reshape(-1,3);nx=len(xs);ny=len(ys)
    i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel();q=np.stack([i,i+1,i+nx+1,i+nx],1);return v,q
def fastmesh(name,v,q,m):
    me=bpy.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel())
    me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.astype(np.int32).ravel());me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype=np.int32))
    me.update(calc_edges=True);me.validate();me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));me.materials.append(m)
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);return o
def spaced(d0,k,R):
    a=[0.]
    while a[-1]<R:a.append(a[-1]+d0+k*a[-1])
    a=np.array(a);return np.concatenate([-a[:0:-1],a])
HAZE=(.50,.62,.80);HZ=[HAZE,.75]
def haze(m,dist,strength=.75):
    m['hz']=1
    m.cycles.emission_sampling='NONE'   # else a million triangles become lamps
    nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];out=[q for q in n if q.type=='OUTPUT_MATERIAL'][0]
    cd=n.new('ShaderNodeCameraData');d=n.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=-dist;L.new(cd.outputs['View Distance'],d.inputs[0])
    e=n.new('ShaderNodeMath');e.operation='EXPONENT';L.new(d.outputs[0],e.inputs[0]);s=n.new('ShaderNodeMath');s.operation='SUBTRACT';s.inputs[0].default_value=1;L.new(e.outputs[0],s.inputs[1])
    em=n.new('ShaderNodeEmission');em.inputs[0].default_value=(*HZ[0],1);em.inputs[1].default_value=HZ[1];mx=n.new('ShaderNodeMixShader');L.new(s.outputs[0],mx.inputs[0]);L.new(b.outputs[0],mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0])
def noisetex():
    """tileable 1/f noise image; far cheaper on a CPU than procedural noise"""
    n=1024;r=np.random.default_rng(7);k=np.hypot(np.fft.fftfreq(n)[:,None],np.fft.rfftfreq(n)[None])*n;k[0,0]=1
    F=np.fft.rfft2(r.normal(size=(n,n)))*k**-1.35*(k>2);z=np.fft.irfft2(F,(n,n));z=np.clip(z/z.std()/6+.5,0,1).astype(np.float32)
    im=bpy.data.images.new('noise',n,n,float_buffer=True,is_data=True);px=np.ones((n*n,4),np.float32);px[:,:3]=z.reshape(-1,1);im.pixels.foreach_set(px.ravel());im.pack();return im
LITE=os.environ.get('LITE')=='1'
NI=noisetex()
def lookup(n,L,g,size,off=0):
    m=n.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(1/size,1/size,1/size);m.inputs['Location'].default_value=(off,off*.37,0);m.inputs['Rotation'].default_value=(0,0,off*2);L.new(g.outputs['Position'],m.inputs[0]);t=n.new('ShaderNodeTexImage');t.image=NI;L.new(m.outputs[0],t.inputs[0]);return t
def snowmat():
    m=mat('snow',(.86,.89,.93),.55);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry')
    sx=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],sx.inputs[0]);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=.25;e[0].color=(.36,.55,.72,1);e[1].position=.72;e[1].color=(.86,.89,.93,1);L.new(sx.outputs[2],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Specular IOR Level'].default_value=.35
    t1=lookup(n,L,g,9.);t2=lookup(n,L,g,1.1,.4);k=n.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';k.inputs[1].default_value=.16;L.new(t2.outputs[0],k.inputs[0]);L.new(t1.outputs[0],k.inputs[2])
    u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=.30;u.inputs['Strength'].default_value=.8;L.new(k.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal']);return m
def rockmat():
    m=mat('peak',(.8,.84,.9),.8);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry')
    t=lookup(n,L,g,420.);u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=38;u.inputs['Strength'].default_value=.8;L.new(t.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal'])
    s=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],s.inputs[0])
    k=n.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';k.inputs[1].default_value=.55;L.new(t.outputs[0],k.inputs[0]);L.new(s.outputs[2],k.inputs[2])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.80;e[0].color=(.06,.058,.062,1);e[1].position=.93;e[1].color=(.82,.86,.92,1);L.new(k.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);return m
def ring(r0,r1,nr,na):
    r=np.geomspace(r0,r1,nr);a=np.linspace(0,2*np.pi,na,endpoint=False);R,Q=np.meshgrid(r,a,indexing='ij');X=R*np.cos(Q);Y=R*np.sin(Q);Z=peaks(X,Y)
    B=Z.copy();w=12
    for ax in(0,1):
        q=np.pad(B,[(w,w) if a==ax else (0,0) for a in(0,1)],mode='edge' if ax==0 else 'wrap');cs=np.cumsum(q,axis=ax);B=(np.take(cs,range(2*w,q.shape[ax]),ax)-np.take(cs,range(0,q.shape[ax]-2*w),ax))/(2*w)
    d=Z-B;Z=B+np.where(d>0,70*np.tanh(d/70),d)-3*(R<420)
    i=np.arange((nr-1)*na).reshape(nr-1,na);j=np.roll(i,-1,1);return np.stack([X,Y,Z],-1).reshape(-1,3),np.stack([i,i+na,j+na,j],-1).reshape(-1,4)
SN=snowmat();haze(SN,2600);RK=rockmat();haze(RK,4200)
bm=mat('ice',(.62,.78,.90),.35);haze(bm,2600);nt=bm.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.0
nn=nt.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=9;nn.inputs['Detail'].default_value=2;gg=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(gg.outputs['Position'],nn.inputs['Vector']);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.03;bu.inputs['Strength'].default_value=.6;nt.links.new(nn.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
rr=nt.nodes.new('ShaderNodeValToRGB');e=rr.color_ramp.elements;e[0].position=.0;e[0].color=(.42,.62,.78,1);e[1].position=.75;e[1].color=(.88,.91,.95,1);sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(gg.outputs['Normal'],sx.inputs[0]);nt.links.new(sx.outputs[2],rr.inputs[0]);nt.links.new(rr.outputs[0],b.inputs['Base Color'])
def cached(k,fn):
    """terrain takes about a minute to compute: keep it on disk between scenes"""
    d=os.environ.get('CACHE','/tmp/terrain');os.makedirs(d,exist_ok=True);f=f'{d}/{k}.npz'
    if os.path.exists(f):z=np.load(f);return z['v'],z['q']
    v,q=fn();t=f'{f}.{os.getpid()}.npz';np.savez(t,v=v.astype(np.float32),q=q.astype(np.int32));os.replace(t,f);return v,q
import bmesh;rng=np.random.default_rng(5)
import bmesh
if not LITE and CFG['build']:
    xs=spaced(.045,.021,420);v,q=cached('near%d%d'%(CFG['pit'],CFG['debris']),lambda:grid(xs,xs,lambda x,y:ground(x,y)+peaks(x,y)));fastmesh('ground',v,q,SN)
    v,q=cached('far',lambda:ring(330,7000,420,1500));fastmesh('peaks',v,q,RK).visible_shadow=False
    # ---------- ice blocks
    blk=[]
    for k in range(10):
        B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=4,radius=1);V=np.array([w.co for w in B.verts]);
        for _ in range(9):   # chop with planes -> broken slab
            d=rng.normal(size=3);d/=np.linalg.norm(d);c=rng.uniform(.38,.72);t=V@d;V-=np.maximum(t-c,0)[:,None]*d
        V+=.05*np.stack([fbm(V[:,0]*3+j*9+k,V[:,1]*3,V[:,2]*3,4) for j in range(3)],1)
        for w,c in zip(B.verts,V):w.co=c
        me=bpy.data.meshes.new('blk');B.to_mesh(me);me.materials.append(bm);[setattr(p,'use_smooth',False) for p in me.polygons];blk.append(me)
    def block(x,y,s,sink=.3):
        o=bpy.data.objects.new('b',blk[rng.integers(10)]);sc.collection.objects.link(o);o.location=(x,y,float(ground(np.array(x),np.array(y)))+s*(.45-sink));o.scale=s*rng.uniform(.6,1.2,3);o.rotation_euler=rng.uniform(0,6.3,3)
    cnt=0
    while cnt<CFG['blocks']:
        x=rng.normal(0,17);y=rng.uniform(1.5,46)
        if np.hypot(x,y)<4.2 : continue
        block(x,y,min(2.3,.16*rng.pareto(1.7)+.1));cnt+=1
    for _ in range(70 if CFG['pit'] else 0):
        a=rng.uniform(.1,3.0);block(3.0*math.cos(a)*rng.uniform(.95,1.4),2.5*math.sin(a)*rng.uniform(.9,1.4),rng.uniform(.07,.26))
# ---------- soldiers
handle=mat('wood',(.32,.17,.07),.55);steel=mat('steel',(.42,.43,.45),.35,1);orange=mat('orange',(.75,.16,.02),.5)
def shovel():
    root=bpy.data.objects.new('sh',None);sc.collection.objects.link(root)
    def cyl(r,z0,z1,m):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=z1-z0,vertices=16,location=(0,0,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(m);o.parent=root;[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
    cyl(.016,0,1.02,handle);o=cyl(.014,-.07,.07,orange);o.rotation_euler=(0,math.pi/2,0);o.location=(0,0,1.04)
    vs=[(x*(.115-.025*(z<-.25)),.02+1.6*(x*.115)**2*1.2+ (z+.3)*-.05,z) for z in np.linspace(.0,-.34,7) for x in np.linspace(-1,1,7)]
    o=mesh('blade',vs,[[i*7+j,i*7+j+1,i*7+j+8,i*7+j+7] for i in range(6) for j in range(6)],steel);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.004;o.parent=root;return root
def empty(n):
    o=bpy.data.objects.new(n,None);sc.collection.objects.link(o);o.rotation_mode='QUATERNION';return o
SO=[]
PRE=36
class Actor:
    def __init__(A,loc,yaw,kind,phase=0,period=1.9,cloth=True,suit=(.80,.82,.84),low=False):
        A.S=S=human.Soldier(cloth=cloth,suitcol=suit);A.kind=kind;A.ph=phase;A.per=period;rig=S.rig
        A.z0=lambda x,y:float(ground(np.array(float(x)),np.array(float(y))));A.loc=np.array([loc[0],loc[1],0]);A.yaw=yaw
        A.C,A.Si=math.cos(yaw),math.sin(yaw);A.t={k:empty(k) for k in('hl','hr','fl','fr','el','er','kl','kr')};pb=rig.pose.bones
        A.hips=pb[P+'Hips'];
        for b in pb:b.rotation_mode='QUATERNION'
        for s,h,f,e,k in(('Left','hl','fl','el','kl'),('Right','hr','fr','er','kr')):
            for bone,tg,pole in((s+'ForeArm',h,e),(s+'Leg',f,k)):
                c=pb[P+bone].constraints.new('IK');c.target=A.t[tg];c.pole_target=A.t[pole];c.chain_count=2;c.pole_angle=A.pole(bone);c.iterations=60
            for bone,tg in((s+'Hand',h),(s+'Foot',f)):
                c=pb[P+bone].constraints.new('COPY_ROTATION');c.target=A.t[tg]
        A.tool=shovel() if kind!='probe' else A.probe()
        A.tool.rotation_mode='QUATERNION';A.fingers()
        for f in range(1-PRE,N+2,2): A.key(f)
    def probe(A):
        r=empty('pr');bpy.ops.mesh.primitive_cylinder_add(radius=.009,depth=2.7,vertices=12,location=(0,0,1.0));o=bpy.context.object;o.data.materials.append(orange);o.parent=r;return r
    def pole(A,bone):
        # pole angle for a 2-bone IK: angle between bone X axis and pole direction at rest
        rb=A.S.rig.data.bones[P+bone].parent;m=rb.matrix_local.to_3x3();y=m.col[1];tip=A.S.rig.data.bones[P+bone].tail_local-rb.head_local
        want=Vector((0,-1,0)) if 'Leg' in bone else Vector((0,1,-.4));want=(want-y*want.dot(y)).normalized()
        a=math.atan2(want.dot(m.col[2]),want.dot(m.col[0]));return a
    def fingers(A):
        S=A.S;pb=S.rig.pose.bones
        for s in('Left','Right'):
            b=S.rig.data.bones;h=lambda n:b[P+s+'Hand'+n].head_local
            side=(h('Index1')-h('Pinky1')).normalized();fd=(h('Middle2')-b[P+s+'Hand'].head_local).normalized()
            pn=side.cross(fd)*(1 if s=='Left' else -1)   # palm normal guess, fixed below
            th=h('Thumb3')-h('Index1')
            if pn.dot(th)<0: pn=-pn
            setattr(A,'pal'+s,pn);setattr(A,'fd'+s,fd);ax=fd.cross(pn).normalized()
            for f in('Index','Middle','Ring','Pinky'):
                for i,a in((1,68),(2,80),(3,55)):
                    n=P+s+'Hand'+f+str(i);R=S.rest[n].to_3x3();l=R.inverted()@ax;pb[n].rotation_quaternion=Matrix.Rotation(math.radians(a),3,l).to_quaternion()
            for i,a in((1,25),(2,35),(3,40)):
                n=P+s+'HandThumb'+str(i);R=S.rest[n].to_3x3();ax2=(fd*.9+pn*.3).normalized();sg=1 if (ax2.cross(h('Thumb3')-h('Thumb1'))).dot(pn-side*.4)>0 else -1;pb[n].rotation_quaternion=Matrix.Rotation(math.radians(a*sg),3,R.inverted()@ax2).to_quaternion()
    def W(A,p):  # actor local (x right.. rest axes, faces -Y) -> world
        return Vector((A.loc[0]+p[0]*A.C-p[1]*A.Si,A.loc[1]+p[0]*A.Si+p[1]*A.C,A.base+p[2]))
    def D(A,d): return Vector((d[0]*A.C-d[1]*A.Si,d[0]*A.Si+d[1]*A.C,d[2]))
    def key(A,f):
        S=A.S;rig=S.rig;blend=float(ss(1-PRE,1-PRE+22,f));t=(f/FPS/A.per+A.ph)%1.0
        A.base=A.z0(A.loc[0],A.loc[1])
        # digging cycle: 0 plunge .3 lift .55 throw .75 return
        def cyc(keys):
            ks=[k for k,_ in keys]+[1.0+keys[0][0]];vs=[np.array(v,float) for _,v in keys]+[np.array(keys[0][1],float)];u=t if t>=ks[0] else t+1
            for a,b,x,y in zip(ks,ks[1:],vs,vs[1:]):
                if a<=u<=b: w=(u-a)/(b-a);w=w*w*(3-2*w);return x*(1-w)+y*w
        if A.kind=='dig':
            #        hip x,y,z   lean  twist   blade tip xyz (local)     handle top xyz
            K=cyc([(0,(0,.02,-.20, 48,  6,  .06,-1.02,-.02,  -.02,-.22,.92)),
                   (.10,(0,-.05,-.27, 58, 6, .05,-1.02,-.10, -.02,-.28,.86)),
                   (.24,(0,-.01,-.27, 56, 4,  .06,-1.02,-.06,  -.02,-.16,.62)),
                   (.46,(-.03,.02,-.10,26,-22, .10,-1.02,.62, -.16,-.10,.98)),
                   (.60,(-.05,.0,-.06,16,-52, .98,-.55,.98,  .02,-.22,1.02)),
                   (.80,(-.01,.02,-.12,32,-8, .22,-1.0,.40,  -.06,-.2,1.05))])
        else:
            q=.5-.5*math.cos(2*math.pi*t);K=np.array((0,.02,-.05-.05*q,12+9*q,0, .10,-.50,-.55-.35*q, .10,-.48,2.05-.35*q))
        hip=K[:3];lean,tw=math.radians(K[3]),math.radians(K[4]);tip=np.array(K[5:8]);top=np.array(K[8:11])
        R=Matrix.Rotation(A.yaw,3,'Z')
        hiph=S.rest[P+'Hips'].translation
        hz=hiph.z+hip[2]*blend
        pelv=Matrix.Rotation(A.yaw+tw*.25*blend,3,'Z')@Matrix.Rotation(lean*.45*blend,3,'X')
        M=pelv.to_4x4()@S.rest[P+'Hips'].to_3x3().to_4x4();M.translation=A.W((hip[0]*blend,hip[1]*blend+.10*math.sin(lean)*blend,hz))
        rest=S.rest[P+'Hips'];A.hips.matrix_basis=rest.inverted()@M;A.hips.keyframe_insert('location',frame=f);A.hips.keyframe_insert('rotation_quaternion',frame=f)
        def rot(bone,m3):
            r=S.rest[P+bone].to_3x3();b=rig.pose.bones[P+bone];b.rotation_quaternion=(r.inverted()@m3@r).to_quaternion();b.keyframe_insert('rotation_quaternion',frame=f)
        for b,a,w in(('Spine',.18,.2),('Spine1',.2,.25),('Spine2',.17,.3)): rot(b,Matrix.Rotation(tw*w*blend,3,'Z')@Matrix.Rotation(lean*a*blend,3,'X'))
        rot('Neck',Matrix.Rotation(-lean*.15*blend,3,'X'));rot('Head',Matrix.Rotation(-lean*.18*blend,3,'X')@Matrix.Rotation(-tw*.3*blend,3,'Z'))
        # tool transform
        ax=Vector(top-tip).normalized();L=1.36
        if A.kind=='dig':
            o=Vector(tip)+ax*.34;side=ax.cross(Vector((0,-1,.0))).normalized();
            if side.x<0: side=-side
            fwd=side.cross(ax)*-1;m=Matrix((side,ax.cross(side),ax)).transposed()
            A.tool.location=A.W(o);A.tool.rotation_quaternion=(R@m).to_quaternion();gl=o+ax*.50;gr=o+ax*.98
        else:
            o=Vector(tip);m=Vector((0,0,1)).rotation_difference(ax).to_matrix();A.tool.location=A.W(o);A.tool.rotation_quaternion=(R@m).to_quaternion();hh=1.12-A.K if 0 else 0;gl=Vector((.10,-.49,1.02-.35*q));gr=Vector((.10,-.485,1.34-.35*q));side=Vector((1,0,0))
        A.tool.keyframe_insert('location',frame=f);A.tool.keyframe_insert('rotation_quaternion',frame=f)
        # hands: palm wraps the shaft. finger dir perpendicular to shaft
        for s,k,g,pn,sg in(('Left','hl',gl,None,1),('Right','hr',gr,None,-1)):
            shoulder=Vector((sg*.18,-.2,1.25));a=ax*(1 if 1 else 1)
            to=(g-shoulder);to=(to-a*to.dot(a)).normalized()   # from shoulder toward shaft
            across=Vector((-sg,0,0));across=(across-a*across.dot(a)).normalized()
            fd=(to*.75+across*.45).normalized();n=(across*.8-to*.3);n=(n-fd*n.dot(fd));n=(n-a*n.dot(a)*.9).normalized()
            Q=S.bonemat(s+'Hand',fd,n,getattr(A,'fd'+s),getattr(A,'pal'+s))
            wr=g-fd*.085-n*.035
            restw=S.rest[P+s+'Hand'].translation;p0=np.array(restw)
            T=A.t[k];p=np.array(wr)*blend+p0*(1-blend);T.location=A.W(p);qr=(R@S.rest[P+s+'Hand'].to_3x3()).to_quaternion();T.rotation_quaternion=qr.slerp((R@Q).to_quaternion(),blend)
            T.keyframe_insert('location',frame=f);T.keyframe_insert('rotation_quaternion',frame=f)
            E=A.t['el' if sg>0 else 'er'];E.location=A.W((sg*(.75),.55,.75));E.keyframe_insert('location',frame=f)
        for s,k,sg,fy in(('Left','fl',1,-.24),('Right','fr',-1,.16)):
            an=S.rest[P+s+'Foot'].translation;x=sg*(.10+.09*blend);y=an.y+fy*blend;w=A.W((x,y,0));gz=A.z0(w.x,w.y-0)
            T=A.t[k];T.location=(w.x,w.y,gz+an.z+.005);T.rotation_quaternion=(R@Matrix.Rotation(sg*.22*blend,3,'Z')@S.rest[P+s+'Foot'].to_3x3()).to_quaternion()
            T.keyframe_insert('location',frame=f);T.keyframe_insert('rotation_quaternion',frame=f)
            E=A.t['kl' if sg>0 else 'kr'];E.location=A.W((sg*.35,-2.2,.6));E.keyframe_insert('location',frame=f)

def cast(cloth):
    """cloth: {actor number: path of baked .pc2}; True for the actor being simulated"""
    R=(.62,.09,.03);G=(.16,.20,.09)
    L=[((-.62,.30),20,'dig',0,1.9,R),((.95,-.1),-75,'dig',.45,2.1,G),((-3.1,-.5),100,'probe',.2,2.4,R),((1.9,3.0),-20,'probe',.7,2.2,G),
       ((-4.6,5.4),40,'dig',.3,2.0,R),((5.4,2.2),-60,'dig',.62,2.2,R),((-3.0,-2.5),150,'probe',.55,2.3,G)]
    return [Actor(l,math.radians(a),k,p,d,cloth.get(i,False),h) for i,(l,a,k,p,d,h) in enumerate(L) if not LITE or i in cloth]
if ENV:env.build(sys.modules[__name__])
