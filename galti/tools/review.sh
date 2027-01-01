#!/bin/bash
# review.sh OUT NAME NAME.. : contact sheets of finished reels (mp4) with the cover at the left
cd /home/user/voxtoon-factory-/galti/reels; O=$1; shift; i=; f=; k=0
for n in "$@"; do ffmpeg -v error -y -skip_frame nointra -i galti-$n.mp4 -vf "fps=1/2.6,scale=176:-2,tile=14x2:nb_frames=28" -frames:v 1 /tmp/ck/_r$k.png & ffmpeg -v error -y -i galti-$n.jpg -vf scale=354:-2,crop=354:626 /tmp/ck/_c$k.png & k=$((k+1)); done; wait
python3 - $O $k <<'P'
import sys;from PIL import Image
o,k=sys.argv[1],int(sys.argv[2]);R=[]
for i in range(k):
    a=Image.open(f'/tmp/ck/_r{i}.png').convert('RGB');c=Image.open(f'/tmp/ck/_c{i}.png').convert('RGB');m=Image.new('RGB',(a.width+c.width,a.height+6));m.paste(c,(0,0));m.paste(a,(c.width,0));R.append(m)
m=Image.new('RGB',(max(r.width for r in R),sum(r.height for r in R)));y=0
for r in R:m.paste(r,(0,y));y+=r.height
m.save(o,quality=88)
P
