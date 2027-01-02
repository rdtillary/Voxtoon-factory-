# buzz.py: Gemini voices end with a burst of loud static (40 ms static, 30 ms nothing, 100 ms static). rd heard it in a reel, 2 Jan 2027.
# cut(x, sr): the take without it.  find(x, sr): seconds where loud, flat noise is left; an "s" or "sh" is quieter or less flat.
import sys, numpy as np, soundfile as sf
def frames(x, sr):
    n = int(.02 * sr); h = n // 2; w = np.hanning(n); o = []
    for i in range(0, len(x) - n + 1, h):
        y = x[i:i + n]; p = np.abs(np.fft.rfft(y * w))[2:int(n * 10000 / sr)] ** 2 + 1e-12; o.append((i / sr, float(np.sqrt((y ** 2).mean())), float(np.exp(np.log(p).mean()) / p.mean())))
    return o
def find(x, sr):                # one or two such frames are a hard consonant; static lasts 30 ms and more
    q = [r > .06 and f > .3 for t, r, f in frames(x, sr)]; return [round(i * (int(.02 * sr) // 2) / sr, 2) for i in range(len(q)) if any(all(q[j:j + 3]) for j in (i - 2, i - 1, i) if 0 <= j <= len(q) - 3)]
def cut(x, sr):
    n = len(x); z = [t for t in find(x, sr) if t > n / sr - .30]
    if not z: return x
    x = x[:max(0, int((min(z) - .012) * sr))].copy(); f = min(int(.008 * sr), len(x)); x[-f:] *= np.linspace(1, 0, f); return x
if __name__ == "__main__":
    for f in sys.argv[1:]:
        x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1); y = cut(x, sr); print(f[-28:], "found", find(x, sr), "| cut", round((len(x) - len(y)) / sr, 3), "s, left", find(y, sr))
