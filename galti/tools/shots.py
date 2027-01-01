# one frame from the later part of every shot
import json,subprocess,sys,io
from PIL import Image
n,o=sys.argv[1:3];S=json.load(open(f'/tmp/g/{n}.tl.json'))['S'];T=[a+(b-a)*.62 for a,b,*_ in S]+[S[-1][1]+1.2,S[-1][1]+4.6]
T=T[:30] if len(T)<=30 else T[:28]+T[-2:];R=[]
for t in T:
    d=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f'galti-{n}.mp4','-frames:v','1','-vf','scale=176:-2','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    if d:R.append(Image.open(io.BytesIO(d)).convert('RGB'))
m=Image.new('RGB',(176*15,626))
for i,x in enumerate(R):m.paste(x,(176*(i%15),313*(i//15)))
m.save(o)
