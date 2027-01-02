# makes every reel whose voice and 3D clips are there; stops when all are made
import sys,os,time,subprocess,json;sys.path.insert(0,'/tmp/k')
from reels import P,ORDER_EXAM,ORDER_PRO;from vo import lines,who
E=[b for a,b in ORDER_EXAM];O=['afcat-dates','pro-pehla-interview'];a=ORDER_PRO[1:];b=E[1:]
while a or b:
    if b:O.append(b.pop(0))
    if a:O.append(a.pop(0))
CN=json.load(open('/tmp/w/clips.json'));F='/tmp/w/jukkgn/galti/engine/f/'
def ok(n):
    d=f'/tmp/w/me/voice_jobs/{n}/take1/'
    if not all(os.path.exists(f'{d}L{k+1:02d}.wav') for k in range(len(who(lines(n))))):return False
    C={s['o'].get('c') if s['k']=='clip' else s['o'].get('clip') for s in P[n]['scenes']}-{None}
    return all(os.path.exists(f'{F}{CN.index(c)*108+k:05d}.jpg') for c in C for k in range(107))
todo=[n for n in O if not os.path.exists(f'/tmp/k/out/{n}.mp4')]
while todo:
    subprocess.run('cd /tmp/w/me && timeout 40 git pull -q --rebase',shell=True,capture_output=True)
    r=next((n for n in todo if ok(n)),None)
    if not r:time.sleep(30);continue
    p=subprocess.run(['bash','/tmp/k/make.sh',r,'2'],capture_output=True,text=True);print(r,p.stdout[-900:],p.stderr[-500:],flush=True);todo.remove(r)
print('ALL DONE')
