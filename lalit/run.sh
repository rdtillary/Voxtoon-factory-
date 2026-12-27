#!/usr/bin/env bash
# Posts today's Lalit ki SSB episode to the main Instagram page at 11:00 AM India, through TR Pilot (like the 3D story).
# lalit/schedule.json: {"YYYY-MM-DD": {"file": "lalit/reels/lalit-dayNN.mp4", "title": "...", "cover": "lalit/covers/dayNN.jpg", "caption": "..."}}
# lalit/posted.txt: one line per posted day "YYYY-MM-DD <instagram address>". Safe to run many times a day.
set -u
today=$(TZ=Asia/Kolkata date +%F); h=$(TZ=Asia/Kolkata date +%-H); hm=$((10#$(TZ=Asia/Kolkata date +%H%M)))
[ "${DRY:-0}" = 1 ] || ! grep -q "^$today " lalit/posted.txt 2>/dev/null || { echo "today's Lalit reel is already up"; exit 0; }
: # 2>/dev/null && { echo "today's Lalit reel is already up"; exit 0; }
# after 11:40 TR Pilot gives the Lalit reel its own second chance, so this job stops then
[ "${NOW:-no}" = yes ] || { [ $hm -ge 1000 ] && [ $hm -lt 1140 ]; } || { echo "Lalit posts between 10:00 and 11:40 AM India only (now $hm)"; exit 0; }
mkdir -p /tmp/l
python3 - "$today" <<'PY' || { echo "no Lalit episode for $today"; exit 0; }
import json, sys
e = json.load(open('lalit/schedule.json')).get(sys.argv[1])
if not e: sys.exit(1)
for k in ('caption', 'title', 'cover', 'file'): open('/tmp/l/' + k, 'w').write(e[k])
PY
f=$(cat /tmp/l/file); n=$(basename "$f" .mp4); cp "$f" "/tmp/l/$n.mp4"; cp /tmp/l/caption /tmp/l/caption.txt
cover="https://raw.githubusercontent.com/$GITHUB_REPOSITORY/$(git rev-parse HEAD)/$(cat /tmp/l/cover)"
[ "${NOW:-no}" = yes ] && export POST_AT=00:00
YOUTUBE=off POST_AT=${POST_AT:-11:00} node lalit/post.mjs "$n" /tmp/l "$(cat /tmp/l/title)" "$cover" | tee /tmp/l/log; ok=${PIPESTATUS[0]}
[ "$ok" = 0 ] || exit 1
[ "${DRY:-0}" = 1 ] && exit 0
url=$(grep '^POSTED ' /tmp/l/log | cut -d' ' -f2)
git config user.name "voxtoon-factory"; git config user.email "actions@users.noreply.github.com"
for i in 1 2 3 4 5; do git fetch -q origin "$BRANCH" && git reset -q --hard "origin/$BRANCH" && echo "$today $url" >> lalit/posted.txt && git add lalit/posted.txt && git commit -qm "Lalit posted $today" && git push -q origin "HEAD:$BRANCH" && exit 0; sleep 6; done
echo "posted, but it could not be written down"; exit 0
