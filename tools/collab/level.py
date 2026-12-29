"""voice_jobs/<reel>/take1 (+ pick/ = chosen re-takes) -> reels/<reel>/voice: every line at the same loudness"""
import glob, os, sys, numpy as np, soundfile as sf
for r in sys.argv[1:]:
    os.makedirs(f"reels/{r}/voice", exist_ok=True)
    for f in sorted(glob.glob(f"voice_jobs/{r}/take1/L*.wav")):
        n = os.path.basename(f); g = f"voice_jobs/{r}/pick/{n}"; x, sr = sf.read(g if os.path.exists(g) else f, always_2d=True); x = x.mean(1); h = sr // 50
        e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1)); act = np.sqrt(np.mean(e[e > 0.25 * np.percentile(e, 95)] ** 2)); y = x * (0.105 / act); pk = np.abs(y).max()
        if pk > 0.93: y = np.where(np.abs(y) > 0.7, np.sign(y) * (0.7 + 0.25 * np.tanh((np.abs(y) - 0.7) / 0.25)), y)
        sf.write(f"reels/{r}/voice/{n}", y, sr, subtype="PCM_16")
