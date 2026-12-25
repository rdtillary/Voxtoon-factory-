"""python rel.py PRID ... : text and photos of PIB releases into /tmp/ph/rel/PRID/"""
import re,subprocess,sys,html,os
from concurrent.futures import ThreadPoolExecutor as X
c=lambda u,*a:subprocess.run(['curl','-s','-L','-m','30',*a,u],capture_output=True).stdout
def one(p):
    d=f'/tmp/ph/rel/{p}';os.makedirs(d,exist_ok=True);h=c(f'https://www.pib.gov.in/PressReleasePage.aspx?PRID={p}&reg=3&lang=1').decode('utf8','ignore');n=0;seen=[]
    for x in re.findall(r'https?://static\.pib\.gov\.in/[^\s"\'<>&]+?\.(?:jpg|jpeg|png|JPG|JPEG|PNG)',h):
        if x in seen or 'specificdocs/photo/' in x and '/ph20' in x or len(seen)>9:continue
        seen.append(x);f=f'{d}/{n}.jpg';c(x,'-o',f);r=subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0:s=x',f],capture_output=True,text=True).stdout.strip().split('x')
        if not r[0].isdigit() or int(r[0])<520:os.path.exists(f) and os.remove(f)
        else:n+=1
    t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>',' ',h,flags=re.S)));m=re.search(r'<h2[^>]*>(.*?)</h2>',h,re.S);ti=re.sub(r'<[^>]+>|\s+',' ',m.group(1)).strip() if m else '';i=t.find('Posted On');e=t.find('Release ID',i);t=t[i:e if e>0 else i+6000][:5000]
    open(d+'/t.txt','w').write(ti+'\n'+t);return p,n,ti,t[11:33]
with X(6) as e:
    for r in e.map(one,sys.argv[1:]):print(*r,sep=' | ')
