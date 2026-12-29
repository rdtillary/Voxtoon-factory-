"""scripts.py -> voice_jobs/<reel>/reel.yaml (the lines for the Voice only workflow)"""
import os, sys, yaml
sys.path[:0] = [os.path.dirname(__file__), os.path.dirname(os.path.dirname(__file__))]
from scripts import R, VOICES
import hinglish
for k, L in R.items():
    os.makedirs(f"voice_jobs/{k}", exist_ok=True); D = []
    for w, s, c, o in L:
        t = " ".join(x.strip() for x in s.split("|")); hinglish.deva(t); D.append({"say": t, "who": w, "voice": VOICES[w]})
    yaml.safe_dump({"lines": D}, open(f"voice_jobs/{k}/reel.yaml", "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=1000)
print(sum(map(len, R.values())), "lines; words not in hinglish.json:", sorted(hinglish.missing))
