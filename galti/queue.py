"""queue.py DIR next YYYY-MM-DD | DIR posted YYYY-MM-DD NAME URL : which "5 galtiyan" reel goes out on a day (galti/queue.json)."""
import datetime
import json
import subprocess
import sys

folder, job, day = sys.argv[1:4]
path = f"{folder}/queue.json"
q = json.load(open(path, encoding="utf-8"))
if job == "next":
    since = (datetime.date.fromisoformat(day) - datetime.date.fromisoformat(q["start"])).days
    daily = q["every_day_from"] <= day <= q["every_day_until"]  # rd, 1 Jan 2027: these reels every day, the 3D stories are on hold
    waiting = [r for r in q["reels"] if not r.get("posted")]
    # a reel with "on" belongs to one date (Army Day): it goes out on that day, or on the first day after it, never before
    waiting = [r for r in waiting if r.get("on") and r["on"] <= day] + [r for r in waiting if not r.get("on")]
    if any(r.get("posted") == day for r in q["reels"]):
        print("done: today's reel is already out")
    elif not daily and (since < 0 or since % q["every_days"]):
        print("story day")
    elif not waiting:
        print("story day: no reel waiting")
    else:
        print(waiting[0]["name"], waiting[0]["title"], sep="\t")
else:
    name, url = sys.argv[4:6]
    row = next(r for r in q["reels"] if r["name"] == name)
    row["posted"], row["url"] = day, url
    json.dump(q, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # keep the branch small: the video of a reel posted over 7 days ago leaves the folder (it stays in the git history and on Instagram)
    old = (datetime.date.fromisoformat(day) - datetime.timedelta(days=7)).isoformat()
    for r in q["reels"]:
        if r.get("posted") and r["posted"] < old:
            subprocess.run(["git", "-C", folder, "rm", "-q", "--sparse", "--cached", "--ignore-unmatch", f"reels/{r['name']}.mp4"], check=False)
