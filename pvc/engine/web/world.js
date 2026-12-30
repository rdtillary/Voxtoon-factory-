import * as THREE from "three";import{drawPuppet,LOOKS}from"./puppet.js";
THREE.ColorManagement.enabled=false;export const W=1080,H=1920;export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,v)=>{const t=cl((v-a)/(b-a));return t*t*(3-2*t)};
export const rng=s=>()=>((s=(s*16807)%2147483647)-1)/2147483646;
const fr=v=>v-Math.floor(v);const h2=(x,y)=>fr(Math.sin(x*127.1+y*311.7)*43758.5453);
export const n2=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return mix(mix(h2(i,j),h2(i+1,j),u),mix(h2(i,j+1),h2(i+1,j+1),u),v)};
export const fbm=(x,y,o=4)=>{let a=.5,s=0;for(let i=0;i<o;i++){s+=a*n2(x,y);x=x*2.03+7.1;y=y*2.03+3.7;a*=.5}return s};
const GN=`float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=p*2.03+vec2(7.1,3.7);a*=.5;}return s;}`;
export const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:"high-performance"});R.setSize(W,H);R.setPixelRatio(1);R.outputColorSpace=THREE.LinearSRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.autoClear=false;
const gm=new THREE.DataTexture(new Uint8Array([70,70,70,255,120,120,120,255,205,205,205,255,255,255,255,255]),4,1);gm.minFilter=gm.magFilter=THREE.NearestFilter;gm.needsUpdate=true;
// painted toon material: posterised blotches + ink cracks in world space, optional snow on flat tops
export const paint=(c,o={})=>{const m=new THREE.MeshToonMaterial({color:c,gradientMap:gm,side:o.side??THREE.FrontSide,emissive:o.emissive??0,emissiveIntensity:o.ei??1,vertexColors:!!o.vc});if(o.plain)return m;
 const f=(o.f??1).toFixed(3),k=(o.k??.22).toFixed(3),cr=(o.crack??0).toFixed(3),sn=(o.snow??0).toFixed(3);
 m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace("#include <common>","#include <common>\nvarying vec3 vWP;varying vec3 vWN;").replace("#include <begin_vertex>","#include <begin_vertex>\nvec4 wpp=vec4(position,1.);\n#ifdef USE_INSTANCING\nwpp=instanceMatrix*wpp;vWN=mat3(instanceMatrix)*normal;\n#else\nvWN=normal;\n#endif\nvWP=(modelMatrix*wpp).xyz;vWN=normalize(mat3(modelMatrix)*vWN);");
  s.fragmentShader=s.fragmentShader.replace("#include <common>","#include <common>\nvarying vec3 vWP;varying vec3 vWN;"+GN).replace("#include <color_fragment>",`#include <color_fragment>
  {vec3 an=abs(vWN);vec2 q=an.y>max(an.x,an.z)?vWP.xz:(an.x>an.z?vWP.zy:vWP.xy);q*=${f};float n=fb(q*1.3);float p=floor(n*6.)/6.;diffuseColor.rgb*=1.+(p-.42)*${k}*3.;
  float d=distance(vWP,cameraPosition);float s2=abs(fb(q*.9+3.)-.5);diffuseColor.rgb*=1.-${cr}*smoothstep(.02,.006,s2)*smoothstep(90.,20.,d);
  float gr=vn(q*14.);diffuseColor.rgb*=1.+(step(.72,gr)-.28)*.10*smoothstep(26.,4.,d);
  float sn=${sn};if(sn>0.){float e=smoothstep(.62,.66,vWN.y+(fb(q*1.7)-.5)*.9-(1.-sn));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.72,.78,.92),e);}}`)};
 m.customProgramCacheKey=()=>[f,k,cr,sn,o.vc].join();return m};
