# "5 galtiyan" reels (one a day, 1 PM India, main page)

- `queue.json`: the order. `post.sh` + `queue.py` post the next one each day (called by "Daily 3D story" on main).
- `reels/galti-NAME.{mp4,jpg,txt}`: video, cover, caption. Names must begin with `galti-` (TR Pilot then skips YouTube).
- `scripts/NAME.txt`: the script. Headers: `set:` io cor conf gd ppdt lec piq ground hall mess dorm home station med; `model: hero=g2 io=io2`;
  `voice: c=Kore`; `scr:` (screen in the hall); `cover: TOP | BIG`; `post:` title; `cap:` first caption line; `m:` five mistakes with `|` between.
  Lines: `who [beat@cam, beat] {screen} (set) title :: words`. who = n narrator, c candidate, i officer, d partner. Title `x ...` = mistake (exactly 5), `v ...` = right way.
  `[#]` = quick look at all the mistakes (first and last line). Cameras m c s l f (hero), i j o t w (officer, over shoulder, both, wide), p partner, d desk, b screen, k crouch.
  `i.` officer, `p.` partner, `o.` others do the beat. Beats: `tools/beats.txt`. About 850-950 letters = 60-70 seconds.
- Steps (paths in the tools are /tmp/g for tools and scripts in /tmp/g/r, /tmp/w for the engine; copy them there first):
  1. `check.py NAME`, `vo.py NAME` and push `voice_jobs/`: the workflow "Voice only" voices it (one take per speaker).
  2. `one.sh NAME`: cuts the takes into lines (`prep2.py`, `align2.py`), timeline, sound mix, cover settings, into `jobs/NAME/`.
  3. Push `jobs/NAME/` and the caption: "Make 5-galtiyan reels" renders it (about 10 minutes) and commits MP4 and cover. `redo.sh NAME` + push renders again.
  4. Look at the MP4 and cover, then add it to `queue.json`.
- `align2.py` needs the speech model (sherpa-onnx omnilingual 300M, int8) in /tmp/asr.
