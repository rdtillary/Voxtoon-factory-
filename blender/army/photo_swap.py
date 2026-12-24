"""Put the real photo into a reel that was finished without it: python photo_swap.py NAME REEL.mp4 OUT.mp4
Only the picture of the photo's seconds changes; captions there are drawn again, sound and all other frames stay."""
import sys,os,json,subprocess,tempfile
n,src,out=sys.argv[1:4];H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);t=tempfile.mkdtemp();run=lambda *a:subprocess.run([str(x) for x in a],check=True)
run(sys.executable,'plan.py','stories/'+n);T=json.load(open(f'stories/{n}/timing.json'));s=next(x for x in T['shots'] if x['block']=='photo');a,b=s['f0'],s['f0']+s['n']
run(sys.executable,'post.py','stories/'+n,t)      # scenes come out black here, only the photo part is used
run('ffmpeg','-v','error','-y','-i',src,'-i',f'{t}/{n}.mp4','-filter_complex',f"[0:v]trim=end_frame={a},setpts=PTS-STARTPTS[x];[1:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[y];[0:v]trim=start_frame={b},setpts=PTS-STARTPTS[z];[x][y][z]concat=n=3:v=1,fps={T['fps']},format=yuv420p[v]",'-map','[v]','-map','0:a','-c:v','libx264','-crf',17,'-preset','medium','-c:a','copy','-movflags','+faststart',out)
print('photo from',round(a/T['fps'],1),'to',round(b/T['fps'],1),'s')