export const makeWorld=()=>{const s=new THREE.Scene();s.fx=[];s.upd=[];
 s.sun=new THREE.DirectionalLight(0xffffff,2);s.sun.castShadow=true;s.sun.shadow.mapSize.set(2048,2048);s.sun.shadow.bias=-.0006;s.sun.shadow.normalBias=.05;s.add(s.sun,s.sun.target);s.hemi=new THREE.HemisphereLight(0x8899ff,0x443322,1);s.add(s.hemi);
 s.pl=[0,1,2].map(()=>{const l=new THREE.PointLight(0xff8a3a,0,26,1.6);s.add(l);return l});return s};
export const skyU={top:{value:new THREE.Color()},mid:{value:new THREE.Color()},hor:{value:new THREE.Color()},cloud:{value:new THREE.Color()},cloudL:{value:new THREE.Color()},cov:{value:.5},star:{value:0},t:{value:0},sunD:{value:V(0,.2,-1)},sunC:{value:new THREE.Color()},sunS:{value:0}};
export const sky=()=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1800,48,32),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:skyU,vertexShader:"varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
 fragmentShader:`varying vec3 d;uniform vec3 top,mid,hor,cloud,cloudL,sunD,sunC;uniform float cov,star,t,sunS;${GN}
 void main(){vec3 n=normalize(d);float y=n.y;vec3 c=mix(hor,mid,smoothstep(-.02,.22,y));c=mix(c,top,smoothstep(.2,.75,y));
 float sd=dot(n,normalize(sunD));c+=sunC*pow(max(sd,0.),18.)*.35*sunS;c=mix(c,sunC*1.25,smoothstep(.9972,.9976,sd)*sunS);
 vec2 g=n.xz*0.+vec2(atan(n.x,-n.z)*38.,asin(y)*60.);vec2 id=floor(g);float h=h21(id);vec2 o=fract(g)-.5-(vec2(h21(id+3.),h21(id+7.))-.5)*.7;c+=star*step(.86,h)*smoothstep(.10,.02,length(o))*smoothstep(.03,.3,y)*vec3(.9,.93,1.)*(h-.8)*5.;
 vec2 q=n.xz/(max(y,0.)+.16)*1.1+vec2(t*.012,0.);float w=fb(q*1.1+2.);float a=fb(q*1.5+w*1.7);float e=smoothstep(1.-cov-.04,1.-cov+.02,a*1.25);float l=fb(q*1.5+w*1.7+vec2(.12,.16));float s1=floor(clamp((a-l)*7.+.5,0.,.999)*4.)/3.;
 float ed=smoothstep(.05,.0,abs(a*1.25-(1.-cov)))*.25;vec3 cc=mix(cloud,cloudL,s1);cc=mix(cc,hor,smoothstep(.25,0.,y)*.55);c=mix(c,cc*(1.-ed),e*smoothstep(-.01,.08,y)*.95);
 gl_FragColor=vec4(c,1.);}`}));m.renderOrder=-10;m.frustumCulled=false;return m};
export const setSky=o=>{for(const k of["top","mid","hor","cloud","cloudL","sunC"])if(o[k]!==undefined)skyU[k].value.set(o[k]);for(const k of["cov","star","sunS"])skyU[k].value=o[k]??0;if(o.sunD)skyU.sunD.value.set(...o.sunD)};
// ------- puppets
export class Puppet{constructor(look,h=2.3,px=560,w=2.6){this.K=LOOKS[look];this.w=w;this.h=h;this.px=px;const c=this.c=document.createElement("canvas");c.width=Math.round(w*px);c.height=Math.round(h*px);this.g=c.getContext("2d");this.t=new THREE.CanvasTexture(c);this.t.generateMipmaps=true;this.t.minFilter=THREE.LinearMipmapLinearFilter;this.t.anisotropy=4;
  this.m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:this.t,transparent:true,alphaTest:.35,side:THREE.DoubleSide}));this.m.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map:this.t,alphaTest:.5});this.m.castShadow=true;this.m.geometry.translate(0,h/2-.08,0);this.L={x:-.6,rim:null}}
 pose(p,tint){const g=this.g;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,this.c.width,this.c.height);g.setTransform(this.px,0,0,this.px,this.c.width/2,this.c.height-.08*this.px);drawPuppet(g,p,this.K,this.L);
  if(this.shade){g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation="source-atop";const q=g.createLinearGradient(0,this.c.height*.12,0,this.c.height);q.addColorStop(0,"rgba(0,0,0,0)");q.addColorStop(1,this.shade);g.fillStyle=q;g.fillRect(0,0,this.c.width,this.c.height);g.restore()}
  this.t.needsUpdate=true;if(tint)this.m.material.color.set(tint);return this}
 at(x,y,z,s=1,flip=1){this.m.position.set(x,y,z);this.m.scale.set(s*flip,s,s);return this}
 face(cam,k=1){this.m.rotation.y=Math.atan2(cam.position.x-this.m.position.x,cam.position.z-this.m.position.z)*k;return this}}
