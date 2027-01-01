#!/bin/bash
# ship.sh N NAME "message" : reel + cover + caption into the queue on the branch and into the project folder
set -e; cd /home/user/voxtoon-factory-; n=$2; [ -s /tmp/ck/cov_$n.jpg ]
cp /tmp/g/out/$n.mp4 galti/reels/galti-$n.mp4; cp /tmp/ck/cov_$n.jpg galti/reels/galti-$n.jpg; git add galti
git commit -qm "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JbWXTVpxpyCAAdtVnvGu12"; git pull -q --no-edit; git push -q origin HEAD:claude/project-thread-jukkgn 2>&1 | grep -v remote || true; git fetch -q; git status -sb | head -1
P=/mnt/project-files/instagram/ssb-galti-series/$1-$n; mkdir -p $P; cp galti/reels/galti-$n.{mp4,jpg,txt} $P/; ls -la $P
