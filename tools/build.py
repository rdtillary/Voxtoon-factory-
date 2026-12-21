#!/usr/bin/env python3
"""Voxtoon reel factory: reel.yaml -> voice lines, plan, story, render folder.

  python tools/build.py lines  reels/<name> work/<name>     # vo_lines.json for the TTS
  python tools/build.py tts    reels/<name> work/<name>     # Gemini TTS per line, cached in cache/tts (keys: env GEMINI_API_KEYS)
  python tools/build.py voice  reels/<name> work/<name>     # join + tighten + tempo, remove the TTS end buzz -> vo.wav, timing.json
  python tools/build.py story  reels/<name> work/<name>     # web/ folder with plan.js, lips.js, story.js ready to render
  python tools/build.py all    reels/<name> work/<name>     # all of the above
"""
import hashlib, json, os, shutil, subprocess, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE = os.path.join(ROOT, "engine")
CACHE = os.path.join(ROOT, "cache", "tts")
MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")


def load(reel_dir):
    y = yaml.safe_load(open(os.path.join(reel_dir, "reel.yaml"), encoding="utf-8"))
    if not y or not y.get("lines"):
        sys.exit(f"{reel_dir}/reel.yaml has no lines")
    return y


def vo_lines(y):
    cast = y.get("cast") or {}
    out = []
    for i, l in enumerate(y["lines"]):
        who = l.get("who", "narrator")
        voice = l.get("voice") or (cast.get(who, {}) or {}).get("voice") or y.get("voice", "Sadaltager")
        d = {"id": f"L{i + 1:02d}", "text": str(l["say"]).strip(), "tags": l.get("tags", "") if os.environ.get("TTS_TAGS") == "1" else "", "voice": voice, "speaker": who}
        for k in ("gap", "maxgap"):
            if k in l:
                d[k] = l[k]
        out.append(d)
    return out


def line_hash(d):
    return hashlib.sha1(json.dumps([MODEL, d["voice"], d["tags"], d["text"]], ensure_ascii=False).encode()).hexdigest()[:16]


