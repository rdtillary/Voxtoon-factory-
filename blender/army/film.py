"""Scene blocks. python film.py BLOCK OUT.blend   (env NF = frames). Each block sets its own ground, light, cast and drone move."""
import os,sys,json
BLOCK,_,ANG_=sys.argv[1].partition(':');sys.argv[1]=BLOCK;ANG_ and os.environ.__setitem__('ANGLE',ANG_)
if '@' in BLOCK:BLOCK,_,_s=BLOCK.partition('@');sys.argv[1]=BLOCK;os.environ['SKY']=_s
NFR=int(os.environ.setdefault('NF','150'))
CFGS=dict(buried=dict(build=False),climb=dict(build=False),camp10=dict(pit=False,blocks=350),peaks=dict(pit=False,blocks=350),flagdrone=dict(pit=False,debris=False,blocks=0),avalanche=dict(pit=False,debris=False,blocks=0),aftermath=dict(pit=False),night=dict(pit=False,flake=1.2),march=dict(pit=False,debris=False,blocks=0),
  search=dict(pit=False,blocks=420),dig=dict(),storm=dict(blocks=300),under=dict(build=False),shaft=dict(build=False),pulse=dict(build=False),radar=dict(build=False),stretcher=dict(pit=False,debris=False,blocks=0),heli=dict(pit=False,debris=False,blocks=0),lamps=dict(pit=False,debris=False,blocks=0),salute=dict(pit=False,debris=False,blocks=0),dogs=dict(pit=False,blocks=300))
WCFG=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/world.json')) if BLOCK[:2]=='w_' else {}       # world blocks: w_<world>_<action>
os.environ['CFG']=json.dumps(dict({} if BLOCK[2:7]=='snow_' else dict(env=BLOCK.split('_')[1]),**(dict(pit=False,debris=False,blocks=0) if BLOCK[2:7]=='snow_' else {}),**WCFG.get(BLOCK.split('_',2)[2],{})) if BLOCK[:2]=='w_' else CFGS.get(BLOCK,dict(pit=False,debris=False,blocks=0) if BLOCK[:2]=='k_' else {}))
from cast import *
D=N/FPS;ANG=os.environ.get('ANGLE','')
# second camera angles, for cuts inside a long line (a shot written as block:b)
ALT=dict(buried=[(0,(-.7,-5.6,-4.6),(-.2,0,-5.4)),(1.4,(.55,-3.0,-6.5),(1.3,.3,-7.0)),(3,(1.75,-1.45,-6.62),(1.85,.45,-7.12))],k_village2=[(0,(10,-9,8.5),(-4,14,2)),(3,(6.5,-3,7),(-6,18,2))],k_march=[(0,(-1.1,-7.2,.62),(0,-2,.7)),(3,(-.7,-8.6,.8),(0,-3.5,.7))],k_window=[(0,(1.5,1.0,1.5),(.3,5,1.7)),(3,(-.9,.9,1.7),(.2,5,1.7))],peaks=[(0,(15,-30,3.4),(0,5,3.4)),(3,(4.5,-8,2.0),(-.5,6,2.4))],avalanche=[(0,(-16,-62,36),(0,40,10)),(3,(-6,-44,24),(0,30,6))],night=[(0,(-8.4,-5.0,2.0),(-1.6,3,1.0)),(3,(-6.4,-3.0,1.2),(-1.4,3,1.0))],
  march=[(0,(1.1,-7.6,.34),(0,-2.5,.75)),(3,(.8,-8.9,.42),(0,-3.5,.9))],dig=[(0,(1.5,-1.9,.75),(-.5,.35,.05)),(3,(.35,-2.2,.55),(-.45,.35,.15))],stretcher=[(0,(1.5,-3.6,1.25),(-.1,.3,.85)),(3,(1.1,-5.6,1.45),(-.1,-1.6,.85))],
  heli=[(0,(-6.2,-2.6,1.0),(-2.4,7,2.2)),(1.5,(-5.6,-3.0,1.0),(.6,12,5)),(3,(-5.0,-3.4,1.1),(6,24,11))],lamps=[(0,(-.25,-.62,.20),(0,.1,.06)),(3,(.35,-.66,.17),(.05,.1,.06))],salute=[(0,(-2.0,-2.6,1.55),(-1.0,-1.0,1.55)),(3,(-1.25,-2.75,1.62),(-1.0,-1.0,1.58))],
  k_carry=[(0,(2.6,-3.4,2.3),(0,1.0,.4)),(3,(1.5,-5.2,1.9),(0,-.6,.4))],k_ambulance=[(0,(-2.7,-7.6,.6),(-.5,3,1)),(3,(-1.9,-8.4,.9),(0,2,1))],k_carrytop=[(0,(-3.3,-3.4,1.9),(0,1.6,.5)),(3,(-1.9,-5.6,1.5),(.1,-.2,.6))])
_drone=drone
def drone(keys,**k):
    if ANG and BLOCK in ALT:keys=scale(ALT[BLOCK]);k['floor']=None if BLOCK=='buried' else min(k.get('floor') or .5,.16)
    return _drone(keys,**k)
WHITE=(.80,.82,.84);BEIGE=(.62,.55,.42);OLIVE=(.10,.12,.055)
v3=lambda *a:np.array(a,float)
def tent(x,y,a,col=(.78,.22,.03),sq=1.):
    m=mat('tent',col,.6);dk=mat('tentd',tuple(c*.3 for c in col),.7);U=np.linspace(0,np.pi,25);V=np.linspace(-1,1,21);v=[]
    for t in V:
        k=max(0,1-abs(t)**3.2)**.5
        for u in U:v.append((1.25*k*math.cos(u)*(1+.03*math.cos(t*14)),2.3*t,sq*1.45*k*math.sin(u)**.8*(1+.035*math.cos(t*14)) if u<np.pi-1e-6 else 0))
    o=mesh('tent',v,[[i*25+j,i*25+j+1,i*25+j+26,i*25+j+25] for i in range(20) for j in range(24)],m);o.data.materials.append(dk)
    for k,p in enumerate(o.data.polygons):
        if k//24<4 and 8<=k%24<16:p.material_index=1
    o.location=(x,y,gz(x,y)-.12);o.rotation_euler=(0,0,a);return o
