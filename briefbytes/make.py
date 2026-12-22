#!/usr/bin/env python3
"""reel.yaml -> finished Brief Bytes reel. Usage: python briefbytes/make.py briefbytes/videos/<name> [--stills]"""
import json, os, subprocess, sys
import yaml
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rd = sys.argv[1].rstrip("/"); name = os.path.basename(rd); W = os.path.join(ROOT, "work", "bb-" + name); O = os.path.join(W, "out"); os.makedirs(O, exist_ok=True)
stills = "--stills" in sys.argv
for step in (["voice"] if stills else ["tts", "voice"]):
    rc = subprocess.run([sys.executable, f"{ROOT}/tools/build.py", step, rd, W]).returncode
    if rc: sys.exit(rc)
y = yaml.safe_load(open(f"{rd}/reel.yaml", encoding="utf-8")); t = json.load(open(f"{W}/timing.json"))
assert len(t["lines"]) == len(y["lines"])
P = {"total": t["total"], "rounds": y["rounds"], "title": y.get("head", ["SAVE", "DELETE?", "ya"]), "cards": y["cards"], "lines": [{**{k: v for k, v in l.items() if k != "say"}, "a": m["a"], "b": m["b"]} for l, m in zip(y["lines"], t["lines"])]}
json.dump(P, open(f"{W}/plan.json", "w"), ensure_ascii=False)
subprocess.run([sys.executable, f"{HERE}/audio.py", W], check=True)
print(f"{P['total'] / 30:.1f} s", flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920}); g.goto("file://" + HERE + "/page.html"); g.evaluate("p=>init(p)", P)
    v = [l for l in P["lines"] if l.get("verdict")]
    if stills:
        fs = [0, 12, P["lines"][1]["b"] + 14, v[0]["a"] + 3, v[0]["a"] + 34, v[1]["a"] - 12, v[1]["a"] + 34, v[2]["a"] - 20, v[2]["a"] + 40, v[-1]["a"] - 12, v[-1]["a"] + 36, P["total"] - 20]
        for i, f in enumerate(fs): g.evaluate("f=>seek(f)", f); g.screenshot(path=f"{W}/s{i:02d}.jpg", type="jpeg", quality=80)
    else:
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-i", f"{W}/audio.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", f"{O}/{name}.mp4"], stdin=subprocess.PIPE)
        for f in range(P["total"]): g.evaluate("f=>seek(f)", f); ff.stdin.write(g.screenshot(type="jpeg", quality=93))
        ff.stdin.close(); assert ff.wait() == 0
        g.evaluate("f=>seek(f)", v[0]["a"] - 8); g.screenshot(path=f"{O}/cover.jpg", type="jpeg", quality=92)
    b.close()
open(f"{O}/caption.txt", "w", encoding="utf-8").write(y["caption"].strip() + "\n")
