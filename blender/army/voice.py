"""Record a story's lines with Google AI Studio TTS: python voice.py stories/NAME [voice]  -> stories/NAME/vo/LNN.wav + heard.json (what a listener model hears).
Finished lines are kept, so a second run only records what is missing."""
import sys,os,json,base64,time,yaml,wave,urllib.request
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../tools')
from gemini_tts import keys,synth,trim,write
d=sys.argv[1];S=yaml.safe_load(open(d+'/story.yaml'));V=S['voice'];name=sys.argv[2] if len(sys.argv)>2 else V['name'];o=d+'/vo' if name==V['name'] else d+'/vo-'+name.lower();os.makedirs(o,exist_ok=True)
ks=keys();st={'i':int(time.time())%len(ks)};models=V.get('models',['gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts']);t0=time.time();bad=set()
for i,l in enumerate(S['lines'],1):
    f=f'{o}/L{i:02d}.wav'
    if os.path.exists(f) or time.time()-t0>900:continue
    for m in models:
        if m in bad:continue
        try:p=trim(synth(dict(text=l['say'],tags=l.get('tag',V.get('tags','')),voice=name),m,ks,st));write(f,p);print(f,m,round(len(p)/24000,2),flush=True);break
        except Exception as e:print(f,m,repr(e)[:120],flush=True);bad.add(m)
t1=time.time();h={};hp=o+'/heard.json'
if os.path.exists(hp):h=json.load(open(hp))
if 'hear' not in sys.argv:sys.exit()
for i,l in enumerate(S['lines'],1):
    n=f'L{i:02d}';f=f'{o}/{n}.wav'
    if not os.path.exists(f) or time.time()-t1>300:continue
    b={"contents":[{"parts":[{"inlineData":{"mimeType":"audio/wav","data":base64.b64encode(open(f,'rb').read()).decode()}},{"text":"Transcribe this audio word for word, in the script used by each language. Output only the transcript."}]}]}
    for k in range(2):
        try:
            r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",data=json.dumps(b).encode(),headers={"x-goog-api-key":ks[(st['i']+k+i)%len(ks)],"content-type":"application/json"})
            h[n]=json.load(urllib.request.urlopen(r,timeout=25))["candidates"][0]["content"]["parts"][0]["text"].strip();break
        except Exception as e:print(n,repr(e)[:80],flush=True);time.sleep(2)
json.dump(h,open(hp,'w'),ensure_ascii=False,indent=1);print(len([x for x in os.listdir(o) if x.endswith('.wav')]),'lines recorded',flush=True)