def cmd_lines(y, rd, wd):
    os.makedirs(wd, exist_ok=True)
    L = vo_lines(y)
    json.dump(L, open(os.path.join(wd, "vo_lines.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(L), "lines")
    return L


def cmd_tts(y, rd, wd):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import gemini_tts as G
    L = cmd_lines(y, rd, wd)
    os.makedirs(CACHE, exist_ok=True)
    od = os.path.join(wd, "vo_lines"); os.makedirs(od, exist_ok=True)
    own = os.path.join(rd, "voice")  # optional: your own recordings, voice/L03.wav replaces line 3
    ks, state, made = None, {"i": 0}, 0
    for d in L:
        dst = os.path.join(od, d["id"] + ".wav")
        mine = os.path.join(own, d["id"] + ".wav")
        if os.path.exists(mine):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mine, "-ac", "1", "-ar", "24000", dst], check=True); print(d["id"], "own recording"); continue
        c = os.path.join(CACHE, line_hash(d) + ".wav")
        if not os.path.exists(c):
            if ks is None:
                ks = G.keys()
                if not ks:
                    sys.exit("No Gemini keys: add the repo secret GEMINI_API_KEYS (comma separated)")
            print(f"{d['id']} ({d['voice']}) TTS ...", flush=True)
            try:
                pcm = G.trim(G.synth(d, MODEL, ks, state))
            except RuntimeError as e:
                print("TTS:", e, "- every key is at its limit, try later"); sys.exit(75)
            G.write(c, pcm); made += 1
        else:
            print(d["id"], "cached")
        shutil.copy(c, dst)
    print("TTS done,", made, "new lines")


def cmd_voice(y, rd, wd):
    T = os.path.join(ROOT, "tools")
    tempo = str(y.get("tempo", 1.12))
    subprocess.run([sys.executable, os.path.join(T, "vo_join.py"), os.path.join(wd, "vo_lines.json"), os.path.join(wd, "vo_lines"), os.path.join(wd, "vo_raw.wav"), os.path.join(wd, "timing.json"), "--tempo", tempo], check=True)
    subprocess.run([sys.executable, os.path.join(ROOT, "audio", "declick.py"), os.path.join(wd, "vo_raw.wav"), os.path.join(wd, "vo.wav")], check=True)
    hold = float(y.get("hold", 1.5))  # seconds of end card after the last word
    if hold > 0:
        import soundfile as sf, numpy as np
        v, sr = sf.read(os.path.join(wd, "vo.wav"), always_2d=True)
        v = np.concatenate([v, np.zeros((int(hold * sr), v.shape[1]))]); sf.write(os.path.join(wd, "vo.wav"), v, sr, subtype="PCM_24")
        tp = os.path.join(wd, "timing.json"); t = json.load(open(tp))
        total = int(np.ceil(len(v) / sr * 30)); t["lips"] += [0] * (total - t["total"]); t["spk"] += [""] * (total - t["total"]); t["total"] = total
        json.dump(t, open(tp, "w"), indent=0)


def plan(y, t):
    lines, total = [], t["total"]
    for i, (l, tl) in enumerate(zip(y["lines"], t["lines"])):
        nxt = t["lines"][i + 1]["a"] - 1 if i + 1 < len(t["lines"]) else total - 1
        stamp = dict(l.get("stamp") or {})
        board = l.get("board")
        d = {"a": tl["a"], "b": tl["b"], "b2": nxt, "who": l.get("who", "narrator"), "shot": l.get("shot", "gd_wide"), "mood": l.get("mood", "calm"),
             "act": l.get("act") or {}, "stamp": stamp, "timer": bool(l.get("timer")), "cut": bool(l.get("cut"))}
        if board:
            d["board"] = int(board)
        if l.get("watch"):
            d["watch"] = l["watch"]
        if l.get("piq"):
            d["piq"] = int(l["piq"])
        if l.get("screen"):
            d["screen"] = True
        if l.get("lect"):
            d["lect"] = int(l["lect"])
        lines.append(d)
    # board: a "board: 2" line shows line 1 at its start and line 2 halfway
    boards, cur = [], 0
    for d in lines:
        if d.get("board"):
            n = d["board"]
            for k in range(cur + 1, n + 1):
                frac = 0 if n - cur == 1 else (k - cur - 1) / (n - cur)
                boards.append([round(d["a"] + 4 + frac * (d["b"] - d["a"])), k])
            cur = max(cur, n)
    ticket = next((d["a"] + max(10, (d["b"] - d["a"]) * 3 // 4) for d in lines if "ticket" in d["stamp"]), -1)
    cast = {k: {"seat": v.get("seat"), "look": v.get("look", "a"), "bib": str(v.get("bib", "".join(c for c in k if c.isdigit()) or "0"))} for k, v in (y.get("cast") or {}).items() if k != "assessor"}
    # beats: a line's shot can be a list -> the line is split evenly between those shots
    beats = []
    for l, d in zip(y["lines"], lines):
        sh = l.get("shot", "gd_wide"); sh = sh if isinstance(sh, list) else [sh]
        n = len(sh); span = d["b2"] + 1 - d["a"]
        for k, x in enumerate(sh):
            beats.append({"a": d["a"] + round(k * span / n), "b": d["a"] + round((k + 1) * span / n) - 1, "shot": x})
        d["shot"] = sh[0]
    beats[0]["a"] = 0
    tb = next((bt for bt in beats if bt["shot"] == "ticket"), None)
    if tb and ticket >= 0:
        ticket = min(tb["b"] - 10, tb["a"] + 14)
    return {"total": total, "lines": lines, "beats": beats, "boards": boards, "ticketAt": ticket, "cast": cast, "clock": y.get("clock", 2)}


def cmd_story(y, rd, wd):
    t = json.load(open(os.path.join(wd, "timing.json")))
    if len(t["lines"]) != len(y["lines"]):
        sys.exit("timing.json does not match reel.yaml: run the voice step again")
    web = os.path.join(wd, "web")
    if os.path.exists(web):
        keep = os.path.join(web, "node_modules")
        for f in os.listdir(web):
            if f != "node_modules":
                p = os.path.join(web, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    shutil.copytree(os.path.join(ENGINE, "web"), web, dirs_exist_ok=True)
    for f in ("render.mjs", "sheet.py"):
        shutil.copy(os.path.join(ENGINE, f), wd)
    json.dump({"w": 1080, "h": 1920}, open(os.path.join(wd, "format.json"), "w"))
    pic = next((os.path.join(rd, p) for p in ("picture.jpg", "picture.png") if os.path.exists(os.path.join(rd, p))), None)
    if pic:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-q:v", "3", os.path.join(web, "ppdt.jpg")], check=True)
    P = plan(y, t)
    sd = os.path.join(rd, "screen")  # optional phone screen recording as frames screen/s001.jpg ... (10 fps), shown on the LED screen
    P["screenN"] = 0
    if os.path.isdir(sd):
        fr = sorted(f for f in os.listdir(sd) if f.endswith(".jpg"))
        os.makedirs(os.path.join(web, "screen"), exist_ok=True)
        for i, f in enumerate(fr):
            shutil.copy(os.path.join(sd, f), os.path.join(web, "screen", f"s{i + 1:03d}.jpg"))
        P["screenN"] = len(fr)
    json.dump(P, open(os.path.join(wd, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(web, "plan.js"), "w", encoding="utf-8").write(
        "export const PLAN = " + json.dumps(P, ensure_ascii=False) + ";\nexport const TEXTS = " + json.dumps(y.get("texts") or {}, ensure_ascii=False) + ";\n")
    open(os.path.join(web, "lips.js"), "w").write("export const LIPS = " + json.dumps(t["lips"]) + ";\n")
    head = open(os.path.join(web, "_head.txt"), encoding="utf-8-sig").read().split("\n")
    imports = """// VOXTOON REEL FACTORY story: engine head + factory_body.js + tail, built by tools/build.py
import { clamp, lin, smooth, smoother, back, lerp, add3, camKeys, kick, blinkAt, idle, q, catmull } from "./motion.js";
import { LIPS } from "./lips.js";
import { PLAN } from "./plan.js";
import { GD_OTHERS, TRAVEL, HERO_TRAVEL, ASSESSOR, CAND_BASE, withBib, IO, GTO, PRESIDENT, PSYCH, TECHO, MOTHER, FATHER } from "./ssb_cast.js";
import { GD, GD_SEATS, DESKS, SCREEN, ENDSCR, ASSESSOR_AT, BOARD, TICKET_AT, IODOOR, IO_AT, HERO_AT, IODESK, PIQ_AT, GTO_C, GTO_OFF, GTO_SPOTS, OBST, CONFDOOR, BOARD_SEATS, CONF_HERO, HOME_MOM, HOME_DAD, HOME_HERO, PODIUM, STAGE_Y } from "./sets_ssb.js";
import { EXTRAS } from "./cast9.js";
"""
    rest = "\n".join(head[8:]).replace("export const FPS = 30, TOTAL = 2676;", f"export const FPS = 30, TOTAL = {t['total']};")
    assert f"TOTAL = {t['total']}" in rest
    body = open(os.path.join(web, "factory_body.js"), encoding="utf-8").read()
    open(os.path.join(web, "story.js"), "w", encoding="utf-8").write(imports + rest + "\n" + body + "\n" + open(os.path.join(web, "_tail.txt"), encoding="utf-8-sig").read())
    print("story.js built,", t["total"], "frames,", round(t["total"] / 30, 1), "s")


if __name__ == "__main__":
    step, rd, wd = sys.argv[1], sys.argv[2], sys.argv[3]
    y = load(rd)
    steps = {"lines": [cmd_lines], "tts": [cmd_tts], "voice": [cmd_voice], "story": [cmd_story], "all": [cmd_tts, cmd_voice, cmd_story]}[step]
    for s in steps:
        s(y, rd, wd)
