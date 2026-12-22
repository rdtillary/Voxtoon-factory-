"""cover.jpg 1080x1920 for a factory reel: one rendered frame + the hook text from reel.yaml "cover:".
python engine/cover.py <reel dir> <work dir> [frame]
cover: { frame: 195, top: "SSB DAY 1, 2 PM:", big: "AADHE LADKE|GHAR WAPAS", sub: "PPDT ki asli galti?" }"""
import json, os, sys
import yaml
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

rd, wd = sys.argv[1], sys.argv[2]
y = yaml.safe_load(open(os.path.join(rd, "reel.yaml"), encoding="utf-8"))
P = json.load(open(os.path.join(wd, "plan.json"), encoding="utf-8"))
cv = y.get("cover") or {}
fr = int(sys.argv[3]) if len(sys.argv) > 3 else cv.get("frame")
if fr is None:  # a strong moment: the ticket stamp, else the first stamp, else the first shout, else 1/3 in
    st = [l["a"] + 30 for l in P["lines"] if l.get("stamp")]
    sh = [(l["a"] + l["b"]) // 2 for l in P["lines"] if "shout" in (l.get("act") or {}).values()]
    fr = P["ticketAt"] + 20 if P.get("ticketAt", -1) >= 0 else (st or sh or [P["total"] // 3])[0]
fr = max(0, min(P["total"] - 1, int(fr)))
src = os.path.join(rd, "cover.jpg")  # optional: a clean still for the cover (no caption on it)
if not os.path.exists(src): src = os.path.join(wd, "frames", f"f{fr:04d}.jpg")
if not os.path.exists(src):  # take it from the finished video
    import glob, subprocess
    mp4 = [m for m in glob.glob(os.path.join(wd, "out", "*.mp4"))][0]; src = os.path.join(wd, "out", "cover_src.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{fr / 30:.3f}", "-i", mp4, "-frames:v", "1", src], check=True)
im = Image.open(src).convert("RGB").resize((1080, 1920))
im = ImageEnhance.Contrast(im).enhance(1.08)
d = ImageDraw.Draw(im, "RGBA")
top = Image.new("RGBA", (1080, 680), (0, 0, 0, 0)); td = ImageDraw.Draw(top)
for yy in range(680): td.line([(0, yy), (1080, yy)], fill=(10, 14, 28, int(215 * (1 - yy / 680) ** 0.8)))
im.paste(top, (0, 0), top)
HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(HERE, "fonts", "InterDisplay-Black.otf")
def font(s): return ImageFont.truetype(K, s)
def fit(t, s, maxw=1000):
    while s > 40 and d.textlength(t, font=font(s)) > maxw: s -= 4
    return font(s)
def centred(text, yy, f, fill, stroke=10, sc=(10, 14, 28)):
    w = d.textlength(text, font=f); d.text(((1080 - w) / 2, yy), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
yy = 120
if cv.get("top"): centred(str(cv["top"]), yy, fit(str(cv["top"]), 84), (255, 255, 255)); yy += 115
for i, t in enumerate(str(cv.get("big") or y.get("title", "")).split("|")[:2]):
    centred(t, yy, fit(t, 128), [(255, 210, 58), (255, 74, 58)][i]); yy += 145
if cv.get("sub"):
    t = str(cv["sub"]); f = fit(t, 64, 920); w = d.textlength(t, font=f)
    d.rounded_rectangle([(1080 - w) / 2 - 40, 1700, (1080 + w) / 2 + 40, 1810], 50, fill=(255, 210, 58, 245))
    d.text(((1080 - w) / 2, 1714), t, font=f, fill=(20, 24, 40))
im.save(os.path.join(wd, "out", "cover.jpg"), quality=93); print("cover from frame", fr)
