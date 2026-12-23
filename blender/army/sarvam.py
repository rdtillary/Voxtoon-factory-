"""Whole narration in one take with Sarvam: SARVAM_API_KEY=... python sarvam.py stories/NAME [takes] -> vo/takeN.wav
story.yaml: voice: {engine: sarvam, name: shubh, model: "bulbul:v3", pace: 1.05, temperature: 0.7}. Never write the key into a file."""
import sys,os,json,base64,yaml,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
d=sys.argv[1];S=yaml.safe_load(open(d+'/story.yaml'));V=S['voice'];text=' '.join(l['say'].replace('|',' ') for l in S['lines'])
for a,b in(V.get('say_as') or {}).items():text=text.replace(a,b)
assert len(text)<=2500,len(text);os.makedirs(d+'/vo',exist_ok=True)
def take(k):
    b=dict(text=text,language_code='hi-IN',speaker=V['name'],model=V.get('model','bulbul:v3'),pace=V.get('pace',1),temperature=V.get('temperature',.6),speech_sample_rate=24000)
    q=urllib.request.Request('https://api.sarvam.ai/text-to-speech',json.dumps(b).encode(),{'api-subscription-key':os.environ['SARVAM_API_KEY'],'Content-Type':'application/json'})
    try:r=json.load(urllib.request.urlopen(q,timeout=110))
    except urllib.error.HTTPError as e:return k,e.code,e.read()[:300].decode()
    for i,a in enumerate(r['audios']):open(f"{d}/vo/take{k}{'' if not i else '_'+str(i)}.wav",'wb').write(base64.b64decode(a))
    return k,'ok',len(r['audios']),len(text)
print(*ThreadPoolExecutor(3).map(take,range(1,int(sys.argv[2])+1 if len(sys.argv)>2 else 2)),sep='\n')
