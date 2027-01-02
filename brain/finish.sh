#!/bin/bash
# finish.sh NAME : quality gate, then release + cover + TR Pilot. A reel that is not good is written down and never posted.
set -uo pipefail; r=$1; f=/tmp/brain-$r.mp4; mkdir -p brain/log brain/covers; L=brain/log/gate-$r.txt
for i in 1 2 3; do python3 -u brain/brain.py gate "$r" "$f" > "$L" 2>&1; ok=$?; [ $ok = 0 ] || [ $ok = 3 ] && break; sleep 90; done; cat "$L"
if [ $ok != 0 ]; then python3 brain/brain.py note "$r" status="$([ $ok = 3 ] && echo rejected || echo 'not checked')" why="$(tail -1 "$L" | cut -c1-300)"; bash brain/save.sh "Brain: $r not published"; exit 0; fi
c=$(python3 -c "import json;print(json.load(open('brain/out/$r/gate.json'))['cover'])"); [ "$c" = -1 ] || cp "brain/out/$r/cover$c.jpg" "brain/covers/$r.jpg"      # no good cover: Instagram takes a frame of the reel
if [ "${DELIVER:-yes}" != yes ]; then python3 brain/brain.py note "$r" status="test, good"; bash brain/save.sh "Brain: $r is good (test)"; exit 0; fi
python3 brain/brain.py note "$r" status=ready; bash brain/save.sh "Brain: $r passed" || exit 1
gh release view brain-reels >/dev/null 2>&1 || gh release create brain-reels --target "$BR" --latest=false --title "Self-learning reels" --notes "Finished reels for TR Pilot. Files older than 30 days are removed by the robot."
gh release upload brain-reels "$f" --clobber || exit 1
U=https://github.com/$GITHUB_REPOSITORY/releases/download/brain-reels/brain-$r.mp4; C=https://raw.githubusercontent.com/$GITHUB_REPOSITORY/$(git rev-parse HEAD)/brain/covers/$r.jpg; [ -s brain/covers/$r.jpg ] || C=
for i in 1 2 3 4; do python3 brain/brain.py deliver "$r" "$U" "${C:--}" "$(stat -c %s "$f")" && { python3 brain/brain.py note "$r" status=delivered; break; }; sleep $((i*40)); done
gh release view brain-reels --json assets -q '.assets[]|select(.createdAt < (now-30*86400|todate))|.name' | while read -r x; do gh release delete-asset brain-reels "$x" -y; done
bash brain/save.sh "Brain: $r handed over"
