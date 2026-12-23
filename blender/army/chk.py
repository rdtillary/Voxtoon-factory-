"""python chk.py stories/NAME -> per shot: frames on screen and how much faster (>1) or slower (<.85 = frozen end) the render plays"""
import json,sys,subprocess,os
d=sys.argv[1]
for q in json.load(open(d+'/timing.json'))['shots']:
    f=f"{d}/shots/{q.get('src',q['id'])}.mp4"
    if not os.path.exists(f):print(q['line'],q['id'],q['block'],q['n'],'no render');continue
    h=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout);r=(h-q.get('skip',0))/q['n'];print(q['line'],q['id'],q['block'],q['n'],f'{r:.2f}','SHORT' if r<.85 else '','QUICK' if q['n']<24 else '')