// ------- fx: one instanced billboard batch. type 0 smoke 1 fire 2 glow 3 streak 4 dust
const MAX=900;export class FX{constructor(){const g=new THREE.InstancedBufferGeometry();g.setAttribute("position",new THREE.BufferAttribute(new Float32Array([-1,-1,0,1,-1,0,1,1,0,-1,1,0]),3));g.setIndex([0,1,2,0,2,3]);this.a={};for(const[n,k]of[["ip",3],["iq",3],["ia",4],["ic",3]]){const b=new THREE.InstancedBufferAttribute(new Float32Array(MAX*k),k);b.setUsage(THREE.DynamicDrawUsage);g.setAttribute(n,b);this.a[n]=b}
 this.u={dep:{value:null},cn:{value:.1},cf:{value:2500},res:{value:new THREE.Vector2(W,H)},warm:{value:new THREE.Color(1,.55,.25)}};this.n=0;this.L=[];
 this.m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:this.u,
 vertexShader:`attribute vec3 ip,iq,ic;attribute vec4 ia;varying vec2 uv2;varying vec4 A;varying vec3 C;varying float vz,ro;void main(){uv2=position.xy;ro=ia.x>2.5&&ia.x<3.5?0.:iq.x;A=ia;C=ic;vec4 a=viewMatrix*vec4(ip,1.);
 if(ia.x>2.5&&ia.x<3.5){vec4 b=viewMatrix*vec4(iq,1.);vec2 d=normalize(b.xy-a.xy+1e-5);vec4 p=mix(a,b,position.x*.5+.5);p.xy+=vec2(-d.y,d.x)*position.y*ia.y;vz=-p.z;gl_Position=projectionMatrix*p;}
 else{float r=iq.x,s=sin(r),c=cos(r);vec2 q=mat2(c,s,-s,c)*position.xy;q.x*=iq.y>0.?iq.y:1.;a.xy+=q*ia.y;vz=-a.z;gl_Position=projectionMatrix*a;}}`,
 fragmentShader:`varying vec2 uv2;varying vec4 A;varying vec3 C;varying float vz,ro;uniform sampler2D dep;uniform float cn,cf;uniform vec2 res;uniform vec3 warm;${GN}
 float bl(vec2 u,float s,float g){float n=fb(u*1.7+s*17.3+vec2(0.,-g));float m=fb(u*4.1+s*9.1);return 1.-length(u)*1.12+(n-.5)*1.15+(m-.5)*.32;}
 void main(){float z=texture2D(dep,gl_FragCoord.xy/res).x*2.-1.;float ld=2.*cn*cf/(cf+cn-z*(cf-cn));float so=smoothstep(0.,min(A.y*.35+.02,1.2),ld-vz+.02);if(so<=0.)discard;float al=A.z;vec4 o=vec4(0.);
 if(A.x<.5||A.x>3.5){float r=min(bl(uv2,A.w,0.),(1.-length(uv2))*2.2);float dis=(1.-al)*.75;r-=dis;float a=smoothstep(.0,.045,r);if(a<=0.)discard;float cs=cos(ro),sn=sin(ro);vec2 up=vec2(sn,cs);float wy=dot(uv2,up);float nn=fb(uv2*2.6+A.w*5.)-.5;float l=(r+dis-bl(uv2+(up*.24+vec2(cs,-sn)*-.14),A.w,0.))*2.4+.44+wy*.16+nn*.25;float p=floor(clamp(l,0.,.999)*4.)/3.;vec3 c=mix(C*.34,C*1.35,p);float un=clamp(-wy*.8+nn*1.5,0.,1.);c+=warm*floor(un*3.)/3.*.55*step(A.x,.5);c*=mix(.35,1.,smoothstep(.02,.07,r));o=vec4(c,1.)*a*(A.x>3.5?.8:1.);}
 else if(A.x<1.5){vec2 u=uv2;u.y=u.y*.85+.12;float r=1.-length(u*vec2(1.25+max(u.y,0.)*.9,1.))*1.1+(fb(u*2.4+vec2(A.w*13.,-A.w*3.-C.x*5.))-.5)*1.3;r=min(r,(1.-length(uv2))*2.6);r-=(1.-al)*.9;if(r<=0.)discard;vec3 c=r<.045?vec3(.32,.06,.03):r<.2?vec3(.86,.2,.05):r<.4?vec3(1.,.47,.08):r<.62?vec3(1.,.76,.2):vec3(1.,.97,.72);o=vec4(c*1.12,1.);}
 else if(A.x<2.5){float r=max(0.,1.-length(uv2));o=vec4(C*r*r*al,0.);}
 else{float r=max(0.,1.-abs(uv2.y));float e=smoothstep(-1.,1.,uv2.x);o=vec4(C*(r*r*2.)*al*e,0.);}
 gl_FragColor=o*so;}`}));this.m.frustumCulled=false;this.s=new THREE.Scene();this.s.add(this.m)}
 clear(){this.L.length=0}
 add(type,p,size,al,seed,col=[1,1,1],rot=0,q=null,asp=1){if(this.L.length<MAX)this.L.push([type,p,size,al,seed,col,rot,q,asp])}
 flush(cam){const v=new THREE.Vector3();for(const e of this.L)e.d=v.set(...e[1]).applyMatrix4(cam.matrixWorldInverse).z;const o=e=>e[0]==2||e[0]==3?1:0;this.L.sort((a,b)=>o(a)-o(b)||a.d-b.d);const A=this.a;this.L.forEach((e,i)=>{A.ip.setXYZ(i,...e[1]);if(e[7])A.iq.setXYZ(i,...e[7]);else A.iq.setXYZ(i,e[6],e[8],0);A.ia.setXYZW(i,e[0],e[2],e[3],e[4]);A.ic.setXYZ(i,...e[5])});for(const k in A)A[k].needsUpdate=true;this.m.geometry.instanceCount=this.L.length}}
