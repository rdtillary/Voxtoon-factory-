// 3D kit for the "5 galtiyan" reels: sets, people, moves, camera and the 2D layer. A reel = shows/NAME.js (shots) + shows/NAME.vo.json (voice times)
import * as W from '/world.js';import * as Z from '/sets.js';import{make}from '/auto.js';const{T,V,clamp,lerp,ss,R}=W;const NAME=new URLSearchParams(location.search).get('show');
export const VO=await(await fetch(`/shows/${NAME}.vo.json`)).json();
const FW=1.496,FD=1.0667;let hero,io,ch,cam,X={},SHOW;const P={};
const DIR={hero:['Business_Male_06','m025'],io:['Business_Male_05','m016'],c31:['Male_Adult_08','m014',1],f1:['Business_Female_01','f014',1],gto:['Male_Adult_14','m012'],c19:['Male_Adult_02','m003',1],c22:['Male_Adult_11','m001'],f4:['Business_Female_04','f020',1],o2:['Business_Male_02','m008',1],o4:['Business_Male_04','m015'],h2:['Male_Adult_17','m022'],s4:['Sports_Male_04','m026'],t10:['Male_Adult_10','m024',1],doc:['Medical_Male_01','m152',1],dad:['Male_Adult_03','m004',1],io2:['Business_Male_03','m020',1],g2:['Business_Female_04','f020',1]};
const N=Math.PI;
let SHIRT=0;
// four looks of the building, so the same office doesn't come back every day
function room(th){let h=7;for(const c of NAME)h=(h*31+c.charCodeAt(0))>>>0;SHIRT=(h>>>5)%4;const k=th??h%4,M=W.M,c=(m,a)=>typeof a=='string'?M[m].color.set(a):M[m].color.setRGB(...a);if(!k)return;
 const q=[0,{wall:'#c9d4da',panel:[1.55,1.5,1.45],dado:[1.5,1.45,1.4],door:[1.15,1.1,1.05],cush:'#22365f',floor:[1.02,1.06,1.12],cwall:'#d8d3c4',cdado:'#3c5670',leather:'#3a2418'},
 {wall:'#c8d2bb',panel:[.72,.66,.66],dado:[.72,.66,.66],door:[.72,.68,.66],cush:'#2d5a3d',floor:[.95,.9,.84],cwall:'#dcd9cb',cdado:'#6b4a35',leather:'#23302a'},
 {wall:'#e4d3b0',panel:[1.15,.86,.78],dado:[.55,.95,1.0],door:[1.2,1.0,.85],cush:'#8a5a1e',floor:[1.08,.9,.78],cwall:'#cdd8d0',cdado:'#7a2f2a',leather:'#1d2430'}][k];for(const m in q)c(m,q[m])}
export async function init(cm){cam=cm;W.buildRoom();ch=W.chair();X.ch=Array.from({length:9},()=>W.chair());props();Z.build();const js=await fetch(`/shows/${NAME}.json`);SHOW=js.ok?make(await js.json(),VO):(await import(`/shows/${NAME}.js`));room(SHOW.theme);const names=new Set(['hero','io','c31','f1',...(SHOW.cast||[])]);if(SHOW.model)Object.assign(DIR,Object.fromEntries(Object.entries(SHOW.model).map(([a,b])=>[a,DIR[b]])));const clips=new Set(['m_walk_neutral','m_sit_down_chair_01','m_sit_chair_idle_neutral_01','m_sit_table_idle_neutral_01','m_idle_neutral_01','m_idle_breathe_01','m_gestic_talk_neutral_01','f_sit_chair_idle_neutral_01','f_idle_neutral_01','m_sit_chair_breathe_01',...(SHOW.clips||[])]);
 await Promise.all([...[...clips].map(W.clip),...[...names].map(async n=>{const[d,p,op]=DIR[n];P[n]=await W.Person.make(d,p,{op,body:d=='Business_Male_06'?SHIRT:0});P[n].name=n;P[n].fem=/Female/.test(d)})]);hero=P.hero;io=P.io;build();return P}
