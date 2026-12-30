# PVC reel in the "3D world + inked puppets" style (Day 9, Capt Manoj Pandey)
1. Voice: repo Voxtoon-factory-, branch claude/project-thread-rcr4n4: pvc/voice.py + pvc/NAME/lines.json (text + acting direction per line); push pvc/NAME/VOICE with JOBS="Sadaltager:3:each".
2. audio/vo.py joins the lines, caps pauses, writes vo.wav and web/timing.json (line times, captions, mouth). audio/mix.py = CC0 music + recorded SFX (from blender/army on branch claude/project-thread-3g8wwc).
3. web/: puppet.js (characters, looks), world.js (paint material, sky, smoke/fire, ink pass, Khalubar ridge, bunkers), sets.js (SSB room, parade ground, Republic Day dais), cap.js (captions, banner, title), main.js (shots, timed on the voice).
4. npm i three@0.160; fonts @fontsource/anton + im-fell-english in web/fonts; `WEB=web node render.mjs t shots` = one still per shot; `RESUME=1 WEB=web node render.mjs fr 0-1800:4` (run 4, starting 0..3), about 10 minutes in the cloud.
Facts: Wikipedia (citation, SSB answer, 26 Jan 2000), Bharat Rakshak ("Na chhodnu").
