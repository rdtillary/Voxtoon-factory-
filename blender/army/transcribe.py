"""Check the takes: Gemini writes down what it hears, so a direction read aloud or a wrong word shows up."""
import base64,json,sys,os,glob,time,urllib.request,urllib.error
sys.path.insert(0,'tools')
from gemini_tts import keys
ks=keys();d=sys.argv[1];out={};k=0
for f in sorted(glob.glob(d+'/L*.wav')):
    b={"contents":[{"parts":[{"inlineData":{"mimeType":"audio/wav","data":base64.b64encode(open(f,'rb').read()).decode()}},{"text":"Transcribe this audio word for word, in the script used by each language. Output only the transcript."}]}]}
    for t in range(len(ks)*2):
        try:
            r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",data=json.dumps(b).encode(),headers={"x-goog-api-key":ks[k%len(ks)],"content-type":"application/json"})
            out[os.path.basename(f)]=json.load(urllib.request.urlopen(r,timeout=120))["candidates"][0]["content"]["parts"][0]["text"].strip();break
        except urllib.error.HTTPError as e: print(f,e.code,flush=True);k+=1;time.sleep(4)
        except Exception as e: print(f,type(e).__name__,flush=True);time.sleep(3)
json.dump(out,open(d+'/heard.json','w'),ensure_ascii=False,indent=1)