def hut(x,y,a):
    """white fibreglass arctic hut"""
    m=mat('hut',(.70,.73,.74),.45);U=np.linspace(0,np.pi,21);v=[(2.0*math.cos(u)*(1.0 if j%2 else 1.03),L,1.0*(j%2==j%2)*2.0*math.sin(u)**.7*(1. if j%2 else 1.03)) for j,L in enumerate(np.linspace(-3,3,13)) for u in U[:-1]]+[]
    n=20;o=mesh('hut',v,[[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(12) for j in range(n-1)]+[list(range(n)),list(range(12*n,13*n))[::-1]],m,smooth=False);d=mesh('door',[(-.45,3.12,0),(.45,3.12,0),(.45,3.12,1.6),(-.45,3.12,1.6)],[[0,1,2,3]],mat('door',(.12,.16,.10),.6))
    for q in(o,d):q.location=(x,y,gz(x,y)-.1);q.rotation_euler=(0,0,a)
def digpose(ph=0,per=1.9):
    def pose(t):
        class A:pass
        return None
    return pose
def diggers(L,cloth):   # reuse the shovel / probe cycles tuned in scene.Actor
    return [Actor(l,math.radians(a),k,p,d,cloth.get(i,False),c) for i,(l,a,k,p,d,c) in enumerate(L)]
def suits(): 
    import glob;return {int(os.path.basename(f)[4]):f for f in glob.glob(os.environ.get('SUITS','/tmp/suits')+f'/{BLOCK}/suit*.pc2')}
DIG=[((-.62,.30),20,'dig',0,1.9,WHITE),((.95,-.1),-75,'dig',.45,2.1,OLIVE),((-3.1,-.5),100,'probe',.2,2.4,WHITE),((1.9,3.0),-20,'probe',.7,2.2,BEIGE),((-4.6,5.4),40,'dig',.3,2.0,WHITE),((5.4,2.2),-60,'dig',.62,2.2,BEIGE),((-3.0,-2.5),150,'probe',.55,2.3,WHITE)]
def flags(P_):
    f_=mat('flag',(.8,.12,.02),.7)
    for x,y in P_:
        z=gz(x,y);cyl(.012,(x,y,z-.2),(x,y,z+1.55),steel,8);mesh('fl',[(x+i*.05,y+.02*math.sin(i*1.3+x),z+1.5-.22*j) for i in range(8) for j in(0,1)],[[i*2,i*2+2,i*2+3,i*2+1] for i in range(7)],f_)
def camp(dx=0,dy=0):
    hut(-6+dx,6+dy,.5);hut(5.5+dx,8+dy,-.35);tent(-1.5+dx,9+dy,.2);tent(9.5+dx,2+dy,-.8);flag(0+dx,3.2+dy,gz(dx,3.2+dy),4.5,1.8)
def scale(keys): # stretch camera timing to the clip
    e=keys[-1][0];return [(k[0]*D/e,)+tuple(k[1:]) for k in keys]
# ------------------------------------------------------------------ outdoor blocks
def peaks_():
    LENS_['k']=1.0;sky('dawn');camp()
    a=[Man(lambda t:dict(lean=4,head=(-5,10)),still(1.5,1,20))]
    snowfall(center=(0,-30,8),count=1500,box=14,vel=(-3,0,-.2))
    drone(scale([(0,(-420,-1250,560),(0,-300,330)),(1.2,(-190,-820,360),(60,0,170)),(2.4,(-70,-420,150),(10,40,40)),(3.6,(-26,-130,38),(0,20,6)),(5,(-7,-26,7.5),(0,5,2.5)),(6,(-3.4,-9,3.4),(.6,5,2.6))]),lens=18,bankk=.012,floor=1.2);finish(-.1)
def dig():
    sky('day');AC=diggers(DIG,suits());flags(((-6,3),(-9,9),(6.5,5),(9,12),(-4.5,-4.5),(5,-4)))
    for q in((-11,-1.5,.5),(-13.5,3.5,.2),(11.5,-2,2.4)):tent(*q)
    snowfall();drone(scale([(0.0,(-25,-60,17),(5,50,15)),(0.9,(-18,-41,15.5),(2,24,5)),(1.8,(-9.5,-21,6.2),(0,5,1.2)),(2.6,(-5.0,-8.6,1.9),(-.2,1.0,.4)),(3.3,(-.6,-4.6,1.35),(-.1,.6,0)),(4.0,(1.0,-2.3,.95),(-.1,.4,-.05)),(4.8,(2.7,-.9,1.05),(-.3,.2,-.05)),(5.6,(2.6,3.4,2.6),(-.6,-.4,-.1)),(6.4,(-2.6,6.4,7.0),(-.4,-1.5,-.4)),(7.2,(-9,9,17),(2,-9,0))]));finish()
def storm():
    sky('storm');diggers(DIG[:4],suits());snowfall(5200,6,(0,0,1.5),(-13,3,-1.5),(.004,.013),2,6);snowfall(1200,2.2,(0,-1.5,1.2),(-15,3,-1.5),(.003,.007),3,3)
    drone(scale([(0,(-2.9,-3.4,1.2),(-.3,.3,.1)),(1.4,(-.8,-3.0,.95),(0,.3,.1)),(2.8,(1.3,-2.7,1.1),(0,.2,.05))]),lens=17,shake=.045);finish(-.05)
def night():
    sky('night');flag(1.2,2.5,gz(1.2,2.5)-.3,3.4,1.5,1.6);tent(-3.4,3.0,.5,sq=.45);tent(5.2,7.5,-.4,sq=.35);snowfall(6000,8,(0,-2,2),(-11,2,-1.2),(.003,.008),2,7)
    lamp((-3.4,2.7,gz(-3.4,2.7)+.35),26,(1,.55,.22),.2);drone(scale([(0,(-7,-10,1.5),(.6,3,1.4)),(2.2,(-3.6,-4.6,.95),(.8,3,1.4)),(4,(-.8,-1.8,1.0),(1.3,3,1.6)),(5.5,(1.9,-.6,1.5),(1.6,3,2.0))]),lens=17,shake=.035);finish(.75)
def aftermath():
    sky('dawn');tent(-2.2,1.6,.7,sq=.4);tent(3.6,5.5,-.6,sq=.3);f=flag(.6,2.6,gz(.6,2.6)-1.6,3.6,1.6,.8)
    for i in range(16):
        a=rng.uniform(0,6.3);x,y=rng.normal(0,3.2),rng.uniform(-1,7);L=rng.uniform(.4,1.6);z=gz(x,y);cyl(.02,(x,y,z-.1),(x+L*math.cos(a),y+L*math.sin(a),z+rng.uniform(.0,.5)),steel if i%2 else handle,8)
    snowfall(2600,8,(0,0,3),(-3,.6,-.3));drone(scale([(0,(8,-10,1.5),(1,3,1.2)),(1.4,(3.2,-2.4,.95),(.4,3,1.0)),(2.5,(-1.2,-1.6,2.4),(.5,3,.9)),(3.4,(-3.5,-3.5,7),(.6,3.4,0))]),lens=17);finish(0)
def march_():
    sky('blue');n=9
    for i in range(n):
        m=Man(walk(1.0,1.15,i*.37,15,head=(-9,0)),march(.55*math.sin(i*1.7),i*1.75-3,0,1.0),suitcol=(WHITE,WHITE,BEIGE,WHITE,OLIVE)[i%5],pack=True)
        headlamp(m)
    snowfall(3200,8,(0,0,2),(-6,1.5,-.8),(.004,.011));drone(scale([(0,(4.6,-10,2.6),(0,-3,1.1)),(1.2,(1.9,-6.6,1.25),(0,-1.5,1.15)),(2.4,(1.45,-2.6,1.45),(-.1,3.5,1.1)),(3.3,(2.0,1.6,2.9),(-.2,8,1.0))]),lens=17);finish(.55)
def headlamp(m,e=60):
    o=lamp((0,0,0),e,(1,.93,.8),.02,'SPOT',angle=1.0);c=o.constraints.new('CHILD_OF');c.target=m.rig;c.subtarget=P+'Head';c.use_scale_x=False;b=m.S.rest[P+'Head'];hc=m.S.hc
    o.matrix_basis=Matrix.Identity(4);c.inverse_matrix=b.inverted();o.location=(0,hc[1]-.21,hc[2]+.01);o.rotation_euler=(math.radians(-66),0,0)
    g=mesh('bulb',[(x*.016,hc[1]-.128,hc[2]+.012+z*.016) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))],[[0,1,2,3]],bulb());m.S.skinnear(g,'Head')
def bulb():
    m=bpy.data.materials.get('bulb')
    if not m:m=mat('bulb');b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.95,.85,1);b.inputs['Emission Strength'].default_value=40;m.cycles.emission_sampling='NONE'
    return m
def salute():
    sky('dawn');flag(0,0,gz(0,0),5.2,2.4,1.1);a=(.17,-.30,1.60)
    Man(lambda t:dict(lean=-2,head=(4,0),hands={'r':((-.235,-.135,1.565),(.80,-.10,.55),(.10,-.75,-.60)),'l':((.235,-.02,.80),(0,-.05,-1),(-1,0,0))},elbow={'r':(-.9,-.05,1.35)},feet={'l':(.07,0,0,0,8),'r':(-.07,0,0,0,-8)}),still(-1.0,-1.0,-14),cloth=suits().get(0,False),goggles=False,curl=.12)
    snowfall(1800,8,(0,0,3),(-3,.6,-.3));drone(scale([(0,(-2.1,-3.2,1.25),(-1.0,-1.0,1.5)),(1.5,(-.1,-3.5,1.35),(-.9,-.9,1.55)),(3.2,(2.3,-2.6,2.0),(-.7,-.5,1.9)),(5.2,(5.5,-3.2,4.6),(-.4,-.2,2.4)),(8.5,(11,-9,10),(-.5,3,3.6))]),lens=18);finish(0)
def flagdrone():
    """closing shot: patrol standing by the flag, the drone circles and climbs away; space on top for the comment text"""
    sky('day');flag(0,0,gz(0,0),4.6,2.2,1.0)
    for i,(x,y,a) in enumerate(((-1.1,.2,-8),(1.15,.25,8),(-2.2,.9,-14),(2.3,1.0,12))):
        Man(lambda t,i=i:dict(lean=-1,head=(2+1.5*math.sin(t*.8+i),3*math.sin(t*.5+i*2)),hands={k:((s*.17,.12,.93),(-s*.8,.1,-.5),(0,1,0)) for k,s in(('l',1),('r',-1))},elbow={'l':(.75,.45,1.15),'r':(-.75,.45,1.15)},feet={'l':(.17,0,0,0,10),'r':(-.17,0,0,0,-10)}),still(x,y,a),suitcol=(WHITE,OLIVE,WHITE,BEIGE)[i])
    snowfall(2000,8,(0,0,3),(-3,.6,-.3));drone(scale([(0,(-3.6,-5.2,1.0),(0,0,1.7)),(1.6,(.6,-5.0,1.25),(0,0,1.9)),(3.4,(4.6,-6.4,3.2),(0,.4,2.6)),(6,(13,-17,12),(0,6,5))]),lens=18);finish(0)
