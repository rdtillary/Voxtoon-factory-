"""Join per-line TTS wavs into one tight VO + a timing map for the animation.

Usage: python vo_join.py lines.json line_dir out_vo.wav out_timing.json [--tempo 1.06]

- silences inside a line longer than `maxgap` (default 0.22 s, per-line "maxgap" overrides) are cut down
- lines are joined with "gap" seconds (per-line "gap", default 0.12) of room tone
- --tempo speeds up without pitch change (ffmpeg atempo)
timing.json: {"fps":30, "total": frames, "lines":[{"id","a","b","speaker"}], "lips":[0..3 per frame], "spk":[speaker id per frame]}
"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf

SR = 24000


def tighten(a, maxgap):
    hop = int(SR * 0.01)
    n = len(a) // hop
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    loud = e > 0.012
    out, i = [], 0
    while i < n:
        if loud[i]:
            out.append(a[i * hop:(i + 1) * hop]); i += 1; continue
        j = i
        while j < n and not loud[j]:
            j += 1
        seg = a[i * hop:j * hop]
        keep = int(maxgap * SR)
        if len(seg) > keep:
            h = keep // 2
            fade = np.linspace(1, 0, 64)
            s1, s2 = seg[:h].copy(), seg[-h:].copy()
            s1[-64:] *= fade; s2[:64] *= fade[::-1]
            seg = np.concatenate([s1, s2])
        out.append(seg); i = j
    out.append(a[n * hop:])
    return np.concatenate(out)


def main():
    lines = json.load(open(sys.argv[1], encoding="utf-8-sig"))
    d, out_wav, out_t = sys.argv[2], sys.argv[3], sys.argv[4]
    tempo = float(sys.argv[sys.argv.index("--tempo") + 1]) if "--tempo" in sys.argv else 1.0
    parts, marks, t = [], [], 0.25
    parts.append(np.zeros(int(0.25 * SR)))
    for ln in lines:
        a, sr = sf.read(os.path.join(d, ln["id"] + ".wav"))
        assert sr == SR
        a = tighten(a, ln.get("maxgap", 0.16))
        marks.append((ln["id"], t, t + len(a) / SR, ln.get("speaker", "narrator")))
        parts.append(a); t += len(a) / SR
        g = ln.get("gap", 0.12)
        parts.append(np.zeros(int(g * SR))); t += g
    parts.append(np.zeros(int(0.6 * SR)))
    vo = np.concatenate(parts)
    tmp = tempfile.mktemp(suffix=".wav")
    sf.write(tmp, vo, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"atempo={tempo},aresample=48000", "-ac", "1", out_wav], check=True)
    os.remove(tmp)
    v, sr = sf.read(out_wav)
    fps = 30
    total = int(np.ceil(len(v) / sr * fps))
    env = np.array([np.sqrt(np.mean(v[int(i * sr / fps):int((i + 1) * sr / fps)] ** 2) + 1e-12) for i in range(total)])
    ref = np.percentile(env[env > 0.01], 90) if (env > 0.01).any() else 1
    lips = [0 if x < 0.015 else 1 if x < 0.35 * ref else 2 if x < 0.7 * ref else 3 for x in env]
    L = [{"id": i, "a": round(a / tempo * fps), "b": round(b / tempo * fps), "speaker": s} for i, a, b, s in marks]
    spk = ["" for _ in range(total)]
    for l in L:
        for f in range(l["a"], min(total, l["b"])):
            spk[f] = l["speaker"]
    json.dump({"fps": fps, "total": total, "lines": L, "lips": lips, "spk": spk}, open(out_t, "w"), indent=0)
    print(f"VO {len(v) / sr:.2f} s, {total} frames")
    for l in L:
        print(f"  {l['id']:5s} {l['a']:5d}-{l['b']:5d}  {l['a'] / fps:6.2f}s  {l['speaker']}")


if __name__ == "__main__":
    main()

