// Inked cel-shaded 2D puppets, drawn every frame on a canvas from a small skeleton. Metres, y up, feet at 0.
export const INK="#1a1015";
const D=Math.PI/180,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t;
const hx=c=>{const n=parseInt(c.slice(1),16);return[n>>16&255,n>>8&255,n&255]};
export const mc=(a,b,t)=>{const A=hx(a),B=hx(b);return`rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join()})`};
const BIG=(()=>{const p=new Path2D();p.rect(-9,-9,18,18);return p})();
export const LOOKS={
 combat:{skin:"#c98a5c",skinD:"#8a4f33",top:"#5f6b3c",topD:"#343d22",pants:"#565f38",pantsD:"#2e3520",boot:"#2b211d",hat:"helmet",web:true,collar:true,belt:"#3a3524",stars:1},
 formal:{skin:"#cf9164",skinD:"#935737",top:"#66733f",topD:"#3f4a28",pants:"#5f6b3b",pantsD:"#394324",boot:"#241a17",hat:"gorkha",collar:true,belt:"#6b3c22",pockets:true,stars:1,ribbons:true,lanyard:true},
 cadet:{skin:"#cf9164",skinD:"#935737",top:"#eef0ea",topD:"#aab4c4",pants:"#2f3a55",pantsD:"#1b2338",boot:"#241a17",hat:"hair",collar:true,tie:"#8d2430",belt:"#2a1d18"},
 io:{skin:"#b9774d",skinD:"#7c452c",top:"#66733f",topD:"#3c4726",pants:"#5f6b3b",pantsD:"#394324",boot:"#241a17",hat:"hairgrey",moustache:"#4b4342",collar:true,belt:"#6b3c22",pockets:true,stars:3,ribbons:true},
 father:{skin:"#bd8058",skinD:"#80492f",top:"#efe6d4",topD:"#b3a48c",pants:"#efe6d4",pantsD:"#b3a48c",boot:"#4a2f22",hat:"hairwhite",moustache:"#e9e4dc",glasses:true,kurta:true,shawl:"#7a3b2b",old:true},
 wife:{skin:"#d09a6c",skinD:"#96603c",top:"#f1eee6",topD:"#b4b3c2",pants:"#f1eee6",pantsD:"#b4b3c2",boot:"#4a2f22",hat:"bun",kurta:true,sari:"#fbf8f0",sariD:"#b9b8c6",bord:"#9aa0b8",slim:true},
 bride:{skin:"#d09a6c",skinD:"#96603c",top:"#c02a2c",topD:"#6d1220",pants:"#c02a2c",pantsD:"#6d1220",boot:"#4a2f22",hat:"bun",kurta:true,sari:"#d0302f",sariD:"#7a1524",bord:"#f0c04c",slim:true,bindi:true,gold:true},
 prisoner:{skin:"#c08256",skinD:"#7d4930",top:"#6e6a62",topD:"#3d3a3c",pants:"#5c5a55",pantsD:"#343236",boot:"#2b211d",hat:"hair",stubble:true},
 enemy:{skin:"#4a3b35",skinD:"#2b211f",top:"#3a3733",topD:"#1f1d1c",pants:"#36332f",pantsD:"#1c1a19",boot:"#151212",hat:"helmet",dark:true}
};
export function drawPuppet(g,P,K,L){ // P pose, K look, L light {x:-1..1,rim,rimW,shade}
 const S=K,lx=(L.x??-.6),lw=.0135,back=!!P.back;g.lineJoin=g.lineCap="round";
 const part=(p,c,d,o={})=>{const w=o.lw??lw;g.strokeStyle=INK;g.lineWidth=w*2;g.stroke(p);g.fillStyle=c;g.fill(p);g.save();g.clip(p);
  if(o.tex)o.tex();const k=o.k??.022;const s=new Path2D(BIG);s.addPath(p,new DOMMatrix([1,0,0,1,lx*k,k*.55]));g.fillStyle=d;g.fill(s,"evenodd");
  if(L.rim){const r=new Path2D(BIG),q=(L.rimW??.008);r.addPath(p,new DOMMatrix([1,0,0,1,-lx*q*1.5,-q*.75]));g.fillStyle=L.rim;g.fill(r,"evenodd")}
  if(o.in)o.in();g.restore()};
 const line=(pts,w=.007,c=INK)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();pts.forEach((q,i)=>i?(q.length>2?g.quadraticCurveTo(...q):g.lineTo(...q)):g.moveTo(...q));g.stroke()};
 const tr=(x,y,a,f)=>{g.save();g.translate(x,y);g.rotate(a);f();g.restore()};
 const limb=(len,w0,w1,bulge=0)=>{const p=new Path2D();p.moveTo(-w0,0);p.quadraticCurveTo(-w0-bulge,len*.45,-w1,len);p.quadraticCurveTo(0,len+w1*.9,w1,len);p.quadraticCurveTo(w0+bulge*.6,len*.45,w0,0);p.quadraticCurveTo(0,-w0*1.25,-w0,0);p.closePath();return p};
 const camo=S.camo?()=>{let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<46;i++){g.fillStyle=["#3f4a2a","#7b7a49","#4b3a28"][i%3];g.globalAlpha=.55;g.beginPath();const x=(r()-.5)*.6,y=(r()-.2)*.85;g.ellipse(x,y,.03+r()*.035,.012+r()*.018,r()*3,0,7);g.fill()}g.globalAlpha=1}:null;
 const hand=(kind)=>{ // wrist at 0,0, fingers down
  const c=S.glove||S.skin,d=S.gloveD||S.skinD;
  if(kind==="fist"||kind==="grip"){const p=new Path2D();p.roundRect(-.043,-.008,.086,.088,.03);part(p,c,d,{k:.014});line([[-.02,.045],[-.02,.075]],.005);line([[.002,.045],[.002,.078]],.005);line([[.023,.045],[.023,.075]],.005);const t=new Path2D();t.ellipse(-.028,.03,.016,.032,.5,0,7);part(t,c,d,{k:.006,lw:.009})}
  else{const t=new Path2D();t.ellipse(-.042,.038,.013,.036,.45,0,7);part(t,c,d,{k:.006});const p=new Path2D();p.moveTo(-.03,-.01);p.bezierCurveTo(-.045,.04,-.036,.075,-.03,.14);p.quadraticCurveTo(0,.17,.03,.14);p.bezierCurveTo(.04,.08,.04,.03,.03,-.01);p.closePath();part(p,c,d,{k:.012});for(const x of[-.014,.001,.016])line([[x,.085],[x*1.05,.145]],.0045)}};
 const arm=(s,a)=>{const[A,B]=a,U=.275,F=.245;tr(s*(S.old?.175:S.slim?.15:.19),-1.405+(P.sh||0)*-.02,-A*D*s*1,()=>{const u=limb(U,.066,.055,.008);part(u,S.top,S.topD,{tex:camo});line([[-.03,.2],[0,.215,.03,.205]],.005);
   tr(0,U-.005,-B*D*s,()=>{if(a[3]!=="under"&&a[2]!==undefined)tr(0,F,(a[4]||0)*D,()=>hand(a[2]));const f=limb(F,.055,.044,.006);part(f,S.top,S.topD,{tex:camo});line([[-.045,F-.03],[0,F-.016,.045,F-.03]],.007);line([[-.03,.03],[0,.05,.034,.028]],.005);
   if(a[5])tr(0,F+.045,0,()=>a[5](g,part,line,tr))})})};
 const leg=(s,a)=>{const[A,B]=a,U=.44,F=.41;tr(s*.088,-.93+(P.dip||0),-A*D*s*0-A*D,()=>{part(limb(U,.092,.072,.008),S.pants,S.pantsD,{tex:camo,k:.03});
   tr(0,U-.01,B*D,()=>{part(limb(F,.072,.056,.012),S.pants,S.pantsD,{tex:camo,k:.026});line([[-.04,.04],[0,.065,.045,.04]],.006);tr(0,F+.005,(a[2]||0)*D,()=>{const b=new Path2D();const f=P.side?1:s*.25;b.moveTo(-.056,-.05);b.lineTo(.056,-.05);b.lineTo(.06+.09*Math.max(f,0),.055);b.quadraticCurveTo(.06+.1*Math.max(f,0),.085,.03,.085);b.lineTo(-.05-.09*Math.max(-f,0),.085);b.quadraticCurveTo(-.075-.09*Math.max(-f,0),.07,-.058,.03);b.closePath();part(b,S.boot,"#0f0a0a",{k:.012})})})})};
 const torso=()=>{const p=new Path2D(),w=S.old?.165:S.slim?.15:.187,h=.142;p.moveTo(-.055,-1.475);p.bezierCurveTo(-.12,-1.455,-w,-1.45,-w-.006,-1.36);p.bezierCurveTo(-w+.004,-1.2,-h-.012,-1.08,-h,-.93);if(S.kurta){p.lineTo(-h-.05,-.5);p.quadraticCurveTo(0,-.465,h+.05,-.5)}else{p.lineTo(-h-.012,-.835);p.quadraticCurveTo(0,-.8,h+.012,-.835)}p.lineTo(h,-.93);p.bezierCurveTo(h+.012,-1.08,w-.004,-1.2,w+.006,-1.36);p.bezierCurveTo(w,-1.45,.12,-1.455,.055,-1.475);p.closePath();
  part(p,S.top,S.topD,{k:.05,tex:camo&&(()=>tr(0,-1.45,0,camo))});
  const t=(P.turn||0)*.05;if(back){line([[0,-1.42],[0,-1.05]],.005);if(S.web){const b=new Path2D();b.roundRect(-.12,-1.4,.24,.33,.04);part(b,"#4d5231","#2a2e1a",{k:.03});line([[-.12,-1.29],[.12,-1.29]],.006)}}
  else{
   if(!S.kurta){line([[t,-1.44],[t*1.1,-.84]],.006);for(const y of[-1.32,-1.2,-1.08])if(!S.tie){g.beginPath();g.arc(t+.016,y,.007,0,7);g.fillStyle="#c9a24a";g.fill();g.lineWidth=.004;g.strokeStyle=INK;g.stroke()}}
   else{line([[t,-1.44],[t,-1.18]],.006);for(const y of[-1.38,-1.3,-1.22]){g.beginPath();g.arc(t,y,.006,0,7);g.fillStyle="#8a6a3a";g.fill()}line([[-.11,-.9],[-.13,-.56]],.005,"#8d7d64");line([[.08,-.85],[.1,-.54]],.005,"#8d7d64")}
   if(S.pockets)for(const s of[-1,1]){const q=new Path2D();q.moveTo(s*.1-.052+t,-1.265);q.lineTo(s*.1+.052+t,-1.265);q.lineTo(s*.1+.05+t,-1.16);q.lineTo(s*.1-.05+t,-1.16);q.closePath();part(q,S.top,S.topD,{lw:.005,k:.012});line([[s*.1-.052+t,-1.24],[s*.1+t,-1.215],[s*.1+.052+t,-1.24]],.007)}
   if(S.ribbons){for(let i=0;i<3;i++){g.fillStyle=["#c0392b","#e0a526","#2f6db0"][i];g.fillRect(.055+t+i*.03,-1.3,.028,.018)}g.strokeStyle=INK;g.lineWidth=.005;g.strokeRect(.055+t,-1.3,.088,.018)}
   if(S.ribbons){g.fillStyle="#17131a";g.fillRect(-.145+t,-1.3,.085,.02);g.fillStyle="#e8e2d0";g.fillRect(-.135+t,-1.293,.065,.005)}
   if(S.tie){const q=new Path2D();q.moveTo(t-.016,-1.43);q.lineTo(t+.016,-1.43);q.lineTo(t+.034,-1.02);q.lineTo(t,-.97);q.lineTo(t-.034,-1.02);q.closePath();part(q,S.tie,"#4d1018",{lw:.007,k:.014})}
   if(S.web){for(const s of[-1,1]){const q=new Path2D();q.moveTo(s*.085,-1.465);q.lineTo(s*.125,-1.455);q.lineTo(s*.12,-1.0);q.lineTo(s*.075,-1.0);q.closePath();part(q,"#4a4d2c","#272a18",{lw:.007,k:.01})}for(const x of[-.105,-.035,.035,.105]){const q=new Path2D();q.roundRect(x-.032,-1.075,.064,.115,.012);part(q,"#585b35","#2f321d",{lw:.007,k:.014});line([[x-.03,-1.04],[x+.03,-1.04]],.005)}}
   if(P.chest){tr(t,-1.23,0,()=>{const q=new Path2D();q.roundRect(-.075,-.05,.15,.1,.008);part(q,"#fdfaf0","#cfc8b8",{lw:.007,k:.01});g.fillStyle="#1a1015";g.font="900 .085px Impact2,Anton,sans-serif";g.textAlign="center";g.fillText(P.chest,0,.033)})}
   if(P.medal){tr(t+-.1,-1.22,0,()=>medal(g,part,.75))}
   if(P.blood){g.fillStyle="#8d1418";g.beginPath();g.ellipse(.135,-1.36,.045*P.blood,.055*P.blood,.4,0,7);g.fill();g.beginPath();g.ellipse(.14,-1.28,.014*P.blood,.05*P.blood,.1,0,7);g.fill()}
  }
  if(!S.kurta){const b=new Path2D();b.moveTo(-.15,-.955);b.quadraticCurveTo(0,-.93,.15,-.955);b.lineTo(.153,-.9);b.quadraticCurveTo(0,-.875,-.153,-.9);b.closePath();part(b,S.belt,"#1d1410",{lw:.008,k:.012});if(!back){const q=new Path2D();q.roundRect(t-.032,-.95,.064,.056,.008);part(q,"#d1a545","#8a6420",{lw:.007,k:.01})}}
  for(const s of[-1,1])if(S.stars){tr(s*.135,-1.452,s*.2,()=>{const q=new Path2D();q.roundRect(-.045,-.013,.09,.026,.008);part(q,S.top,S.topD,{lw:.006,k:.006});for(let i=0;i<S.stars;i++){g.fillStyle="#e8bb4e";g.beginPath();g.arc(-.026+i*.026,0,.009,0,7);g.fill()}})}
  if(S.sari&&!back){const q=new Path2D();q.moveTo(.05,-1.5);q.bezierCurveTo(.13,-1.49,.165,-1.44,.165,-1.36);q.bezierCurveTo(.12,-1.2,.02,-1.05,-.15,-.93);q.lineTo(-.165,-1.12);q.bezierCurveTo(-.08,-1.24,.0,-1.36,.05,-1.5);q.closePath();part(q,S.sari,S.sariD,{k:.024});line([[.158,-1.36],[.09,-1.13,-.15,-.945]],.014,S.bord);line([[.09,-1.45],[.03,-1.27,-.13,-1.07]],.005,S.sariD);line([[.12,-1.42],[.06,-1.22,-.13,-1.02]],.005,S.sariD);for(const x of[-.07,-.02,.03])line([[x,-.92],[x*1.3,-.52]],.005,S.sariD);line([[-.185,-.53],[0,-.49,.185,-.53]],.02,S.bord)}
  if(S.gold&&!back){line([[-.05,-1.42],[0,-1.33,.05,-1.42]],.011,"#f0c04c");g.fillStyle="#f0c04c";g.beginPath();g.arc(0,-1.365,.014,0,7);g.fill()}
  if(S.shawl){for(const s of[-1,1]){const q=new Path2D();q.moveTo(s*.05,-1.49);q.bezierCurveTo(s*.16,-1.48,s*.21,-1.42,s*.215,-1.3);q.lineTo(s*.19,-.68);q.lineTo(s*.085,-.66);q.bezierCurveTo(s*.09,-1.0,s*.08,-1.3,s*.045,-1.42);q.closePath();part(q,S.shawl,"#451d17",{k:.03});line([[s*.19,-.72],[s*.086,-.70]],.012,"#d8a94a");line([[s*.12,-1.35],[s*.13,-1.05,s*.12,-.8]],.005)}}};
 const collar=()=>{if(back)return;if(S.sari){line([[-.075,-1.462],[0,-1.375,.075,-1.462]],.007);return}const t=(P.turn||0)*.05;for(const s of[-1,1]){const q=new Path2D();q.moveTo(t+s*.004,-1.415);q.lineTo(s*.062,-1.505);q.quadraticCurveTo(s*.1,-1.47,s*.095,-1.415);q.lineTo(t*.7+s*.05,-1.375);q.closePath();part(q,S.top,S.topD,{lw:.009,k:.01})}};
 const head=()=>{const t=cl(P.turn||0,-1,1),n=P.nod||0;const nk=new Path2D();nk.moveTo(-.052,-1.56);nk.lineTo(-.056,-1.43);nk.quadraticCurveTo(0,-1.38,.056,-1.43);nk.lineTo(.052,-1.56);nk.closePath();part(nk,S.skin,S.skinD,{k:.05});
  tr((P.hx||0),-1.55,(P.tilt||0)*D,()=>{const o=.075*t; // face features shift
   for(const s of[-1,1]){if(s*t>.55)continue;const e=new Path2D();e.ellipse(s*.117-t*.018,-.105,.022,.036,s*.12,0,7);part(e,S.skin,S.skinD,{k:.01,lw:.011})}
   const f=new Path2D();f.moveTo(-.116,-.16);f.bezierCurveTo(-.118,-.06,-.112,-.02,-.07+o*.35,.022);f.quadraticCurveTo(o*.5,.052,.07+o*.35,.022);f.bezierCurveTo(.112,-.02,.118,-.06,.116,-.16);f.bezierCurveTo(.12,-.31,-.12,-.31,-.116,-.16);f.closePath();
   part(f,S.skin,S.skinD,{k:.03,lw:.0145,in(){if(back)return;g.fillStyle=S.skinD;g.globalAlpha=.32;for(const s of[-1,1]){g.beginPath();g.moveTo(s*.1+o*.3,-.09);g.lineTo(s*.062+o*.6,-.035);g.lineTo(s*.075+o*.4,.01);g.lineTo(s*.12,-.04);g.fill()}g.globalAlpha=1}});
   const hair=S.hat==="hairwhite"?["#ece8e2","#b5aea8"]:S.hat==="hairgrey"?["#6d6765","#3d3838"]:["#2a1c1a","#140c0d"];
   if(back){const h=new Path2D();h.moveTo(-.118,-.09);h.bezierCurveTo(-.13,-.33,.13,-.33,.118,-.09);h.quadraticCurveTo(0,-.03,-.118,-.09);h.closePath();part(h,...hair,{k:.03})}
   else face(o,t,n,hair);
   hat(t,back,hair)})};
 const face=(o,t,n,hair)=>{const y=-.105+n*.02,open=P.eye??1,bl=P.blink||0,e=cl(open*(1-bl),0.02,1.4),ang=P.anger||0,sad=P.sad||0;
  for(const s of[-1,1]){const x=o+s*.049*(1-.22*Math.max(0,s*t)),w=.029*(1-.25*Math.max(0,s*t)),h=.0165*e;g.save();g.translate(x,y);const p=new Path2D();p.moveTo(-w,.002);p.quadraticCurveTo(-w*.2,-h*1.75,w,-.001);p.quadraticCurveTo(0,h*1.35,-w,.002);p.closePath();if(e>.12){g.fillStyle="#fff6ea";g.fill(p);g.save();g.clip(p);const gx=(P.gx||0)*.012,gy=(P.gy||0)*.006;g.fillStyle=L.eye||"#4a2512";g.beginPath();g.arc(gx,-.001+gy,.0138,0,7);g.fill();g.fillStyle="#120808";g.beginPath();g.arc(gx,-.001+gy,.0075,0,7);g.fill();g.fillStyle="#fff";g.beginPath();g.arc(gx-.005,-.006+gy,.0035,0,7);g.fill();if(P.tear){g.fillStyle="rgba(190,225,255,.75)";g.fillRect(-w,h*.45,w*2,.01)}g.restore()}
   g.strokeStyle=INK;g.lineWidth=.0085;g.beginPath();g.moveTo(-w-.002,.003);g.quadraticCurveTo(-w*.2,-h*1.8,w+.002,-.001);g.stroke();g.lineWidth=.004;g.beginPath();g.moveTo(w*.8,.004);g.quadraticCurveTo(0,h*1.4,-w*.8,.005);g.stroke();
   line([[-w*.7,.0225],[0,.029,w*.7,.022]],.0035,S.skinD);if(S.old){line([[s*w*1.1,.004],[s*w*1.5,-.004]],.004,S.skinD);line([[s*w*1.1,.01],[s*w*1.5,.014]],.004,S.skinD)}
   const by=-.036-.012*(P.brow||0)+.003,bi=ang*.016-sad*.014,bo=-ang*.006+sad*.008;const b=new Path2D(),q=s; // brow: inner end towards nose
   b.moveTo(-q*w*1.05,by+bi-.004);b.quadraticCurveTo(0,by-.012+bi*.3,q*w*1.35,by+bo+.004);b.quadraticCurveTo(0,by-.0+bi*.4,-q*w*1.05,by+bi+.008);b.closePath();g.fillStyle=S.hat==="hairwhite"?"#d9d2ca":S.hat==="hairgrey"?"#4b4342":INK;g.strokeStyle=INK;g.lineWidth=.004;g.stroke(b);g.fill(b);
   if(P.tear){g.fillStyle="rgba(205,235,255,.95)";g.strokeStyle="rgba(60,90,130,.9)";g.lineWidth=.0025;const ty=.02+.075*(P.tear%1);g.beginPath();g.moveTo(q*.004,ty-.012);g.quadraticCurveTo(q*.004+.008,ty+.004,q*.004,ty+.006);g.quadraticCurveTo(q*.004-.008,ty+.004,q*.004,ty-.012);g.fill();g.stroke()}
   g.restore()}
  if(S.glasses){for(const s of[-1,1]){g.strokeStyle="#241a1c";g.lineWidth=.007;g.beginPath();g.roundRect(o+s*.05-.039,y-.026,.078,.058,.022);g.fillStyle="rgba(200,225,255,.14)";g.fill();g.stroke()}line([[o-.011,y-.004],[o,y-.01,o+.011,y-.004]],.006)}
  if(ang>.5){line([[o-.008,y-.05],[o-.005,y-.03]],.004);line([[o+.008,y-.05],[o+.005,y-.03]],.004)}
  const sd=t>=0?1:-1;line([[o*1.15+sd*.004,y-.012],[o*1.2+sd*.019,y+.043],[o*1.2+sd*.006,y+.052,o*1.2-sd*.011,y+.047]],.0055);
  const my=y+.083,mo=P.mouth||0,mw=.03+.012*(P.wide||0),sm=(P.smile||0)*.012,mx=o*1.15;
  if(S.moustache){const q=new Path2D();q.moveTo(mx-.05,my-.002);q.quadraticCurveTo(mx-.025,my-.032,mx,my-.02);q.quadraticCurveTo(mx+.025,my-.032,mx+.05,my-.002);q.quadraticCurveTo(mx+.02,my-.012,mx,my-.008);q.quadraticCurveTo(mx-.02,my-.012,mx-.05,my-.002);q.closePath();g.strokeStyle=INK;g.lineWidth=.007;g.stroke(q);g.fillStyle=S.moustache;g.fill(q)}
  if(mo>.08){const h=.045*mo,p=new Path2D();p.moveTo(mx-mw,my-sm);p.quadraticCurveTo(mx,my-.012-sm*.3,mx+mw,my-sm);p.quadraticCurveTo(mx+mw*.9,my+h,mx,my+h*1.1);p.quadraticCurveTo(mx-mw*.9,my+h,mx-mw,my-sm);p.closePath();g.fillStyle="#4a1216";g.fill(p);g.save();g.clip(p);g.fillStyle="#fff7ee";g.fillRect(mx-.05,my-.02,.1,.022);if(P.teeth){g.fillRect(mx-.05,my+h*.7,.1,.02)}g.fillStyle="#b8474a";g.beginPath();g.ellipse(mx,my+h*1.15,mw*.7,h*.45,0,0,7);g.fill();g.restore();g.strokeStyle=INK;g.lineWidth=.0065;g.stroke(p)}
  else{line([[mx-mw,my-sm+(P.sad||0)*.004],[mx,my+sm*.8-(P.sad||0)*.006,mx+mw,my-sm+(P.sad||0)*.004]],.0065);line([[mx-.012,my+.017],[mx,my+.02,mx+.012,my+.017]],.004,S.skinD)}
  if(S.old){line([[mx-.055,y+.045],[mx-.07,y+.07,mx-.058,y+.095]],.004,S.skinD);line([[mx+.055,y+.045],[mx+.07,y+.07,mx+.058,y+.095]],.004,S.skinD);line([[o-.04,y-.075],[o,y-.08,o+.04,y-.075]],.004,S.skinD)}
  if(S.stubble){g.fillStyle="rgba(50,32,28,.30)";g.beginPath();g.moveTo(mx-.085,y+.05);g.quadraticCurveTo(mx-.03,y+.055,mx,y+.062);g.quadraticCurveTo(mx+.03,y+.055,mx+.085,y+.05);g.quadraticCurveTo(mx+.06,y+.14,mx,y+.15);g.quadraticCurveTo(mx-.06,y+.14,mx-.085,y+.05);g.fill()}
  if(P.dirt){g.fillStyle="rgba(40,22,16,.45)";for(const[a,b,c,d]of[[-.075,.03,.022,.01],[.08,-.01,.012,.016],[.03,-.075,.02,.007]]){g.beginPath();g.ellipse(a+o*.6,y+b,c,d,.5,0,7);g.fill()}}
  if(P.sweat){for(const[a,b]of[[-.088,-.03],[.09,.02],[-.06,.045]]){g.fillStyle="rgba(220,240,255,.85)";g.beginPath();g.ellipse(a+o*.4,y+b,.004,.009,0,0,7);g.fill()}}
 };
 const hat=(t,back,hair)=>{const o=t*.03;
  if(S.hat==="helmet"){const p=new Path2D();p.moveTo(-.148,-.135);p.bezierCurveTo(-.165,-.39,.165,-.39,.148,-.135);p.quadraticCurveTo(o,back?-.115:-.175,-.148,-.135);p.closePath();
   part(p,S.dark?"#2c2a28":"#5d683a",S.dark?"#171615":"#333c20",{k:.04,tex(){if(S.dark)return;g.strokeStyle="rgba(24,28,14,.55)";g.lineWidth=.0035;for(let i=-9;i<14;i++){g.beginPath();g.moveTo(i*.026-.1,-.36);g.lineTo(i*.026+.1,-.1);g.stroke();g.beginPath();g.moveTo(i*.026+.1,-.36);g.lineTo(i*.026-.1,-.1);g.stroke()}}});
   const b=new Path2D();b.moveTo(-.153,-.145);b.quadraticCurveTo(o,back?-.128:-.19,.153,-.145);b.lineTo(.151,-.122);b.quadraticCurveTo(o,back?-.1:-.163,-.151,-.122);b.closePath();part(b,S.dark?"#232120":"#464f2a","#23290f",{lw:.009,k:.008});
   if(!back)for(const s of[-1,1])line([[s*.122,-.135],[s*.112,-.03],[s*.05+o*2,.036]],.009,"#2c2a18")}
  else if(S.hat==="gorkha"){ // felt slouch hat, worn tilted
   tr(o,-.2,(P.hatTilt??-5)*D,()=>{const b=new Path2D();b.ellipse(0,.012,.215,.05,0,0,7);part(b,"#8d7748","#54431f",{k:.02});const c=new Path2D();c.moveTo(-.122,.0);c.bezierCurveTo(-.135,-.15,-.09,-.19,-.04,-.165);c.quadraticCurveTo(0,-.145,.04,-.165);c.bezierCurveTo(.09,-.19,.135,-.15,.122,0);c.quadraticCurveTo(0,.035,-.122,0);c.closePath();part(c,"#9a8350","#5c4a24",{k:.035});
    const r=new Path2D();r.moveTo(-.126,-.04);r.quadraticCurveTo(0,.0,.126,-.04);r.lineTo(.123,.0);r.quadraticCurveTo(0,.036,-.123,0);r.closePath();part(r,"#2f4a2c","#182a18",{lw:.007,k:.01});
    if(!back)tr(.07,-.045,.1,()=>{g.strokeStyle=INK;g.lineWidth=.005;g.fillStyle="#e2c15c";g.beginPath();g.arc(0,0,.024,0,7);g.fill();g.stroke();g.strokeStyle="#7a5a1c";g.lineWidth=.005;g.beginPath();g.moveTo(-.013,.013);g.quadraticCurveTo(.004,.002,.015,-.015);g.moveTo(.013,.013);g.quadraticCurveTo(-.004,.002,-.015,-.015);g.stroke()})});
   if(!back)for(const s of[-1,1])line([[s*.118,-.17],[s*.112,-.03],[s*.03+o*2.2,.03]],.007,"#4a2d1a")}
  else if(S.hat==="bun"){const h=new Path2D();if(back){h.moveTo(-.12,-.09);h.bezierCurveTo(-.15,-.35,.15,-.35,.12,-.09);h.quadraticCurveTo(0,0,-.12,-.09);h.closePath();part(h,"#2a1c1a","#120b0c",{k:.03});const b=new Path2D();b.ellipse(0,-.06,.07,.06,0,0,7);part(b,"#2a1c1a","#120b0c",{k:.02})}
   else{h.moveTo(o*.9,-.255);h.bezierCurveTo(-.06+o*.5,-.235,-.1,-.17,-.112,-.05);h.bezierCurveTo(-.155,-.12,-.16,-.33,0,-.335);h.bezierCurveTo(.16,-.33,.155,-.12,.112,-.05);h.bezierCurveTo(.1,-.17,.06+o*.5,-.235,o*.9,-.255);h.closePath();part(h,"#2a1c1a","#120b0c",{k:.026});line([[o*.9,-.257],[o*.7,-.32]],.004,"#6a4a42");line([[-.05+o,-.25],[-.1,-.21,-.128,-.12]],.004,"#59403a");line([[.05+o,-.25],[.1,-.21,.128,-.12]],.004,"#59403a");
    if(S.bindi){g.fillStyle="#d0202a";g.beginPath();g.arc(o*1.0,-.165,.0105,0,7);g.fill();line([[o*.9,-.262],[o*.72,-.312]],.009,"#d0202a")}if(S.gold)for(const s of[-1,1]){g.fillStyle="#f0c04c";g.strokeStyle=INK;g.lineWidth=.004;g.beginPath();g.arc(s*.12-t*.018,-.058,.013,0,7);g.fill();g.stroke()}
    if(P.veil){const v=new Path2D();v.moveTo(-.112,-.02);v.bezierCurveTo(-.15,-.16,-.13,-.31,0,-.312);v.bezierCurveTo(.13,-.31,.15,-.16,.112,-.02);v.lineTo(.15,.1);v.bezierCurveTo(.21,-.2,.17,-.39,0,-.39);v.bezierCurveTo(-.17,-.39,-.21,-.2,-.15,.1);v.closePath();part(v,S.sari,S.sariD,{k:.02});line([[-.114,-.02],[-.15,-.16,-.13,-.24]],.009,S.bord);line([[.114,-.02],[.15,-.16,.13,-.24]],.009,S.bord)}}}
  else if(!back){const h=new Path2D();h.moveTo(-.122,-.115);h.bezierCurveTo(-.15,-.3,-.07,-.335,0,-.325);h.bezierCurveTo(.1,-.335,.15,-.27,.122,-.115);h.quadraticCurveTo(.112,-.16,.098+o*.4,-.19);h.quadraticCurveTo(.02+o,-.225,-.055+o,-.205);h.quadraticCurveTo(-.1+o*.4,-.19,-.108,-.16);h.closePath();part(h,...hair,{k:.03});line([[-.05+o,-.215],[-.02+o,-.27,.05,-.3]],.005,hair[0]==="#2a1c1a"?"#59403a":"#8d8682")}
 };
 // ---- order
 g.save();g.translate(P.x||0,-(P.y||0));if(P.rot){g.translate(0,-.9);g.rotate(P.rot*D);g.translate(0,.9)}
 const la=P.legL||[0,0],ra=P.legR||[0,0];if(!P.noLegs){leg(-1,ra);leg(1,la)}
 const by=P.dip||0;g.translate(0,by);g.translate(0,-.93);g.rotate((P.lean||0)*D);g.translate(0,.93);
 const aL=P.armL||[6,4,"open"],aR=P.armR||[6,4,"open"];
 if(aL[3]==="under")arm(1,aL.map((v,i)=>i===3?null:v));if(aR[3]==="under")arm(-1,aR.map((v,i)=>i===3?null:v));
 torso();if(back){head();}else{head();if(S.collar||S.kurta)collar()}
 if(P.garland&&!back)for(let i=0;i<=30;i++){const u=i/30*2-1,x=u*.105*(1+.2*(1-u*u)),y=-1.43+(1-u*u)*.42;g.fillStyle=i%3?(i%2?"#f39a1f":"#f7c332"):"#e2542a";g.strokeStyle=INK;g.lineWidth=.007;g.beginPath();g.arc(x,y,.0235,0,7);g.stroke();g.fill()}
 if(P.gun&&!P.gunOver)tr(P.gun[0],-P.gun[1],P.gun[2]*D,()=>rifle(g,part,line));
 if(aL[3]!=="under")arm(1,aL);if(aR[3]!=="under")arm(-1,aR);
 g.restore();
}
export function rifle(g,part,line){ // Lee-Enfield No.4, +x forward
 const b=new Path2D();b.moveTo(-.4,-.03);b.lineTo(-.385,-.05);b.lineTo(-.16,-.05);b.quadraticCurveTo(-.1,-.03,-.06,-.045);b.lineTo(.5,-.045);b.lineTo(.5,-.012);b.lineTo(.12,.01);b.lineTo(-.04,.015);b.quadraticCurveTo(-.09,.05,-.13,.025);b.lineTo(-.38,.085);b.lineTo(-.4,.075);b.closePath();part(b,"#7d4a29","#432414",{k:.016,lw:.01});
 const m=new Path2D();m.rect(.02,.008,.08,.055);part(m,"#33343a","#191a1f",{k:.008,lw:.009});const r=new Path2D();r.rect(-.07,-.062,.17,.026);part(r,"#3f4046","#1d1d22",{k:.006,lw:.009});const n=new Path2D();n.rect(.5,-.042,.13,.02);part(n,"#34353b","#1a1b20",{k:.006,lw:.009});line([[-.03,-.05],[-.045,-.02]],.011);const s=new Path2D();s.rect(.6,-.066,.012,.03);part(s,"#34353b","#1a1b20",{k:.003,lw:.007});line([[.3,-.045],[.3,-.018]],.008);line([[.46,-.045],[.46,-.015]],.008)}