CLIMB=lambda u:float(ss(.10,.84,u))**1.15       # share of the height reached at time u (0..1); post.py uses the same curve for the counter
def climb():
    """how high is it: from a green valley a height scale runs up a giant snow mountain, marker and camera climb with it (1 unit = 10 m, top = 19,600 ft)"""
    LENS_['k']=1.0;sky('day');TOP=597.4;ft=TOP/19600;cx,cy=95.,150.
    def H(X,Y):
        x,y=X-cx,Y-cy;r0=np.hypot(x,y);w_=np.clip(r0/90,0,1);x=x+w_*85*fbm(X/210,Y/210,0*X+11,4);y=y+w_*85*fbm(X/210,Y/210,0*X+17,4);r=np.hypot(x,y*.88);k=np.clip(1-r/640,0,1)
        r1=1-2*np.abs(fbm(X/210+5,Y/210,0*X+3,3));r2=1-2*np.abs(fbm(X/82,Y/82+4,0*X+6,4));r3=1-2*np.abs(fbm(X/30,Y/30,0*X+9,4));e_=np.clip(r0/45,0,1)
        h=TOP*(.34*k+.66*k**1.85)+e_*k**.55*(95*(r1-.72)+62*(r2-.70)+22*(r3-.7));h=np.minimum(h,TOP*(1-.27*np.clip(r0/150,0,1)**1.15)+7*np.clip(r0/40,0,1)*fbm(X/24,Y/24,0*X+21,4))
        for bx,by,bh,br in((-520,420,430,520),(640,520,470,560),(120,980,520,700),(-900,900,520,700),(1000,1000,500,700)):
            q=np.clip(1-np.hypot(X-bx,Y-by)/br,0,1);h=np.maximum(h,bh*(.3*q+.7*q**2)*(1-.5*np.abs(fbm(X/150+bx,Y/150,0*X+7,6)))+18*np.abs(fbm(X/26,Y/26,0*X+9,5))*q**.4)
        return h+3.5*fbm(X/60,Y/60,0*X+1,4)+2
    U=np.sign(np.linspace(-1,1,760))*np.abs(np.linspace(-1,1,760))**1.5;v,q=grid(U*1500+cx*.5,np.concatenate([np.linspace(-640,250,620),np.linspace(252,1700,260)]),H)
    m=mat('valley',(.2,.2,.2),.85);o=fastmesh('mount',v,q,m);n_=np.empty(len(v)*3,np.float32);o.data.vertices.foreach_get('normal',n_);nz=n_.reshape(-1,3)[:,2];X,Y,Z=v.T;w=fbm(X/38,Y/38,0*X+3,5);w2=fbm(X/9,Y/9,0*X+8,4)
    g=np.array([.040,.075,.022]);g2=np.array([.105,.115,.040]);rk=np.array([.085,.072,.062]);rk2=np.array([.16,.145,.135]);sn=np.array([.84,.88,.93]);t=lambda a,b,x:np.clip((x-a)/(b-a),0,1)[:,None]
    c=g+(g2-g)*t(-.2,.25,w);R_=rk+(rk2-rk)*t(-.25,.3,w2);c=c+(R_-c)*np.maximum(t(105,190,Z+70*w),t(.80,.62,nz)*t(20,60,Z));s_=t(190,275,Z+95*w)*t(.26,.50,nz+.20*w2);c=c+(sn-c)*s_
    a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel());nt=m.node_tree;k=nt.nodes.new('ShaderNodeVertexColor');k.layer_name='c';nt.links.new(k.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']);haze(m,2300,.75)
    # forest dots and a few village roofs near the foot of the scale
    B=bmesh.new();bmesh.ops.create_cone(B,segments=7,radius1=1,radius2=0,depth=2.6);me=bpy.data.meshes.new('fir');B.to_mesh(me);me.materials.append(mat('fir',(.020,.045,.018),.9));k=0
    XY=np.stack([rng.normal(20,190,5000),rng.uniform(-500,-60,5000)],1);HH=H(XY[:,0],XY[:,1]);ok=(HH<120)&(fbm(XY[:,0]/50,XY[:,1]/50,0*HH+4,3)>-.02)&~((abs(XY[:,0])<14)&(XY[:,1]<-400))
    for (x,y),h in list(zip(XY[ok],HH[ok]))[:1500]:
        q=bpy.data.objects.new('fir',me);sc.collection.objects.link(q);z=rng.uniform(1.3,2.6);q.location=(x,y,h+z);q.scale=(z,z,z*1.3)
    for k in range(26):
        x,y=rng.uniform(-75,85),rng.uniform(-505,-380);z=float(H(np.array([[x]]),np.array([[y]]))[0,0]);s=rng.uniform(1.5,2.5);
        if abs(x)<13:continue
        q=mesh('vil',[(-s,-s*.7,-1),(s,-s*.7,-1),(s,s*.7,-1),(-s,s*.7,-1),(-s,-s*.7,s),(s,-s*.7,s),(s,s*.7,s),(-s,s*.7,s),(-s,0,s*1.7),(s,0,s*1.7)],[[0,1,5,4],[2,3,7,6],[1,2,6,9,5],[3,0,4,8,7],[4,5,9,8],[6,7,8,9]],mat('wall',(.62,.55,.45),.8),smooth=False);q.data.materials.append(mat('roofr',(.42,.09,.04),.6));q.data.polygons[4].material_index=q.data.polygons[5].material_index=1;q.location=(x,y,z);q.rotation_euler=(0,0,rng.uniform(-.5,.5))
    # the scale
    def em(n,col,e):
        m=mat(n,col,.6);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=e;m.cycles.emission_sampling='NONE';return m
    W=em('scw',(.95,.95,.95),.55);O_=em('sco',(1,.22,.0),.35);K=em('sck',(.03,.04,.06),.0);ry=-430.;rx=-8.
    def bx(n,x0,x1,z0,z1,m,y0=-1.,y1=1.):return mesh(n,[(rx+x,ry+y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],m,smooth=False)
    zg=0
    for k in range(20):
        z0,z1=k*1000*ft,min(19600,(k+1)*1000)*ft;bx('bar',-2.6,2.6,z0,z1,O_ if k%2 else W)
    for k in range(0,197):
        big=k%20==0;mid=k%10==0
        if k%2 and not mid:continue
        bx('tick',2.6,17 if big else 11 if mid else 6.5,k*100*ft-(.55 if mid else .22),k*100*ft+(.55 if mid else .22),W)
    def text(s,x,z,size,mt):
        c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=.35;c.align_y='CENTER';c.offset=.18;c.materials.append(mt);o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);o.location=(rx+x,ry-1.2,z);o.rotation_euler=(math.pi/2,0,0)
        c2=c.copy();c2.materials.clear();c2.materials.append(K);c2.offset=.75;c2.extrude=.1;o2=bpy.data.objects.new('ts',c2);sc.collection.objects.link(o2);o2.location=(rx+x+.35,ry+.3,z-.35);o2.rotation_euler=o.rotation_euler;return o
    for k in range(2000,19000,2000):text(f'{k:,} FT',19,k*ft,9.5,W)
    text('GROUND',19,3.2,9.5,W);text('19,600 FT',19,TOP,15,O_);bx('topl',-9,17,TOP-.9,TOP+.9,O_)
    mk=mesh('mk',[(-15,-2,5),(-4,-2,0),(-15,-2,-5),(-15,2,5),(-4,2,0),(-15,2,-5)],[[0,2,1],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]],O_,smooth=False)
    # flag on the summit
    fz=float(H(np.array([[cx]]),np.array([[cy]]))[0,0]);cyl(.5,(cx,cy,fz-3),(cx,cy,fz+26),steel,8)
    for i,cc in enumerate(((.05,.22,.03),(.9,.9,.9),(.95,.34,.05))):mesh('fl',[(cx+x,cy+1.5*math.sin(x*.4),fz+10+5*i+z) for x in np.linspace(0,24,13) for z in(0,5)],[[a*2,a*2+2,a*2+3,a*2+1] for a in range(12)],em('fc%d'%i,cc,.25))
    # cloud belt the camera passes
    pm=puffmat('cloud',(.95,.97,1),.62,.34);CL=[]
    for k in range(5):
        B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=5,radius=1);V=np.array([w_.co for w_ in B.verts]);V=V*(1+.42*np.abs(fbm(V[:,0]*1.6+k*7,V[:,1]*1.6,V[:,2]*1.6,4))[:,None]);[setattr(w_,'co',c_) for w_,c_ in zip(B.verts,V)];cm=bpy.data.meshes.new('cl');B.to_mesh(cm);cm.materials.append(pm);[setattr(p,'use_smooth',True) for p in cm.polygons];CL.append(cm)
    for k in range(34):
        a=rng.uniform(0,6.3);r=rng.uniform(330,900);x,y=cx+r*math.cos(a),cy+r*math.sin(a);z0=rng.normal(320,30)
        if abs(x-20)<120 and y<-150 or y<-420:continue
        for j in range(9):
            q=bpy.data.objects.new('cl',CL[j%5]);sc.collection.objects.link(q);u_=rng.normal(0,1,3);s=rng.uniform(16,38)*(1-.22*abs(u_[0]));s=max(s,8);q.location=(x+44*u_[0],y+26*u_[1],z0+7*u_[2]);q.scale=(s*1.35,s*1.1,s*.62);q.rotation_euler=(0,0,rng.uniform(0,6.3))
    T=np.arange(0,N+2)/N;keys=[]
    for f in range(-1,N+3):
        z=TOP*CLIMB(max(0,f-1)/N);mk.location=(rx,ry,z);mk.keyframe_insert('location',frame=f)
    for fc in human.fcurves(mk):
        for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    for u in np.linspace(0,1,41):
        z=TOP*CLIMB(u);p=float(ss(.86,1.,u))**1.6;a=float(ss(0,.30,u));P0=np.array([34-6*a,-556-34*math.sin(math.pi*min(1,u/.85)),7+z*.985]);L0=np.array([18+8*a,-430+0*u,(1-a)*62+a*(z+8*(1-u))+z*(1-a)]);P1=np.array([cx-10,cy-95,TOP+34]);L1=np.array([cx,cy,fz+4]);keys.append((u*D,tuple(P0*(1-p)+P1*p),tuple(L0*(1-min(1,p*2.2))+L1*min(1,p*2.2))))
    drone(keys,lens=15,shake=.006,floor=None,bankk=.0);finish(.05)
def camp10():
    """fast dive out of the sky down to the post: ten jawans in front of their tents"""
    LENS_['k']=1.0;sky('day');camp()
    P10=[(-2.0,1.0,8),(-1.05,.55,4),(-.05,.35,0),(.95,.55,-4),(1.9,1.0,-8),(-2.5,2.3,10),(-1.5,2.0,4),(-.5,1.85,2),(.5,1.85,-3),(1.5,2.1,-6)]
    for i,(x,y,a) in enumerate(P10):
        Man(lambda t,i=i:dict(lean=2+1.2*math.sin(t*1.1+i),head=(-2+3*math.sin(t*.9+i*1.7),(8 if x<0 else -8)*math.sin(t*.6+i)),hands={'l':((.16,-.16,1.12),(-1,-.2,.1),(0,-.3,1)),'r':((-.10,-.19,1.06),(1,-.2,.1),(0,-.3,1))} if i%3==1 else {k:((s*.25,-.02,.86),(0,-.1,-1),(-s,0,0)) for k,s in(('l',1),('r',-1))},feet={'l':(.13,0,0,0,10),'r':(-.13,0,0,0,-10)}),still(x,y,-a),suitcol=(WHITE,OLIVE,WHITE,BEIGE,WHITE,OLIVE,WHITE,WHITE,OLIVE,BEIGE)[i],pack=i in(5,8))
    snowfall(2200,7,(0,-3,2),(-3,.6,-.4),(.003,.008),2,4)
    drone(scale([(0,(-60,-560,330),(0,-60,120)),(.55,(-22,-250,130),(0,-10,20)),(1.05,(-6,-85,34),(0,2,3)),(1.5,(-1.5,-17,5.4),(0,1.2,1.5)),(2.0,(.15,-5.0,1.62),(0,1,1.42)),(2.9,(.35,-3.7,1.55),(0,1,1.45))]),lens=18,bankk=.006,floor=1.1);finish(.0)
