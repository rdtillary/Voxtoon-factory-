"""python pvc/voice.py DIR VOICE:TAKE:one|each ... -> DIR/vo/VOICE-TAKE/{full|LNN}.wav
Every line carries its own acting direction (speech_metadata.style), which the model never reads aloud."""
import sys,os,json,base64,time,urllib.request,urllib.error
ks=[k.strip() for k in os.environ['GEMINI_API_KEYS'].split(',') if k.strip()];st=[0]
MODELS=['gemini-3.8-flash-tts','gemini-3.8-flash-lite-tts']
def call(parts,voice):
    for m in MODELS:
        b=json.dumps({"model":m,"input":[{"type":"user_input","content":[{"type":"text","text":t,"annotations":[{"type":"speech_metadata","style":s}]} for t,s in parts]}],"response_format":{"type":"audio"},"generation_config":{"speech_config":[{"voice":voice}]}}).encode()
        for n in range(len(ks)):
            k=ks[st[0]%len(ks)]
            try:
                d=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',data=b,headers={'x-goog-api-key':k,'content-type':'application/json'}),timeout=240))
                a=[c for s in d['steps'] if s['type']=='model_output' for c in s['content'] if c['type']=='audio'];return base64.b64decode(a[-1]['data']),m
            except urllib.error.HTTPError as e:
                w=e.read().decode('utf8','ignore').replace(k,'KEY');print(m,'key',st[0]%len(ks)+1,e.code,' '.join(w.split())[:300],flush=True)
                if e.code==400:break
            except Exception as e:print(m,repr(e)[:150],flush=True)
            st[0]+=1;time.sleep(1)
    return None,None
d=sys.argv[1];L=json.load(open(d+'/lines.json'))
for j in sys.argv[2:]:
    v,t,mode=j.split(':')[:3];o=f'{d}/vo/{v}-{t}';os.makedirs(o,exist_ok=True)
    only=j.split(':')[3].split(',') if j.count(':')>2 else None
    jobs=[('full',L)] if mode=='one' else [(f'L{i:02d}',[l]) for i,l in enumerate(L,1) if not only or str(i) in only]
    for n,p in jobs:
        if os.path.exists(f'{o}/{n}.wav'):continue
        a,m=call(p,v)
        if a:open(f'{o}/{n}.wav','wb').write(a);print(j,n,m,len(a),flush=True)
