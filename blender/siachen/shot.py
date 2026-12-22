import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
CL=os.environ.get('CLOTH','1')=='1'
import glob
AC=cast({int(os.path.basename(f)[4]):f for f in glob.glob(os.environ.get('SUITS','/tmp/suits')+'/suit*.pc2')} if CL else {})
# flag markers + rope line give scale
fl=mat('flag',(.8,.12,.02),.7)
for x,y in((-6,3),(-9,9),(6.5,5),(9,12),(-4.5,-4.5),(5,-4)):
    z=float(ground(np.array(x*1.),np.array(y*1.)));bpy.ops.mesh.primitive_cylinder_add(radius=.012,depth=1.7,vertices=8,location=(x,y,z+.7));bpy.context.object.data.materials.append(steel)
    v=[(x+i*.05,y+.02*math.sin(i*1.3+x),z+1.5-.22*j*(1-.0*i)) for i in range(8) for j in(0,1)];o=mesh('fl',v,[[i*2,i*2+2,i*2+3,i*2+1] for i in range(7)],fl)
tm=mat('tent',(.78,.22,.03),.6);dk=mat('tentd',(.25,.05,.02),.7)
for x,y,a in((-11,-1.5,.5),(-13.5,3.5,.2),(11.5,-2,2.4)):
    U=np.linspace(0,np.pi,25);V=np.linspace(-1,1,21);v=[];
    for t in V:
        k=(1-abs(t)**3.2)**.5 if abs(t)<1 else 0
        for u in U: v.append((1.25*k*math.cos(u)*(1+.03*math.cos(t*14)),2.3*t,1.45*k*math.sin(u)**.8*(1+.035*math.cos(t*14))))
    q=[[i*25+j,i*25+j+1,i*25+j+26,i*25+j+25] for i in range(20) for j in range(24)];o=mesh('tent',v,q,tm);o.data.materials.append(dk)
    for k,pp in enumerate(o.data.polygons):
        if k//24<4 and 8<=k%24<16: pp.material_index=1
    o.location=(x,y,float(ground(np.array(x*1.),np.array(y*1.)))-.12);o.rotation_euler=(0,0,a)
# ---- sky + sun
w=bpy.data.worlds.new('w');sc.world=w;nt=w.node_tree if w.node_tree else None
if nt is None: w.use_nodes=True;nt=w.node_tree
bg=nt.nodes['Background'];g=nt.nodes.new('ShaderNodeTexCoord');s=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs['Generated'],s.inputs[0]);r=nt.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements
e[0].position=0;e[0].color=(.56,.68,.84,1);e[1].position=.6;e[1].color=(.045,.13,.36,1);x=e.new(.16);x.color=(.27,.45,.72,1);nt.links.new(s.outputs[2],r.inputs[0])
n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.5;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1.6,5);nt.links.new(g.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector'])
cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.50;cr.color_ramp.elements[1].position=.78;nt.links.new(n.outputs[0],cr.inputs[0]);m=nt.nodes.new('ShaderNodeMix');m.data_type='RGBA';nt.links.new(cr.outputs[0],m.inputs[0]);nt.links.new(r.outputs[0],m.inputs[6]);m.inputs[7].default_value=(.8,.85,.92,1);nt.links.new(m.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.75
l=bpy.data.lights.new('sun','SUN');l.energy=4.6;l.angle=.012;l.color=(1,.90,.76);o=bpy.data.objects.new('sun',l);sc.collection.objects.link(o);o.rotation_euler=Vector((-.70,-.18,.52)).to_track_quat('Z','Y').to_euler()
# ---- blowing snow: drifting flakes, wrapped in a box round the camera path
flk=mat('flake',(1,1,1),.6);flk.cycles.emission_sampling='NONE';flk.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1);flk.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25
B=bmesh.new();r2=np.random.default_rng(1)
for _ in range(2600):
    p=(r2.uniform(-9,9),r2.uniform(-9,9),r2.uniform(-1,7));bmesh.ops.create_icosphere(B,subdivisions=1,radius=r2.uniform(.004,.011),matrix=Matrix.Translation(p))
me=bpy.data.meshes.new('flakes');B.to_mesh(me);me.materials.append(flk)
for k in range(-1,2):
    o=bpy.data.objects.new('flakes',me);sc.collection.objects.link(o)
    for f,q in((1,0),(N,1)): o.location=(-18*k+ (-14)*q*0-18*q*(N/FPS/7),4*q,-1.0*q);o.keyframe_insert('location',frame=f)
    for fc in human.fcurves(o): 
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
# ---- FPV drone camera
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.rotation_mode='QUATERNION';cam.lens=20;cam.sensor_fit='HORIZONTAL';cam.sensor_width=20;cam.clip_end=20000;cam.clip_start=.05
KEY=[ # t, position, look-at
 (0.0,(-25,-60,17),(5,50,15)),(0.9,(-18,-41,15.5),(2,24,5)),(1.8,(-9.5,-21,6.2),(0,5,1.2)),(2.6,(-5.0,-8.6,1.9),(-.2,1.0,.4)),
 (3.3,(-.6,-4.6,1.35),(-.1,.6,.0)),(4.0,(1.0,-2.3,.95),(-.1,.4,-.05)),(4.8,(2.7,-.9,1.05),(-.3,.2,-.05)),(5.6,(2.6,3.4,2.6),(-.6,-.4,-.1)),(6.4,(-2.6,6.4,7.0),(-.4,-1.5,-.4)),(7.2,(-9,9,17),(2,-9,0))]
from numpy import interp
T=np.array([k[0] for k in KEY])
def spline(A,t):
    A=np.array(A,float);i=int(np.clip(np.searchsorted(T,t)-1,0,len(T)-2));d=np.gradient(A,T,axis=0);h=T[i+1]-T[i];u=(t-T[i])/h
    return (2*u**3-3*u**2+1)*A[i]+(u**3-2*u**2+u)*h*d[i]+(-2*u**3+3*u**2)*A[i+1]+(u**3-u**2)*h*d[i+1]
def campose(t):
    p=spline([k[1] for k in KEY],t);q=spline([k[2] for k in KEY],t);return p,q
for f in range(0,N+2):
    t=(f-1)/FPS*(7.0/(N/FPS));t=max(t,0);p,q=campose(t);a=(campose(min(t+.08,7.2))[0]-2*p+campose(max(t-.08,0))[0])/.08**2
    g=float(ground(np.array(p[0]),np.array(p[1])));p[2]=max(p[2],g+.55)
    d=Vector(q-p);rq=d.to_track_quat('-Z','Y');rt=rq@Vector((1,0,0));bank=float(np.clip(-np.dot(a,rt)*.028,-.45,.45))
    j=np.array([fbm(np.array(t*2.1),np.array(k*7.),np.array(.5),3) for k in range(3)])*.016
    co.location=p;co.rotation_quaternion=rq@Euler((j[0],j[1],bank+j[2])).to_quaternion()
    if f>0 and co.rotation_quaternion.dot(prevq)<0: co.rotation_quaternion.negate()
    prevq=co.rotation_quaternion.copy();co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_quaternion',frame=f)
# ---- render settings
sc.render.engine='CYCLES';c=sc.cycles;c.samples=int(os.environ.get('SPP',24));c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL'
c.use_light_tree=False;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.caustics_reflective=False;c.caustics_refractive=False
sc.render.use_persistent_data=True;sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45
sc.render.resolution_x=int(os.environ.get('RX',1080));sc.render.resolution_y=sc.render.resolution_x*16//9;sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.12
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94