def lamps():
    LENS_['k']=1.0;sky('blue');cl=mat('clay',(.38,.15,.07),.8);fm=mat('flame');b=fm.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.48,.12,1);b.inputs['Emission Strength'].default_value=26;fm.cycles.emission_sampling='NONE'
    for i in range(9):
        x=(i-4)*.42;y=.10*abs(i-4)**1.5;z=gz(x,y);pr=[(.0,.0),(.055,.0),(.085,.028),(.09,.045),(.075,.040),(.0,.022)];n=24;vs=[(x+r*math.cos(t)*1.0,y+r*math.sin(t)*(1.25 if math.sin(t)<-.8 else 1),z+h) for r,h in pr for t in np.linspace(0,2*np.pi,n,endpoint=False)];mesh('diya',vs,[[a*n+j,a*n+(j+1)%n,(a+1)*n+(j+1)%n,(a+1)*n+j] for a in range(5) for j in range(n)],cl)
        o=mesh('fl',[(.013*math.sin(math.pi*u**.75)*math.cos(t),.013*math.sin(math.pi*u**.75)*math.sin(t),.062*u) for u in np.linspace(0,1,9) for t in np.linspace(0,2*np.pi,10,endpoint=False)],[[a*10+j,a*10+(j+1)%10,(a+1)*10+(j+1)%10,(a+1)*10+j] for a in range(8) for j in range(10)],fm);o.location=(x,y-.055,z+.042);l=lamp((x,y-.06,z+.10),1.1,(1,.55,.2),.02)
        for f in range(-1,N+3,3):
            k=float(fbm(np.array(f*.11),np.array(i*3.),np.array(0.),2));o.rotation_euler=(k*.5,.35+k*.6,0);o.scale=(1,1,1+k*.5);l.data.energy=1.1*(1+k*.7);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f);l.data.keyframe_insert('energy',frame=f)
    snowfall(1300,3,(0,0,1),(-.9,.2,-.35),(.002,.005),4,3);drone(scale([(0,(-2.4,-1.5,.42),(-.9,.1,.08)),(1.6,(-.2,-1.35,.34),(.1,.1,.10)),(3.2,(1.5,-2.2,.85),(.1,.6,.2))]),lens=20,floor=.2,shake=.008);finish(.5)
def stretcher():
    sky('day');v=.95;w=.31;base=march(0,1.5,0,v);H=lambda x,y:((x,y,.80),(0,-.25,-1),(-1 if x>0 else 1,0,0))
    for i,(dy,xx) in enumerate(((-1.35,0),(1.35,0))):
        g={'l':((w,-.02,.83),(0,-.3,-1),(-1,0,0)),'r':((-w,-.02,.83),(0,-.3,-1),(1,0,0))}
        Man(walk(v,1.15,i*.5,9,hands=lambda t,g=g:g,head=(-4,0)),march(0,1.5+dy,0,v),suitcol=(WHITE,OLIVE)[i])
    for i,(x,y,c) in enumerate(((-1.1,.3,WHITE),(1.15,.9,BEIGE),(-1.4,3.1,OLIVE),(1.5,3.6,WHITE))):Man(walk(v,1.15,.2*i,10,head=(-5,(-14,14)[i%2])),march(x,1.5+y,0,v),suitcol=c,pack=i>1)
    e=empty('st');z0=.80;rail=mat('rail',(.55,.56,.58),.35,1);red=mat('red',(.55,.07,.04),.7)
    for s in(-1,1):o=cyl(.018,(s*w,-1.45,z0),(s*w,1.45,z0),rail);o.parent=e
    vs=[(x*w,y,z0-.05*(1-x*x)) for y in np.linspace(-1.02,1.02,12) for x in np.linspace(-1,1,9)];o=mesh('bed',vs,[[j*9+i,j*9+i+1,j*9+i+10,j*9+i+9] for j in range(11) for i in range(8)],mat('canvas',(.12,.15,.07),.8));o.parent=e
    vs=[];                                  # blanket-wrapped body
    for y in np.linspace(-.62,.98,34):
        r=.215*(1-.22*ss(.1,.95,y))*(1+.03*math.sin(y*40)) ;hgt=.24*(1-.25*ss(.0,.8,y))+.05*math.exp(-((y-.88)/.08)**2)
        for a in np.linspace(0,np.pi,17):vs.append((r*math.cos(a)*1.12*(1 if y>-.60 else 1),y,z0-.03+hgt*math.sin(a)**.8*(1+.06*float(fbm(np.array(y*5.),np.array(a*2),np.array(0.),3)))))
    o=mesh('blanket',vs,[[j*17+i,j*17+i+1,j*17+i+18,j*17+i+17] for j in range(33) for i in range(16)]+[list(range(17)),list(range(33*17,34*17))],red);o.parent=e
    S=human.Soldier(cloth=False,goggles=False,asleep=True);hc=S.hc
    for o in list(S.objs):
        if o.name.split('.')[0] in('parka','suit','boots','gloves','hood'):o.hide_render=True
    S.rig.parent=e;S.rig.matrix_basis=Matrix.Translation((0,-.62+S.H*.835,z0+.09))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.pi,4,'Z')
    held(e,lambda t:base(t)@Matrix.Translation((0,0,-.02+.018*math.cos(4*math.pi*t/1.15))));snowfall(2200,8,(0,-2,3),(-3,.6,-.3))
    drone(scale([(0,(4.2,-6.5,1.6),(0,.5,.9)),(1.6,(1.9,-3.6,1.55),(0,.2,.85)),(3.2,(-1.6,-3.9,1.9),(0,-1.2,.85)),(5,(-4.6,-7.0,5.0),(0,-2,.8))]),lens=18);finish()
def heli():
    sky('dawn');h=helicopter();p=lambda t:(-2+1.0*t+.7*t*t,8+2*t+1.3*t*t,gz(-2,8)+1.9+1.6*t+.55*t*t)
    held(h,lambda t:Matrix.Translation(p(t))@Matrix.Rotation(math.radians(152),4,'Z')@Matrix.Rotation(math.radians(9+3*math.sin(t*2)),4,'X')@Matrix.Rotation(math.radians(5*math.sin(t*1.4)),4,'Y'))
    for i,(x,y,a) in enumerate(((-5,2,150),(-3.4,1.2,165),(3.8,2.0,205))):
        k=i;Man(lambda t,k=k:dict(lean=10,head=(-22,0),hands={'r':((-.42,-.22,1.62+.05*math.sin(t*7+k)),(-.15,-.1,1),(0,-1,0))} if k!=1 else dict(hands={}).get('x',{})),still(x,y,a),suitcol=(WHITE,OLIVE,WHITE)[i],curl=.3)
    snowfall(4200,9,(0,6,2.5),(-7,-3,.6),(.004,.013),2,8);q=lambda t,a,b,c:tuple(np.array(p(t))+np.array((a,b,c)));drone([(0,(-7.5,-1.5,1.3),p(0)),(D*.35,q(D*.35,-5.5,-7.5,-1.6),q(D*.35,0,0,.2)),(D*.7,q(D*.7,3.5,-9.5,1.6),q(D*.7,0,0,.3)),(D,q(D,9,-7.5,3.6),q(D,0,2,.4))],lens=17);finish(.0)
def helicopter():
    e=empty('heli');body=mat('oliv',(.075,.085,.045),.42);gl=mat('hglass',(.02,.03,.045),.06,.3);dk=mat('hd',(.03,.03,.032),.5);sec=[(-2.15,.05,.05,-.12),(-2.0,.38,.34,-.08),(-1.6,.68,.66,.0),(-1.0,.84,.86,.08),(-.2,.88,.92,.10),(.7,.86,.90,.12),(1.3,.70,.72,.22),(1.8,.42,.46,.36),(2.4,.22,.24,.46),(4.2,.15,.16,.52),(6.2,.10,.12,.60),(6.4,.03,.05,.62)];n=28;vs=[]
    for y,w,hh,z in sec:
        for t in np.linspace(0,2*np.pi,n,endpoint=False):vs.append((w*abs(math.cos(t))**.75*np.sign(math.cos(t)),y,z+hh*abs(math.sin(t))**.8*np.sign(math.sin(t))))
    o=mesh('fus',vs,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(sec)-1) for j in range(n)],body);o.data.materials.append(gl);O=[o]
    for k,p in enumerate(o.data.polygons):
        i,j=divmod(k,n);t=(j+.5)/n
        if (i<3 and t<.52) or (i in(3,4) and (.03<t<.16 or .34<t<.47)):p.material_index=1
    human.Soldier.sub(None,o,1);O+=[cyl(.10,(0,.1,.9),(0,.1,1.62),dk),cyl(.42,(0,.55,.98),(0,1.7,.86),body,20,.3)]
    for s in(-1,1):O+=[cyl(.045,(s*.95,-1.7,-1.35),(s*.95,1.6,-1.35),dk),cyl(.03,(s*.95,-1.7,-1.35),(s*.95,-2.1,-1.15),dk),cyl(.032,(s*.5,-.8,-.6),(s*.95,-.8,-1.35),dk),cyl(.032,(s*.5,.8,-.6),(s*.95,.8,-1.35),dk)]
    O.append(mesh('fin',[(0,5.7,.6),(0,6.4,.6),(0,6.9,1.75),(0,6.5,1.75),(.03,5.7,.6),(.03,6.4,.6),(.03,6.9,1.75),(.03,6.5,1.75)],[[0,1,2,3],[7,6,5,4],[0,3,7,4],[1,2,6,5]],body,smooth=False));O.append(mesh('stab',[(-1.0,4.7,.55),(1.0,4.7,.55),(1.0,5.1,.55),(-1.0,5.1,.55)],[[0,1,2,3]],body))
    # tricolour roundel on both sides
    for s in(-1,1):
        for r,c in((.30,(.85,.22,.03)),(.20,(.9,.9,.9)),(.10,(.02,.25,.04))):O.append(mesh('rd',[(s*(.905+.004*(.3-r)*10),.95+r*math.cos(t)*.9,.15+r*math.sin(t)*.9) for t in np.linspace(0,2*np.pi,24,endpoint=False)],[list(range(24))[::s]],mat('rd',c,.5)))
    rt=empty('rotor');rt.parent=e;rt.location=(0,.1,1.62);bl=[mesh('bl',[(-.16,0,0),(.16,0,.02),(.16,5.1,.12),(-.16,5.1,.1)],[[0,1,2,3]],dk) for _ in range(3)]
    for i,b in enumerate(bl):b.parent=rt;b.rotation_euler=(0,0,i*2*math.pi/3)
    tr=empty('tail');tr.parent=e;tr.location=(-.16,6.55,1.1);[setattr(b,'parent',tr) or setattr(b,'rotation_euler',(i*math.pi/2,0,0)) for i,b in enumerate([mesh('tb',[(0,-.05,0),(0,.05,0),(0,.05,.85),(0,-.05,.85)],[[0,1,2,3]],dk) for _ in range(4)])]
    for f in(-1,N+3):rt.rotation_euler=(0,0,f*.92);rt.keyframe_insert('rotation_euler',frame=f);tr.rotation_euler=(f*1.7,0,0);tr.keyframe_insert('rotation_euler',frame=f)
    for q in(rt,tr):
        for fc in human.fcurves(q):
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    join(O,'x');[setattr(o,'parent',e) for o in O];return e

