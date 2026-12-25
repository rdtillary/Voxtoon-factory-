#!/usr/bin/env python3
"""Re-voice a finished reel without rendering it again (rd, 25 Dec 2026: one Indian accent throughout).
Every line with English words is voiced again with those words spelled in Devanagari (tools/hinglish.py), fitted into the
old line's place on the timeline, and the sound is mixed again over the untouched picture. Lines in pure Devanagari keep their old take.

  python tools/redub.py <reel name> <work dir> <old.mp4> <new.mp4>
exit 0 = done, 3 = can't rebuild the old timeline (old voice not in the cache), 75 = voice quota used up (try after 1:30 PM IST)"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(ROOT, "tools")
sys.path.insert(0, T)
from hinglish import deva

name, wd, old_mp4, new_mp4 = sys.argv[1:5]
rd = os.path.join(ROOT, "reels", name)
y = yaml.safe_load(open(os.path.join(rd, "reel.yaml"), encoding="utf-8"))
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

# 1. the old timeline, exactly as it was rendered: same text, so every take comes from the cache (or the reel's own voice/ folder)
env = dict(os.environ, TTS_LATIN="1")
r = subprocess.run([sys.executable, os.path.join(T, "build.py"), "all", rd, wd], capture_output=True, text=True, env=env)
print(r.stdout[-1500:], r.stderr[-1500:])
if r.returncode or re.search(r"\) TTS \.\.\.", r.stdout):
    print("old takes are not all in the cache: the old timeline can't be rebuilt exactly"); sys.exit(3)
tm = json.load(open(os.path.join(wd, "timing.json")))
vd = dur(old_mp4)
if abs(tm["total"] / 30 - vd) > 0.6: print(f"timeline {tm['total'] / 30:.2f}s does not match the video {vd:.2f}s"); sys.exit(3)

# 2. new takes for the lines that change
import gemini_tts as G
lines = json.load(open(os.path.join(wd, "vo_lines.json"), encoding="utf-8"))
own = os.path.join(rd, "voice"); MODELS = [m.strip() for m in os.environ.get("TTS_MODELS", "gemini-3.8-flash-tts,gemini-3.8-flash-lite-tts").split(",") if m.strip()]
import importlib.util
spec = importlib.util.spec_from_file_location("b", os.path.join(T, "build.py")); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
ks, state, dead, new = None, {"i": 0}, set(), {}
from vo_join import tighten


def clean(pcm, maxgap):
    """same cleanup the factory gives every take: the TTS end buzz cut (audio/declick.py, it needs the digital silence after the take), long pauses tightened, trimmed"""
    import tempfile
    a = np.concatenate([pcm.astype(np.float32) / 32768, np.zeros(int(0.5 * 24000), np.float32)])
    t1, t2 = tempfile.mktemp(suffix=".wav"), tempfile.mktemp(suffix=".wav"); sf.write(t1, a, 24000, subtype="PCM_24")
    subprocess.run([sys.executable, os.path.join(ROOT, "audio", "declick.py"), t1, t2], check=True)
    b = sf.read(t2, always_2d=True)[0].mean(1); os.remove(t1); os.remove(t2)
    b = tighten(b, maxgap)
    return G.trim((b * 32768).clip(-32768, 32767).astype(np.int16)).astype(np.float32) / 32768
for d in lines:
    t2 = deva(d["text"])
    if t2 == d["text"]: continue
    d2 = dict(d, text=t2); hit = next((os.path.join(B.CACHE, B.line_hash(d2, m) + ".wav") for m in MODELS if os.path.exists(os.path.join(B.CACHE, B.line_hash(d2, m) + ".wav"))), None)
    if hit: pcm = (sf.read(hit, dtype="int16")[0]); print(d["id"], "new take from cache")
    else:
        ks = ks or G.keys(); pcm = None
        for m in MODELS:
            if m in dead: continue
            try: pcm = G.synth(d2, m, ks, state); break
            except Exception as e: print(f"TTS {m}: {e}"); dead.add(m); state["i"] = 0
        if pcm is None: print("voice quota used up"); sys.exit(75)
        os.makedirs(B.CACHE, exist_ok=True); sf.write(os.path.join(B.CACHE, B.line_hash(d2, m) + ".wav"), pcm, 24000, subtype="PCM_16"); print(d["id"], "new take", t2)
    new[d["id"]] = clean(np.asarray(pcm, dtype=np.int16), d.get("maxgap", 0.16))

# 3. fit each new take into its old place: same start, stretched (within 0.8..1.25) to the old length, same loudness
vo, sr = sf.read(os.path.join(wd, "vo.wav"), always_2d=True); vo = vo.mean(1)
L = tm["lines"]; tot = len(vo) / sr
def stretch(x, k, rate=24000):  # k > 1 = faster; out at the vo.wav rate
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f},aresample={sr}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32)
for i, l in enumerate(L):
    if l["id"] not in new: continue
    a, b = l["a"] / 30, l["b"] / 30; old_len = b - a; nxt = L[i + 1]["a"] / 30 - 0.08 if i + 1 < len(L) else tot - 0.05
    x = new[l["id"]]; k = (len(x) / 24000) / max(0.2, old_len); k = min(1.25, max(0.8, k)); x = stretch(x, k)
    room = nxt - a
    if len(x) / sr > room: x = stretch(x, min(1.3, (len(x) / sr) / room), sr)  # a little faster to fit before the next line; the rest is cut with a fade
    x = x[: int(room * sr)]
    seg = vo[int(a * sr): int(b * sr)]; act = seg[np.abs(seg) > 0.02]; ref = np.sqrt(np.mean(act ** 2)) if len(act) else 0.1
    xa = x[np.abs(x) > 0.02]; cur = np.sqrt(np.mean(xa ** 2)) if len(xa) else ref; x = x * (ref / max(cur, 1e-4))
    f = int(0.012 * sr); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    z0, z1 = int(max(0, a - 0.03) * sr), int(min(nxt + 0.05, max(b, a + len(x) / sr) + 0.1) * sr)
    vo[z0:z1] = 0; s0 = int(a * sr); vo[s0: s0 + len(x)] += x[: len(vo) - s0]
    print(f"{l['id']}: old {old_len:.2f}s, new {len(x) / sr:.2f}s (tempo {k:.2f})")
if not new: print("no line has English words: nothing to do"); sys.exit(0)
sf.write(os.path.join(wd, "vo.wav"), np.clip(vo, -1, 1), sr, subtype="PCM_24")

# 4. the sound again, over the old picture
subprocess.run([sys.executable, os.path.join(ROOT, "audio", "factory_audio.py"), wd], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", old_mp4, "-i", os.path.join(wd, "out", "final_audio.wav"), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{vd:.3f}", "-movflags", "+faststart", new_mp4], check=True)
print("redubbed", name, f"{len(new)} lines", new_mp4)
