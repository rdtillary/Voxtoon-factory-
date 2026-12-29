"""Clean cover pictures: one frame per reel with its own camera (heads below the title, no captions) -> reels/<reel>/cover.jpg
 python tools/collab/covers.py reel ...   (needs work/<reel> from prep.sh)"""
import os, re, shutil, subprocess, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reels import cam
CV = {"01-papa": (42, cam(0, -0.5, 1.9, 6, 4, y=1.24)), "02-wallet": (24, cam(0.05, 1.2, 2.1, 4, 1, y=1.42)), "03-aath-ladke": (40, [[[0, 2.0, 5.7], [0, 1.75, -0.4], 60]] * 2), "04-bag-check": (960, [[[0.05, 3.5, 2.05], [0.05, 0.0, -0.16], 47]] * 2),
      "05-papa-ne-mana": (76, cam(-0.42, -0.15, 1.95, 4, 1, y=1.45)), "06-ppdt": (60, None), "07-kal-raat": (27, cam(0, -0.5, 1.9, 6, 4, y=1.24)), "08-do-ladke": (700, None), "09-screened-out": (108, cam(-0.05, 0.25, 2.1, 5, 1, y=1.42)), "10-chauthi-baar": (45, cam(0, 0.15, 2.1, -4, 1, y=1.44))}
def one(r):
    f, c = CV[r[8:]]; w = f"work/{r}"; t = f"work/cover_{r}"; shutil.rmtree(t, ignore_errors=True); os.makedirs(t); shutil.copytree(w + "/web", t + "/web", symlinks=True); [shutil.copy(f"{w}/{x}", t) for x in ("render.mjs", "format.json", "plan.json")]
    P = json.load(open(w + "/plan.json")); sh = [b["shot"] for b in P["beats"] if b["a"] <= f][-1]; p = t + "/web/plan.js"; s = open(p, encoding="utf-8").read()
    if c: a, b = s.split("export const TEXTS = "); T = json.loads(b.strip().rstrip(";")); T["story"]["shots"][sh] = [T["story"]["shots"][sh][0], *c]; s = a + "export const TEXTS = " + json.dumps(T, ensure_ascii=False) + ";\n"
    open(p, "w", encoding="utf-8").write(s + "\nwindow.NOCAPS = 1;\n"); subprocess.run(["node", "render.mjs", "s", str(f)], cwd=t, check=True, capture_output=True, timeout=100)
    shutil.copy(f"{t}/s/f{f:04d}.jpg", f"reels/{r}/cover.jpg"); os.makedirs(w + "/out", exist_ok=True); subprocess.run([sys.executable, "engine/cover.py", f"reels/{r}", w], check=True); shutil.rmtree(t)
if __name__ == "__main__":
    for r in sys.argv[1:]: one(r)
