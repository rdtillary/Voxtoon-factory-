"""Builds a rigged soldier (MakeHuman CC0 base) in snow gear. metres, Z up, faces -Y in rest T-pose."""
import bpy,json,gzip,os,math,numpy as np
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
    def __init__(S,suitcol=(.80,.82,.84),helmet=(.62,.09,.03),cloth=True,harness=False,goggles=True,gear='cap',trouser=(.78,.80,.83),cap=(.03,.032,.036),asleep=False,pack=False,kit=None,hat=None):
        '''kit: None = snow gear; dict(camo=[3 colours]) or dict(plain=colour, legs=colour) = summer clothes, optional vest=colour, skirt=colour; hat: helmet, beret, turban, hair, scarf, hat, none'''
        S.kit=kit;goggles=goggles and not kit;S.tone=(kit or {}).get('tone',.5)
        S.cloth_live=cloth is True;raw,uv,faces=load_base()
        target(raw,'macrodetails/caucasian-male-young',.55);target(raw,'macrodetails/african-male-young',.15);target(raw,'macrodetails/asian-male-young',.3)
        target(raw,'macrodetails/universal-male-young-averagemuscle-averageweight',.6);target(raw,'macrodetails/universal-male-young-maxmuscle-averageweight',.4)
        for n,w in(('nose/nose-hump-incr',.5),('nose/nose-scale-depth-incr',.35),('expression/units/caucasian/eyebrows-left-down',.5),('expression/units/caucasian/eyebrows-right-down',.5),('expression/units/caucasian/eye-left-slit',.35),('expression/units/caucasian/eye-right-slit',.35),('expression/units/caucasian/mouth-compression',.4)):target(raw,n,w)
        if asleep:
            for q in('left','right'): target(raw,f'expression/units/caucasian/eye-{q}-closure',1.0)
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
        cut=1.46*V[ids][:,2].max()/1.75;ids,F,U=sub(faces,body,lambda c:c[2]>cut,V)
        S.H=V[:,2].max() if 0 else V[S.col_ids][:,2].max()
        head=mesh('head',V[ids],F,S.skinmat(goggles),UV[U]);S.skin(head,ids);S.sub(head,1);S.objs.append(head)
        bk=mat('balaclava',(.025,.026,.03),.85);fabric_bump(bk,900,.4);head.data.materials.append(bk);hv=V[ids]
        cy=hv[hv[:,2]>S.H-.12][:,1].mean()
        for q in head.data.polygons:
            c=q.center
            q.material_index=0
        # suit
        g=sorted({g for g,_,_ in faces if g=='helper-tights'})
        ank=.17;S.neckz=S.H*.845;S.ank=ank;S.wrist=wrist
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
        if kit:u,FF=part(lambda c:c[2]>ank and c[3]<-.5 and c[2]<S.H*.60);inf=np.full(len(u),.016);x=S.ax[ids[u]];z=T[u][:,2];inf+=.012*np.clip(1-abs(z-.55)/.35,0,1)
        v=smoothv(T[u]+n[u]*inf[:,None],FF,3);ms=S.suitmat(trouser) if not kit else S.kitmat('legs');suit=mesh('suit',v,FF,ms);S.skin(suit,ids[u])
        at=suit.data.attributes.new('armc','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',S.arm3[ids[u]].astype(np.float32).ravel())
        # pin map: seams at cuffs, waist belt, shoulders; loose elsewhere
        pin=np.full(len(u),.12);pin[(x>wrist-.05)]=1;pin[z<ank+.05]=1;pin[(abs(z-1.0)<.03)&(x<0)]=1;pin[z>neckz-.05]=1;pin[(z>S.H*.79)&(x<.03)]=.7
        vg=suit.vertex_groups.new(name='pin')
        for i,p in enumerate(pin): vg.add([i],float(p),'REPLACE')
        S.sub(suit,1,render=False);bpy.context.view_layer.objects.active=suit;suit.select_set(True)
        bpy.ops.object.modifier_move_to_index(modifier='ss',index=0);bpy.ops.object.modifier_apply(modifier='ss');suit.select_set(False)
        so=suit.modifiers.new('thick','SOLIDIFY');so.thickness=.004;so.offset=-1;S.sub(suit,1);S.suit=suit;S.objs.append(suit)
        # boots
        mb=mat('boot',(.30,.24,.16),.7);ba=fabric_bump(mb,300,.3,.5);nb=mb.node_tree;sz=nb.nodes.new('ShaderNodeSeparateXYZ');nb.links.new(ba.outputs['Vector'],sz.inputs[0]);mr=nb.nodes.new('ShaderNodeValToRGB');e=mr.color_ramp.elements;e[0].position=.0;e[0].color=(.035,.03,.027,1);e[1].position=.10;e[1].color=(*[q*.93 for q in trouser],1);mr.color_ramp.interpolation='CONSTANT';x=e.new(.018);x.color=(.27,.215,.14,1);nb.links.new(sz.outputs[2],mr.inputs[0]);nb.links.new(mr.outputs[0],nb.nodes['Principled BSDF'].inputs['Base Color'])
        u,FF=part(lambda c:c[2]<ank+.09);v=T[u]+n[u]*np.where(T[u][:,2]<.05,.012,np.where(T[u][:,2]<.10,.018,.040))[:,None];v=smoothv(v,FF,4);v[:,2]=np.maximum(v[:,2],-.022)
        if kit:mb=mat('kboot',kit.get('boot',(.035,.03,.026)),.55);fabric_bump(mb,300,.3,.4)
        o=mesh('boots',v,FF,mb);S.skin(o,ids[u]);S.sub(o,2);S.objs.append(o)
        # gaiter above boots / glove cuffs
        # gloves
        mg=mat('glove',(.03,.03,.035),.65);fabric_bump(mg,500,.3)
        if kit:mg=mat('hand',tuple(a*(1-S.tone)+b*S.tone for a,b in zip((.46,.25,.15),(.17,.085,.05))),.5) if not kit.get('gloves') else mg
        i2,F2,_=sub(faces,body,lambda c,f:S.ax[f].mean()>wrist-.05,V);hv=V[i2];hn=normals(hv,F2);hv=smoothv(hv+hn*(.001 if kit else .006),F2,1,.3);hv+=hn*((.0 if kit else .016)*np.clip((wrist+.02-S.ax[i2])/.06,0,1))[:,None]
        o=mesh('gloves',hv,F2,mg);S.skin(o,i2);S.sub(o,1);S.objs.append(o)
        # neck gaiter from body neck
        i3,F3,_=sub(faces,body,lambda c:S.H*.80<c[2]<S.H*.872 and abs(c[0])<.13,V);nv=V[i3];nn=normals(nv,F3)
        nv=smoothv(nv+nn*.014,F3,6);mo=mat('gaiter',(.03,.032,.036),.8);fabric_bump(mo,700,.4,.5)
        
        if not kit:o=mesh('gaiter',nv,F3,mo);S.skin(o,i3);S.sub(o,2);S.objs.append(o)
        S.faceparts();S.gog=goggles;S.black=mat('blk',(.02,.02,.022),.5)
        if kit:
            S.dress(kit,hat or 'helmet')
            if pack:S.ruck()
            return
        if gear=='helmet': S.helmet(helmet)
        else: S.cap(cap,goggles)
        S.parka(suitcol,cloth)
        if pack: S.ruck()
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
    def skinmat(S,goggles=True):
        m=mat('skin',rough=.48);nt=m.node_tree;n=nt.nodes;b=n['Principled BSDF']
        def im(f):
            t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(MH+'/skins/textures/'+f);return t
        at=n.new('ShaderNodeAttribute');at.attribute_name='rest';vm=n.new('ShaderNodeMapping');vm.vector_type='TEXTURE' if 0 else 'POINT';hb=S.V[S.col_ids];cy=hb[hb[:,2]>S.H-.12][:,1].mean()
        fw,fz,fh=(9,.14,9) if S.kit else (.050,.143,.064) if goggles else (.060,.140,.082);vm.inputs['Location'].default_value=(0,-(cy-.115)/.10,-(S.H-fz)/fh);vm.inputs['Scale'].default_value=(1/fw,1/.10,1/fh);vm.inputs['Scale'].default_value=(.01,.01,.01) if S.kit else vm.inputs['Scale'].default_value
        if S.kit:vm.inputs['Location'].default_value=(0,0,0)
        nt.links.new(at.outputs['Vector'],vm.inputs[0]);ln=n.new('ShaderNodeVectorMath');ln.operation='LENGTH';nt.links.new(vm.outputs[0],ln.inputs[0])
        rp=n.new('ShaderNodeMapRange');rp.inputs[1].default_value=.97;rp.inputs[2].default_value=1.0;nt.links.new(ln.outputs['Value'],rp.inputs[0])
        a=im('young_lightskinned_male_diffuse2.png');c=im('young_darkskinned_male_diffuse.png')
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[0].default_value=S.tone
        nt.links.new(a.outputs[0],mx.inputs[6]);nt.links.new(c.outputs[0],mx.inputs[7]);m3=n.new('ShaderNodeMix');m3.data_type='RGBA';nt.links.new(rp.outputs[0],m3.inputs[0]);nt.links.new(mx.outputs[2],m3.inputs[6]);m3.inputs[7].default_value=(.025,.026,.03,1);nt.links.new(m3.outputs[2],b.inputs['Base Color'])
        rr=n.new('ShaderNodeMapRange');rr.inputs[3].default_value=.48;rr.inputs[4].default_value=.95;nt.links.new(rp.outputs[0],rr.inputs[0]);nt.links.new(rr.outputs[0],b.inputs['Roughness'])
        b.inputs['Subsurface Weight'].default_value=.0;b.inputs['Subsurface Radius'].default_value=(.012,.004,.002);b.inputs['Subsurface Scale'].default_value=1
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

    def shell(S,name,cond,inflate,material,it=3,extra=None):
        """garment cut from the body suit mesh: cond(centre, arm distance), inflate(v, arm) metres"""
        T=S.tV;n=normals(T,S.tF);FF=[f for f in S.tF if cond(T[f].mean(0),S.ax[S.tids[f]].mean())];u=np.array(sorted({i for f in FF for i in f}));m={i:k for k,i in enumerate(u)};FF=[[m[i] for i in f] for f in FF]
        x=S.ax[S.tids[u]];v=smoothv(T[u]+n[u]*np.array([inflate(p,a) for p,a in zip(T[u],x)])[:,None],FF,it)
        o=mesh(name,v,FF,material);S.skin(o,S.tids[u]);at=o.data.attributes.new('armc','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',S.arm3[S.tids[u]].astype(np.float32).ravel());return o,u,x
    def parka(S,col,cloth):
        hem=S.H*.455
        cond=lambda c,a:(a>-.5 and a<S.wrist-.01) or (a<=-.5 and hem<c[2]<S.neckz+.012)
        inf=lambda p,a:(.034+.010*max(0,1-abs(a-.28)/.2)) if a>-.5 else .034+.030*float(np.clip((S.H*.60-p[2])/.22,0,1))+.012*float(np.clip(1-abs(p[2]-S.H*.68)/.12,0,1))
        o,u,x=S.shell('parka',cond,inf,S.suitmat(col),4);z=S.tV[u][:,2];S.pk=o
        # one draped skirt instead of two trouser legs: pull the inner thighs outwards towards the hull
        me=o.data;co=np.array([q.co for q in me.vertices]);low=(z<S.H*.53)&(x<-.5)
        if low.any():
            c=co[low];cy=c[:,1].mean();a=np.arctan2(c[:,1]-cy,c[:,0]);t=np.clip((S.H*.53-c[:,2])/.09,0,1);R=1/np.sqrt((np.cos(a)/.215)**2+(np.sin(a)/.165)**2)
            tgt=np.stack([R*np.cos(a),cy+R*np.sin(a),c[:,2]],1);r=np.hypot(c[:,0],c[:,1]-cy);w=t*np.clip((R-r)/.03,0,1);co[low]=c*(1-w[:,None])+tgt*w[:,None];me.vertices.foreach_set('co',co.astype(np.float32).ravel())
        pin=np.full(len(u),.10);pin[x>S.wrist-.06]=1;pin[(z>S.neckz-.05)&(x<0)]=1;pin[(z>S.H*.79)&(x<.03)]=.75;pin[(z<S.H*.56)&(x<-.5)]=.03
        vg=o.vertex_groups.new(name='pin')
        for i,p in enumerate(pin): vg.add([i],float(p),'REPLACE')
        S.sub(o,1,render=False);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_move_to_index(modifier='ss',index=0);bpy.ops.object.modifier_apply(modifier='ss');o.select_set(False)
        if isinstance(cloth,str):
            m=o.modifiers.new('cache','MESH_CACHE');m.cache_format='PC2';m.filepath=cloth;m.frame_start=1;m.interpolation='LINEAR';o.modifiers.remove(o.modifiers['arm'])
        elif cloth:
            c=o.modifiers.new('cloth','CLOTH');q=c.settings;q.quality=6;q.mass=.35;q.tension_stiffness=22;q.compression_stiffness=22;q.shear_stiffness=8;q.bending_stiffness=.6;q.air_damping=2;q.vertex_group_mass='pin';q.pin_stiffness=.6;q.shrink_min=-.05
            c.collision_settings.distance_min=.012;c.collision_settings.collision_quality=2;S.col.modifiers.new('col','COLLISION');S.col.collision.thickness_outer=.018;S.col.collision.cloth_friction=8
        th=o.modifiers.new('thick','SOLIDIFY');th.thickness=.008;th.offset=-1;S.sub(o,1);S.objs.append(o);S.suit=o
        # hood bunched behind the neck, drawcord
        k=S.H;vs=[];fs=[];n,m=20,10;yb=S.tV[(abs(S.tV[:,0])<.06)&(abs(S.tV[:,2]-k*.82)<.03)][:,1].max()
        for i in range(n):
            a=math.pi*(-.08+1.16*i/(n-1));c=np.array([.112*math.cos(a),-.035+(yb+.045)*math.sin(a)*1.0,k*.838+.012*math.sin(a)-.018*(1-math.sin(a))]);d=np.array([math.cos(a),math.sin(a),0]);r=.030*(.55+.65*math.sin(max(0,min(math.pi,a))))
            for j in range(m): b=2*math.pi*j/m;vs.append(c+d*r*math.cos(b)*1.15+np.array([0,0,1])*r*math.sin(b)*1.5)
        for i in range(n-1):
            for j in range(m): fs.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
        h=mesh('hood',vs,fs,o.data.materials[0]);S.sub(h,1);S.skinnear(h,'Spine2')
    def kitmat(S,part):
        """camouflage or plain cotton"""
        k=S.kit;c=k.get(part) or k.get('camo') or k.get('plain');C=c if isinstance(c[0],(list,tuple)) else None;m=mat('kit',(C[0] if C else c),.85);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];at=fabric_bump(m,1500,.25,.45);b.inputs['Sheen Weight'].default_value=.1
        if not C:return m
        prev=None
        for i,(col,th) in enumerate(zip(C[1:],(.50,.56,.62))):
            t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=(9,12,17)[i];t.inputs['Detail'].default_value=2;t.inputs['Distortion'].default_value=1.1;mp=n.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(i*3.7,i*1.3,i*5.1);mp.inputs['Scale'].default_value=(1,1,1.7);L.new(at.outputs['Vector'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs['Vector'])
            r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=th-.012;r.inputs[2].default_value=th+.012;L.new(t.outputs[0],r.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';L.new(r.outputs[0],x.inputs[0]);x.inputs[7].default_value=(*col,1)
            if prev:L.new(prev,x.inputs[6])
            else:x.inputs[6].default_value=(*C[0],1)
            prev=x.outputs[2]
        L.new(prev,b.inputs['Base Color']);return m
    def dress(S,k,hat):
        """summer uniform or civilian clothes: loose shirt, optional vest and skirt, head cover"""
        H=S.H;hem=H*(.50 if k.get('camo') else .47);cond=lambda c,a:(a>-.5 and a<S.wrist-(.02 if not k.get('short') else .30)) or (a<=-.5 and hem<c[2]<S.neckz-.005)
        inf=lambda p,a:(.020+.008*max(0,1-abs(a-.28)/.2)) if a>-.5 else .022+.016*float(np.clip((H*.62-p[2])/.2,0,1))
        o,u,x=S.shell('shirt',cond,inf,S.kitmat('top'),3);S.sub(o,2);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.005;S.objs.append(o);S.suit=o
        if k.get('vest'):
            vm=mat('vest',k['vest'],.85);fabric_bump(vm,700,.4,.3);o,u,x=S.shell('vest',lambda c,a:a<.0 and H*.60<c[2]<H*.80 and abs(c[0])<.19,lambda p,a:.044,vm,9)
            q=np.array([p.co for p in o.data.vertices]);mid=(q[:,1].max()+q[:,1].min())/2;fy=q[:,1].min()
            for sgn,e in((-1,fy),(1,q[:,1].max())):        # flat plates in front and at the back instead of body curves
                w=np.clip((q[:,1]-mid)*sgn/.05,0,1)*np.clip((.19-abs(q[:,0]))/.05,0,1);q[:,1]=q[:,1]*(1-.92*w)+.92*w*(e-sgn*(1.3*q[:,0]**2+.012))
            o.data.vertices.foreach_set('co',q.astype(np.float32).ravel());S.sub(o,1);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.018;t.offset=1;S.objs.append(o)
            fr=S.tV[(abs(S.tV[:,2]-H*.66)<.05)&(abs(S.tV[:,0])<.12)][:,1].min()-.075
            for i in range(-1,2):
                c=np.array([i*.095,fr,H*.655]);s=np.array([.040,.022,.065]);q=[(c+s*np.array(e)) for e in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))];o=mesh('pouch',q,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],vm);m=o.modifiers.new('b','BEVEL');m.width=.012;m.segments=3;S.skinnear(o,'Spine1')
        if k.get('skirt'):
            sm=mat('skirt',k['skirt'],.75);fabric_bump(sm,900,.2,.4);vs=[];N=72;R=14
            for i in range(R+1):
                q=i/R;z=H*.60*(1-q)+.05*q;r=.165+.12*q**.8
                for j in range(N):a=2*math.pi*j/N;w=1+.07*q*math.sin(a*11+1.3*math.sin(a*2));vs.append((r*w*math.cos(a),-.02+r*w*.86*math.sin(a),z))
            o=mesh('skirt',vs,[[i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N] for i in range(R) for j in range(N)],sm);W=np.zeros((len(vs),len(S.bones)),np.float32);ix=S.bones.index
            for i,(x_,y_,z_) in enumerate(vs):
                q=float(np.clip((H*.55-z_)/.5,0,1))*.75;l=float(np.clip(x_/.12*.5+.5,0,1));W[i,ix(P+'Hips')]=1-q;W[i,ix(P+'LeftUpLeg')]=q*l;W[i,ix(P+'RightUpLeg')]=q*(1-l)
            S.weights(o,W);S.objs.append(o)
        bv=S.V[S.col_ids];cy=bv[bv[:,2]>H-.12][:,1].mean();S.hc=c=np.array([0,cy,H-.098]);hc=k.get('hatcol',(.09,.10,.045))
        if hat=='none':return
        if hat=='hair':S.hair(cy);return
        if hat=='turban':S.hair(cy,1.0);tm=mat('turban',hc,.8);fabric_bump(tm,800,.3,.3)
        N,M=60,20;vs=[]
        def dome(rx,ry,rz,rim,off=0,flare=0):
            for i in range(M+1):
                for j in range(N):
                    a=2*math.pi*j/N;th=math.radians(rim(math.cos(a)))*i/M;e=flare*max(0,(i/M-.86)/.14)**1.5;yield (c[0]+(rx+e)*math.sin(th)*math.sin(a),c[1]+off-(ry+e)*math.sin(th)*math.cos(a),c[2]+rz*math.cos(th))
        F=[[i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N] for i in range(M) for j in range(N)]
        if hat=='helmet':
            S.hair(cy);m=S.kitmat('hatmat') if k.get('camo') else mat('mh',hc,.6);v=np.array(list(dome(.122,.146,.135,lambda f:97-20*max(0,f)**2+8*max(0,-f),.004,.012)));o=mesh('mhelmet',v,F,m);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.012;S.sub(o,1);S.skinnear(o,'Head')
            bk=mat('blk',(.02,.02,.022),.5)
            for s in(-1,1):S.tube('chin',[(s*.095,c[1]-.01,c[2]-.01),(s*.080,c[1]-.03,c[2]-.075),(s*.045,c[1]-.075,c[2]-.128),(0,c[1]-.088,c[2]-.137)],.0045,bk,'Head')
        elif hat=='hat':     # jungle hat
            S.hair(cy);v=np.array(list(dome(.105,.128,.128,lambda f:92-12*max(0,f),0,.055)));o=mesh('jhat',v,F,S.kitmat('hatmat'));t=o.modifiers.new('t','SOLIDIFY');t.thickness=.004;S.sub(o,1);S.skinnear(o,'Head')
        elif hat=='beret':
            S.hair(cy);m=mat('beret',hc,.9);v=[]
            for i in range(M+1):
                for j in range(N):
                    a=2*math.pi*j/N;q=i/M;th=q*math.pi*.62;r=math.sin(th)**.75;sl=max(0,-math.sin(a))      # pulled down on the right side
                    v.append((c[0]+(.104+.040*sl*math.sin(math.pi*q))*r*math.sin(a),c[1]-.126*r*math.cos(a),c[2]+.022+.090*math.cos(th)**1.0*(1 if q<.8 else .9)-.040*sl*r*math.sin(math.pi*min(1,q))))
            o=mesh('beret',v,F,m);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.006;S.sub(o,1);S.skinnear(o,'Head');g=mat('badge',(.75,.55,.2),.3,1);S.tube('badge',[(.03+.016*math.cos(t),c[1]-.121,c[2]+.055+.018*math.sin(t)) for t in np.linspace(0,2*np.pi,16,endpoint=False)],.005,g,'Head',True)
        elif hat=='turban':
            v=[]
            for i in range(M+1):
                for j in range(N):
                    a=2*math.pi*j/N;q=i/M;th=q*math.pi*.60;f=math.cos(a);rr=1+.030*abs(math.sin(q*22+f*3.0*(1 if math.sin(a)>0 else -1)))*(q>.12);v.append((c[0]+.128*math.sin(th)**.8*math.sin(a)*rr,c[1]+.006-.150*math.sin(th)**.8*math.cos(a)*rr,c[2]+.030+.135*math.cos(th)+.020*max(0,f)*q))
            o=mesh('turban',v,F,tm);S.sub(o,2);S.skinnear(o,'Head');bd=mat('beard',(.012,.010,.009),.95);fabric_bump(bd,500,1.0,.6);ids=S.col_ids;V=S.V[ids];FF=[list(p.vertices) for p in S.col.data.polygons];ok=[f for f in FF if H-.262<V[f].mean(0)[2]<H-.150-.055*float(np.clip((cy-.045-V[f].mean(0)[1])/.05,0,1)) and V[f].mean(0)[1]<cy+.005 and abs(V[f].mean(0)[0])<.085];u=sorted({i for f in ok for i in f});m={i:q for q,i in enumerate(u)};ok=[[m[i] for i in f] for f in ok];v=V[u];o=mesh('beard',smoothv(v+normals(v,ok)*.012,ok,3),ok,bd);S.sub(o,1);S.skinnear(o,'Head')
        elif hat=='scarf':
            S.hair(cy);m=mat('scarf',hc,.8);fabric_bump(m,900,.2,.4);v=[]
            for i in range(M+1):
                for j in range(N):
                    a=2*math.pi*j/N;q=i/M;f=max(0,math.cos(a));z=H+.012-.36*q*(1-.72*f**1.5);r=.108*math.sin(min(q*2.2,1)*math.pi/2)+.095*max(0,q-.5)**1.2*(1-f);v.append((r*1.02*math.sin(a),cy+.006-r*1.18*math.cos(a),z))
            o=mesh('scarf',v,F,m);t=o.modifiers.new('t','SOLIDIFY');t.thickness=.004;S.sub(o,1);S.skinnear(o,'Head')
    def hair(S,cy,w=1.0):
        ids=S.col_ids;V=S.V[ids];H=S.H;FF=[list(p.vertices) for p in S.col.data.polygons];cond=lambda c:c[2]>H-.062-.092*float(np.clip((c[1]-cy+.045)/.05,0,1)) and not(abs(c[0])>.072 and c[2]<H-.10)
        FF=[f for f in FF if cond(V[f].mean(0))];u=sorted({i for f in FF for i in f});m={i:q for q,i in enumerate(u)};FF=[[m[i] for i in f] for f in FF];v=V[u];n=normals(v,FF);h=mat('hair',(.010,.008,.007),.75);fabric_bump(h,420,1.0,.5);o=mesh('hair',smoothv(v+n*.011,FF,3),FF,h);S.sub(o,1);S.skinnear(o,'Head')
    def knit(S,m,cy):
        nt=m.node_tree;n=nt.nodes;L=nt.links;at=n.new('ShaderNodeAttribute');at.attribute_name='rest';se=n.new('ShaderNodeSeparateXYZ');L.new(at.outputs['Vector'],se.inputs[0])
        def M(op,a,b=None):
            q=n.new('ShaderNodeMath');q.operation=op
            for i,x in enumerate((a,b)):
                if x is None:continue
                if isinstance(x,(int,float)):q.inputs[i].default_value=x
                else:L.new(x,q.inputs[i])
            return q.outputs[0]
        an=M('ARCTAN2',se.outputs[0],M('SUBTRACT',se.outputs[1],float(cy)));h=M('ADD',M('ABSOLUTE',M('SINE',M('MULTIPLY',an,45.))),M('MULTIPLY',M('SINE',M('MULTIPLY',se.outputs[2],1500.)),.25))
        u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=.003;u.inputs['Strength'].default_value=.9;L.new(h,u.inputs['Height']);L.new(u.outputs[0],n['Principled BSDF'].inputs['Normal'])
    def cap(S,col,goggles):
        ids=S.col_ids;V=S.V;bv=V[ids];cy=bv[bv[:,2]>S.H-.12][:,1].mean();S.hc=np.array([0,cy,S.H-.098])
        F=[list(map(int,p.vertices)) for p in S.col.data.polygons]
        def cond(c): f=np.clip((cy-c[1])/.09,-1,1);return c[2]>S.H-.092+.030*max(0,f)-.040*max(0,-f)
        FF=[f for f in F if cond(bv[f].mean(0))];u=sorted({i for f in FF for i in f});m={i:k for k,i in enumerate(u)};FF=[[m[i] for i in f] for f in FF];v=bv[u];n=normals(v,FF);n/=1
        v=smoothv(v+n*.013,FF,8);v[:,2]+=.012*np.clip((v[:,2]-(S.H-.06))/.06,0,1)
        k=mat('cap',col,.95);S.knit(k,cy);o=mesh('cap',v,FF,k);t=o.modifiers.new('s','SOLIDIFY');t.thickness=.008;t.offset=1;S.sub(o,2);S.skinnear(o,'Head')
        # turned-up brim
        vs=[];fs=[];N=60;zz=lambda a:S.H-.088+.034*max(0,math.cos(a))-.036*max(0,-math.cos(a))
        cv=np.array([q.co for q in o.data.vertices])
        for j in range(N):
            a=2*math.pi*j/N;d=np.array([math.sin(a),-math.cos(a)]);r=cv[:,:2]-[0,cy];w=np.where((r@d>.02)&(abs(r[:,0]*d[1]-r[:,1]*d[0])<.022)&(abs(cv[:,2]-zz(a)-.012)<.022))[0];R=(r[w]@d).max() if len(w) else .1
            for dr,dz in((.003,0),(.014,.003),(.015,.026),(.004,.032)): vs.append((d[0]*(R+dr),cy+d[1]*(R+dr),zz(a)+dz))
        fs=[[j*4+q,((j+1)%N)*4+q,((j+1)%N)*4+(q+1)%4,j*4+(q+1)%4] for j in range(N) for q in range(4)];o=mesh('brim',vs,fs,k);S.sub(o,1);S.skinnear(o,'Head')
        if not goggles:return
        ez=np.mean([q.co.z for o2 in S.objs if o2.name.startswith('high-poly') for q in o2.data.vertices]);sl=bv[(abs(bv[:,2]-ez)<.012)&(abs(bv[:,0])<.12)]
        rx=abs(sl[:,0]).max()*.93;ry=(sl[:,1].max()-sl[:,1].min())/2;cy2=(sl[:,1].max()+sl[:,1].min())/2
        P_=lambda a,k,z:(rx*k*math.sin(a),cy2-ry*k*math.cos(a),z)
        nu,nv=30,10;vs=[];fs=[]
        for i in range(nv+1):
            for j in range(nu+1):
                a=(j/nu-.5)*2;q=(i/nv-.5)*2;hh=.034*(1-.25*abs(a)**3)*(1-.35*max(0,-q)*math.exp(-(a/.16)**2));e=max(0,(1-abs(q)**5)*(1-abs(a)**8));vs.append(P_(a*1.12,1.02+.20*e**.45+.0*a,ez+.004+q*hh))
        fs=[[i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j] for i in range(nv) for j in range(nu)]
        lens=mat('lens',(.05,.055,.07),.05,.6);o=mesh('goggles',vs,fs,lens);o.data.materials.append(mat('gframe',(.80,.81,.82),.4))
        for k,p in enumerate(o.data.polygons):
            i,j=divmod(k,nu)
            if i in(0,1,nv-1,nv-2) or j<3 or j>nu-4:p.material_index=1
        S.sub(o,1);S.skinnear(o,'Head')
        vs=[];N=48
        for j in range(N):
            a=2*math.pi*j/N
            for k,z in((1.10,-.012),(1.10,.012),(1.145,.012),(1.145,-.012)): vs.append(P_(a,k+.02,ez+.006+z+.012*(1-math.cos(a))/2))
        fs=[[j*4+q,((j+1)%N)*4+q,((j+1)%N)*4+(q+1)%4,j*4+(q+1)%4] for j in range(N) for q in range(4) if 5<=j<=N-6];o=mesh('gstrap',vs,fs,S.black);S.skinnear(o,'Head')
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
    def ruck(S):
        # rucksack: rounded box with lid, rigid to Spine2
        yb=S.tV[(abs(S.tV[:,0])<.1)&(abs(S.tV[:,2]-1.25)<.1)][:,1].max()+.075
        pk=mat('ruck',(.20,.21,.17),.8);fabric_bump(pk,600,.4,.5)
        def rbox(n,c,s,mt,b=.05):
            x,y,z=np.array(s)/2;v=[(c[0]+a*x*(1-.12*(d>0)),c[1]+e*y,c[2]+d*z) for d in(-1,1) for e in(-1,1) for a in(-1,1)]
            o=mesh(n,v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],mt);m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=5;S.skinnear(o,'Spine2');return o
        rbox('ruck',(0,yb+.09,1.27),(.29,.18,.40),pk,.06);rbox('lid',(0,yb+.09,1.49),(.27,.20,.10),pk,.04);rbox('pocket',(0,yb+.20,1.20),(.20,.07,.20),pk,.03)
        rbox('rope1',(0,yb+.10,1.565),(.30,.12,.07),mat('mat',(.55,.12,.02),.8),.03)
        fr=lambda z,x:S.tV[(abs(S.tV[:,2]-z)<.04)&(abs(S.tV[:,0]-x)<.04)]
        for s in(-1,1):
            pts=[]
            for z in(1.10,1.18,1.26,1.34,1.41): pts.append((s*(.10+.035*(z-1.1)/.3),fr(z,s*.12)[:,1].min()-.062,z))
            zt=fr(1.45,s*.12)[:,2].max()+.062;pts+=[(s*.125,0,zt+.01),(s*.12,yb-.01,1.42)]
            pts=[pts[0]]+pts;vs=[];fs=[]
            for j,p in enumerate(pts):
                t=np.array(pts[min(j+1,len(pts)-1)])-np.array(pts[max(j-1,0)]);nn=np.cross(t,(1,0,0));nn/=np.linalg.norm(nn)+1e-9
                for a,b in((-.026,0),(.026,0),(.026,.012),(-.026,.012)): vs.append(np.array(p)+np.array([a,0,0])-nn*b*(1 if 1 else -1))
            for j in range(len(pts)-1):
                for q in range(4): fs.append([j*4+q,(j+1)*4+q,(j+1)*4+(q+1)%4,j*4+(q+1)%4])
            o=mesh('strap',vs[4:],[[i-4 for i in f] for f in fs if min(f)>=4],pk);S.sub(o,2);S.skinnear(o)
    def harness(S):
        web=mat('web',(.025,.03,.035),.7);fabric_bump(web,1200,.3);red=mat('webred',(.5,.03,.02),.6);S.metal=mat('alu',(.75,.76,.78),.25,1)
        k=S.H/1.75
        S.band('waist',(0,0,1.02*k),(0,.10,1),.026,.030,web,lambda p:abs(p[0])<.3 and .85<p[2]<1.2)
        S.band('waist2',(0,0,1.02*k),(0,.10,1),.007,.0365,red,lambda p:abs(p[0])<.3 and .85<p[2]<1.2)
        for s in(-1,1):
            S.band('leg',(s*.1,0,.80*k),(-s*.18,0,1),.022,.034,web,lambda p:p[0]*s>.004 and .6<p[2]<.95)
        S.band('chest',(0,0,1.30*k),(0,.0,1),.012,.028,web,lambda p:abs(p[0])<.19 and 1.2<p[2]<1.4)
        S.ruck()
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
