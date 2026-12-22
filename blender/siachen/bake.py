"""simulate one soldier's suit as cloth and save it as PC2: LITE=1 python bake.py ACTOR OUT.pc2 [last frame]"""
import os,sys;os.environ['LITE']='1'
from scene import *
import struct
i=int(sys.argv[1]);A=cast({i:True})[0];su=A.S.suit;last=int(sys.argv[3]) if len(sys.argv)>3 else N+2
pc=su.modifiers['cloth'].point_cache;pc.frame_start=1-PRE;pc.frame_end=last;sc.frame_start=1-PRE;sc.frame_end=last
su.modifiers.remove(su.modifiers['thick']);[su.modifiers.remove(m) for m in list(su.modifiers) if m.type=='SUBSURF']
for o in A.S.objs:
    if o!=su:o.hide_viewport=True
out=[];t=time.time()
for f in range(1-PRE,last+1):
    sc.frame_set(f)
    if f>=1:
        e=su.evaluated_get(bpy.context.evaluated_depsgraph_get());a=np.empty(len(e.data.vertices)*3,np.float32);e.data.vertices.foreach_get('co',a);out.append(a)
    if f%20==0: print('BAKE',i,f,round(time.time()-t),flush=True)
a=np.array(out)
if last>=N: 
    with open(sys.argv[2],'wb') as h: h.write(struct.pack('<12siiffi',b'POINTCACHE2',1,a.shape[1]//3,1.0,1.0,len(a)));h.write(a.tobytes())
print('BAKED',a.shape,flush=True)
if len(sys.argv)>4:
    w=bpy.data.worlds.new('w');sc.world=w;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.6,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
    l=bpy.data.lights.new('s','SUN');l.energy=4;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.rotation_euler=(.9,.1,-.9)
    for o in A.S.objs:o.hide_viewport=False
    m=su.modifiers.new('th','SOLIDIFY');m.thickness=.004;m.offset=-1;A.S.sub(su,1)
    k=bpy.data.cameras.new('k');k.lens=36;K=bpy.data.objects.new('k',k);sc.collection.objects.link(K);sc.camera=K;c_=A.W((0,-.3,.85));q=A.W((-1.6,-2.6,1.5));K.location=q;K.rotation_euler=(c_-q).to_track_quat('-Z','Y').to_euler()
    sc.render.engine='CYCLES';sc.cycles.samples=16;sc.render.resolution_x=600;sc.render.resolution_y=800;sc.render.filepath=sys.argv[4];sc.view_settings.view_transform='AgX';bpy.ops.render.render(write_still=True)
