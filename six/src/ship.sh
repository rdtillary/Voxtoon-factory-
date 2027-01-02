# ship.sh NAMES: push finished, checked reels and add them to TR Pilot (once)
cd /tmp/k; for n in "$@"; do cp out/$n.mp4 /tmp/w/me/six/reels/; [ -f web/covers/$n.jpg ] || echo "NO COVER $n"; cp web/covers/$n.jpg /tmp/w/me/six/covers/; done
bash /tmp/w/push.sh "6 AM reels: $*"
for n in "$@"; do grep -q "^$n " posted.txt && continue; until curl -sIL https://raw.githubusercontent.com/rdtillary/Voxtoon-factory-/claude/project-thread-tnyzpi/six/reels/$n.mp4 | grep -q "^HTTP/2 200"; do sleep 8; done; python3 publish.py post $n | cut -c1-90 | tee -a posted.txt; done