# ------------------------------------------------------------------ under the snow
def cave(cx,cy,cz,rx,ry,rz,open_up=None,seed=0):
    """inside of an ice cavity; open_up=(x,y,radius) cuts a hole in the roof"""
    m=mat('cave',(.45,.66,.82),.45);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');t=lookup(n,L,g,2.6);t.projection='BOX';t.projection_blend=.3;u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=.05;u.inputs['Strength'].default_value=.9;L.new(t.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal'])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.28;e[0].color=(.34,.55,.72,1);e[1].position=.74;e[1].color=(.74,.83,.90,1);L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    U=np.linspace(0,2*np.pi,241)[:-1];V=np.linspace(0,np.pi,121);A,B_=np.meshgrid(U,V);X,Y,Z=np.sin(B_)*np.cos(A),np.sin(B_)*np.sin(A),np.cos(B_);k=1+.28*fbm(X*2.2+seed,Y*2.2,Z*2.2,5)+.10*np.abs(fbm(X*7,Y*7+seed,Z*7,3))
    X,Y,Z=cx+rx*X*k,cy+ry*Y*k,cz+rz*Z*k;fl=cz-rz*.62;Z=np.where(Z<fl,fl+.05*fbm(X*4,Y*4,0*X+seed,4)+.0*(Z-fl),Z);v=np.stack([X,Y,Z],-1).reshape(-1,3);n_=240;i=np.arange(120*n_).reshape(120,n_);j=np.roll(i,-1,1);q=np.stack([i,j,j+n_,i+n_],-1).reshape(-1,4)
    if open_up is not None:c=v[q].mean(1);q=q[~((np.hypot(c[:,0]-open_up[0],c[:,1]-open_up[1])<open_up[2])&(c[:,2]>cz))]
    fastmesh('cave',v,q,m);return fl,m
def rubble(cx,cy,z,n,r0,r1,s0,s1,m):
    for _ in range(n):
        a=rng.uniform(0,6.3);r=rng.uniform(r0,r1);B=blkmesh();o=bpy.data.objects.new('rb',B);sc.collection.objects.link(o);s=rng.uniform(s0,s1);o.location=(cx+r*math.cos(a),cy+r*math.sin(a),z+s*.2);o.scale=(s,s*rng.uniform(.6,1),s*rng.uniform(.5,.9));o.rotation_euler=rng.uniform(0,6.3,3)
_bk=[]
def blkmesh():
    if len(_bk)<6:
        B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=3,radius=1);V=np.array([w.co for w in B.verts])
        for _ in range(9):d=rng.normal(size=3);d/=np.linalg.norm(d);c=rng.uniform(.4,.75);V-=np.maximum(V@d-c,0)[:,None]*d
        for w,c in zip(B.verts,V):w.co=c
        me=bpy.data.meshes.new('rb');B.to_mesh(me);me.materials.append(bpy.data.materials.get('cave') or SN);_bk.append(me);return me
    return _bk[int(rng.integers(6))]
def fallen(x,y,z,yaw,br=1.,**kw):
    """jawan lying on his back, knees a little bent, one hand on the chest; breathing"""
    B=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Translation((0,.9,.12))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.pi,4,'Z')
    return Man(lambda t:dict(lean=5+br*1.6*math.sin(t*2.1),head=(8,24),hands={'l':((.07,-.215-br*.006*math.sin(t*2.1),1.17),(-.9,-.05,.25),(0,1,.1)),'r':((-.36,-.02,.80),(-.1,-.1,-1),(0,1,0))},elbow={'l':(.7,.12,1.0)},feet={'l':(.12,-.20,.16,18,14),'r':(-.13,.0,.02,24,-22)},knee={'l':(.35,-2.4,.8),'r':(-.8,-2.,.6)}),lambda t:B,goggles=False,asleep=True,curl=.45,step=4,**kw)
def cavelight(kind='blue'):
    w=bpy.data.worlds.new('w');sc.world=w;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.24,.42,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
def drift(n,x,y,z,r,h):
    m=mat('mote',(1,1,1),.6);r2=np.random.default_rng(4);p=np.c_[r2.uniform(-r,r,n)+x,r2.uniform(-r,r,n)+y,r2.uniform(0,h,n)+z];t=np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])/1.7;s=r2.uniform(.0012,.0035,n);v=(p[:,None]+t[None]*s[:,None,None]).reshape(-1,3);i=np.arange(n)[:,None]*4;o=fastmesh('mote',v,np.concatenate([i+np.array([[0,1,2]]),i+np.array([[0,3,1]]),i+np.array([[0,2,3]]),i+np.array([[1,3,2]])]),m)
    for f,d in((1,0),(N,-.25*D)):o.location=(0,.1*d,d);o.keyframe_insert('location',frame=f)
def halfburied(fl,x,y,m,yaw=0):
    """snow heaped over the legs and one side"""
    g=np.linspace(-1.5,1.5,150);X,Y=np.meshgrid(g+x,g+y);c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw));u=(X-x)*c+(Y-y)*s;w=-(X-x)*s+(Y-y)*c;Z=fl-.04+.46*ss(.25,.75,w)*ss(1.2,.45,np.abs(u))+.20*ss(.16,.5,np.abs(u))*ss(1.4,.6,np.abs(u))*ss(-1.2,-.3,w)+.06*fbm(X*5,Y*5,0*X+2,4)
    fastmesh('heap',np.stack([X,Y,Z],-1).reshape(-1,3),grid(g,g,lambda a,b:a*0)[1],SN)
def under():
    LENS_['k']=1.0;cavelight();fl,m=cave(0,0,0,1.75,2.1,1.0);fallen(0,-.1,fl,0);halfburied(fl,0,0,m);rubble(0,0,fl,34,.75,1.7,.05,.24,m)
    lamp((.55,-1.0,.62),16,(.45,.72,1),.25);lamp((-1.0,.9,.5),9,(.35,.62,1),.3);lamp((.9,-1.25,fl+.35),3.2,(1,.66,.35),.08);drift(500,0,-.5,fl,1.3,1.3)
    breath(0,-.98,fl+.36);drone(scale([(0,(1.05,.75,.42),(0,-.55,fl+.2)),(1.6,(.78,-.35,.12),(0,-.80,fl+.22)),(3.6,(.50,-1.12,fl+.62),(.0,-.88,fl+.20))]),lens=20,floor=None,shake=.012);finish(.15)
def buried():
    """cut-away of the snow: ten jawans buried at different depths, still and cold; only the deepest one breathes (warm light)"""
    LENS_['k']=1.0;sky('blue');fl,m=cave(0,90,0,1,1,1);P=[]
    for r in range(5):
        for c in(-1,1):P.append((c*1.30+.16*math.sin(r*2.3+c),-1.25-1.45*r+.24*math.sin(r*1.7+c*1.3)))
    P[9]=(1.25,-7.05);W_,HH=1.22,.50
    def Y(X,Z):
        y=.10*fbm(X*.9,Z*.9,0*X+3,5)+.03*np.abs(fbm(X*5,Z*5,0*X+7,4))
        for i,(x,z) in enumerate(P):
            dx=(X-x)/W_;dz=(Z-z)/HH;d=np.hypot(dx,dz)*(1+.16*fbm(X*2.4+i,Z*2.4,0*X+i,3));y=y+1.15*ss(1.02,.86,d)*ss(-.80,-.70,dz)
        return y
    v,q=grid(np.linspace(-7,7,1000),np.linspace(-14,.0,1000),lambda X,Z:0*X);X,Z=v[:,0],v[:,1];top=.12*fbm(X*.6,0*X,0*X+9,3);y=Y(X,Z);Z2=np.where(Z>-.6,Z+top*(Z+.6)/.6,Z);o=fastmesh('wall',np.stack([X,y,Z2],-1),q,m)
    # white snow on the first metre, blue ice below
    s=grid(np.linspace(-30,30,400),np.linspace(0,60,400),lambda X,Y_:.12*fbm(X*.6,0*X,0*X+9,3)+.5*fbm(X*.12,Y_*.12,0*X+4,4)*ss(0,6,Y_)+.05*fbm(X*2,Y_*2,0*X+4,4)*ss(0,.6,Y_));fastmesh('snowtop',s[0],s[1],SN)
    band=grid(np.linspace(-7,7,500),np.linspace(-.75,0,60),lambda X,Z:0*X);X,Z=band[0][:,0],band[0][:,1];t=(Z+.75)/.75;e=.12*fbm(X*.6,0*X,0*X+9,3);Zb=Z*(1+.5*fbm(X*.8,0*X+2,0*X,4))+e*t;fastmesh('band',np.stack([X,Y(X,Zb)-.05-.05*ss(0,.4,t)*ss(1.2,.9,t),Zb],-1),band[1],SN)
    for i,(x,z) in enumerate(P):
        live=i==9;s=1 if i%2 else -1;s=1 if live else s*(1 if i%3 else -1);fallen(x,.55,z-HH*.74,90*s,br=1.3 if live else 0.,suitcol=WHITE if live else (WHITE,OLIVE,BEIGE,WHITE,WHITE,BEIGE,WHITE,OLIVE,WHITE)[i])
        for k in range(9):
            o=bpy.data.objects.new('rb',blkmesh());sc.collection.objects.link(o);q=rng.uniform(.04,.13);o.location=(x+rng.uniform(-1,1),rng.uniform(.05,.25),z-HH*.74+q*.2);o.scale=(q,q*.8,q*.7);o.rotation_euler=rng.uniform(0,6.3,3)
        lamp((x-.2*s,-.05,z+.22),6.5 if live else 1.5,(1,.58,.22) if live else (.40,.66,1),.12)
        if live:breath(x+.80*s,.36,z-HH*.74+.36,1.5,.13)
    lamp((-3,-7,-3),420,(.45,.68,1),2.);lamp((3,-6,3),420,(.9,.95,1),1.5)
    tent(-2.6,6,.5,sq=.45).location=(-2.3,5,-.1);flag(2.0,3.,.1,h=2.6,w=1.3,yaw=.2);snowfall(1500,8,(0,-2,1.5),(-2,.4,-.3),(.003,.009),2,4)
    drone(scale([(0,(.2,-5.2,1.5),(.1,3,.2)),(.6,(0,-4.6,-1.2),(0,0,-2.0)),(1.5,(-.1,-6.0,-3.6),(0,0,-3.8)),(3,(0,-6.9,-3.75),(0,0,-3.85))]),lens=20,floor=None,shake=.01);finish(.95)
