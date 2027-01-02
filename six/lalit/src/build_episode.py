import base64,json,sys,os
# usage: python3 build_episode.py <episode_dir>   (episode_dir has episode.json, scenes html, voice.mp3, seg.json)
d=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))+'/'
d2=d+'d2/';lib=d+'work/';EP=os.path.abspath(sys.argv[1])+'/'
cfg=json.load(open(EP+'episode.json'));D=str(cfg['day'])
q1=open(d2+'q1.html').read()
for a,b in [('max="70.4"','max="70"'),('0.0 / 70.4','0.0 / 70.0'),('Lalit Ki SSB Day 2','Lalit Ki SSB Day '+D+''),('Day 2 animated','Day '+D+' animated'),('DAY 2 &middot; LALIT','DAY '+D+' &middot; LALIT'),('<g id="hF"></g>','<g id="hF"></g><g id="hU"></g><g id="hP"></g><g id="hM"></g><g id="hD"></g><g id="hG"></g><g id="hB"></g>')]:
    assert a in q1,a
    q1=q1.replace(a,b)

# rig8: shirt modes
t1="${tube(58,72,shirt)}</g>`;"
assert t1 in q1
q1=q1.replace(t1,'<g id="${p}msl${s}">${tube(58,72,shirt)}</g><g id="${p}psl${s}" opacity="0">${tube(58,72,\'#2d5fb4\')}</g><g id="${p}fsl${s}" opacity="0">${tube(92,72,\'#e6f1ff\')}</g></g>`;')
t2="${belly}${shirtP}${arm('L')}"
assert t2 in q1
chest="""<g id="${p}chest" opacity="0"><path d="M-126,-532 Q0,-565 126,-532 L152,-405 L-152,-405Z" fill="${skin}" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/><circle cx="-64" cy="-468" r="10" fill="#b86a45"/><circle cx="64" cy="-468" r="10" fill="#b86a45"/><path d="M-70,-430 Q0,-398 70,-430" fill="none" stroke="#c98a63" stroke-width="6" stroke-linecap="round"/><path d="M-20,-500 q8,10 0,18 M14,-490 q8,10 0,18 M-6,-460 q8,10 0,18" stroke="${INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>"""
polo="""<g id="${p}polo" opacity="0"><path d="M-132,-532 Q0,-568 132,-532 L142,-430 Q184,-350 140,-286 L130,-262 L-130,-262 L-140,-286 Q-184,-350 -142,-430Z" fill="#2d5fb4" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/><path d="M-52,-552 L0,-496 L52,-552 L32,-566 L0,-532 L-32,-566Z" fill="#fff" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M-70,-372 Q0,-346 70,-372" fill="none" stroke="#1d4590" stroke-width="5" opacity=".7"/><path d="M0,-496 V-390" stroke="${INK}" stroke-width="6"/><circle cx="0" cy="-470" r="6" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="0" cy="-430" r="6" fill="#fff" stroke="${INK}" stroke-width="3"/><path d="M-100,-520 L-100,-300 M100,-520 L100,-300" stroke="#1d4590" stroke-width="5" opacity=".6"/><rect x="-134" y="-290" width="268" height="30" fill="#2b2b2b" stroke="${INK}" stroke-width="6"/><rect x="-18" y="-294" width="36" height="38" fill="#e0b73a" stroke="${INK}" stroke-width="5"/></g>"""
formal="""<g id="${p}formal" opacity="0"><path d="M-130,-532 Q0,-568 130,-532 L140,-430 Q168,-350 134,-286 L128,-262 L-128,-262 L-134,-286 Q-168,-350 -140,-430Z" fill="#e6f1ff" stroke="${INK}" stroke-width="10" stroke-linejoin="round"/><path d="M-52,-552 L0,-496 L52,-552 L32,-566 L0,-532 L-32,-566Z" fill="#fff" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M0,-496 V-290" stroke="#9fb9da" stroke-width="5"/><path d="M-15,-520 L0,-500 L15,-520 L10,-494 L22,-400 L0,-368 L-22,-400 L-10,-494Z" fill="#8c1f35" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/><rect x="-130" y="-290" width="260" height="30" fill="#6b4020" stroke="${INK}" stroke-width="6"/><rect x="-18" y="-294" width="36" height="38" fill="#e0b73a" stroke="${INK}" stroke-width="5"/></g><g id="${p}bib" opacity="0"><path d="M-70,-548 L-88,-470 H88 L70,-548" fill="none" stroke="${INK}" stroke-width="18"/><path d="M-70,-548 L-88,-470 H88 L70,-548" fill="none" stroke="#fff" stroke-width="8"/><rect x="-104" y="-474" width="208" height="160" rx="12" fill="#fff" stroke="${INK}" stroke-width="9"/><text x="0" y="-348" font-size="138" font-family="Anton" text-anchor="middle" fill="#c8102e">30</text></g>"""
q1=q1.replace(t2,"${belly}"+chest+'<g id="${p}shirtG">${shirtP}</g>'+polo+formal+"${arm('L')}")
t4="if(!fit)S('belly',"
assert t4 in q1
q1=q1.replace(t4,"if(!fit){const sh=o.sh|0;const E=e;E('shirtG').setAttribute('opacity',sh==0?1:0);E('chest').setAttribute('opacity',sh==1?1:0);E('polo').setAttribute('opacity',sh==2?1:0);E('belly').setAttribute('opacity',sh>=2?0:1);E('formal').setAttribute('opacity',sh==3?1:0);E('bib').setAttribute('opacity',o.bib?1:0);['L','R'].forEach(s=>{E('msl'+s).setAttribute('opacity',sh==0?1:0);E('psl'+s).setAttribute('opacity',sh==2?1:0);E('fsl'+s).setAttribute('opacity',sh==3?1:0);E('ftr'+s).setAttribute('opacity',sh==3?1:0)})}\n  if(!fit)S('belly',",1)

