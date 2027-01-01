#!/usr/bin/env bash
# The 1 PM main page slot: every day a "5 galtiyan" reel from galti/queue.json; the 3D stories are on hold (rd, 1 Jan 2027).
# Called by the "Daily 3D story" workflow before it picks a story, from the root of its own checkout:
#   exit 10 = not this series' day, or no reel waiting: the 3D story goes out as always, so no day stays empty
#   exit 0  = today's reel is out (or was already)      exit 1 = it is this series' day and posting failed; the next timer tries again
set -uo pipefail
BR=claude/project-thread-jukkgn; W=$(mktemp -d)/g; today=$(TZ=Asia/Kolkata date +%F)
git fetch -q --depth 1 origin "$BR" && git worktree add -q -f --detach --no-checkout "$W" FETCH_HEAD && git -C "$W" sparse-checkout set --no-cone '/galti/queue.*' && git -C "$W" checkout -q || { echo "galti: branch not readable, story day"; exit 10; }
pick=$(python3 "$W/galti/queue.py" "$W/galti" next "$today") || { echo "galti: queue not readable, story day"; exit 10; }
case "$pick" in
  story*) echo "galti: $pick"; exit 10;;
  done*) echo "galti: $pick"; exit 0;;
esac
IFS=$'\t' read -r name title <<< "$pick"
git -C "$W" sparse-checkout add "/galti/reels/$name.*"   # only today's reel, the branch holds months of them
[ -s "$W/galti/reels/$name.mp4" ] && [ -s "$W/galti/reels/$name.jpg" ] && [ -s "$W/galti/reels/$name.txt" ] || { echo "galti: files of $name missing, story day"; exit 10; }
mkdir -p /tmp/galti; cp "$W/galti/reels/$name.mp4" /tmp/galti/; cp "$W/galti/reels/$name.txt" /tmp/galti/caption.txt
cover="https://raw.githubusercontent.com/$GITHUB_REPOSITORY/$(git -C "$W" rev-parse HEAD)/galti/reels/$name.jpg"
echo "galti: today is $name"
YOUTUBE=off node tools/story_post.mjs "$name" /tmp/galti "$title" "$cover" | tee /tmp/galti.log; ok=${PIPESTATUS[0]}
[ "${DRY:-0}" = 1 ] && exit "$ok"
[ "$ok" = 0 ] || exit 1
url=$(grep '^POSTED ' /tmp/galti.log | cut -d' ' -f2)
for i in 1 2 3 4 5; do
  git -C "$W" fetch -q --depth 1 origin "$BR" && git -C "$W" reset -q --hard FETCH_HEAD && python3 "$W/galti/queue.py" "$W/galti" posted "$today" "$name" "$url" \
    && git -C "$W" -c user.name=voxtoon-factory -c user.email=actions@users.noreply.github.com commit -qam "Posted: $name" && git -C "$W" push -q origin "HEAD:$BR" && exit 0
  sleep 6
done
echo "posted, but it could not be written down"; exit 0
