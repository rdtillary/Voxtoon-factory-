import sys, numpy as np, soundfile as sf
x, sr = sf.read(sys.argv[1], always_2d=True); m = x.mean(1); H = int(0.01 * sr)
n = len(m) // H; lv = np.array([20*np.log10(np.sqrt((m[i*H:(i+1)*H]**2).mean())+1e-12) for i in range(n)])
def cent(i):
    s = m[i*H:(i+1)*H]; S = np.abs(np.fft.rfft(s*np.hanning(H))); f = np.fft.rfftfreq(H, 1/sr); return (S*f).sum()/(S.sum()+1e-12)
hot = [i for i in range(n) if lv[i] > -16 and cent(i) > 3500]
groups = []
for i in hot:
    if groups and i - groups[-1][1] <= 3: groups[-1][1] = i
    else: groups.append([i, i])
fixed = []
for a, b in groups:
    after = lv[b+1:b+26]
    if len(after) and after.min() < -90:          # digital silence right after: an end-of-clip artifact
        # start of burst: walk back while level stays high
        s = a
        while s > 0 and lv[s-1] > -30: s -= 1
        e = b + 1
        while e < n and lv[e] > -90: e += 1
        i0, i1 = s*H, e*H; f = int(0.015*sr)
        x[max(0,i0-f):i0] *= np.linspace(1, 0, min(f, i0))[:, None]; x[i0:i1] = 0
        fixed.append((round(s*0.01,2), round(e*0.01,2)))
sf.write(sys.argv[2], x, sr, subtype='PCM_24')
print(len(fixed), 'bursts removed:', fixed)