// ------- post
const HF=THREE.HalfFloatType;const A0=new THREE.WebGLRenderTarget(W,H,{type:HF,samples:4});A0.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType);const A1=new THREE.WebGLRenderTarget(W,H,{type:HF,depthBuffer:false}),B0=new THREE.WebGLRenderTarget(W/4,H/4,{type:HF,depthBuffer:false}),B1=B0.clone();
const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const pass=(fs,u)=>new THREE.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:"varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}",fragmentShader:"varying vec2 v;"+fs});
const pI=pass(`uniform sampler2D c,d;uniform float cn,cf,ik;uniform vec3 fog;uniform float fd,fm;float L(vec2 u){float z=texture2D(d,u).x*2.-1.;return 2.*cn*cf/(cf+cn-z*(cf-cn));}
void main(){vec4 a=texture2D(c,v);float z=L(v);vec2 e=vec2(1./${W}.,1./${H}.)*mix(2.1,1.1,smoothstep(6.,60.,z));float l=L(v-vec2(e.x,0.)),r=L(v+vec2(e.x,0.)),u=L(v+vec2(0.,e.y)),b=L(v-vec2(0.,e.y));
float g=max(max(l,r),max(u,b))-z;float cu=abs(l+r+u+b-4.*z);float k=smoothstep(.035,.09,g/z)*step(z,1200.)+smoothstep(.012,.035,cu/z)*.8*step(z,300.);k=clamp(k,0.,1.)*ik*smoothstep(900.,60.,z);
float f=(1.-exp(-z*fd))*fm*step(z,1700.);vec3 q=mix(a.rgb,vec3(.075,.045,.06),k);gl_FragColor=vec4(mix(q,fog,f),1.);}`,{c:{value:A0.texture},d:{value:A0.depthTexture},cn:{value:.1},cf:{value:2500},ik:{value:1},fog:{value:new THREE.Color()},fd:{value:.01},fm:{value:.8}});
const pD=pass(`uniform sampler2D c;void main(){vec3 a=texture2D(c,v).rgb;float l=max(a.r,max(a.g,a.b));gl_FragColor=vec4(a*smoothstep(.72,1.1,l),1.);}`,{c:{value:A1.texture}});
const pB=pass(`uniform sampler2D c;uniform vec2 d;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){float k=exp(-float(i*i)/14.);s+=texture2D(c,v+d*float(i)*1.6).rgb*k;w+=k;}gl_FragColor=vec4(s/w,1.);}`,{c:{value:null},d:{value:new THREE.Vector2()}});
export const G={bloom:.55,tint:new THREE.Color(1,1,1),con:1.08,sat:1.12,vig:.75,flash:0,flashC:new THREE.Color(1,.97,.88),red:0,fade:0,sep:0,ca:0};
const pF=pass(`uniform sampler2D c,b;uniform float bl,con,sat,vig,fl,red,fade,s,sep,ca;uniform vec3 ti,fc;${GN}
void main(){vec2 o=(v-.5)*(.0012+ca);vec3 a=vec3(texture2D(c,v+o).r,texture2D(c,v).g,texture2D(c,v-o).b);a+=texture2D(b,v).rgb*bl;a*=ti;float l=dot(a,vec3(.3,.59,.11));a=mix(vec3(l),a,sat);a=mix(a,vec3(l)*vec3(1.12,.9,.66),sep);a=(a-.42)*con+.42;a=a/(1.+max(a-.85,0.)*.55);
vec2 q=(v-.5)*vec2(1.05,1.);float r=length(q);a*=1.-vig*smoothstep(.32,.82,r)*.85;a=mix(a,vec3(.6,.03,.02)*(.4+l),red*smoothstep(.15,.7,r));a=mix(a,fc,fl);a*=1.-fade;a+=(h21(v*vec2(1080.,1920.)+s)-.5)*.035;gl_FragColor=vec4(max(a,0.),1.);}`,{c:{value:A1.texture},b:{value:B0.texture},bl:{value:0},con:{value:1},sat:{value:1},vig:{value:1},fl:{value:0},red:{value:0},fade:{value:0},s:{value:0},sep:{value:0},ca:{value:0},ti:{value:new THREE.Color()},fc:{value:new THREE.Color()}});
const run=(m,t)=>{qm.material=m;R.setRenderTarget(t);R.render(qs,qc)};
export const INKP=pI.uniforms;
export const draw=(sc,cam,fx,f)=>{cam.updateMatrixWorld();R.setRenderTarget(A0);R.clear();R.render(sc,cam);pI.uniforms.cn.value=fx.u.cn.value=cam.near;pI.uniforms.cf.value=fx.u.cf.value=cam.far;run(pI,A1);fx.u.dep.value=A0.depthTexture;fx.flush(cam);R.setRenderTarget(A1);if(fx.L.length)R.render(fx.s,cam);
 run(pD,B0);for(let i=0;i<2;i++){pB.uniforms.c.value=B0.texture;pB.uniforms.d.value.set((i+1)*4/W,0);run(pB,B1);pB.uniforms.c.value=B1.texture;pB.uniforms.d.value.set(0,(i+1)*4/H);run(pB,B0)}
 const u=pF.uniforms;u.bl.value=G.bloom;u.con.value=G.con;u.sat.value=G.sat;u.vig.value=G.vig;u.fl.value=G.flash;u.red.value=G.red;u.fade.value=G.fade;u.s.value=f%97;u.sep.value=G.sep;u.ca.value=G.ca;u.ti.value.copy(G.tint);u.fc.value.copy(G.flashC);run(pF,null)};
