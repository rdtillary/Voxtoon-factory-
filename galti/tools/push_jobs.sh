#!/bin/bash
# push_jobs.sh : sends finished job folders in groups of up to 40, one render run at a time (leaves machines free for the daily posts)
cd /home/user/voxtoon-factory-; for r in $(seq 1 600); do
b=$(gh api "repos/rdtillary/voxtoon-factory-/actions/workflows/galti-reels.yml/runs?per_page=5" --jq '[.workflow_runs[]|select(.status!="completed")]|length' 2>/dev/null || echo 1)
if [ "$b" = 0 ]; then L=; c=0; for n in $(cat /tmp/g/order); do [ -f /tmp/g/ok/$n ] || continue; [ -f /tmp/g/sent/$n ] && continue; grep -q FAILED /tmp/g/$n.one && continue; L="$L galti/jobs/$n"; c=$((c+1)); [ $c = 40 ] && break; done
if [ $c -ge 4 ] || { [ $c -gt 0 ] && grep -q ALLDONE /tmp/g/prep.log; }; then /tmp/g/push.sh "Render jobs:$(echo $L | sed 's#galti/jobs/# #g')" $L $(for p in $L; do echo galti/reels/galti-$(basename $p).txt; done) >> /tmp/g/sent.log; for p in $L; do touch /tmp/g/sent/$(basename $p); done; echo "$(date +%T) sent $L" >> /tmp/g/sent.log; sleep 60; fi; fi
[ $(ls /tmp/g/sent | wc -l) -ge ${1:-83} ] && break; sleep 30; done; echo SENTALL >> /tmp/g/sent.log