// ---- helpers
const q=()=>new T.Quaternion();
const C=(a,b,la,lb,k,f0=40,f1=f0)=>{k=clamp(k);k=k*k*(3-2*k);const p=V(...a).lerp(V(...b),k);cam.position.copy(p);cam.fov=lerp(f0,f1,k);cam.updateProjectionMatrix();cam.lookAt(V(...la).lerp(V(...lb),k));X.look=1};
const door=a=>{R.door.rotation.y=a};
const chairAt=(z,y=0,rx=0)=>{ch.position.set(0,y,z);ch.rotation.set(rx,Math.PI,0,'YXZ')};
const blink=(t,s=0)=>{const u=((t+s)%3.4);return u<.16?Math.sin(u/.16*Math.PI):0};
const env=t=>VO.env[Math.round(t*30)]||0;
const face=(p,t,o={})=>{const b=blink(t,p===hero?0:1.3),f={blinkL:b,blinkR:b,...o};if(o.talk){const e=env(t)*o.talk,s=.5+.5*Math.sin(t*23);f.jaw=e*.33;f.aa=e*.45*s;f.E=e*.4*(1-s);f.O=e*.3*Math.max(0,Math.sin(t*11));delete f.talk}p.face(f)};
function orient(p,side,fdir,tdir,w=1){const h=side+'_Hand';p.up();const a=p.wp(h),f=p.wp(side+'_Finger2').sub(a).normalize(),th=p.wp(side+'_Finger0').sub(a);const bas=(f,t)=>{const z=f.clone().normalize(),x=t.clone().sub(z.clone().multiplyScalar(t.dot(z))).normalize(),y=z.clone().cross(x);return new T.Matrix4().makeBasis(x,y,z)};const m=bas(fdir,tdir).multiply(bas(f,th).invert());const Q=q().setFromRotationMatrix(m);p.wrot(h,q().slerp(Q,w));p.up()}
const lean=(p,a,ks=['Spine','Spine1','Spine2'])=>{p.up();const r=V(1,0,0).applyQuaternion(p.root.quaternion);for(const k of ks)p.wrot(k,q().setFromAxisAngle(r,a/ks.length));p.up()};
const walkTo=(p,t,t0,sp,x,z0,z1,ry)=>{const D=Math.abs(z1-z0),s=clamp((t-t0)*sp,0,D),w=1-ss(D-.35,D,s);p.at(x,lerp(z0,z1,D?s/D:1),ry);p.reset();p.pose('m_idle_neutral_01',2+t%6);p.pose('m_walk_neutral',.18+s/FW*FD,Math.min(w,1),{loop:1});p.up();return s>=D};
const stand=(p,t,x,z,ry)=>{p.at(x,z,ry);p.reset();p.pose('m_idle_neutral_01',2+t%6);p.up()};
const ioSit=(t,o={})=>{io.root.visible=true;io.at(0,-2.25,0);io.reset();io.pose('m_sit_table_idle_neutral_01',3+t%20);io.up();const h=o.at||(()=>{hero.up();return hero.wp('Head')})();if(o.clip)io.pose(o.clip,(o.t0||0)+t%9,o.cw??1);io.up();io.look(h,o.w??1);if(o.nod)lean(io,o.nod,['Neck','Head']);if(o.invite){const k=o.invite;io.ik('L_UpperArm','L_Forearm','L_Hand',V(.42,1.0,-1.6),V(.6,-.8,-.4),k);orient(io,'L',V(.25,-.12,1),V(.6,.5,0),k)}face(io,t,o.f||{browD1:.25,browD2:.25})};
const sitDown=(p,t,t0,sp=1,z=.02)=>{p.at(0,z-.461,N);p.reset();p.pose('m_sit_down_chair_01',(t-t0)*sp,1,{move:1});p.up()};
const seated=(t,o={})=>{hero.at(0,.02,N);hero.reset();hero.pose('m_sit_chair_idle_neutral_01',2+t%20);hero.up();if(o.look!==0)hero.look(V(0,1.22,-2.2),.8);if(o.cross){const k=o.cross;const Lk=hero.wp('L_Calf');const tg=Lk.clone().add(V(-.13,-.17,-.24));hero.ik('R_Thigh','R_Calf','R_Foot',tg,V(.12,1,-.55),k);const a=hero.wp('R_Foot'),to=hero.wp('R_Toe0');const sw=(o.shake||0)*Math.sin(t*17);hero.aim('R_Foot',to.sub(a),V(-.12,-.42+sw*.38,-1),k);hero.up()}};
const shakeHand=(k)=>{if(k<=0)return;lean(hero,.16*k);hero.up();const s=hero.wp('R_UpperArm');hero.ik('R_UpperArm','R_Forearm','R_Hand',V(s.x-.14,1.12,s.z-.56),V(.5,-1,.1),k);orient(hero,'R',V(-.05,.03,-1),V(-.12,1,0),k)};
// chair moved from za to zb by the candidate; y = how high it is lifted
const chairMove=(t,k,y,tilt=0)=>{const z=lerp(-.6,.1,k);chairAt(z,y,tilt);const hz=z+.5;hero.at(0,hz,N);hero.reset();hero.pose('m_idle_breathe_01',t,1,{loop:1});hero.pose('m_walk_neutral',.18+(1-k)*.7/FW*FD*1.4,ss(0,.12,k)*(1-ss(.85,1,k))*.8,{loop:1});lean(hero,.36);hero.up();for(const[s,x]of[['L',-.17],['R',.17]]){hero.ik(s+'_UpperArm',s+'_Forearm',s+'_Hand',V(x,.985+y,z+.29),V(x*4,-1,.5),1);orient(hero,s,V(0,-.45,-1),V(-Math.sign(x),0,-.2),1)}hero.look(V(0,.6,z),.8)};
// ---- props and sets
const PR={};
function tb(w,h,d,m,x,y,z,g,r=0){return W.box(w,h,d,m,x,y,z,g,r)}
function live(w,h,px){const c=document.createElement('canvas');c.width=px;c.height=Math.round(px*h/w);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.6,envMapIntensity:.5}));m.receiveShadow=true;let key;m.draw=(k,f)=>{if(k===key)return;key=k;f(c.getContext('2d'),c.width,c.height);t.needsUpdate=true};return m}
function props(){const M=W.M,sc=W.scene;const gr=()=>{const g=new T.Group();sc.add(g);return g};
 PR.phone=gr();tb(.074,.152,.009,M.black,0,0,0,PR.phone,.004);const s=live(.066,.138,256);s.position.z=.0052;s.draw('x',(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#ff8a3d');q.addColorStop(1,'#c2338f');g.fillStyle=q;g.fillRect(0,0,w,h);g.fillStyle='#fff';g.beginPath();g.moveTo(w*.38,h*.42);g.lineTo(w*.68,h*.5);g.lineTo(w*.38,h*.58);g.fill()});s.material.emissive=new T.Color('#fff');s.material.emissiveMap=s.material.map;s.material.emissiveIntensity=.8;PR.phone.add(s);
 PR.table=gr();tb(1.1,.035,.62,M.door,0,.735,0,PR.table,.008);for(const x of[-.5,.5])for(const z of[-.26,.26])tb(.045,.72,.045,M.door,x,.36,z,PR.table);tb(1.0,.09,.03,M.door,0,.67,-.27,PR.table);
 PR.form=live(.36,.5,1024);PR.form.rotation.set(-N/2,0,0);sc.add(PR.form);PR.card=live(.2,.27,800);sc.add(PR.card);
 PR.pen=gr();{const c=new T.Mesh(new T.CylinderGeometry(.0045,.004,.13,10),new T.MeshStandardMaterial({color:'#1b3fa8',roughness:.35}));c.position.y=.065;c.castShadow=true;PR.pen.add(c);const n=new T.Mesh(new T.ConeGeometry(.004,.014,10),M.brass);n.rotation.x=N;n.position.y=-.006;PR.pen.add(n)}
 PR.screen=gr();tb(2.86,1.96,.05,M.black,0,0,-.03,PR.screen);PR.pic=live(2.74,1.84,1400);PR.pic.material.emissive=new T.Color('#fff');PR.pic.material.emissiveMap=PR.pic.material.map;PR.pic.material.emissiveIntensity=.55;PR.screen.add(PR.pic);PR.screen.position.set(0,1.78,-2.86);
 PR.pads=Array.from({length:6},()=>{const g=gr();tb(.25,.008,.34,M.dark,0,0,0,g);const p=new T.Mesh(new T.PlaneGeometry(.21,.29),M.white);p.rotation.x=-N/2;p.position.y=.0055;g.add(p);return g});
 PR.ltable=gr();for(const x of[-1.55,0,1.55])tb(1.56,.05,.78,M.desk,x,.755,0,PR.ltable,.01);for(const x of[-1.55,0,1.55]){tb(1.5,.66,.04,M.panel,x,.4,.3,PR.ltable);tb(1.2,.42,.02,M.dark,x,.4,.325,PR.ltable)}for(const x of[-2.3,2.3])tb(.05,.73,.7,M.panel,x,.365,0,PR.ltable);for(const x of[-1.6,-.8,0,.8,1.6]){const f=tb(.23,.01,.31,std2('#7d2630'),x,.787,.05,PR.ltable);const p=new T.Mesh(new T.PlaneGeometry(.2,.28),M.white);p.rotation.x=-N/2;p.position.set(x,.793,.05);PR.ltable.add(p)}PR.ltable.position.set(0,0,-1.5);
 PR.oc=[0,1,2,3].map(()=>{const c=R.officerChair.clone();sc.add(c);return c});
 PR.board=gr();{const l=W.label(1.5,.42,(g,w,h)=>{g.fillStyle='#14306b';g.fillRect(0,0,w,h);g.strokeStyle='#fff';g.lineWidth=10;g.strokeRect(14,14,w-28,h-28);g.fillStyle='#fff';g.textAlign='center';g.font=`800 ${h*.5}px AD`;g.fillText('GTO TESTING',w/2,h*.67)});PR.board.add(l);PR.board.position.set(R.Rt-.06,2.0,-.8);PR.board.rotation.y=-N/2}
}
const std2=c=>new T.MeshStandardMaterial({color:c,roughness:.6,envMapIntensity:.55});
const vis=(o,v)=>{for(const x of[].concat(o))x.visible=v};
function reset(){for(const n in P)P[n].root.visible=false;for(const k in PR)vis(PR[k],false);for(const k in Z.G)Z.G[k]&&(Z.G[k].visible=false);vis(R.room,true);light();vis(X.ch,false);ch.visible=false;R.sign.visible=true;vis(R.desk,false)}
const light=(o={})=>{R.sun.intensity=o.sun??2;R.key.intensity=o.key??26;R.hemi.intensity=o.hemi??.75;R.hemi.groundColor.set(o.g||'#8a6a4a');R.wallspot.intensity=o.wall??14;R.corl.intensity=o.cor??9;R.fill.intensity=o.fill??5.5;W.scene.environmentIntensity=o.env??.42};const only=(k,o)=>{vis(R.room,false);vis(R.sign,false);for(const q of[].concat(k))Z.G[q].visible=true;light(o)};
const place=(c,x,z,ry)=>{c.visible=true;c.position.set(x,0,z);c.rotation.set(0,ry,0,'YXZ')};
const ring=th=>{const a=th*N/180,r=1.5;return[.55+r*Math.sin(a),.25+r*Math.cos(a),a+N]};
export const SEAT={}; // name -> [x,z,ry]
const SETS={
 io(){vis(R.desk,true);place(ch,0,.1,N);SEAT.hero=[0,.1,N];P.io.root.visible=true},
 cor(){[0,1,2,3].forEach(i=>{place(X.ch[i],.42+i*.64,4.02,0);SEAT['b'+i]=[.42+i*.64,4.02,0]})},
 gd(){R.sign.visible=false;const A={hero:-152,c19:-100,c31:-52,f1:152,c22:100,f4:52};let i=0;for(const n in A){const s=ring(A[n]);SEAT[n]=s;place(X.ch[i++],...s)}SEAT.gto=[3.55,-1.9,-.95];place(X.ch[i],...SEAT.gto)},
 ppdt(){vis(PR.screen,true);R.sign.visible=false;const A={hero:[0,.5],c31:[-.95,.5],c19:[.95,.5],f1:[-.5,1.65],c22:[.5,1.65],f4:[1.45,1.65]};let i=0;for(const n in A){SEAT[n]=[...A[n],N];place(X.ch[i++],...SEAT[n])}},
 lec(){R.sign.visible=false;const A={c19:[-1.15,.75,N+.5],c31:[-.4,1.05,N+.2],f1:[.4,1.05,N-.2],c22:[1.15,.75,N-.5],gto:[2.9,-.55,-1.9]};let i=0;for(const n in A){SEAT[n]=A[n];place(X.ch[i++],...A[n])}},
 piq(){vis(PR.table,true);PR.table.position.set(0,0,-.48);place(ch,0,.1,N);SEAT.hero=[0,.1,N];vis(PR.form,true);PR.form.position.set(0,.7545,-.42)},
 conf(){vis(PR.ltable,true);vis(PR.oc,true);R.officerChair.visible=true;PR.oc.forEach((c,i)=>c.position.set([-1.6,-.8,.8,1.6][i],0,-2.33));const B={gto:-1.6,o2:-.8,io:0,o4:.8,f1:1.6};for(const n in B)SEAT[n]=[B[n],-2.33,0,'t'];place(ch,0,.55,N);SEAT.hero=[0,.55,N]},
 ground(){only(['ground','sky'],{sun:3.1,key:0,hemi:1.5,g:'#9a8a5a',wall:0,cor:0,fill:3.2,env:.6})},
 station(){only(['station','sky'],{sun:2.9,key:0,hemi:1.5,g:'#9a958b',wall:0,cor:0,fill:4,env:.6})},
 hall(){only('hall',{sun:1.1,hemi:1.0,wall:0,cor:0});const A={hero:[0,.1],c31:[-1.25,.1],c19:[1.25,.1],f1:[-.62,1.58],c22:[.62,1.58],f4:[1.87,1.58]};let i=0;for(const n in A){SEAT[n]=[...A[n],N];place(X.ch[i++],...SEAT[n])}},
 mess(){only('mess',{sun:1.2,hemi:.95,wall:0,cor:0});const A={hero:[0,.08,N],c31:[-.95,.08,N],c19:[.95,.08,N],c22:[0,-1.42,0],f1:[-.95,-1.42,0],f4:[.95,-1.42,0]};let i=0;for(const n in A){SEAT[n]=A[n];place(X.ch[i++],...A[n])}},
 dorm(){only('dorm',{sun:1.0,hemi:.95,wall:0,cor:0});SEAT.hero=[.3,.02,N];SEAT.c31=[.1,-1.68,0];SEAT.c19=[-2.2,.02,N];SEAT.c22=[.85,-1.68,0]},
 home(){only('home',{sun:.25,key:13,hemi:.5,wall:0,cor:0,fill:4.2,env:.3});place(ch,0,.1,N);SEAT.hero=[0,.1,N]},
 med(){only('med',{sun:1.0,hemi:1.05,wall:0,cor:0});place(ch,0,.1,N);SEAT.hero=[0,.1,N]}
};
// ---- one person in one shot
const FACES={smile:{smileL:.45,smileR:.45},grin:{smileL:.95,smileR:.95,browU:.2},laugh:{smileL:1,smileR:1,jaw:.3,browU:.3},worry:{browU:.75,frL:.35,frR:.35},angry:{browD1:.85,browD2:.85,frL:.45,frR:.45},shock:{browU:.95,jaw:.22},stern:{browD1:.3,browD2:.3},calm:{smileL:.18,smileR:.18},sleepy:{blinkL:.55,blinkR:.55},n:{}};
const val=(v,u,t)=>typeof v=='function'?v(u,t):v;
const pt=(p,u,t)=>{p=val(p,u,t);if(!p)return null;if(p.isVector3)return p;if(Array.isArray(p))return V(...p);if(p=='cam')return cam.position.clone();if(p=='floor')return null;if(p=='io'&&X.set=='io')return V(0,1.22,-2.2);const q=P[p];q.up();return q.wp('Head')};
const speaker=t=>{const i=VO.lines.findIndex(l=>t>=l.a-.02&&t<l.b);return i<0?null:VO.lines[i].who};
function act(n,o,u,t){const p=P[n];p.root.visible=true;const fem=p.fem;let idle=(fem?'f':'m')+'_idle_neutral_01',sitc=(fem?'f':'m')+'_sit_chair_idle_neutral_01',ph=n.length*1.7+n.charCodeAt(n.length-1)*.37;
 const seat=typeof o.sit=='string'?SEAT[o.sit]:Array.isArray(o.sit)?o.sit:(!o.at&&!o.walk&&!o.own)?SEAT[n]:null;
 if(o.own)o.own(p,u,t);
 else if(n=='io'&&X.set=='io'&&!o.at){ioSit(t,{at:pt(o.look||'hero',u,t),clip:o.clip,t0:o.t0,cw:val(o.cw,u,t),nod:val(o.nod,u,t),invite:val(o.invite,u,t),f:{}})}
 else if(seat){const[x,z,ry,tab]=seat;p.at(x+Math.sin(ry)*.08,z+Math.cos(ry)*.08,ry);p.reset();p.pose(tab?'m_sit_table_idle_neutral_01':sitc,2+(t+ph)%18);if(o.clip)p.pose(o.clip,(o.t0||0)+u*(o.sp||1),val(o.cw??1,u,t),{loop:o.loop});p.up()}
 else if(o.walk){const w=o.walk,[x0,z0]=w.a,[x1,z1]=w.b,D=Math.hypot(x1-x0,z1-z0),s=clamp((u-(w.t||0))*(w.sp||1.1),0,D),k=D?s/D:1,ry=Math.atan2(x1-x0,z1-z0),we=1-ss(D-.35,D,s);p.at(lerp(x0,x1,k),lerp(z0,z1,k),w.ry!==undefined?lerp(ry,w.ry,ss(D-.3,D,s)):ry);p.reset();p.pose(idle,2+t%6);p.pose(w.clip||'m_walk_neutral',.18+s/FW*FD,w.full?1:we,{loop:1});p.up()}
 else{const[x,z,ry]=val(o.at,u,t);p.at(x,z,ry);p.reset();p.pose(idle,2+(t+ph)%6);if(o.clip)p.pose(o.clip,(o.t0||0)+u*(o.sp||1),val(o.cw??1,u,t),{loop:o.loop});p.up()}
 if(o.lean)lean(p,val(o.lean,u,t));
 if(o.look&&!(n=='io'&&X.set=='io')){const h=pt(o.look,u,t);if(h)p.look(h,val(o.lw??.9,u,t),1.25)}
 if(o.head)lean(p,val(o.head,u,t),['Neck','Head']);
 if(o.post)o.post(p,u,t);
 const sp=speaker(t),me=SHOW.voice?SHOW.voice[n]:{hero:'c',io:'i',gto:'i'}[n];const tk=o.talk!==undefined?val(o.talk,u,t):(me&&sp==me&&!o.mute&&(SHOW.voice||(SHOW.iSpeaker||'io')==(n=='gto'?'gto':n=='io'?'io':SHOW.iSpeaker||'io'))?1:0);
 face(p,t+(n=='hero'?0:ph),{...(FACES[val(o.f,u,t)]||FACES.n),talk:0});if(tk){const b=FACES[val(o.f,u,t)]||{};p.face(talkFace(t,b,tk,p==hero))}}
const talkFace=(t,b,k,h)=>{const e=env(t)*k,s=.5+.5*Math.sin(t*23),bl=blink(t,h?0:1.3);return{blinkL:bl,blinkR:bl,...b,jaw:e*.33,aa:e*.45*s,E:e*.4*(1-s),O:e*.3*Math.max(0,Math.sin(t*11))}};
// hands: write on a board or table, hold things
const hand=(p,s,to,pole,f,th,w=1)=>{p.ik(s+'_UpperArm',s+'_Forearm',s+'_Hand',to,pole,w);if(f)orient(p,s,f,th,w)};
const loc=(p,x,y,z)=>V(x,y,z).applyAxisAngle(V(0,1,0),p.root.rotation.y).add(p.root.position);
const dir=(p,x,y,z)=>V(x,y,z).applyAxisAngle(V(0,1,0),p.root.rotation.y);
let padN=0;const writing=(p,u,t,fast=1)=>{const g=PR.pads[padN++];g.visible=true;const c=loc(p,0,.66,.42);g.position.copy(c);g.rotation.set(.22,p.root.rotation.y,0,'YXZ');p.look(c.clone().add(V(0,-.1,0)),.75);const w=t*7*fast;hand(p,'R',loc(p,-.075+.03*Math.sin(t*1.3)+.006*Math.sin(w*2.3),.735+.004*Math.sin(w*3),.40),dir(p,-1,-.7,-.2),dir(p,.25,-.35,1),dir(p,.8,.6,0));hand(p,'L',loc(p,.13,.70,.36),dir(p,1,-.6,-.2),dir(p,-.3,-.2,1),dir(p,-.4,1,0))};
const phoneIn=(p,at,u)=>{const g=PR.phone;g.visible=true;p.up();const h=p.wp('R_Hand'),m=p.wp('R_Finger2');const c=h.clone().lerp(m,1.15).add(V(0,.035,0));g.position.copy(c);const hd=p.wp('Head');g.lookAt(hd)};
export const K={Z,light,T,V,clamp,lerp,ss,R,N,P,PR,X,SEAT,C:(...a)=>C(...a),hand,loc,dir,writing,phoneIn,orient,lean,door,chairAt,chairMove:(...a)=>chairMove(...a),sitDown,seated,walkTo,face,shakeHand,FACES,vis,place,wd:(l,i)=>wd(l,i),get hero(){return hero},get io(){return io},get cam(){return cam},get ch(){return ch},VO};
const wd=(l,i)=>VO.lines[l-1].w[i][1];
// camera presets for the interview room: [from, to, look from, look to, fov]
const CAM={
 heroM:[[1.0,1.42,-1.95],[.9,1.38,-1.8],[0,.95,-.15],[0,.97,-.12],44],heroC:[[.42,1.3,-1.35],[.38,1.3,-1.22],[0,1.17,-.02],[0,1.17,0],36],heroS:[[2.45,1.15,-1.0],[2.25,1.13,-.95],[0,.88,-.1],[0,.9,-.1],42],heroL:[[-1.35,1.3,-1.55],[-1.2,1.28,-1.45],[0,.98,-.1],[0,1,-.08],42],
 ioM:[[.55,1.46,-.7],[.45,1.44,-.85],[.05,1.14,-2.2],[.05,1.15,-2.2],44],ioC:[[.3,1.38,-1.05],[.22,1.36,-1.2],[0,1.27,-2.25],[0,1.27,-2.25],36],ots:[[-.72,1.55,1.35],[-.6,1.5,1.15],[.1,1.12,-1.9],[.1,1.14,-1.9],46],two:[[4.1,1.4,-.95],[3.95,1.38,-.98],[0,.9,-1.08],[0,.92,-1.08],67],back:[[1.05,1.6,1.7],[.9,1.55,1.5],[-.05,1.05,-1.6],[-.05,1.08,-1.6],46]
};
const S=[],TI=[],MARK=[];
const at=(l,o=0)=>{const L=VO.lines[l-1];return typeof o=='string'?wd(l,+o.slice(1).split(/[+-]/)[0])+(+(o.match(/[+-][\d.]+$/)||[0])[0]):L.a+o};
function build(){for(const s of SHOW.shots(K)){s.t=s.l?at(s.l,s.o):s.t;S.push(s)}S.sort((a,b)=>a.t-b.t);S.forEach((s,i)=>{s.e=S[i+1]?S[i+1].t:VO.lines.at(-1).a-.05});for(const[l,o,x]of SHOW.titles)TI.push([l?at(l,o):0,x]);TI.sort((a,b)=>a[0]-b[0]);for(const[l,o]of SHOW.marks)MARK.push(at(l,o));
 const n=VO.lines.length;S.CTA=VO.lines[n-1].a-.05;TI.push([S.CTA,'SSB की तैयारी?'],[wd(n,9)-.15,'कमेंट करो SSB']);TITLES=TI;window.TL_={S:S.map(s=>[s.t,s.e,s.l,s.sfx||0]),CTA:S.CTA,TI,MARK,box:wd(n,9)-.1,type:wd(n,11)}}
let TITLES=TI;
function play(s,u,t){X.set=s.set||SHOW.set||'io';padN=0;reset();door(0);SETS[X.set]();
 if(s.pre)s.pre(u,t);const c=s.cam?(typeof s.cam=='string'?CAM[s.cam]:val(s.cam,u,t)):null;if(s.cam=='ots'||s.cam=='back'||s.nosign)R.sign.visible=false;const d=s.dur||Math.max(1.2,s.e-s.t);if(c)C(c[0],c[1],c[2],c[3],u/d,c[4],c[5]);
 const who={...(s.who||{})};if(X.set=='io'&&!SHOW.voice){who.hero??={};who.io??={}}for(const n in who)if(who[n])act(n,{...who[n]},u,t);
 if(s.post)s.post(u,t);if(s.circ){const[n,b,dl,r,off]=s.circ;circ(u,dl,()=>P[n].wp(b).add(V(...(off||[0,0,0]))),r)}X.sh=s.sh??.06}
function cta(u,t){X.set='cor';reset();door(0);SETS.cor();X.ch[2].visible=X.ch[3].visible=false;act('hero',{mute:1,at:[-.28,4.75,.75],clip:'m_gestic_talk_neutral_01',t0:4,look:(u,t)=>V(1.3,1.25,4.3).lerp(V(0,1.5,7.5),ss(.6,1.3,u)),lw:1,f:'smile',talk:.9},u,t);act('c31',{sit:[.52,4,-.25],look:'hero',f:'calm'},u,t);act('f1',{sit:[1.14,4,-.25],look:'hero',f:'calm'},u,t);C([.2,1.5,7.6],[.2,1.48,7.4],[.22,1.0,4.2],[.22,1.0,4.2],u/3,52);X.sh=-.02}
let circles=[];const circ=(u,d,f,r)=>{if(u>d)circles.push([f(),clamp((u-d)/.32),r])};
export const FN='AD,sans-serif';
export function render(t,r,g){circles=[];X.glitch=0;if(t>=S.CTA)cta(t-S.CTA,t);else{let s=S[0];for(const z of S)if(z.t<=t+1e-6)s=z;const u=t-s.t;if(s.ref){const L=s.ref,i=Math.min(L.length-1,Math.floor(u/((s.e-s.t)/L.length))),d=(s.e-s.t)/L.length;const[k,a]=L[i];const z=S.find(z=>z.id==k);play(z,a+(u-i*d),z.t+a+(u-i*d))}else play(s,u,t)}
 const dr=.004;cam.position.x+=Math.sin(t*.9)*dr;cam.position.y+=Math.sin(t*1.3+1)*dr;cam.updateMatrixWorld();
 {const sh=X.sh;cam.setViewOffset(1080,1920,0,-sh*1920,1080,1920);cam.updateProjectionMatrix();const d=V(0,0,-1).applyQuaternion(cam.quaternion);R.fill.position.copy(cam.position).add(V(0,.35,0));R.fill.target.position.copy(cam.position).addScaledVector(d,3);R.fill.target.updateMatrixWorld()}r.render(W.scene,cam);const cv=g.canvas,w=cv.width,h=cv.height,K=w/1080;
 if(X.glitch){const n=26;for(let i=0;i<n;i++){const y=i*h/n|0,hh=Math.ceil(h/n);const o=(Math.sin(i*12.9+Math.floor(t*30)*78.2)*43758.5%1)*34*K*(i%3==Math.floor(t*30)%3?1:.12);g.drawImage(r.domElement,0,y*r.domElement.height/h,r.domElement.width,hh*r.domElement.height/h,o,y,w,hh)}g.globalCompositeOperation='lighter';g.globalAlpha=.16;g.fillStyle='#0af';g.fillRect(0,0,w,h);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle='rgba(0,0,0,.16)';for(let y=0;y<h;y+=6*K)g.fillRect(0,y,w,2*K)}else g.drawImage(r.domElement,0,0,w,h);
 g.save();g.scale(K,K);
 // soft vignette and top shade so the titles read
 let q=g.createLinearGradient(0,0,0,620);q.addColorStop(0,'rgba(15,10,6,.5)');q.addColorStop(1,'rgba(15,10,6,0)');g.fillStyle=q;g.fillRect(0,0,1080,620);q=g.createRadialGradient(540,960,700,540,960,1250);q.addColorStop(0,'rgba(10,6,3,0)');q.addColorStop(1,'rgba(10,6,3,.42)');g.fillStyle=q;g.fillRect(0,0,1080,1920);
 for(const[p,k,rad]of circles){const v=p.clone().project(cam),x=(v.x+1)*540,y=(1-v.y)*960;g.lineCap='round';g.strokeStyle='#ff1d1d';g.shadowColor='rgba(255,0,0,.55)';g.shadowBlur=22;g.lineWidth=15;g.beginPath();g.ellipse(x,y,rad,rad*.96,-.4,-1.2,-1.2+6.5*(1-Math.pow(1-k,3)));g.stroke();g.shadowBlur=0}
 if(window.COVER)window.COVER(g,txt,icon);else overlay(g,t);g.restore()}
const pop=x=>x<0?0:x<.12?ss(0,.12,x)*1.18:lerp(1.18,1,ss(.12,.24,x));
function icon(g,x,y,r,k,ok){g.save();g.translate(x,y);g.scale(k,k);g.fillStyle=ok?'#17a34a':'#e5231f';g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=8;g.beginPath();g.arc(0,0,r,0,7);g.fill();g.shadowBlur=0;g.strokeStyle='#fff';g.lineWidth=r*.24;g.lineCap=g.lineJoin='round';g.beginPath();if(ok){g.moveTo(-r*.42,r*.02);g.lineTo(-r*.1,r*.34);g.lineTo(r*.45,-r*.32)}else{const a=r*.34;g.moveTo(-a,-a);g.lineTo(a,a);g.moveTo(a,-a);g.lineTo(-a,a)}g.stroke();g.restore()}
const txt=(g,s,x,y,z,c='#fff',wt=800)=>{g.font=`${wt} ${z}px ${FN}`;g.lineJoin='round';g.strokeStyle='rgba(18,12,8,.85)';g.lineWidth=z*.13;g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=14;g.shadowOffsetY=4;g.strokeText(s,x,y);g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=c;g.fillText(s,x,y)};
// captions: two to four words at a time, the spoken word is yellow
const CAP=[];for(const l of VO.lines){let c=[];const ln=c=>c.reduce((a,w)=>a+w[0].length+1,0);const push=()=>{if(c.length)CAP.push(c);c=[]};l.w.forEach((w,i)=>{if(c.length&&ln(c)+w[0].length>17)push();c.push(w);if(/[।,!?]$/.test(w[0]))push()});push()}
for(let i=0;i<CAP.length;i++)CAP[i].end=Math.min(CAP[i+1]?CAP[i+1][0][1]:99,CAP[i].at(-1)[2]+.45);
function overlay(g,t){g.textBaseline='alphabetic';
 let T0=TITLES[0];for(const z of TITLES)if(z[0]<=t+1e-6)T0=z;const u=t-T0[0],rec=0,END=S.CTA;
 if(t<END)for(let i=0;i<5;i++){const x=540+(i-2)*68,y=238;g.beginPath();g.arc(x,y,22,0,7);g.fillStyle='rgba(20,20,22,.62)';g.fill();g.lineWidth=4.5;g.strokeStyle='#fff';g.stroke();const m=MARK[i];if(t>=m)icon(g,x,y,24,pop(t-m),rec)}
 // title, slides up from its own line
 const big=!/^[xv] /.test(T0[1]);let s=T0[1],ic=null;if(/^[xv] /.test(s)){ic=s[0]=='v';s=s.slice(2)}let z=big?118:98;const y=t<END?384:330,iw=ic===null?0:104;g.font=`800 ${z}px ${FN}`;g.textAlign='left';let tw=g.measureText(s).width;if(tw+iw>1000){z*=(1000-iw)/tw;g.font=`800 ${z}px ${FN}`;tw=1000-iw}const x0=540-(tw+iw)/2,k=T0[0]==0?1:1-Math.pow(1-clamp(u/.22),3);g.save();g.beginPath();g.rect(0,y-z*1.2,1080,z*1.75);g.clip();g.translate(0,(1-k)*z*1.3);if(iw)icon(g,x0+38,y-z*.33,38,1,ic);txt(g,s,x0+iw,y,z);g.restore();
 // handle
 const side=Math.floor(t/11)%2,hx=side?60:1020;g.globalAlpha=.8;g.textAlign=side?'left':'right';g.font=`700 34px ${FN}`;g.fillStyle='#fff';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=8;if(t<END)g.fillText('@ssb.arena',hx,side?1130:520);g.shadowBlur=0;g.globalAlpha=1;
 // captions
 const c=CAP.find(c=>t>=c[0][1]-.04&&t<c.end-.04);if(c){const z=82;g.font=`800 ${z}px ${FN}`;g.textAlign='left';const sp=22,ws=c.map(w=>g.measureText(w[0]).width),tot=ws.reduce((a,b)=>a+b+sp,-sp),f=Math.min(1,960/tot);g.save();g.translate(540,1372);const k=f*lerp(.93,1,ss(0,.1,t-c[0][1]+.04));g.scale(k,k);let x=-tot/2;let cur=0;c.forEach((w,i)=>{if(t>=w[1]-.04)cur=i});c.forEach((w,i)=>{txt(g,w[0],x,0,z,i==cur?'#ffd23a':'#fff');x+=ws[i]+sp});g.restore()}
 // comment box
 const a=window.TL_.box;if(t>=a){const k=pop(t-a),ty=window.TL_.type;const n=clamp(Math.floor((t-ty)/.13)+1,0,3);g.save();g.translate(540,1130);g.scale(k,k);const pl=1+.03*Math.max(0,Math.sin((t-ty-.6)*5))*(t>ty+.6);g.scale(pl,pl);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=40;g.shadowOffsetY=14;g.fillStyle='#fff';g.beginPath();g.roundRect(-430,-92,860,184,92);g.fill();g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle='#5b2c18';g.beginPath();g.arc(-338,0,62,0,7);g.fill();g.fillStyle='#ffd23a';g.textAlign='center';g.font=`800 46px ${FN}`;g.fillText('27',-338,17);g.textAlign='left';if(n){g.fillStyle='#111';g.font=`800 122px ${FN}`;g.fillText('SSB'.slice(0,n),-246,43);if(Math.floor(t*2.5)%2&&t<ty+1.2){const cw=g.measureText('SSB'.slice(0,n)).width;g.fillRect(-240+cw,-52,6,104)}}else{g.fillStyle='#9a9a9a';g.font=`600 58px ${FN}`;g.fillText('कमेंट करो…',-246,20)}g.fillStyle=n==3?'#0a7cff':'#b9cfe8';g.beginPath();g.arc(338,0,66,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.moveTo(0+338,-32);g.lineTo(338+30,4);g.lineTo(338+11,4);g.lineTo(338+11,32);g.lineTo(338-11,32);g.lineTo(338-11,4);g.lineTo(338-30,4);g.closePath();g.fill();g.restore()}
 const lk=window.TL_.type+1.0;if(t>=lk){const k=ss(lk,lk+.25,t);g.globalAlpha=k;g.textAlign='center';txt(g,'लिंक DM में मिलेगा',540,1530,64,'#ffd23a');g.textAlign='center';txt(g,'@ssb.arena',540,1620,46);g.globalAlpha=1}
}
