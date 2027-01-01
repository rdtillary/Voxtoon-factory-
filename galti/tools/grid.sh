#!/bin/bash
# grid.sh OUT NAME... : 8 frames (one per line, spread) of each reel, drawn locally without rendering it
out=$1;shift;cd /tmp/w
for n in "$@"; do T=$(python3 - $n <<'P'
import json,sys
v=json.load(open(f'/tmp/w/shows/{sys.argv[1]}.vo.json'));L=v['lines'][:-1];k=len(L)/8
print(*[round(L[int(i*k)]['a']+(.5 if i%2 else .62*(L[int(i*k)]['b']-L[int(i*k)]['a'])),1) for i in range(8)])
P
); rm -f /tmp/ck/g_${n}_*; timeout 170 node src/two.js $n /tmp/ck/g_$n $T & done; wait
python3 - $out "$@" <<'P'
import sys,glob
from PIL import Image
o,*N=sys.argv[1:];m=Image.new('RGB',(8*250,444*len(N)))
for r,n in enumerate(N):
    for i,f in enumerate(sorted(glob.glob(f'/tmp/ck/g_{n}_*.jpg'),key=lambda f:float(f.rsplit('_',1)[1][:-4]))):m.paste(Image.open(f).resize((250,444)),(i*250,r*444))
m.save(o)
P