// ------- sets
export const hgt=(x,z)=>{ // Khalubar ridge: a rising crest running to -z, steep flanks
 const cx=6*Math.sin(z*.03)+3*Math.sin(z*.071+1),d=Math.abs(x-cx),up=(20-z)*.13;const crest=up+(fbm(x*.12+5,z*.12,4)-.5)*3.4+(fbm(x*.5,z*.5,3)-.5)*.9;return crest-Math.pow(Math.max(0,d-9)*.34,1.35)*1.5+Math.max(0,d-9)*(fbm(x*.09,z*.09+9,4)-.5)*1.4};
const instRock=(n,fn,mat,seed)=>{const g=new THREE.DodecahedronGeometry(1,1),p=g.attributes.position,r=rng(seed);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=.78+.5*fbm(x*1.7+seed+9,y*1.7+z*1.3+9,3);p.setXYZ(i,x*k,y*k*.8,z*k)}g.computeVertexNormals();const m=new THREE.InstancedMesh(g,mat,n),o=new THREE.Object3D();for(let i=0;i<n;i++){fn(o,r,i);o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.castShadow=m.receiveShadow=true;m.frustumCulled=false;return m};
export const mountain=()=>{const s=makeWorld();s.add(sky());const g=new THREE.PlaneGeometry(190,230,300,360);g.rotateX(-Math.PI/2);g.translate(0,0,-45);const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hgt(p.getX(i),p.getZ(i)));g.computeVertexNormals();
 const rock=paint("#8d7a70",{f:.55,k:.24,crack:.5,snow:.40}),t=new THREE.Mesh(g,rock);t.receiveShadow=true;t.castShadow=true;s.add(t);
 const rm=paint("#8f7c72",{f:1.1,k:.24,crack:.55,snow:.34});const big=[];s.add(s.rk=instRock(520,(o,r)=>{const z=48-r()*150,cx=6*Math.sin(z*.03)+3*Math.sin(z*.071+1);let x=cx+(r()-.5)*44;if(Math.abs(x-cx)<3.2)x=cx+Math.sign(x-cx||1)*(3.4+r()*5);let k=.22+Math.pow(r(),4)*2.5;if(Math.abs(x-cx)<10.5)k=Math.min(k,.34+r()*.12);o.position.set(x,hgt(x,z)+k*.15,z);o.rotation.set(r()*3,r()*6,r()*3);o.scale.set(k*(.8+r()*.6),k*(.7+r()*.5),k);o.updateMatrix();big.push([o.position.clone(),k,o.matrix.clone()])},rm,11));const Z=new THREE.Matrix4().makeScale(0,0,0),dv=new THREE.Vector3();s.clearView=cam=>{cam.getWorldDirection(dv);big.forEach(([p,k,m],i)=>{const x=p.x-cam.position.x,y=p.y-cam.position.y,z=p.z-cam.position.z,t=Math.max(0,Math.min(4.5,x*dv.x+y*dv.y+z*dv.z)),d=Math.hypot(x-dv.x*t,y-dv.y*t,z-dv.z*t);s.rk.setMatrixAt(i,d<k*1.5+.25+t*.12&&k>.25?Z:m)});s.rk.instanceMatrix.needsUpdate=true};
 s.add(instRock(900,(o,r)=>{const z=48-r()*130,cx=6*Math.sin(z*.03)+3*Math.sin(z*.071+1),x=cx+(r()-.5)*22,k=.04+r()*.1;o.position.set(x,hgt(x,z)+k*.2,z);o.rotation.set(r()*3,r()*6,r()*3);o.scale.setScalar(k)},rm,23));
 for(const[d,hh,c,sd]of[[260,85,"#5d5672",3],[430,150,"#4d4a72",8],[700,250,"#464a78",15]]){const q=new THREE.PlaneGeometry(d*5.2,d*1.4,170,34);q.rotateX(-Math.PI/2);const a=q.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),z=a.getZ(i),v=1-Math.abs(z)/(d*.7);const n=fbm(x/d*3.1+sd,z/d*3.1+sd,5),rd=1-Math.abs(fbm(x/d*2.2+sd*2,z/d*2.4,4)-.5)*3.4;a.setY(i,-55+hh*Math.pow(cl(v),.9)*(.35+n*.8+rd*.45))}q.computeVertexNormals();for(const[ry,k]of[[0,1],[1.75,1],[-1.75,1],[3.14,1]]){const m=new THREE.Mesh(q,paint(c,{f:14/d,k:.2,crack:0,snow:.62}));m.rotation.y=ry;m.position.set(Math.sin(ry)*-d*k,0,-Math.cos(ry)*d*k-20);s.add(m)}}
 return s};