export function khukri(g,part,line,s=1){ // handle at 0,0, blade along +y down, edge forward
 g.save();g.scale(s,s);const b=new Path2D();b.moveTo(-.018,.05);b.bezierCurveTo(-.02,.13,.0,.17,.035,.225);b.bezierCurveTo(.06,.28,.06,.33,.035,.41);b.bezierCurveTo(-.02,.37,-.055,.3,-.05,.23);b.bezierCurveTo(-.047,.17,.012,.12,.018,.05);b.closePath();part(b,"#dfe6ee","#7f8ba0",{k:.02,lw:.009});line([[.012,.17],[.04,.25,.03,.36]],.005,"#ffffff");const h=new Path2D();h.roundRect(-.022,-.075,.044,.13,.012);part(h,"#5b3520","#2c170d",{k:.01,lw:.009});const c=new Path2D();c.rect(-.026,.042,.052,.016);part(c,"#d8ad4c","#8a6420",{k:.004,lw:.007});const e=new Path2D();e.rect(-.027,-.085,.054,.016);part(e,"#d8ad4c","#8a6420",{k:.004,lw:.007});g.restore()}
export function handset(g,part,line){const h=new Path2D();h.roundRect(-.028,-.1,.056,.2,.02);part(h,"#2c2c31","#121216",{k:.012,lw:.009});for(const y of[-.09,.09]){const c=new Path2D();c.ellipse(0,y,.04,.03,0,0,7);part(c,"#3a3a40","#17171b",{k:.01,lw:.009})}}
export function baby(g,part,line){const b=new Path2D();b.moveTo(-.2,.02);b.bezierCurveTo(-.2,-.1,-.02,-.12,.1,-.09);b.bezierCurveTo(.26,-.04,.28,.08,.14,.11);b.bezierCurveTo(.0,.15,-.17,.13,-.2,.02);b.closePath();part(b,"#f6e2b0","#b98f5a",{k:.03});line([[.02,-.095],[.0,.02,.07,.125]],.006,"#a9803f");line([[.1,-.085],[.09,.02,.15,.1]],.006,"#a9803f");const f=new Path2D();f.ellipse(-.105,-.005,.07,.077,0,0,7);part(f,"#d8a274","#a06a46",{k:.018,lw:.01});for(const x of[-.13,-.08]){line([[x-.014,.002],[x,.01,x+.014,.002]],.006)}line([[-.118,.036],[-.105,.046,-.09,.036]],.006);const h=new Path2D();h.moveTo(-.172,-.02);h.bezierCurveTo(-.17,-.11,-.04,-.11,-.036,-.02);h.quadraticCurveTo(-.1,-.07,-.172,-.02);h.closePath();part(h,"#e8534a","#8f2424",{k:.012,lw:.009})}
export function grenade(g,part,line){const b=new Path2D();b.ellipse(0,.02,.04,.052,0,0,7);part(b,"#56653a","#2c361d",{k:.016,lw:.01});for(const y of[-.005,.02,.045])line([[-.037,y],[0,y+.01,.037,y]],.005);line([[0,-.03],[0,.07]],.005);const c=new Path2D();c.rect(-.016,-.055,.032,.03);part(c,"#8d8f96","#54555c",{k:.006,lw:.008});const l=new Path2D();l.moveTo(.0,-.06);l.quadraticCurveTo(.05,-.055,.052,.03);l.lineTo(.04,.03);l.quadraticCurveTo(.036,-.035,0,-.045);l.closePath();part(l,"#a5a7ae","#63656c",{k:.004,lw:.007})}
export function medal(g,part,s=1){ // Param Vir Chakra: purple ribbon, bronze disc with four vajras
 g.save();g.scale(s,s);const r=new Path2D();r.rect(-.036,-.075,.072,.085);part(r,"#6a2f7a","#3f1850",{lw:.007,k:.012});const b=new Path2D();b.rect(-.044,.005,.088,.014);part(b,"#c98b45","#7d4f20",{lw:.006,k:.004});
 const d=new Path2D();d.arc(0,.075,.056,0,7);part(d,"#c6843f","#8a5220",{lw:.008,k:.014});g.strokeStyle="#5e3512";g.lineWidth=.004;g.beginPath();g.arc(0,.075,.046,0,7);g.stroke();
 for(let i=0;i<4;i++){g.save();g.translate(0,.075);g.rotate(i*Math.PI/2+Math.PI/4);const v=new Path2D();v.moveTo(-.004,-.012);v.lineTo(-.011,-.03);v.quadraticCurveTo(0,-.046,.011,-.03);v.lineTo(.004,-.012);v.closePath();g.fillStyle="#efbd74";g.fill(v);g.strokeStyle="#5e3512";g.lineWidth=.003;g.stroke(v);g.restore()}
 g.fillStyle="#efbd74";g.beginPath();g.arc(0,.075,.013,0,7);g.fill();g.stroke();g.restore()}
