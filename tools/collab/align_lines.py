"""Time every "|" phrase of the collab lines in the joined voice (work/<reel>/vo.wav) -> tools/collab/align.json
  python tools/collab/align_lines.py MODEL_DIR [reel ...]     (forced alignment, same method as blender/army/align.py)
Prints a line whose sound does not match its text (ok < 0.55): listen to it or record it again."""
import json, os, re, sys
import numpy as np, soundfile as sf, onnxruntime as ort
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from scripts import R; from hinglish import deva
M = sys.argv[1]; OUT = os.path.join(HERE, "align.json"); AL = json.load(open(OUT)) if os.path.exists(OUT) else {}
tok = {}
for l in open(M + "/tokens.txt", encoding="utf8"): a, b = l.rstrip("\n").rsplit(" ", 1); tok[a] = int(b)
URDU = {'क':'ک','ख':'ک','ग':'گ','घ':'گ','च':'چ','छ':'چ','ज':'جزذظض','झ':'ج','ट':'ٹ','ठ':'ٹ','ड':'ڈڑ','ढ':'ڈڑ','त':'تط','थ':'ت','द':'د','ध':'د','न':'ن','ण':'ن','प':'پ','फ':'پف','ब':'ب','भ':'ب','म':'م','य':'یئ','र':'ر','ल':'ل','व':'و','श':'ش','ष':'ش','स':'سصث','ह':'ہحھه','ा':'اآع','आ':'آا','अ':'اع','ी':'ی','ई':'یئ','इ':'ای','े':'ےی','ए':'اے','ै':'ےی','ऐ':'ا','ो':'و','ओ':'او','ौ':'و','औ':'ا','ू':'و','उ':'ا','ऊ':'او','ं':'ںن','ँ':'ں'}
so = ort.SessionOptions(); so.intra_op_num_threads = os.cpu_count(); net = ort.InferenceSession(M + "/model.int8.onnx", so)
def align(x, sr, phrases):
    T, own = [], []
    for i, p in enumerate(phrases):
        for w in re.sub(r"[।,.!?…\-—:;\"']", " ", deva(p)).split():
            for c in w:
                if c in tok: T.append(tok[c]); own.append(i)
            if " " in tok: T.append(tok[" "]); own.append(-1)
    if own[-1] < 0: T, own = T[:-1], own[:-1]
    n = int(len(x) / sr * 16000); y = np.interp(np.arange(n) / 16000, np.arange(len(x)) / sr, np.convolve(x, np.ones(2) / 2, "same")).astype(np.float32); y = np.r_[np.zeros(4800, np.float32), y, np.zeros(4800, np.float32)]
    c = (y - y.mean()) / (y.std() + 1e-7); r = net.run(None, {net.get_inputs()[0].name: c[None]})[0][0]; r = r - r.max(1, keepdims=True); r = np.exp(r - np.log(np.exp(r).sum(1, keepdims=True))); Q = r.copy()
    z = Q.argmax(1); inv = {v: k for k, v in tok.items()}; heard = "".join(inv.get(int(t), "") for j, t in enumerate(z) if t != 0 and (j == 0 or z[j - 1] != t))
    for h, u in URDU.items():
        if h in tok: r[:, tok[h]] = Q[:, tok[h]] + sum(Q[:, tok[q]] for q in u if q in tok)
    LP = np.log(r + 1e-9); any_ = np.log(1 - Q[:, 0] - (Q[:, tok[" "]] if " " in tok else 0) + 1e-9); N = len(LP); st = [0]
    for t in T: st += [t, 0]
    st = np.array(st); K = len(st); D = np.full(K, -1e18); D[0] = LP[0, 0]; D[1] = LP[0, st[1]]; B = np.zeros((N, K), np.int8); can = np.zeros(K, bool); can[3::2] = st[3::2] != st[1:-2:2]
    for i in range(1, N):
        b = np.r_[-1e18, D[:-1]]; q = np.where(can, np.r_[-1e18, -1e18, D[:-2]], -1e18); A = np.stack([D, b, q]); B[i] = A.argmax(0); D = A.max(0) + LP[i, st]
    k = K - 1 if D[-1] > D[-2] else K - 2; path = np.zeros(N, int)
    for i in range(N - 1, -1, -1): path[i] = k; k -= int(B[i, k])
    tm, sc = [], []
    for j in range(len(T)): q = np.where(path == 2 * j + 1)[0]; tm.append((q[0] * .02 - .3, (q[-1] + 1) * .02 - .3)); sc.append(min(1, np.exp((LP[q, T[j]] - any_[q]).max())))
    own = np.array(own); return [max(0, tm[int(np.where(own == i)[0][0])][0]) for i in range(len(phrases))], [round(float(np.mean(np.array(sc)[own == i])), 2) for i in range(len(phrases))], heard
if __name__ == "__main__":
    for reel in sys.argv[2:] or R:
        wd = f"work/{reel}"
        if not os.path.exists(wd + "/timing.json"): print(reel, "no voice yet"); continue
        x, sr = sf.read(wd + "/vo.wav", always_2d=True); x = x.mean(1); t = json.load(open(wd + "/timing.json")); AL[reel] = {}
        for i, (l, tl) in enumerate(zip(R[reel], t["lines"])):
            a, b = tl["a"] / 30, tl["b"] / 30; s = x[int(a * sr):int((b + 0.1) * sr)]; ph = [p.strip() for p in l[1].split("|")]; at, ok, heard = align(s, sr, ph)
            at[0] = 0; AL[reel][f"L{i + 1:02d}"] = {"at": [round(q / (b - a), 4) for q in at], "sec": round(b - a, 3), "ok": ok}
            print(("!! " if min(ok) < .5 or np.mean(ok) < .6 else "   ") + f"{reel[8:]} L{i + 1:02d} {b - a:5.2f}s ok {np.mean(ok):.2f} {ok}" + (f"\n      heard: {heard}" if min(ok) < .5 or np.mean(ok) < .6 else ""))
        print(reel, round(t["total"] / 30, 1), "s")
    json.dump(AL, open(OUT, "w"), indent=0)