export const bunkers=[];
export const bunker=(s,x,z,seed)=>{const g=new THREE.Group(),y=hgt(x,z)-.1;g.position.set(x,y,z);const st=paint("#a08a78",{f:1.6,k:.3,crack:.5});const pts=[];const r=rng(seed);for(let l=0;l<6;l++)for(let i=0;i<30;i++){const a=i/30*Math.PI*2+l*.1;const fz=Math.sin(a);if(fz>.72&&(l===3||l===4)&&Math.abs(Math.cos(a))<.42)continue;pts.push([Math.cos(a)*2.25,l*.27+.1,Math.sin(a)*1.9])}
 const w=instRock(pts.length,(o,q,i)=>{const[a,b,c]=pts[i];o.position.set(a+(q()-.5)*.12,b,c+(q()-.5)*.12);o.rotation.set(q()*.5,q()*6,q()*.5);o.scale.set(.3+q()*.09,.2+q()*.05,.27+q()*.08)},st,seed);g.add(w);
 const dk=new THREE.Mesh(new THREE.CylinderGeometry(1.75,1.75,1.5,20),new THREE.MeshBasicMaterial({color:0x0b0709}));dk.position.y=.72;g.add(dk);
 const lm=paint("#6b4a32",{f:2,k:.3,crack:.3}),roof=new THREE.Group();for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.15,.17,4.6,8),lm);m.rotation.z=Math.PI/2;m.rotation.y=(r()-.5)*.08;m.position.set((r()-.5)*.3,1.74,-1.75+i*.43);m.castShadow=true;roof.add(m)}
 const bg=paint("#a8936a",{f:2.4,k:.2,crack:.2}),bgg=new THREE.CapsuleGeometry(.17,.36,4,10);for(let i=0;i<13;i++){const m=new THREE.Mesh(bgg,bg);m.rotation.z=Math.PI/2+(r()-.5)*.15;m.rotation.y=(r()-.5)*.3;const l=i<7?0:1;m.position.set(-1.65+(i-l*7)*.55+l*.27,2.0+l*.27,1.55-l*.1);m.scale.set(.85,1,1);m.castShadow=true;roof.add(m)}g.add(roof);
 const mg=new THREE.Mesh(new THREE.CylinderGeometry(.045,.05,1.1,8),paint("#2c2b30",{plain:true}));mg.rotation.x=Math.PI/2;mg.position.set(0,1.06,2.15);g.add(mg);s.add(g);const b={g,roof,mg,x,y,z,w,muz:[x,y+1.06,z+2.75]};bunkers.push(b);return b};
export {THREE};
