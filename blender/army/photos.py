"""Real photos from Wikimedia Commons for the end of the stories. Reads PHOTOS, writes photos/KEY.jpg (1920 wide at most) and photos/list.txt (licence, author, date, description)."""
import json,re,time,os,urllib.request,urllib.parse
UA={'User-Agent':'defence-story-photos/1.0 (small educational video project; about 1 request every 2 seconds)'};os.makedirs('photos',exist_ok=True);out=[]
def get(u,tries=4):
    for k in range(tries):
        time.sleep(2)
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in(429,503):print(e.code,u[:120]);return None
            time.sleep(min(int(e.headers.get('retry-after') or 30),120))
        except Exception as e:print(e)
    print('gave up',u[:120])
def api(**k):
    for _ in range(5): # the search answers 'too busy' now and then: ask again
        r=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1920,iiextmetadatafilter='LicenseShortName|Artist|Credit|DateTimeOriginal|ImageDescription',**k)));j=json.loads(r) if r else {}
        if r and 'error' not in j:break
        print('again',str(j)[:120]);time.sleep(25)
    return list(j.get('query',{}).get('pages',{}).values())
def line(p,key=''):
    i=p['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k,n:re.sub(r'<[^>]+>|\s+',' ',m.get(k,{}).get('value','')).strip()[:n]
    return f"{key}|{p['title'][5:]}|{i['width']}x{i['height']}|{c('LicenseShortName',40)}|{c('Artist',60)}|{c('Credit',90)}|{c('DateTimeOriginal',20)}|{c('ImageDescription',260)}"
for l in open('PHOTOS').read().splitlines():
    if not l.strip() or l[0]=='#':continue
    cmd,a=l.split(' ',1)
    if cmd=='get':
        key,f=a.split('=',1);ps=[p for p in api(titles='File:'+f) if 'imageinfo' in p]
        if not ps:out.append(f'{key}|NOT FOUND|{f}');continue
        i=ps[0]['imageinfo'][0];b=get(i.get('thumburl') or i['url']);out.append(line(ps[0],key))
        if b:open(f'photos/{key}.jpg','wb').write(b)
    else:
        out.append('## '+l);ps=api(generator='search',gsrnamespace=6,gsrlimit=15,gsrsearch=a) if cmd=='find' else api(generator='categorymembers',gcmtype='file',gcmlimit=50,gcmtitle='Category:'+a)
        out+=[line(p) for p in ps if 'imageinfo' in p]
open('photos/list.txt','a').write('\n'.join(out)+'\n');print('\n'.join(out))
