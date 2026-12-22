"""Builds a rigged soldier (MakeHuman CC0 base) in snow gear. metres, Z up, faces -Y in rest T-pose."""
import bpy,json,gzip,os,numpy as np
from mathutils import Matrix,Vector,Quaternion
A=os.environ.get('ANNY','/home/user/bl/anny/anny/data/mpfb2'); MH=os.environ.get('MHD','/home/user/bl/mh/makehuman-1.1.1/makehuman/data')
P='mixamorig:'
def load_base():
    v=[];uv=[];faces=[];g=None
    for l in open(A+'/3dobjs/base.obj'):
        s=l.split()
        if not s: continue
        if s[0]=='v': v.append(list(map(float,s[1:4])))
        elif s[0]=='vt': uv.append(list(map(float,s[1:3])))
        elif s[0]=='g': g=s[1]
        elif s[0]=='f':
            q=[t.split('/') for t in s[1:]]; faces.append((g,[int(t[0])-1 for t in q],[int(t[1])-1 for t in q]))
    return np.array(v),np.array(uv),faces
def target(v,name,w):
    for l in gzip.open(f'{A}/targets/{name}.target.gz','rt'):
        s=l.split()
        if len(s)==4 and s[0][0]!='#': v[int(s[0])]+=w*np.array(list(map(float,s[1:])))
def conv(v): return np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1
def mat(name,col=(.8,.8,.8),rough=.6,metal=0,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,c in k.items(): b.inputs[a.replace('_',' ')].default_value=c
    return m
def fabric_bump(m,scale=900,strength=.25,big=0):
    nt=m.node_tree;n=nt.nodes;b=n['Principled BSDF'];at=n.new('ShaderNodeAttribute');at.attribute_name='rest'
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;nt.links.new(at.outputs['Vector'],no.inputs['Vector'])
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=strength;bu.inputs['Distance'].default_value=.0015
    nt.links.new(no.outputs[0],bu.inputs['Height']);last=bu
    if big:
        n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=26;n2.inputs['Distortion'].default_value=1.2;n2.inputs['Detail'].default_value=2
        nt.links.new(at.outputs['Vector'],n2.inputs['Vector']);b2=n.new('ShaderNodeBump');b2.inputs['Strength'].default_value=big;b2.inputs['Distance'].default_value=.02
        nt.links.new(n2.outputs[0],b2.inputs['Height']);nt.links.new(bu.outputs[0],b2.inputs['Normal']);last=b2
    nt.links.new(last.outputs[0],b.inputs['Normal']);return at
def mesh(name,v,f,material=None,uv=None,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in v],[],[list(map(int,q)) for q in f]);me.update()
    if uv is not None:
        l=me.uv_layers.new(name='UV');l.data.foreach_set('uv',np.asarray(uv,dtype=np.float32).ravel())
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(v,dtype=np.float32).ravel())
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    if material: me.materials.append(material)
    return o
def sub(faces,groups,keep,V):
    F=[];U=[]
    for g,f,t in faces:
        if g in groups and (keep(V[f].mean(0),f) if keep.__code__.co_argcount==2 else keep(V[f].mean(0))): F.append(f);U.append(t)
    ids=sorted({i for f in F for i in f});m={i:k for k,i in enumerate(ids)}
    return np.array(ids),[[m[i] for i in f] for f in F],[i for t in U for i in t]
def normals(v,f):
    n=np.zeros_like(v)
    for q in f:
        c=np.cross(v[q[2]]-v[q[0]],v[q[-1]]-v[q[1]]);
        for i in q:n[i]+=c
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def smoothv(v,f,it,w=.5):
    v=v.copy();e=np.array([(q[i],q[(i+1)%len(q)]) for q in f for i in range(len(q))]);cnt=np.zeros(len(v))
    np.add.at(cnt,e[:,0],1);np.add.at(cnt,e[:,1],1)
    for _ in range(it):
        s=np.zeros_like(v);np.add.at(s,e[:,0],v[e[:,1]]);np.add.at(s,e[:,1],v[e[:,0]]);v=v*(1-w)+w*s/np.maximum(cnt,1)[:,None]
    return v