def puffmat(name,col=(.9,.94,1),dens=.5,em=.12):
    """soft edged snow-dust ball: opaque in the middle, clear at the rim"""
    m=mat(name,col,1);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=1.;r.inputs[2].default_value=.02 if dens<.15 else .25 if dens<.3 else .42;r.inputs[3].default_value=0;r.inputs[4].default_value=dens;L.new(lw.outputs[1],r.inputs[0])
    g=n.new('ShaderNodeNewGeometry');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.7 if dens>.3 else 14;t.inputs['Detail'].default_value=2;tc=n.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],t.inputs['Vector']);q=n.new('ShaderNodeMath');q.operation='MULTIPLY';L.new(r.outputs[0],q.inputs[0]);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=.35;k.inputs[2].default_value=.6;L.new(t.outputs[0],k.inputs[0]);L.new(k.outputs[0],q.inputs[1]) if dens<.3 else setattr(q.inputs[1],'default_value',1.);L.new(q.outputs[0],b.inputs['Alpha'])
    b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em;b.inputs['Specular IOR Level'].default_value=0;m.cycles.emission_sampling='NONE';return m
def breath(x,y,z,k=1.,dens=.16):
    m=puffmat('breath',(.8,.9,1),dens,.25);B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=3,radius=1);me=bpy.data.meshes.new('br');B.to_mesh(me);me.materials.append(m);[setattr(p,'use_smooth',True) for p in me.polygons]
    for c in range(int(D/2.9)+1):
        for i in (range(7) if k==1 else (1,3,5)):
            o=bpy.data.objects.new('br',me);sc.collection.objects.link(o);f0=8+c*2.9*FPS+i*3
            for u in np.linspace(0,1,7):
                r=(.012+.10*u)*k*(1 if k==1 else .7+.6*((i*5)%7)/6);o.location=(x+(.05 if k==1 else .035)*(i-3)*u,y-.10*u-.02*i*u,z+.22*u+.01*i);o.scale=(r,r,r*.8) if 0<u<1 else (.0005,)*3;o.keyframe_insert('location',frame=f0+u*46);o.keyframe_insert('scale',frame=f0+u*46)
DEPTH=9.1
def shaftmesh():
    fl,m=cave(0,0,-DEPTH+.55,1.8,2.1,1.0,open_up=(0,-.3,.95));A,Z=np.meshgrid(np.linspace(0,2*np.pi,301)[:-1],np.linspace(.6,-DEPTH+1.15,520));R=.98+.10*fbm(np.cos(A)*2,np.sin(A)*2,Z*1.1,5)+.035*np.abs(fbm(np.cos(A)*9,np.sin(A)*9,Z*2.2,3))+.7*ss(-.3,.6,Z);v=np.stack([R*np.cos(A),-.3+R*np.sin(A),Z],-1).reshape(-1,3);i=np.arange(519*300).reshape(519,300);j=np.roll(i,-1,1);fastmesh('shaft',v,np.stack([i,j,j+300,i+300],-1).reshape(-1,4),m)
    red=mat('mark',(.75,.10,.03),.5)
    for k in range(1,6):         # painted marker flags each 5 ft + rope
        z=-k*1.524
        for a in np.linspace(.2,2.9,9):cyl(.016,(.93*math.cos(a),-.3+.93*math.sin(a),z),(.93*math.cos(a+.24),-.3+.93*math.sin(a+.24),z),red,6)
    cyl(.012,(.62,.1,.6),(.55,.15,-DEPTH+.4),mat('rope',(.75,.32,.05),.8),8);cyl(.012,(-.62,.1,.6),(-.5,.2,-DEPTH+.4),mat('rope2',(.05,.2,.55),.8),8);return fl,m
def shaft():
    LENS_['k']=1.0;cavelight();fl,m=shaftmesh();fallen(0,-.35,fl,0);halfburied(fl,0,-.25,m);rubble(0,0,fl,30,.8,1.7,.05,.2,m);lamp((.2,-.5,2.2),620,(1,.93,.82),.12,'SPOT',rot=(0,0,0),angle=1.2)
    for k in range(5):lamp((.78 if k%2 else -.78,-.3,-1.2-k*1.6),7,(.55,.78,1),.1)
    lamp((-.7,-1.2,fl+.7),14,(1,.82,.6),.1);lamp((.9,.9,fl+.8),7,(.4,.7,1),.2);drift(900,0,-.3,-DEPTH,.9,DEPTH+1);drone(scale([(0,(.12,-.62,1.9),(0,-.3,-3)),(1.0,(.25,-.35,-.6),(-.05,-.3,-5)),(2.6,(-.22,-.15,-4.6),(0,-.6,-9)),(3.7,(.12,-.2,-7.15),(0,-.95,fl)),(5,(.42,-.55,fl+1.12),(0,-1.18,fl+.2))]),lens=16,floor=None,shake=.02,bankk=.0);finish(.35)
def pulse():
    LENS_['k']=1.0;cavelight();fl,m=shaftmesh();fallen(0,-.35,fl,0);halfburied(fl,0,-.25,m);rubble(0,0,fl,20,.9,1.7,.05,.2,m);R=Matrix.Translation((-.62,-.92,fl))@Matrix.Rotation(math.radians(90),4,'Z')
    # rescuer kneeling at his side, two fingers on the neck
    Man(lambda t:dict(hip=(0,.05,-.50),lean=46+1.5*math.sin(t*2),head=(6,0),hands={'r':((-.10,-.50,.40+.004*math.sin(t*7)),(.08,-.75,-.62),(.0,.35,-.9)),'l':((.30,-.47,.37),(-.1,-.8,-.55),(0,.3,-.9))},feet={'l':(.12,-.30,0,0,0),'r':(-.12,.42,.10,62,0)},knee={'r':(-.2,-2.5,-.3),'l':(.2,-2.5,1.2)}),lambda t:R,step=4,curl=.35)
    lamp((.2,-.5,2.2),420,(1,.93,.82),.12,'SPOT',angle=1.2);lamp((.5,-1.9,fl+.75),17,(1,.84,.62),.12);lamp((.9,.5,fl+.8),8,(.4,.7,1),.2);drift(400,0,-.8,fl,1,1.4);drone([(0,(.95,-1.55,fl+.72),(-.05,-1.1,fl+.30)),(D/2,(.72,-1.62,fl+.64),(-.06,-1.13,fl+.30)),(D,(.50,-1.66,fl+.60),(-.07,-1.15,fl+.30))],lens=22,floor=None,shake=.01);finish(.3)
