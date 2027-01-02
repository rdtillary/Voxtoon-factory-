# qc.py OUT NAMES: peak/length check + contact sheet (1 row per reel)
import sys,subprocess,glob,os,re
from concurrent.futures import ThreadPoolExecutor
def q(n):
    d=f'/tmp/qc/{n}';os.makedirs(d,exist_ok=True);f=f'/tmp/k/out/{n}.mp4'
    L=float(subprocess.run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}',shell=True,capture_output=True,text=True).stdout)
    for i in range(10):subprocess.run(f'ffmpeg -v error -y -ss {.5+i*(L-1)/9.3} -i {f} -frames:v 1 -vf scale=270:-1 {d}/{i:02d}.jpg',shell=True)
    e=subprocess.run(f'ffmpeg -i {f} -vn -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr
    return n,round(L,1),re.findall(r'I:\s+(\S+)',e)[-1],re.findall(r'Peak:\s+(\S+)',e)[-1]
for r in ThreadPoolExecutor(2).map(q,sys.argv[2:]):print(*r)
subprocess.run(['python3','/tmp/k/sheet.py',sys.argv[1],'20',*[x for n in sys.argv[2:] for x in sorted(glob.glob(f'/tmp/qc/{n}/*.jpg'))]])