class Soldier:
    def __init__(S,suitcol=(.80,.82,.84),helmet=(.62,.09,.03),cloth=True,harness=False,goggles=True):
        raw,uv,faces=load_base()
        target(raw,'macrodetails/caucasian-male-young',.55);target(raw,'macrodetails/african-male-young',.15);target(raw,'macrodetails/asian-male-young',.3)
        target(raw,'macrodetails/universal-male-young-averagemuscle-averageweight',.6);target(raw,'macrodetails/universal-male-young-maxmuscle-averageweight',.4)
        for n,w in(('nose/nose-hump-incr',.5),('nose/nose-scale-depth-incr',.35),('expression/units/caucasian/eyebrows-left-down',.5),('expression/units/caucasian/eyebrows-right-down',.5),('expression/units/caucasian/eye-left-slit',.35),('expression/units/caucasian/eye-right-slit',.35),('expression/units/caucasian/mouth-compression',.4)):target(raw,n,w)
        V=conv(raw);low=min(V[f].min(0)[2] for g,f,t in faces if g=='body');V[:,2]-=low;S.V=V;S.objs=[]
        # rig
        R=json.load(open(A+'/rigs/standard/rig.mixamo.json'))['bones'];W=json.load(open(A+'/rigs/standard/weights.mixamo.json'))['weights']
        J=json.load(open(MH+'/rigs/none.json')) if 0 else None
        off=[]
        def pos(d):
            i=d.get('vertex_indices') or d.get('vertices')
            if i: return V[i].mean(0)
            c=S.cubes[d['cube_name']];return V[c].mean(0)
        S.cubes={}
        for g,f,t in faces:
            if g.startswith('joint-'): S.cubes.setdefault(g,set()).update(f)
        S.cubes={k:sorted(v) for k,v in S.cubes.items()}
        ar=bpy.data.armatures.new('rig');S.rig=bpy.data.objects.new('rig',ar);bpy.context.scene.collection.objects.link(S.rig)
        bpy.context.view_layer.objects.active=S.rig;bpy.ops.object.mode_set(mode='EDIT')
        for k,b in R.items():
            e=ar.edit_bones.new(k);e.head=pos(b['head']);e.tail=pos(b['tail']);e.roll=b.get('roll',0)
        for k,b in R.items():
            if b['parent']: ar.edit_bones[k].parent=ar.edit_bones[b['parent']]
        # tiny bend so IK knows the way (knees forward, elbows back)
        bpy.ops.object.mode_set(mode='OBJECT')
        S.rest={b.name:b.matrix_local.copy() for b in ar.bones}
        S.bones=list(R);S.WM=np.zeros((len(V),len(S.bones)),np.float32)
        for j,k in enumerate(S.bones):
            for i,w in W.get(k,[]): S.WM[i,j]=w
        s=S.WM.sum(1);S.has=s>.01;S.WM[S.has]/=s[S.has][:,None]
        bi=np.array(sorted({i for g,f,t in faces if g=='body' for i in f}));bi=bi[S.has[bi]]
        for k in sorted({i for g,f,t in faces if g=='helper-tights' for i in f}):
            if not S.has[k]: S.WM[k]=S.WM[bi[np.argmin(((V[bi]-V[k])**2).sum(1))]];S.has[k]=True
        # arm coordinate: distance along the arm (0 at shoulder joint), arm-weighted vertices only
        ix=S.bones.index;S.ax=np.full(len(V),-1.);S.arm3=np.zeros((len(V),3))
        aw=np.zeros(len(V));S.L={}
        for sd in('Left','Right'):
            js=[j for j,b in enumerate(S.bones) if sd in b and any(q in b for q in('Arm','ForeArm','Hand')) and 'Shoulder' not in b]
            w=S.WM[:,js].sum(1);a,b,c=[np.array(ar.bones[P+sd+q].head_local) for q in('Arm','ForeArm','Hand')]
            u1=(b-a);l1=np.linalg.norm(u1);u1/=l1;u2=(c-b);l2=np.linalg.norm(u2);u2/=l2;S.L[sd]=(l1,l2)
            t1=(V-a)@u1;t2=(V-b)@u2;t=np.where(t2>0,l1+t2,t1);m=(w>.5)&(V[:,0]*(1 if sd=='Left' else -1)>0);S.ax[m]=t[m]
            out=np.cross(u1,(0,1,0));out*=np.sign(out[2]);S.arm3[m]=np.stack([t1,(V-a)[:,1],(V-a)@out],1)[m]
        # weights of helper (clothes) vertices are missing: copy from the nearest body vertex first
        wrist=l1+l2;UV=uv
        body=('body',)
        # collider (whole body, hidden from render)
        ids,F,_=sub(faces,body,lambda c:True,V);S.col=mesh('collider',V[ids],F);S.skin(S.col,ids);S.col.hide_render=True
        # head+neck skin
        ids,F,U=sub(faces,body,lambda c:c[2]>1.46*V[ids][:,2].max()/1.75 ,V)
        S.H=V[:,2].max() if 0 else V[S.col_ids][:,2].max()
        head=mesh('head',V[ids],F,S.skinmat(),UV[U]);S.skin(head,ids);S.sub(head,1);S.objs.append(head)
        bk=mat('balaclava',(.025,.026,.03),.85);fabric_bump(bk,900,.4);head.data.materials.append(bk);hv=V[ids]
        cy=hv[hv[:,2]>S.H-.12][:,1].mean()
        for q in head.data.polygons:
            c=q.center
            if not(c.y<cy-.030 and ((c.x/.066)**2+((c.z-(S.H-.150))/.088)**2)<1): q.material_index=1
        # suit
        g=sorted({g for g,_,_ in faces if g=='helper-tights'})
        ank=.17
        ids,F,_=sub(faces,g,lambda c:True,V);T=V[ids];print('tights',len(ids),T.min(0),T.max(0))
        n=normals(T,F);S.tV,S.tF,S.tids=T,F,ids
        cen=[np.append(T[f].mean(0),S.ax[ids[f]].mean()) for f in F]
        def part(cond):
            FF=[f for f,c in zip(F,cen) if cond(c)];u=sorted({i for f in FF for i in f});m={i:k for k,i in enumerate(u)};return np.array(u),[[m[i] for i in f] for f in FF]
        neckz=S.H*.845
        u,FF=part(lambda c:c[2]>ank and c[3]<wrist+.02 and c[2]<neckz)
        inf=np.full(len(u),.020);x=S.ax[ids[u]];z=T[u][:,2]
        inf+=.010*np.clip(1-abs(z-1.15)/.25,0,1)*(x<0)+.012*np.clip(1-abs(z-.55)/.35,0,1)
        v=smoothv(T[u]+n[u]*inf[:,None],FF,3)
        ms=S.suitmat(suitcol);suit=mesh('suit',v,FF,ms);S.skin(suit,ids[u])
        at=suit.data.attributes.new('armc','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',S.arm3[ids[u]].astype(np.float32).ravel())
        # pin map: seams at cuffs, waist belt, shoulders; loose elsewhere
        pin=np.full(len(u),.12);pin[(x>wrist-.05)]=1;pin[z<ank+.05]=1;pin[(abs(z-1.0)<.03)&(x<0)]=1;pin[z>neckz-.05]=1;pin[(z>S.H*.79)&(x<.03)]=.7
        vg=suit.vertex_groups.new(name='pin')
        for i,p in enumerate(pin): vg.add([i],float(p),'REPLACE')
        S.sub(suit,1,render=False);bpy.context.view_layer.objects.active=suit;suit.select_set(True)
        bpy.ops.object.modifier_move_to_index(modifier='ss',index=0);bpy.ops.object.modifier_apply(modifier='ss');suit.select_set(False)
        if isinstance(cloth,str):   # play back a baked simulation
            m=suit.modifiers.new('cache','MESH_CACHE');m.cache_format='PC2';m.filepath=cloth;m.frame_start=1;m.interpolation='LINEAR';suit.modifiers.remove(suit.modifiers['arm'])
        elif cloth:
            c=suit.modifiers.new('cloth','CLOTH');c.settings.quality=6;c.settings.mass=.25;c.settings.tension_stiffness=18;c.settings.compression_stiffness=18
            c.settings.shear_stiffness=6;c.settings.bending_stiffness=.35;c.settings.air_damping=2;c.settings.vertex_group_mass='pin';c.settings.pin_stiffness=.6
            c.settings.shrink_min=-.06;c.collision_settings.distance_min=.006;c.collision_settings.collision_quality=2;S.cloth=c
            k=S.col.modifiers.new('col','COLLISION');S.col.collision.thickness_outer=.008;S.col.collision.cloth_friction=8
        so=suit.modifiers.new('thick','SOLIDIFY');so.thickness=.004;so.offset=-1;S.sub(suit,1);S.suit=suit;S.objs.append(suit)
        # boots
        mb=mat('boot',(.035,.033,.03),.55);fabric_bump(mb,300,.3)
        u,FF=part(lambda c:c[2]<ank+.09);v=T[u]+n[u]*np.where(T[u][:,2]<.05,.012,.024)[:,None];v=smoothv(v,FF,4);v[:,2]=np.maximum(v[:,2],-.022)
        o=mesh('boots',v,FF,mb);S.skin(o,ids[u]);S.sub(o,2);S.objs.append(o)
        # gaiter above boots / glove cuffs
        # gloves
        mg=mat('glove',(.03,.03,.035),.65);fabric_bump(mg,500,.3)
        i2,F2,_=sub(faces,body,lambda c,f:S.ax[f].mean()>wrist-.05,V);hv=V[i2];hn=normals(hv,F2);hv=smoothv(hv+hn*.006,F2,1,.3);hv+=hn*(.016*np.clip((wrist+.02-S.ax[i2])/.06,0,1))[:,None]
        o=mesh('gloves',hv,F2,mg);S.skin(o,i2);S.sub(o,1);S.objs.append(o)
        # neck gaiter from body neck
        i3,F3,_=sub(faces,body,lambda c:S.H*.80<c[2]<S.H*.872 and abs(c[0])<.13,V);nv=V[i3];nn=normals(nv,F3)
        nv=smoothv(nv+nn*.014,F3,6);mo=mat('gaiter',(.55,.12,.02),.8);fabric_bump(mo,700,.4,.5)
        o=mesh('gaiter',nv,F3,mo);S.skin(o,i3);S.sub(o,2);S.objs.append(o)
        S.faceparts();S.gog=goggles;S.helmet(helmet)
        if harness:S.harness()
    def skin(S,o,ids):
        if o.name.startswith('collider'): S.col_ids=ids
        W=S.WM[ids].copy();bad=~S.has[ids]
        if bad.any():
            good=np.where(S.has)[0]
            for k in np.where(bad)[0]: W[k]=S.WM[good[np.argmin(((S.V[good]-S.V[ids[k]])**2).sum(1))]]
        S.weights(o,W)
    def weights(S,o,W):
        for j,k in enumerate(S.bones):
            nz=np.where(W[:,j]>.003)[0]
            if len(nz):
                g=o.vertex_groups.new(name=k)
                for i in nz: g.add([int(i)],float(W[i,j]),'REPLACE')
        m=o.modifiers.new('arm','ARMATURE');m.object=S.rig
    def sub(S,o,l,render=True):
        m=o.modifiers.new('ss','SUBSURF');m.levels=l if not render else 0;m.render_levels=l
    def skinnear(S,o,rigid=None):
        v=np.array([p.co for p in o.data.vertices]);W=np.zeros((len(v),len(S.bones)),np.float32)
        if rigid: W[:,S.bones.index(P+rigid)]=1
        else:
            tw=S.tids;TV=S.V[tw];ok=S.has[tw]
            src=S.WM[tw].copy()
            if not ok.all():
                bi=S.col_ids
                for k in np.where(~ok)[0]: src[k]=S.WM[bi[np.argmin(((S.V[bi]-TV[k])**2).sum(1))]]
            for i,p in enumerate(v):
                d=((TV-p)**2).sum(1);n=np.argsort(d)[:6];w=1/(d[n]+1e-5);W[i]=(src[n]*w[:,None]).sum(0)/w.sum()
        S.weights(o,W);S.objs.append(o);return o
    def skinmat(S):
        m=mat('skin',rough=.48);nt=m.node_tree;n=nt.nodes;b=n['Principled BSDF']
        def im(f):
            t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(MH+'/skins/textures/'+f);return t
        a=im('young_lightskinned_male_diffuse2.png');c=im('young_darkskinned_male_diffuse.png')
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[0].default_value=.5
        nt.links.new(a.outputs[0],mx.inputs[6]);nt.links.new(c.outputs[0],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
        b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.012,.004,.002);b.inputs['Subsurface Scale'].default_value=1
        bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.002;bu.inputs['Strength'].default_value=.35;nt.links.new(a.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
        return m
    def suitmat(S,col):
        m=mat('snowsuit',col,.72);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];at=fabric_bump(m,1400,.3,.35)
        b.inputs['Sheen Weight'].default_value=.15
        no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=2;L.new(at.outputs['Vector'],no.inputs['Vector'])
        r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(col[0]*.62,col[1]*.66,col[2]*.70,1);e[1].position=.55;e[1].color=(*col,1);L.new(no.outputs[0],r.inputs[0])
        # Indian flag patch on both upper arms, from rest position (x along arm, y across)
        a2=n.new('ShaderNodeAttribute');a2.attribute_name='armc'
        se=n.new('ShaderNodeSeparateXYZ');L.new(a2.outputs['Vector'],se.inputs[0])
        def M(op,a,c=None,d=None):
            q=n.new('ShaderNodeMath');q.operation=op
            for i,x in enumerate((a,c,d)):
                if x is None: continue
                if isinstance(x,(int,float)): q.inputs[i].default_value=x
                else: L.new(x,q.inputs[i])
            return q.outputs[0]
        ax=se.outputs[0];t=M('DIVIDE',M('SUBTRACT',ax,.085),.054);y0=M('SUBTRACT',se.outputs[1],.005)
        inside=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',t,0),M('LESS_THAN',t,1)),M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',y0),.040),M('GREATER_THAN',se.outputs[2],.03)))
        fr=n.new('ShaderNodeValToRGB');fr.color_ramp.interpolation='CONSTANT';e=fr.color_ramp.elements;e[0].color=(.85,.20,.02,1);e[1].position=.333;e[1].color=(.85,.85,.85,1);x=e.new(.667);x.color=(.01,.20,.03,1);L.new(t,fr.inputs[0])
        rad=M('SQRT',M('ADD',M('POWER',M('SUBTRACT',ax,.112),2),M('POWER',y0,2)));ring=M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',rad,.0062)),.0014)
        m1=n.new('ShaderNodeMix');m1.data_type='RGBA';L.new(ring,m1.inputs[0]);L.new(fr.outputs[0],m1.inputs[6]);m1.inputs[7].default_value=(.01,.02,.2,1)
        m2=n.new('ShaderNodeMix');m2.data_type='RGBA';L.new(inside,m2.inputs[0]);L.new(r.outputs[0],m2.inputs[6]);L.new(m1.outputs[2],m2.inputs[7]);L.new(m2.outputs[2],b.inputs['Base Color']);return m
    def proxy(S,path,material,sublevel=0):
        base=MH+'/'+path;z=np.load(base+'.npz');sc=np.ones(3);refs=[];on=False
        bv=S.rawV
        for l in open(base+'.mhclo'):
            s=l.split()
            if not s: continue
            if s[0] in('x_scale','y_scale','z_scale'):
                k='xyz'.index(s[0][0]);sc[k]=abs(bv[int(s[1]),k]-bv[int(s[2]),k])/float(s[3])
            elif s[0]=='verts': on=True
            elif on:
                if len(s)==1 and s[0].isdigit(): refs.append((int(s[0]),0,0,1,0,0,0,0,0))
                elif len(s)==9: refs.append(tuple(map(int,s[:3]))+tuple(map(float,s[3:])))
                else: on=False
        r=np.array(refs);i=r[:,:3].astype(int);w=r[:,3:6];v=(bv[i]*w[:,:,None]).sum(1)+r[:,6:]*sc
        v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1
        nf=z['nfaces'];
        F=[list(f[:3]) if len(set(f))==3 or f[3]==f[0] else list(f) for f in z['fvert']];FU=[list(u[:len(f)]) for f,u in zip(F,z['fuvs'])]
        o=mesh(path.split('/')[-1],v,F,material,z['texco'][[k for u in FU for k in u]]);S.weights(o,(S.WM[i]*w[:,:,None]).sum(1).astype(np.float32));S.objs.append(o)
        if sublevel:S.sub(o,sublevel)
        return o
    def faceparts(S):
        S.rawV=np.stack([S.V[:,0],S.V[:,2],-S.V[:,1]],1)*10
        def tex(name,f,rough,alpha=False,tint=None):
            m=mat(name,rough=rough);nt=m.node_tree;b=nt.nodes['Principled BSDF'];t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(MH+'/'+f)
            if tint: b.inputs['Base Color'].default_value=(*tint,1)
            else: nt.links.new(t.outputs[0],b.inputs['Base Color'])
            if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha'])
            return m
        S.proxy('eyes/high-poly/high-poly',tex('eye','eyes/materials/brown_eye.png',.08,alpha=True))
        S.proxy('eyebrows/eyebrow009/eyebrow009',tex('brow','eyebrows/eyebrow009/eyebrow009.png',.8,True,(.01,.008,.006)))
        S.proxy('eyelashes/eyelashes01/eyelashes01',tex('lash','eyelashes/eyelashes01/eyelashes01.png',.8,True,(.01,.008,.006)))
    def helmet(S,col):
        hv=S.V[S.col_ids];top=S.H;c=np.array([0,hv[hv[:,2]>top-.12][:,1].mean(),top-.098]);S.hc=c
        rx,ry,rz=.098,.122,.128
        import math
        vs=[];fs=[];N=64;M=26
        for i in range(M+1):
            for j in range(N):
                a=2*math.pi*j/N;fy=-math.cos(a) # -1 = front
                low=-.18-.22*max(0,fy if 0 else math.cos(a+math.pi)*-1*0)  # rim
                front=max(0,-(-math.cos(a)));front=max(0,math.cos(a))
                rim=math.radians(106-26*front**1.3)
                th=rim*i/M;rib=1+.012*max(0,math.cos(6*a))*math.sin(th)**2
                vs.append((c[0]+rx*1.12*math.sin(th)*math.sin(a)*rib,c[1]-ry*1.06*math.sin(th)*math.cos(a)*rib,c[2]+rz*math.cos(th)*rib))
        for i in range(M):
            for j in range(N): fs.append([i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N])
        o=mesh('helmet',vs,fs,mat('helmet',col,.28,Coat_Weight=.4));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012;m.offset=1;S.skinnear(o,'Head')
        black=mat('blk',(.02,.02,.022),.5);S.black=black
        def ell(name,th0,k,w,h,mt):   # strap round the helmet
            vs=[];fs=[]
            for j in range(N):
                a=2*math.pi*j/N
                for dz,dr in((-w,0),(w,0),(w,h),(-w,h)):
                    th=math.radians(th0(a))+dz/rz;r=1+dr
                    vs.append((c[0]+rx*1.12*math.sin(th)*math.sin(a)*(k+dr),c[1]-ry*1.06*math.sin(th)*math.cos(a)*(k+dr),c[2]+rz*math.cos(th)*(k+dr)))
            for j in range(N):
                for q in range(4): fs.append([j*4+q,((j+1)%N)*4+q,((j+1)%N)*4+(q+1)%4,j*4+(q+1)%4])
            o=mesh(name,vs,fs,mt,smooth=False);S.skinnear(o,'Head')
        ell('gstrap',lambda a:80-22*max(0,math.cos(a)),1.115,.012,.02,black)
        # goggles pushed up on the helmet front
        vs=[];fs=[];nu,nv=24,8
        for lay,k in((0,1.13),(1,1.30)):
            for i in range(nv+1):
                for j in range(nu+1):
                    a=(j/nu-.5)*2.0;q=(i/nv-.5)*2;edge=min(1,(1-abs(q)**4)*(1-abs(a)**6)+.0);th=math.radians(56+16*q*(1-.25*abs(a)**2))
                    kk=1.12 if lay==0 else 1.12+.17*edge**.5
                    vs.append((c[0]+rx*1.12*math.sin(th)*math.sin(a)*kk,c[1]-ry*1.06*math.sin(th)*math.cos(a)*kk,c[2]+rz*math.cos(th)*kk))
        nn=(nu+1)
        off=nn*(nv+1)
        for i in range(nv):
            for j in range(nu): fs.append([off+i*nn+j,off+(i+1)*nn+j,off+(i+1)*nn+j+1,off+i*nn+j+1])
        o=mesh('goggles',vs,fs,mat('lens',(.9,.32,.03),.06,.85));o.data.materials.append(black)
        for k,p in enumerate(o.data.polygons):
            i,j=divmod(k,nu)
            if i in(0,nv-1) or j in(0,1,nu-1,nu-2): p.material_index=1
        S.skinnear(o,'Head')
        # headlamp + chin straps
        for sx in(-1,1):
            pts=[(sx*.103,c[1]-.02,c[2]-.02),(sx*.088,c[1]-.035,c[2]-.085),(sx*.055,c[1]-.075,c[2]-.135),(0,c[1]-.092,c[2]-.150)]
            S.tube('chin',pts,.005,black,'Head')
    def tube(S,name,pts,r,mt,bone=None,cyclic=False):
        cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';sp=cu.splines.new('NURBS' if not cyclic else 'POLY');sp.points.add(len(pts)-1)
        for p,q in zip(sp.points,pts): p.co=(*q,1)
        sp.use_cyclic_u=cyclic
        if not cyclic: sp.use_endpoint_u=True;sp.order_u=3
        cu.bevel_depth=r;cu.bevel_resolution=3;cu.resolution_u=8
        o=bpy.data.objects.new(name,cu);bpy.context.scene.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
        o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);me.materials.clear();me.materials.append(mt)
        for p in me.polygons:p.use_smooth=True
        if bone: S.skinnear(o,bone)
        return o
    def band(S,name,origin,normal,w,off,mt,cond,N=56):
        """webbing loop: slice tights with a plane, take outline by angle"""
        nrm=np.array(normal,float);nrm/=np.linalg.norm(nrm);T=S.tV;sel=np.array([cond(p) for p in T]);seg=[]
        d=(T-origin)@nrm
        for f in S.tF:
            if not all(sel[i] for i in f): continue
            for a,b in zip(f,f[1:]+f[:1]):
                if d[a]*d[b]<0: seg.append(T[a]+(T[b]-T[a])*d[a]/(d[a]-d[b]))
        q=np.array(seg);c=q.mean(0);ux=np.cross(nrm,(0,1,0));ux/=np.linalg.norm(ux);uy=np.cross(nrm,ux);a=np.arctan2((q-c)@uy,(q-c)@ux);r=np.linalg.norm(q-c,axis=1)
        ang=np.linspace(-np.pi,np.pi,N,endpoint=False);rr=np.array([np.max(np.where(abs((a-x+np.pi)%(2*np.pi)-np.pi)<.16,r,0)) for x in ang]);rr[rr==0]=np.median(rr[rr>0])
        rr=np.maximum(rr,(np.roll(rr,1)+np.roll(rr,-1))/2)
        for _ in range(3): rr=(np.roll(rr,1)+rr*2+np.roll(rr,-1))/4
        vs=[];fs=[]
        for k in range(N):
            dr=ux*np.cos(ang[k])+uy*np.sin(ang[k])
            for h,o in((-w,off),(w,off),(w,off+.006),(-w,off+.006)): vs.append(c+dr*(rr[k]+o)+nrm*h)
        for k in range(N):
            for j in range(4): fs.append([k*4+j,((k+1)%N)*4+j,((k+1)%N)*4+(j+1)%4,k*4+(j+1)%4])
        o=mesh(name,vs,fs,mt,smooth=False);S.skinnear(o);return c
    def harness(S):
        web=mat('web',(.025,.03,.035),.7);fabric_bump(web,1200,.3);red=mat('webred',(.5,.03,.02),.6);S.metal=mat('alu',(.75,.76,.78),.25,1)
        k=S.H/1.75
        S.band('waist',(0,0,1.02*k),(0,.10,1),.026,.030,web,lambda p:abs(p[0])<.3 and .85<p[2]<1.2)
        S.band('waist2',(0,0,1.02*k),(0,.10,1),.007,.0365,red,lambda p:abs(p[0])<.3 and .85<p[2]<1.2)
        for s in(-1,1):
            S.band('leg',(s*.1,0,.80*k),(-s*.18,0,1),.022,.034,web,lambda p:p[0]*s>.004 and .6<p[2]<.95)
        S.band('chest',(0,0,1.30*k),(0,.0,1),.012,.028,web,lambda p:abs(p[0])<.19 and 1.2<p[2]<1.4)
        # rucksack: rounded box with lid, rigid to Spine2
        yb=S.tV[(abs(S.tV[:,0])<.1)&(abs(S.tV[:,2]-1.25)<.1)][:,1].max()+.03
        pk=mat('ruck',(.20,.21,.17),.8);fabric_bump(pk,600,.4,.5)
        def rbox(n,c,s,mt,b=.05):
            x,y,z=np.array(s)/2;v=[(c[0]+a*x*(1-.12*(d>0)),c[1]+e*y,c[2]+d*z) for d in(-1,1) for e in(-1,1) for a in(-1,1)]
            o=mesh(n,v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],mt);m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=5;S.skinnear(o,'Spine2');return o
        rbox('ruck',(0,yb+.09,1.27),(.29,.18,.40),pk,.06);rbox('lid',(0,yb+.09,1.49),(.27,.20,.10),pk,.04);rbox('pocket',(0,yb+.20,1.20),(.20,.07,.20),pk,.03)
        rbox('rope1',(0,yb+.10,1.565),(.30,.12,.07),mat('mat',(.55,.12,.02),.8),.03)
        fr=lambda z,x:S.tV[(abs(S.tV[:,2]-z)<.04)&(abs(S.tV[:,0]-x)<.04)]
        for s in(-1,1):
            pts=[]
            for z in(1.10,1.18,1.26,1.34,1.41): pts.append((s*(.10+.035*(z-1.1)/.3),fr(z,s*.12)[:,1].min()-.036,z))
            zt=fr(1.45,s*.12)[:,2].max()+.045;pts+=[(s*.125,0,zt+.01),(s*.12,yb-.01,1.42)]
            pts=[pts[0]]+pts;vs=[];fs=[]
            for j,p in enumerate(pts):
                t=np.array(pts[min(j+1,len(pts)-1)])-np.array(pts[max(j-1,0)]);nn=np.cross(t,(1,0,0));nn/=np.linalg.norm(nn)+1e-9
                for a,b in((-.026,0),(.026,0),(.026,.012),(-.026,.012)): vs.append(np.array(p)+np.array([a,0,0])-nn*b*(1 if 1 else -1))
            for j in range(len(pts)-1):
                for q in range(4): fs.append([j*4+q,(j+1)*4+q,(j+1)*4+(q+1)%4,j*4+(q+1)%4])
            o=mesh('strap',vs[4:],[[i-4 for i in f] for f in fs if min(f)>=4],pk);S.sub(o,2);S.skinnear(o)
        # belay loop, carabiner, descender at the waist front (rigid to Hips)
        yf=S.tV[(abs(S.tV[:,0])<.05)&(abs(S.tV[:,2]-1.0)<.04)][:,1].min()-.05
        S.belay=Vector((0,yf-.13,1.03))
        ring=lambda c,rx,rz,n=28:[(c[0]+.0*np.sin(t),c[1]+rx*np.cos(t),c[2]+rz*np.sin(t)) for t in np.linspace(0,2*np.pi,n,endpoint=False)]
        S.tube('loop',ring((0,yf+.0,.98),.022,.04),.007,red,'Hips',True)
        S.tube('biner',ring((0,yf-.055,1.0),.050,.026),.0055,S.metal,'Hips',True)
        S.tube('fig8a',ring((0,yf-.13,1.02),.042,.034),.008,S.metal,'Hips',True)
        for s,z in((1,.97),(1,.985),(-1,.97)):
            S.tube('gear',[(s*(.17+.01*(z>.98)),yf+.12+.03*np.cos(t),z+.045*np.sin(t)-.035) for t in np.linspace(0,2*np.pi,20,endpoint=False)],.0045,S.metal,'Hips',True)
    # ---- posing helpers
    def bonemat(S,bone,d,nrm,rest_d,rest_n):
        """world rotation (3x3) for bone so that rest dir/normal map to d/nrm"""
        def fr(a,b):
            a=Vector(a).normalized();b=Vector(b);b=(b-a*b.dot(a)).normalized();return Matrix((a,b,a.cross(b))).transposed()
        return fr(d,nrm)@fr(rest_d,rest_n).transposed()@S.rest[P+bone].to_3x3()
def fcurves(o):
    a=o.animation_data.action
    try: return list(a.fcurves)
    except AttributeError: return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
