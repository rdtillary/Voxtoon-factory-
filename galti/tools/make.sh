#!/bin/bash
# make.sh NAME : render every frame (4 browsers), mix the sound, encode -> /tmp/g/out/NAME.mp4
set -e; n=$1; mkdir -p /tmp/g/out; cd /tmp/w; export SHOW=$n
node src/tl.js $n > /tmp/g/$n.tl.json
F=$(python3 -c "import json;print(round(json.load(open('/tmp/w/shows/$n.vo.json'))['dur']*30))"); q=$(( (F+3)/4 ))
for k in 0 1 2 3; do a=$((k*q)); b=$((a+q)); [ $b -gt $F ] && b=$F; node src/krend.js /tmp/g/f_$n 1080 $a-$b & done; wait
[ $(ls /tmp/g/f_$n/*.jpg | wc -l) = $F ] || { echo "$n: frames missing"; exit 1; }
python3 /tmp/g/kmix.py $n
ffmpeg -v error -y -framerate 30 -i /tmp/g/f_$n/%05d.jpg -i /tmp/g/$n.mix.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 18 -maxrate 9M -bufsize 18M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart /tmp/g/out/$n.mp4
ls -la /tmp/g/out/$n.mp4; echo "DONE $n $(date +%T)"
