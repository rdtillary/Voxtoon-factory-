#!/bin/bash
# save.sh MESSAGE : commits brain/ (memory, scripts, covers, logs) to the brain's own branch
git config user.name voxtoon-factory; git config user.email actions@users.noreply.github.com
git add --sparse brain/data brain/scripts brain/covers brain/log 2>/dev/null; git diff --cached --quiet && exit 0
git commit -qm "$1"; for i in 1 2 3 4 5 6; do git pull -q --rebase origin "$BR" && git push -q origin "HEAD:$BR" && exit 0; sleep $((i*4)); done; exit 1
