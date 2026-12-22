import bpy,sys,time,os
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]);sc=bpy.context.scene;c=sc.cycles
c.samples=int(os.environ.get('SPP',24));sc.render.resolution_x=int(os.environ.get('RX',1080));sc.render.resolution_y=sc.render.resolution_x*16//9;out=os.environ.get('OUT','/tmp/f')
sc.render.use_motion_blur=os.environ.get('MB','1')=='1'
for f in map(int,sys.argv[2].split(',')):
    sc.frame_set(f);sc.render.filepath=f'{out}{f:04d}.jpg';t=time.time();bpy.ops.render.render(write_still=True);print('RENDER',f,round(time.time()-t,1),flush=True)
