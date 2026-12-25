"""arch.py YEAR MONTH... : titles of Ministry of Defence releases for whole months -> list.tsv"""
import re,sys,html,http.cookiejar,urllib.request,urllib.parse,time
U='https://www.pib.gov.in/allRel.aspx?reg=3&lang=1'
def run(y,months):
    o=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()));o.addheaders=[('User-Agent','Mozilla/5.0')]
    h=o.open(U,timeout=60).read().decode('utf8','ignore')
    def post(tgt,**v):
        nonlocal h
        f={}
        for t in re.findall(r'<input[^>]*type="hidden"[^>]*>',h):
            n=re.search(r'name="([^"]*)"',t);x=re.search(r'value="([^"]*)"',t)
            if n:f[n.group(1)]=html.unescape(x.group(1)) if x else ''
        for n,b in re.findall(r'<select name="([^"]*)"(.*?)</select>',h,re.S):
            s=re.search(r'<option selected="selected" value="([^"]*)"',b) or re.search(r'<option value="([^"]*)"',b);f[n]=s.group(1) if s else ''
        P='ctl00$ContentPlaceHolder1$'
        for k,x in v.items():f[P+k]=str(x)
        f['__EVENTTARGET']=P+tgt;f['__EVENTARGUMENT']='';time.sleep(1)
        h=o.open(U,urllib.parse.urlencode(f).encode(),timeout=90).read().decode('utf8','ignore')
    post('ddlMinistry',ddlMinistry=33);post('ddlYear',ddlYear=y);post('ddlday',ddlday=0)
    for m in months:
        post('ddlMonth',ddlMonth=m)
        r=re.findall(r'<a[^>]*PRID=(\d+)[^>]*?(?:title=[\'"]([^\'"]*)[\'"])?[^>]*>(.*?)</a>',h,re.S);n=0
        with open('/tmp/pib/list.tsv','a') as F:
            for p,t,x in r:
                x=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))).strip()
                if x:F.write(f'{y}\t{m}\t{p}\t{x}\n');n+=1
        print(y,m,n,flush=True)
run(int(sys.argv[1]),[int(x) for x in sys.argv[2:]])
