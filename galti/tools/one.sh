#!/bin/bash
# one.sh NAME... : voice -> timings -> timeline -> mix -> job folder in the repo
cd /tmp/w; for n in "$@"; do python3 /tmp/g/prep2.py $n > /tmp/g/$n.prep 2>&1 && python3 /tmp/g/comp.py $n >/dev/null && timeout 240 node src/tl.js $n > /tmp/g/$n.tl.json && python3 /tmp/g/kmix.py $n > /tmp/g/$n.mixlog 2>&1 || echo "$n FAILED"
d=/home/user/voxtoon-factory-/galti/jobs/$n; mkdir -p $d; cp shows/$n.json shows/$n.vo.json $d/; ffmpeg -v error -y -i /tmp/g/$n.mix.wav -c:a aac -b:a 192k $d/mix.m4a; echo "$(grep -vE '^  ' /tmp/g/$n.prep | tr '\n' ' ') $(grep -E '^  |rror' /tmp/g/$n.prep | tr '\n' ';') $(grep -E 'I:|Peak' /tmp/g/$n.mixlog | tr -s ' \n' ' ')"; python3 /tmp/g/covers.py $n >> /tmp/g/covers.log 2>&1; done
