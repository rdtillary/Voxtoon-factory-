"""Looks for a leftover buzz (steady tone, 2-9 kHz) in the finished sound, above all where a line ends or the picture changes.  buzz_check.py work/<reel> ...
A buzz = a narrow peak at least 18 dB over its neighbours for 60 ms or more, louder than -52 dBFS."""
import json, sys, numpy as np, soundfile as sf
for wd in sys.argv[1:]:
    for name in ("vo.wav", "out/final_audio.wav"):
        x, sr = sf.read(f"{wd}/{name}", always_2d=True); x = x.mean(1); n = int(.04 * sr); h = n // 2; w = np.hanning(n); fr = np.fft.rfftfreq(n, 1 / sr); b = (fr > 2000) & (fr < 9000); hit = []
        for i in range(0, len(x) - n, h):
            S = np.abs(np.fft.rfft(x[i:i + n] * w)) / (n / 4); B = S[b]; k = int(B.argmax()); lv = 20 * np.log10(B[k] + 1e-9); nb = np.r_[B[max(0, k - 25):max(0, k - 4)], B[k + 5:k + 26]]; low = 20 * np.log10(S[(fr > 100) & (fr < 1500)].max() + 1e-9)
            hit.append((lv > -52 and lv - 20 * np.log10(np.median(nb) + 1e-9) > 18 and lv > low - 12, fr[b][k], lv))
        t = json.load(open(f"{wd}/timing.json"))["lines"]; run = []; j = 0
        while j < len(hit):
            q = j
            while q < len(hit) and hit[q][0] and abs(hit[q][1] - hit[j][1]) < 150: q += 1
            if q - j >= 3: s = j * h / sr; run.append(f"{s:.2f}s {(q - j) * h / sr * 1000:.0f}ms {hit[j][1]:.0f}Hz {max(z[2] for z in hit[j:q]):.0f}dB near-end:{min(abs(s - l['b'] / 30) for l in t):.2f}")
            j = max(q, j + 1)
        ends = [np.sqrt(np.mean(x[int((l["b"] / 30 + .05) * sr):int((l["b"] / 30 + .14) * sr)] ** 2) + 1e-12) for l in t]
        print(wd[5:], name, "tones:", run or "none", "| after line ends, dB:", " ".join(f"{20 * np.log10(e):.0f}" for e in ends))
