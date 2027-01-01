#!/bin/bash
# prep_all.sh NAME... : as voices arrive, makes the job folder of each reel (2 at a time); then push_jobs.sh sends them to GitHub in groups
cd /home/user/voxtoon-factory-; V(){ [ "$(ls voice_jobs/galti-$1/take1/*.wav 2>/dev/null | wc -l)" -ge "$(grep -c '^- say' voice_jobs/galti-$1/reel.yaml)" ]; }
for r in $(seq 1 400); do (flock 9; git pull -q --no-edit) 9>/tmp/g/git.lock; L=; left=0
for n in $(cat /tmp/g/order); do [ -f /tmp/g/ok/$n ] && continue; left=1; V $n && L="$L $n"; done; [ $left = 0 ] && break; [ -z "$L" ] && { sleep 30; continue; }
echo $L | tr ' ' '\n' | xargs -P 4 -I{} sh -c '/tmp/g/one.sh {} > /tmp/g/{}.one 2>&1; cat /tmp/g/{}.one >> /tmp/g/prep.log; grep -q FAILED /tmp/g/{}.one && echo "{} FAILED" >> /tmp/g/prep.log; touch /tmp/g/ok/{}'; done; echo ALLDONE >> /tmp/g/prep.log
