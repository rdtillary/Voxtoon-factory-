#!/bin/bash
# push.sh "message" PATH... : commit + merge remote + push (one at a time)
cd /home/user/voxtoon-factory-; m="$1"; shift; exec 9>/tmp/g/git.lock; flock 9
git pull -q --no-edit; git add "$@"; git commit -qm "$m

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01JbWXTVpxpyCAAdtVnvGu12"; for i in 1 2 3; do git push origin HEAD:claude/project-thread-jukkgn 2>&1 | grep -q "jukkgn -> \|HEAD -> claude" && echo pushed && exit; git pull -q --no-edit; done; echo PUSHFAIL