def radar():
    LENS_['k']=1.0;"""cutaway of the snow: scanner on top, pulses going down, a man shape 30 ft below"""
    sky('blue');top=lambda x:.25*float(fbm(np.array(x*.35),np.array(1.),np.array(2.),4));m=mat('cut',(.6,.75,.88),.6);nt=m.node_tree;n=nt.nodes;L=nt.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.0;no.inputs['Detail'].default_value=6;mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,1,3.2);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[0].color=(.05,.16,.32,1);e[1].position=.68;e[1].color=(.42,.62,.80,1);L.new(no.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);u=n.new('ShaderNodeBump');u.inputs['Distance'].default_value=.15;L.new(no.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal'])
    xs=np.linspace(-14,14,280);zs=np.linspace(0,-20,130);X,Z=np.meshgrid(xs,zs);T=np.array([top(x) for x in xs]);hx,hz=X/1.75,(Z+DEPTH)/.62;d=np.hypot(hx,hz)-.12*fbm(X*1.5,Z*1.5,0*X,4);Y=1.7*ss(1.02,.72,d)+.10*fbm(X*.9,Z*.9,0*X+3,4);v=np.stack([X,Y,Z+T[None]*ss(-3,0,Z)],-1).reshape(-1,3);i=np.arange(129*280).reshape(129,280)[:,:-1].ravel();fastmesh('cut',v,np.stack([i,i+1,i+281,i+280],1),m)
    ys=np.linspace(0,60,120);X,Y=np.meshgrid(xs,ys);Z=np.array([T for _ in ys])+.5*fbm(X*.2,Y*.2,0*X+5,4)*ss(0,6,Y);fastmesh('topsnow',np.stack([X,Y+.10*fbm(X*.9,0*X,0*X+3,4)*(Y<.01),Z],-1).reshape(-1,3),grid(xs,ys,lambda a,b:a*0)[1],SN)
    M=fallen(0,.62,-DEPTH-.42,90,suitcol=(.85,.75,.6));lamp((0,.1,-DEPTH+.35),30,(1,.55,.22),.2);v_=.55;rx=lambda t:-1.6+v_*t*1.0
    Man(walk(v_,1.4,0,20,hands=lambda t:{'l':((.16,-.52,.92),(0,-.8,-.5),(0,-.3,-1)),'r':((-.16,-.52,.92),(0,-.8,-.5),(0,-.3,-1))}),lambda t:Matrix.Translation((rx(t)-1.05,.9,top(rx(t)-1.05)+.06))@Matrix.Rotation(math.radians(90),4,'Z'))
    e=empty('gpr');bx=mesh('box',[(a*.34,b*.26,.06+c*.30) for c in(0,1) for b in(-1,1) for a in(-1,1)],[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],mat('gbox',(.75,.30,.03),.4),smooth=False);bv=bx.modifiers.new('b','BEVEL');bv.width=.03;bv.segments=3
    O=[bx,cyl(.014,(-.30,-.16,.3),(-.56,-.16,.97),steel),cyl(.014,(-.30,.16,.3),(-.56,.16,.97),steel),cyl(.016,(-.56,-.20,.97),(-.56,.20,.97),handle)]
    sm=mat('scr');sb=sm.node_tree.nodes['Principled BSDF'];sb.inputs['Emission Color'].default_value=(.15,1,.55,1);sb.inputs['Emission Strength'].default_value=4;O.append(mesh('scr',[(-.10,-.14,.38),(-.10,.14,.38),(-.02,.14,.52),(-.02,-.14,.52)],[[0,1,2,3]],sm))
    for o in O:o.parent=e
    held(e,lambda t:Matrix.Translation((rx(t),.9,top(rx(t))+.04)))
    pm=mat('pulse');pb=pm.node_tree.nodes['Principled BSDF'];pb.inputs['Emission Color'].default_value=(.10,.85,1,1);pb.inputs['Emission Strength'].default_value=5;pm.cycles.emission_sampling='NONE';A=np.linspace(-.62,.62,40);me=mesh('arc',[((1+w)*math.sin(a),0,-(1+w)*math.cos(a)) for w in(-.006,.006) for a in A],[[i,i+1,i+41,i+40] for i in range(39)],pm)
    me.hide_render=True;k=0;f=2
    while f<N:
        o=bpy.data.objects.new('arc',me.data);sc.collection.objects.link(o);x0=rx(f/FPS);T_=26
        for u in np.linspace(0,1,6):rr=.3+10.5*u;o.location=(x0,-.16,top(x0));o.scale=(rr,1,rr) if 0<u<1 else (.001,)*3;o.keyframe_insert('scale',frame=f+u*T_);o.keyframe_insert('location',frame=f+u*T_)
        f+=8
    drone(scale([(0,(1.6,-4.4,1.7),(-.4,.6,.5)),(1.0,(1.2,-5.2,.2),(-.1,.5,-1.6)),(2.0,(.4,-6.6,-5.6),(0,.5,-7.6)),(3.2,(-.1,-3.5,-DEPTH+.45),(0,.5,-DEPTH))]),lens=18,floor=None);finish(.35)
# ------------------------------------------------------------------ crowd, dogs, avalanche
def statue(M,frame):
    """freeze a posed soldier into one mesh that can be copied cheaply"""
    sc.frame_set(frame);dg=bpy.context.evaluated_depsgraph_get();inv=M.root(0).inverted();B=bmesh.new();ms=[];
    vs=[];fs=[];mi=[];rs=[];ar=[]
    for o in M.S.objs:
        e=o.evaluated_get(dg);me=e.to_mesh();me.transform(inv@o.matrix_world);b0=len(vs)
        r=np.zeros((len(me.vertices),3),np.float32);a=np.zeros_like(r);q=me.attributes.get('rest');q and q.data.foreach_get('vector',r.ravel()) if 0 else None
        if q:tmp=np.empty(len(me.vertices)*3,np.float32);q.data.foreach_get('vector',tmp);r=tmp.reshape(-1,3)
        q=me.attributes.get('armc')
        if q:tmp=np.empty(len(me.vertices)*3,np.float32);q.data.foreach_get('vector',tmp);a=tmp.reshape(-1,3)
        rs.append(r);ar.append(a);mm=[]
        for s in o.data.materials:
            if s not in ms:ms.append(s)
            mm.append(ms.index(s))
        vs+= [tuple(v.co) for v in me.vertices]
        for p in me.polygons:fs.append([b0+i for i in p.vertices]);mi.append(mm[p.material_index] if mm else 0)
        e.to_mesh_clear()
    me=bpy.data.meshes.new('jawan');me.from_pydata(vs,[],fs);[me.materials.append(m) for m in ms];me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',[True]*len(fs))
    for n_,x in(('rest',rs),('armc',ar)):q=me.attributes.new(n_,'FLOAT_VECTOR','POINT');q.data.foreach_set('vector',np.concatenate(x).ravel())
    return me
def search():
    sky('day');L=[((-1.8,-2.0),200,'probe',.0,2.2,WHITE),((1.7,-.4),150,'probe',.5,2.3,OLIVE),((-2.6,3.0),170,'dig',.3,2.0,WHITE),((3.2,4.2),200,'probe',.7,2.4,BEIGE),((-.3,6.6),180,'dig',.1,2.1,WHITE),((-5.2,.4),130,'dig',.6,1.9,BEIGE)];AC=diggers(L,suits())
    pr=[];
    for i,A in enumerate(AC[:4]):
        A.root=lambda t,A=A:Matrix.Translation(A.W((0,0,0)))@Matrix.Rotation(A.yaw,4,'Z')
        for fr in(12,40):pr.append((statue(A,fr),A,fr))
    ph=[];
    k=0;tries=0
    while k<64 and tries<3000:
        tries+=1;x,y=rng.normal(0,13),rng.uniform(-9,42)
        if any(math.hypot(x-a,y-b)<1.7 for a,b in ph) or any(math.hypot(x-l[0][0],y-l[0][1])<2 for l in L) or (abs(x-math.sin(y*.22)*1.6)<1.7 and y<30):continue
        ph.append((x,y));me,A,fr=pr[k%len(pr)];yw=rng.uniform(0,6.3);o=bpy.data.objects.new('jw',me);sc.collection.objects.link(o);z=gz(x,y);o.location=(x,y,z);o.rotation_euler=(0,0,yw);s=rng.uniform(.96,1.04);o.scale=(s,s,s);k+=1
        if A.kind=='probe':c=Matrix.Translation((x,y,z))@Matrix.Rotation(yw,4,'Z');p=c@Vector((.10,-.49,-.3)),c@Vector((.10,-.48,1.95));cyl(.009,p[0],p[1],orange,6)
    flags(((-4,4),(4,9),(-7,12),(8,15),(1,17),(-3,24),(6,-3)));tent(-14,10,.4);tent(14,8,-.3);tent(11,20,.6);snowfall(2200,9,(0,2,3))
    drone(scale([(0,(1.5,-24,5.5),(0,0,1)),(1.0,(-.2,-8.5,1.9),(.2,6,1)),(2.0,(.5,.8,1.7),(1.2,14,1.2)),(3.0,(1.5,10,2.4),(-1.0,24,1.6)),(4.2,(-1,25,9),(0,44,6))]),lens=16);finish()
def dog(col,dark,phase=0,v=1.6,seed=0,vest=(.75,.14,.02)):
    """labrador: lofted body, jointed legs, trotting"""
    e=empty('dog');m=mat('fur',col,.85);fabric_bump_=None;d=mat('furd',dark,.8);vm=mat('vest',vest,.7);nose=mat('nose',(.01,.01,.012),.3)
    def loft(sec,mt,n=18,name='l'):
        vs=[(x+rx*math.cos(t),y,z+rz*math.sin(t)) for x,y,z,rx,rz in sec for t in np.linspace(0,2*np.pi,n,endpoint=False)];k=len(sec);o=mesh(name,vs,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(k-1) for j in range(n)]+[list(range(n))[::-1],list(range((k-1)*n,k*n))],mt);human.Soldier.sub(None,o,1);return o
    body=loft([(0,.42,.50,.03,.04),(0,.38,.50,.09,.10),(0,.25,.50,.105,.125),(0,.05,.49,.105,.135),(0,-.15,.48,.12,.165),(0,-.28,.50,.115,.165),(0,-.36,.55,.085,.12),(0,-.42,.62,.06,.08)],m);body.parent=e
    vest_=loft([(0,.10,.49,.112,.142),(0,.09,.49,.120,.150),(0,-.15,.48,.133,.178),(0,-.24,.49,.130,.180),(0,-.25,.49,.120,.170)],vm);vest_.parent=e
    hd=empty('hd');hd.parent=e;hd.location=(0,-.40,.64);H=[loft([(0,.04,-.04,.055,.075),(0,-.06,.05,.066,.075),(0,-.14,.08,.072,.072),(0,-.20,.07,.060,.058),(0,-.25,.045,.040,.040),(0,-.33,.035,.034,.034),(0,-.37,.035,.022,.022)],m),loft([(0,-.362,.045,.016,.012),(0,-.384,.045,.014,.010)],nose)]
    for s in(-1,1):
        H.append(mesh('ear',[(s*.055,-.10,.135),(s*.060,-.16,.13),(s*.098,-.155,.06),(s*.100,-.105,.045),(s*.085,-.09,.09)],[[0,1,2,3,4]],d));z=H[-1].modifiers.new('s','SOLIDIFY');z.thickness=.014;human.Soldier.sub(None,H[-1],2);H.append(loft([(s*.045,-.212,.098,.010,.010),(s*.047,-.222,.098,.008,.008)],nose,8))
    for o in H:o.parent=hd
    tl=empty('tl');tl.parent=e;tl.location=(0,.41,.54);o=loft([(0,.0,.0,.03,.03),(0,.12,.08,.028,.028),(0,.25,.20,.022,.022),(0,.33,.30,.008,.008)],m,10);o.parent=tl;legs=[]
    for x,y,hind,ph in((.075,-.25,0,0),(-.075,-.25,0,.5),(.075,.29,1,.5),(-.075,.29,1,0)):
        a=empty('a');a.parent=e;a.location=(x,y,.46);b=empty('b');b.parent=a;b.location=(0,.05 if hind else .02,-.21)
        def seg(sec,p):o=loft([(0,yy,zz,r,r*1.25) for yy,zz,r in sec],m,10) if 0 else mesh('lg',[(r*math.cos(t),yy+r*1.25*math.sin(t),zz) for yy,zz,r in sec for t in np.linspace(0,2*np.pi,10,endpoint=False)],[[i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j] for i in range(len(sec)-1) for j in range(10)]+[list(range(10))[::-1],list(range((len(sec)-1)*10,len(sec)*10))],m);human.Soldier.sub(None,o,1);o.parent=p
        seg([(0,.05,.055 if hind else .045),(0,-.05,.062 if hind else .048),(.05 if hind else .02,-.23,.030)],a);seg([(0,.02,.031),(.02 if hind else 0,-.12,.022),(0,-.22,.022),(-.02,-.245,.032),(-.04,-.262,.028)],b);legs.append((a,b,hind,ph))
    T=.52
    for f in range(-1,N+4,2):
        t=f/FPS/T+phase;w=2*math.pi*t
        for a,b,hind,ph in legs:
            u=w+2*math.pi*ph;a.rotation_euler=(.50*math.sin(u)+(.10 if hind else 0),0,0);b.rotation_euler=((-1 if hind else 1)*(-.15-.55*max(0,math.cos(u))) if hind else -(.10+.75*max(0,math.cos(u))),0,0)
            if hind:b.rotation_euler=(-(.25+.55*max(0,math.cos(u))),0,0)
            a.keyframe_insert('rotation_euler',frame=f);b.keyframe_insert('rotation_euler',frame=f)
        hd.rotation_euler=(.28+.10*math.sin(w*2)+.12*math.sin(w*.23+seed),.0,.25*math.sin(w*.31+seed));tl.rotation_euler=(.1,0,.5*math.sin(w*1.7));hd.keyframe_insert('rotation_euler',frame=f);tl.keyframe_insert('rotation_euler',frame=f)
    return e,T