tr='stroke="#5e6a80" stroke-width="5" fill="none"/>`}</g>`};'
assert tr in q1
q1=q1.replace(tr,'stroke="#5e6a80" stroke-width="5" fill="none"/><g id="${p}ftr${s}" opacity="0">${tube(232,76,"#262b45")}<ellipse cx="${k*6}" cy="252" rx="56" ry="22" fill="#1a1a1a" stroke="${INK}" stroke-width="8"/></g>`}</g>`};')
# rig patches: dirt group + clean param
old='<path d="M-70,22 Q-42,42 -14,22 M14,22 Q42,42 70,22" fill="none" stroke="#7d4f93" stroke-width="8" stroke-linecap="round" opacity=".85"/>${stub}<g transform="translate(0 6)">${bh}</g>'
assert old in q1
q1=q1.replace(old,'<g id="${p}dirt">'+old+'</g>')
a="stk:1,sign:1,...o};"
assert a in q1
q1=q1.replace(a,"stk:1,sign:1,clean:0,sh:0,...o};")
b="if(!fit){e('hairM')"
assert b in q1
q1=q1.replace(b,"if(!fit){e('dirt').setAttribute('opacity',1-o.clean);e('hairM')")
# fix: flies only when not clean (viewers spotted flies on clean Lalit, Day 9-11)
f="e('fly'+i).setAttribute('transform',"
assert f in q1
q1=q1.replace(f,"e('fly'+i).setAttribute('opacity',1-o.clean);"+f,1)
import sys
names=['sh','kh','uih','a0','q0']
parts=[q1,open(d2+'q2a.html').read(),open(d2+'q2b.html').read(),open(lib+'n1.html').read(),open(lib+'h3.html').read()]
for n in names:parts.append(open(lib+n+'.html').read())
for n in cfg['scenes']:parts.append(open(EP+n).read())
r7=open(lib+'r7.html').read()
for a,b in [("DAY 3","DAY "+D),("'29'","'"+str(cfg['days_left'])+"'"),("const END=71","const END="+str(cfg['end'])),("Math.round(8+8*eo3(prog(t,47.6,48.8)))","Math.round(%s+%s*eo3(prog(t,%s,%s)))"%(cfg['glow_from'],cfg['glow_to']-cfg['glow_from'],cfg['glow_t0'],cfg['glow_t1'])),("const RIGS={L,F,U:rU,P:rP,M:rM,D:rD,G:rG}","const RIGS={L,F,U:rU,P:rP,M:rM,D:rD,G:rG,B:rB}"),("SC[i].fn(t-SC[i].a,t)","SC[i].fn((t-SC[i].a)*(SC[i].k||1),t)"),("const BND=SC.slice(0,-1).map(s=>s.b)","const BND=SC.slice(0,-1).map(s=>s.nw?-99:s.b)")]:
    assert a in r7,a
    r7=r7.replace(a,b)

parts.append(r7)
s=''.join(parts)
s=s.replace("/*ENV*/''","'"+open(lib+'env.txt').read().strip()+"'")
s=s.replace("/*SEG*/[]",json.dumps(json.load(open(EP+'seg.json')),ensure_ascii=False) if os.path.exists(EP+'seg.json') else '[]')
s=s.replace('/*PPDT*/','');s=s.replace("/*AUDIO*/",base64.b64encode(open(EP+'voice.mp3','rb').read()).decode())
import re
def esc_js(m):
    return ''.join(c if ord(c)<128 else ('\\u%04x'%ord(c) if ord(c)<0x10000 else '\\u%04x\\u%04x'%(0xd800+((ord(c)-0x10000)>>10),0xdc00+((ord(c)-0x10000)&0x3ff))) for c in m.group(0))
def esc_h(c):return ''.join(x if ord(x)<128 else '&#%d;'%ord(x) for x in c)
out=[];pos=0
for m in re.finditer(r'<script[^>]*>.*?</script>',s,re.S):
    out.append(esc_h(s[pos:m.start()]));out.append(esc_js(m));pos=m.end()
out.append(esc_h(s[pos:]));s=''.join(out)
open(EP+'episode.html','w').write(s);print(len(s))