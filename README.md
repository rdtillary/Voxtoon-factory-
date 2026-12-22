# Voxtoon reel factory (SSB Arena)

Write one small text file per reel. GitHub renders it in the cloud (voice, 3D animation, sound, cover) and puts the MP4 in **Releases**. No PC, no Claude needed per reel.

## One-time setup (2 minutes)
1. **Gemini keys**: repo **Settings → Secrets and variables → Actions → New repository secret**.
   Name: `GEMINI_API_KEYS`. Value: your AI Studio keys, comma separated (`key1,key2,key3`). They are used in order; when one hits its limit the next one is used.
2. That's it. (Optional: a repository *variable* `CHUNKS` = how many machines render one reel, default 4.)

## Make a reel
1. Copy `reels/_template/` to `reels/<reel-name>/` (on github.com: open `reels/_template/reel.yaml`, copy the text, then **Add file → Create new file**, name it `reels/<reel-name>/reel.yaml`, paste, edit).
2. Write the lines (voice-over), and for each line the `shot`, `mood` and any `act` / `stamp`. Every option is explained inside the template.
3. **Commit**. The **Actions** tab shows "Make reels" running (about 25–50 min).
4. Download: **Releases** (right side of the repo page) → newest `<reel-name>-…` → `<reel-name>.mp4`, `cover.jpg`, `caption.txt`.

**TR pilot:** every finished reel is also sent straight into TR pilot's Trial Pool (same as its Upload button), titled with the reel's `title:`. Turn off with the repo variable `TRPILOT` = `off`; put it in a Series Bucket with the variable `TRPILOT_BUCKET` = bucket id; if you switch on TR pilot's password lock, add the secret `TRPILOT_PASSWORD`. To re-render without sending, Run workflow and type yes in "skip TR pilot".

Many reels at once: add the folders in one commit (or several). Each run makes up to 6 reels (repo variable `MAX_REELS`); an hourly run keeps going with every reel that has no release yet, so 50 scripts finish on their own. If all Gemini keys hit their daily limit, those reels wait and the hourly run retries them.
Re-render one: change its `reel.yaml` and commit, or **Actions → Make reels → Run workflow** and type the folder name.

**Realistic IO room:** a reel that uses only `iop_*` shots plays in the detailed IO room with flat 2D characters in the 3D world, real expressions, captions and one smooth camera move. The options are at the end of `reels/_template/reel.yaml`; working example: `reels/pakka-confidence-trap/`. A line `manual: true` keeps a reel out of the automatic runs.

### Optional files in a reel folder
- `picture.jpg`: replaces the PPDT picture on the screen (use a real, credited picture).
- `voice/L03.wav`: your own recording replaces line 3 (lines are numbered L01, L02, ... in order).

## Good to know
- Lines whose words/tags/voice didn't change reuse the old voice (cached), so edits cost no TTS.
- Gemini TTS reads out any stage direction you write in `say`. Put emotion only in `tags`, as single words.
- The TTS end-of-line "electric" buzz is removed automatically.
- Private repo: GitHub gives 2,000 free minutes a month on 2-core machines; one 55 s reel uses about 45–60 of them (≈ 30–40 reels a month). A **public** repo has no limit and 4-core machines (about twice as fast), but anyone can see the scripts and the released MP4s.

## What's inside
- `engine/web/`: voxtoon engine (three.js toon renderer), `sets_ssb.js` (railway station → SSB gate → hall with OIR desks, PPDT screen, GD circle, assessor, blackboard, end screen), `ssb_cast.js`, `factory_body.js` (turns reel.yaml lines into one continuous drone take + acting).
- Pro set: `io_pro.js` (3D IO room: autumn window, green buttoned leather, honour board, PIQ file, lamp, phone, own lights), `cast2d.js` (the flat 2D IO + candidate: thick outlines, stick arms, lip sync), `cast3d.js` (the 17 shared facial expressions, plus an older 3D cast), `factory_pro.js` (camera, acting, prop cues).
- `tools/build.py`: reel.yaml → TTS (Gemini, key rotation) → joined voice + timing → story.js. `render_chunk.sh`, `finish.sh`.
- `audio/`: scrap-style music instruments + sound-effects-skill SFX masters; `factory_audio.py` cues them from the plan and mixes (-14 LUFS).
- Local run (Linux): `python tools/build.py all reels/x work/x && python audio/factory_audio.py work/x`, then render with `tools/render_chunk.sh work/x 0 <frames-1>` and `tools/finish.sh`.

## Credits
PPDT picture: "The good Samaritan", engraving, Wellcome Collection (Wellcome V0015273), CC BY 4.0 — credit it in the caption when it's on screen.