def dogs():
    sky('day');v=1.75
    for i,(x,y,c,d) in enumerate(((-.55,0,(.42,.24,.09),(.24,.12,.04)),(.62,.85,(.025,.022,.02),(.015,.013,.012)))):
        e,T=dog(c,d,i*.3,v,i*2.);r=march(x,y+2.5,0,v);held(e,lambda t,r=r,i=i:r(t)@Matrix.Translation((0,0,-.012+.022*abs(math.sin(2*math.pi*(t/.52+i*.3)))))@Matrix.Scale(1.15,4))
    Man(walk(v,.95,.1,14,head=(-4,0)),march(-1.35,4.4,0,v),suitcol=WHITE);Man(walk(v,.95,.6,14,head=(-4,0)),march(1.5,5.3,0,v),suitcol=OLIVE)
    snowfall(2200,8,(0,-2,2));e=v*D;drone(scale([(0,(2.6,-1.2,.75),(0,2.2,.5)),(1.2,(1.3,-.9-e*.5,.50),(0,2.0-e*.5,.55)),(2.4,(-1.2,-.3-e,.60),(.1,2.6-e,.62))]),lens=18,floor=.32);finish()
def avalanche():
    sky('day');camp(0,2);T0=.9;slope=lambda y:float(ground(np.array(0.),np.array(float(y))))+float(peaks(np.array(0.),np.array(float(y))))
    # hanging ice wall behind the post
    slabs=[]
    for k in range(8):
        B=bmesh.new();bmesh.ops.create_cube(B,size=2);bmesh.ops.subdivide_edges(B,edges=B.edges,cuts=9,use_grid_fill=True);V=np.array([w.co for w in B.verts])
        for _ in range(7):d=rng.normal(size=3);d/=np.linalg.norm(d);c=rng.uniform(.75,1.15);V-=np.maximum(V@d-c,0)[:,None]*d
        V+=.07*np.stack([fbm(V[:,0]*2+j*9+k*3,V[:,1]*2,V[:,2]*1.2,4) for j in range(3)],1)
        for w,c in zip(B.verts,V):w.co=c
        me=bpy.data.meshes.new('slab');B.to_mesh(me);me.materials.append(bm);slabs.append(me)
    for i in range(330):
        x=rng.uniform(-80,80);yy=rng.uniform(67,76);s=rng.uniform(1.6,5.2);h=rng.uniform(-2,31);o=bpy.data.objects.new('serac',slabs[i%8]);sc.collection.objects.link(o);z0=gz(x,yy)+h;o.scale=(s*.75,s*.8,s*2.0);r0=rng.uniform(-.16,.16,3);r0[2]=rng.uniform(0,6.3);o.rotation_euler=r0;go=T0*FPS+rng.uniform(0,30)+max(0,(34-h))*.35+abs(x)*.18
        vx,vy=rng.normal(0,2.4),-rng.uniform(13,24);o.location=(x,yy,z0);o.keyframe_insert('location',frame=1);o.keyframe_insert('rotation_euler',frame=1);o.keyframe_insert('location',frame=go);o.keyframe_insert('rotation_euler',frame=go);sp=rng.normal(0,2.2,3)
        for k in range(1,14):
            t=k*.3;zz=max(z0-4.9*t*t*1.1,gz(x,yy+vy*t)+s*.35);o.location=(x+vx*t,max(yy+vy*t*min(1,t),-7+s+.1*abs(x)),zz);o.rotation_euler=r0+sp*t*.5;o.keyframe_insert('location',frame=go+t*FPS);o.keyframe_insert('rotation_euler',frame=go+t*FPS)
    # solid slope that stays behind
    gx,gy=np.linspace(-150,150,240),np.linspace(66,190,120);v,q=grid(gx,gy,lambda X,Y:ground(X,Y)+36*ss(68,86,Y+.0012*0*X)*(1+.25*fbm(X/9,Y/9,0*X+3,5))+14*np.abs(fbm(X/5,Y/14,0*X+7,4))*ss(66,76,Y)+.55*np.maximum(Y-86,0));fastmesh('icewall',v,q,SN)
    cam_=drone(scale([(0,(9,-17,2.6),(-1,30,13)),(1.6,(4,-13,2.2),(-1,34,12)),(3.6,(-1.0,-12.5,2.8),(0,26,11)),(5.6,(-3.0,-17,3.6),(0,14,8)),(7.4,(-4,-31,5.5),(0,4,8)),(8,(-4,-37,6.5),(0,0,8))]),lens=17,shake=.03,floor=1.0);CY=[]
    for q_ in range(0,N+2):sc.frame_set(q_);CY.append(cam_.matrix_world.translation.y)
    pm=puffmat('powder',(.90,.93,.98),.9,.16);P=[]
    for k in range(7):
        B=bmesh.new();bmesh.ops.create_icosphere(B,subdivisions=5,radius=1);V=np.array([w.co for w in B.verts]);d=V*(1+.34*np.abs(fbm(V[:,0]*1.7+k*9,V[:,1]*1.7,V[:,2]*1.7,3))[:,None]+.16*np.abs(fbm(V[:,0]*5+k,V[:,1]*5,V[:,2]*5,3))[:,None])
        for w,c in zip(B.verts,d):w.co=c
        me=bpy.data.meshes.new('puff');B.to_mesh(me);me.materials.append(pm);[setattr(p,'use_smooth',True) for p in me.polygons];P.append(me)
    n_=1000;
    for i in range(n_):
        u=(i/n_);x=rng.normal(0,34);b=T0+.25+(u/.3*.7 if u<.3 else .7+(u-.3)/.7*(D-T0-1.2))+abs(x)*.006;layer=rng.random();o=bpy.data.objects.new('puff',P[i%7]);sc.collection.objects.link(o);S_=rng.uniform(3.6,8.8)*(1.25-.5*layer);sp=rng.uniform(9.2,14.2)*(1.1-.30*layer);r0=rng.uniform(0,6.3,3);y0=rng.uniform(58,78);ds=rng.normal(0,.5,3);dr=rng.normal(0,2.5)
        for t in np.arange(0,min(D-b,7.5)+.3,.3):
            y=y0-sp*t*(1-.022*t);z=gz(x,max(y,-60))+S_*.35+layer*(6+15*min(t,3)/3)+ (22*max(0,1-t/.8) if y>50 else 0);s=S_*(.12+.88*(1-math.exp(-t*2.2)))*(1+.11*t);y=max(y,CY[int(min(max((b+t)*FPS,0),N))]+1.35*s+1.5+.10*abs(x));o.location=(x+dr*t,y,z);o.scale=(s,s,s*.85);o.rotation_euler=r0+ds*t+np.array([-.9*t,0,0]);f=1+(b+t)*FPS
            for q_ in('location','scale','rotation_euler'):o.keyframe_insert(q_,frame=f)
        o.scale=(.001,)*3;o.keyframe_insert('scale',frame=1+b*FPS-1)
        for fc in human.fcurves(o):
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    snowfall(3000,9,(0,-8,3),(1,-16,-1),(.005,.016),2,8);finish(-.05)
if __name__=='__main__' and BLOCK[:2] in('k_','w_'):import runpy;runpy.run_path('kashmir.py' if BLOCK[0]=='k' else 'world.py',run_name='__main__')
elif __name__=='__main__':
    t=time.time();globals()[{'peaks':'peaks_','march':'march_'}.get(BLOCK,BLOCK)]();sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2]),compress=True);print('BUILT',BLOCK,round(time.time()-t,1),flush=True)
