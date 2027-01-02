# planned order from 3 Jan 2027 (rd's income plan, 2 Jan): interview-room question reels first, every 6th day another place, body language and GD last
import re,json
O=open('/tmp/g/order.0101').read().split()
late='haath aankhein didi aawaaz dress gpe gdpart2'.split()
new='rapid khel naam seva kitab train naksha film engineer bhai'.split()          # voices still to come: not in the first weeks
st=lambda n:(re.search(r'^set: (\w+)',open(f'/tmp/g/r/{n}.txt').read(),re.M) or [0,'io'])[1]
A=['trap']+[n for n in O if st(n)=='io' and n not in late and n not in new+['armyday']]
k=22
for i,n in enumerate(new):A.insert(k+i*3,n)
B=['waiting','piq','ppdt','lecturette']+[n for n in O if st(n)!='io' and n not in late]
# the older four are spread between the new ones
B=['tat','waiting','command','reporting','piq','srt','mess','ppdt','raat','wat','screenout','medical','lecturette']+[n for n in B if n not in 'tat waiting command reporting piq srt mess ppdt raat wat screenout medical lecturette'.split()]
R=[];
while A:
    R+=A[:5];A=A[5:]
    if B:R.append(B.pop(0))
mix=[]
while B or late:
    for _ in range(3):
        if B:mix.append(B.pop(0))
    if late:mix.append(late.pop(0))
R+=mix;R.insert(12,'armyday')
assert len(R)==88==len(set(R)) and set(O)<set(R),len(R)
open('/tmp/g/order','w').write('\n'.join(R))
import datetime
for i,n in enumerate(R):print((datetime.date(2027,1,3)+datetime.timedelta(i)).strftime('%d%b'),n,end=' | ')
