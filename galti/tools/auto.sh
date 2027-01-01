#!/bin/bash
# auto.sh NAME... : waits for each voice on the branch, then one.sh + contact sheet; runs by itself
cd /home/user/voxtoon-factory-; for n in "$@"; do w=$(grep -c "^- say" voice_jobs/galti-$n/reel.yaml); for i in $(seq 1 60); do [ "$(ls voice_jobs/galti-$n/take1/*.wav 2>/dev/null | wc -l)" = $w ] && break; (flock 9; git pull -q --no-edit) 9>/tmp/g/git.lock; sleep 20; done
/tmp/g/one.sh $n >> /tmp/g/auto.log 2>&1; J=2 bash /tmp/g/looks.sh $n >> /tmp/g/auto.log 2>&1; echo "READY $n $(date +%T)" >> /tmp/g/auto.log; done; echo ALLDONE >> /tmp/g/auto.log
