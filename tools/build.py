#!/usr/bin/env python3
"""Voxtoon reel factory: reel.yaml -> voice lines, plan, story, render folder.

  python tools/build.py lines  reels/<name> work/<name>     # vo_lines.json for the TTS
  python tools/build.py tts    reels/<name> work/<name>     # Gemini TTS per line, cached in cache/tts (keys: env GEMINI_API_KEYS)
  python tools/build.py voice  reels/<name> work/<name>     # join + tighten + tempo, remove the TTS end buzz -> vo.wav, timing.json
  python tools/build.py story  reels/<name> work/<name>     # web/ folder with plan.js, lips.js, story.js ready to render
  python tools/build.py all    reels/<name> work/<name>     # all of the above
"""
import hashlib, urllib.error, json, os, re, shutil, subprocess, sys
import yaml
from hinglish import deva  # English words spelled in Devanagari so the voice keeps one Indian accent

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
        d = {"id": f"L{i + 1:02d}", "text": deva(str(l["say"]).strip()), "tags": l.get("tags", "") if os.environ.get("TTS_TAGS") == "1" else "", "voice": voice, "speaker": who}
        for k in ("gap", "maxgap"):
            if k in l:
                d[k] = l[k]
        out.append(d)
    return out


# fallback voice models: each has its own daily quota, and a retired model (HTTP 404) is skipped
MODELS = [m.strip() for m in os.environ.get("TTS_MODELS", MODEL + ",gemini-3.8-flash-lite-tts").split(",") if m.strip()]


def line_hash(d, model=MODEL):
    return hashlib.sha1(json.dumps([model, d["voice"], d["tags"], d["text"]], ensure_ascii=False).encode()).hexdigest()[:16]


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
    ks, state, made, dead = None, {"i": 0}, 0, set()
    for d in L:
        dst = os.path.join(od, d["id"] + ".wav")
        mine = os.path.join(own, d["id"] + ".wav")
        if os.path.exists(mine):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mine, "-ac", "1", "-ar", "24000", dst], check=True); print(d["id"], "own recording"); continue
        c = next((x for x in (os.path.join(CACHE, line_hash(d, m) + ".wav") for m in MODELS) if os.path.exists(x)), None)
        if not c:
            if ks is None:
                ks = G.keys()
                if not ks:
                    sys.exit("No Gemini keys: add the repo secret GEMINI_API_KEYS (comma separated)")
            print(f"{d['id']} ({d['voice']}) TTS ...", flush=True)
            pcm = None
            while models_left := [m for m in MODELS if m not in dead]:
                m = models_left[0]
                try:
                    pcm = G.trim(G.synth(d, m, ks, state)); break
                except RuntimeError as e:
                    print(f"TTS {m}:", e, "- trying the next voice model"); dead.add(m); state["i"] = 0
                except urllib.error.HTTPError as e:
                    print(f"TTS {m}: HTTP {e.code} - trying the next voice model"); dead.add(m); state["i"] = 0
            if pcm is None:
                print("TTS: every key of every voice model is at its limit, try later"); sys.exit(75)
            c = os.path.join(CACHE, line_hash(d, m) + ".wav")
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


def is_pro(y):
    """a reel whose every shot is iop_* plays in the realistic IO room (io_pro.js + factory_pro.js)"""
    shots = [x for l in y["lines"] for x in (l.get("shot") if isinstance(l.get("shot"), list) else [l.get("shot", "")])]
    return all(str(x).startswith("iop_") for x in shots)


STORY = ("trn_", "psy_", "stn_", "hall_", "std_", "duel_", "cs_")
STORY_CAP_Y = {"trn_siddh": 1420, "trn_rd": 1420, "hall_rd": 1420, "trn_hero": 1560, "psy_sheet": 1640, "trn_phone": 1640, "hall_clock": 1590, "hall_wide": 1440, "std_both": 400, "std_aarav": 1500, "std_kabir": 1500, "std_phone": 1790, "duel_wide": 1650, "duel_low": 1650, "duel_scr": 1650, "duel_aarav": 1500, "duel_kabir": 1330, "duel_copies": 1600, "duel_copya": 1720, "duel_copyb": 1720}


def is_story(y):
    """a reel whose every shot is a story shot plays in the train / office / station / hall sets (story_sets.js + factory_story.js)"""
    shots = [x for l in y["lines"] for x in (l.get("shot") if isinstance(l.get("shot"), list) else [l.get("shot", "")])]
    return all(str(x).startswith(STORY) for x in shots)


def marks(spec, d, default=0.0, sep=","):
    """'ask, doubt@0.6' -> [[frame, 'ask'], [frame, 'doubt']]; @ is the moment inside the spoken line (0 start, 1 last word, 1.2 = in the pause after it)"""
    out = []
    for x in str(spec).split(sep):
        n, _, at = x.strip().partition("@")
        if n:
            out.append([round(d["a"] + float(at or default) * (d["b"] - d["a"])), n.strip()])
    return out


def pro_plan(y, lines):
    """tracks of the pro room: faces, hands, gaze, prop cues, extra sounds, captions"""
    tr, cues, snd, caps, snd_o = {}, [], [], [], []
    for l, d in zip(y["lines"], lines):
        for key, name in (("face", "face"), ("hands", "hand"), ("gaze", "gaze")):
            for who, spec in (l.get(key) or {}).items():
                tr.setdefault(name + str(who)[0].upper() + str(who)[1:], []).extend(marks(spec, d))
        cues += marks(l["cue"], d) if l.get("cue") else []
        for f, n in marks(re.sub(r"@([\d.-]+):(-?\d+)", r":\2@\1", l["sfx"]), d) if l.get("sfx") else []:
            n, _, db = n.partition(":"); snd.append([f, n, float(db or -8)])
        parts = marks(l["cap"], d, sep="|") if l.get("cap") else []
        for i, (f, txt) in enumerate(parts):
            caps.append({"a": f, "b": parts[i + 1][0] if i + 1 < len(parts) else d["b"] + min(6, max(2, d["b2"] - d["b"])), "t": txt.lstrip("!").strip(), "big": txt.startswith("!"), **({"y": 1500} if str(d["shot"]) in ("iop_phone", "iop_board") else {})})
        for o in l.get("over") or []:  # overlays on the picture: ring / chip / tag / stamp, from / to = moments of the line
            a, b = (round(d["a"] + float(o.get(k, v)) * (d["b"] - d["a"])) for k, v in (("from", 0), ("to", 1))); snd_o.append({**{k: v for k, v in o.items() if k not in ("from", "to")}, "a": a, "b": min(b, d["b2"] + 1) if not o.get("long") else b})  # these two shots need the middle of the frame for their own text
    for k in tr:
        tr[k].sort(key=lambda x: x[0])
        if not is_story(y): tr[k][0][0] = min(0, tr[k][0][0])
    return {"tracks": tr, "cues": cues, "sfx": snd, "caps": caps, "over": snd_o}


def mouth(wav, lines, total):
    """lip sync for the 3D cast: per frame [opening 0..1, width -1..1, speaker], from loudness and brightness of the voice"""
    import numpy as np, soundfile as sf
    v, sr = sf.read(wav, always_2d=True); v = v.mean(1); n = int(sr / 30); win = np.hanning(2 * n); fr = np.fft.rfftfreq(2 * n, 1 / sr)
    lo, hi = (fr > 250) & (fr < 1000), (fr > 1700) & (fr < 3600)
    pad = np.concatenate([np.zeros(n), v, np.zeros(3 * n)]); E, W = np.zeros(total + 1), np.zeros(total + 1)
    for i in range(total):
        c = int((i + 0.5) * sr / 30) + n; x = pad[c - n:c + n]
        if len(x) < 2 * n: break
        E[i] = np.sqrt(np.mean((x * win) ** 2)); S = np.abs(np.fft.rfft(x * win)) ** 2; W[i] = np.log10((S[hi].sum() + 1e-9) / (S[lo].sum() + 1e-9))
    out = [[0, 0, ""] for _ in range(total)]
    for l in lines:
        if l["who"] == "narrator": continue
        a, b = l["a"], min(total, l["b"] + 2); e = E[a:b]; ref = max(1e-4, np.percentile(e, 90)); o = np.clip(e / ref, 0, 1.15) ** 0.8; o[o < 0.13] = 0
        w = np.clip((W[a:b] - np.median(W[a:b])) * 0.9, -1, 1) * np.clip(o * 3, 0, 1)
        k = np.array([0.2, 0.6, 0.2]); o = np.convolve(np.pad(o, 1), k, "valid"); w = np.convolve(np.pad(w, 1), k, "valid")
        for i in range(b - a): out[a + i] = [round(float(min(1, o[i] * 0.8)), 3), round(float(w[i]) * 0.7, 3), l["who"]]
    return out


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
        if l.get("music"):
            d["music"] = l["music"]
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
        if any("@" in str(x) for x in sh):  # "iop_board@0.3" = this shot starts 30% into the spoken line
            at = [(f, nm) for x in sh for f, nm in marks(x, d)]
            for k, (f, nm) in enumerate(at):
                beats.append({"a": f, "b": (at[k + 1][0] if k + 1 < n else d["b2"] + 1) - 1, "shot": nm})
            d["shot"] = at[0][1]; continue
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
    story = is_story(y); pro = is_pro(y) or story
    if pro:
        P.update(pro_plan(y, P["lines"]))
        if story:  # captions keep clear of the text inside these shots
            for c in P["caps"]:
                sh = next((b["shot"] for b in reversed(P["beats"]) if b["a"] <= c["a"] + 3), "")
                cy = {**STORY_CAP_Y, **((y.get("texts") or {}).get("story") or {}).get("capY", {})}
                if sh in cy: c["y"] = cy[sh]
            if any(str(b["shot"]).startswith("cs_") for b in P["beats"]):
                P["capY"] = cy
                for c in P["caps"]: c.pop("y", None)
            if y.get("whoosh"): P["whoosh"] = y["whoosh"]
            if y.get("paid"): P["paid"] = round(P["total"] * float(y["paid"]))
        P["pro"] = True; P["story"] = story; P["mouth"] = mouth(os.path.join(wd, "vo.wav"), P["lines"], P["total"])
    json.dump(P, open(os.path.join(wd, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(web, "plan.js"), "w", encoding="utf-8").write(
        "export const PLAN = " + json.dumps(P, ensure_ascii=False) + ";\nexport const TEXTS = " + json.dumps(y.get("texts") or {}, ensure_ascii=False) + ";\n")
    open(os.path.join(web, "lips.js"), "w").write("export const LIPS = " + json.dumps(t["lips"]) + ";\n")
    head = open(os.path.join(web, "_head.txt"), encoding="utf-8-sig").read().split("\n")
    imports = """// VOXTOON REEL FACTORY story: engine head + factory_body.js + tail, built by tools/build.py
import { clamp, lin, smooth, smoother, back, lerp, add3, camKeys, kick, blinkAt, idle, q, catmull } from "./motion.js";
import { LIPS } from "./lips.js";
import { PLAN, TEXTS } from "./plan.js";
import { GD_OTHERS, TRAVEL, HERO_TRAVEL, ASSESSOR, CAND_BASE, withBib, IO, GTO, PRESIDENT, PSYCH, TECHO, MOTHER, FATHER } from "./ssb_cast.js";
import { GD, GD_SEATS, DESKS, SCREEN, ENDSCR, ASSESSOR_AT, BOARD, TICKET_AT, IODOOR, IO_AT, HERO_AT, IODESK, PIQ_AT, GTO_C, GTO_OFF, GTO_SPOTS, OBST, CONFDOOR, BOARD_SEATS, CONF_HERO, HOME_MOM, HOME_DAD, HOME_HERO, PODIUM, STAGE_Y } from "./sets_ssb.js";
import { EXTRAS } from "./cast9.js";
"""
    rest = "\n".join(head[8:]).replace("export const FPS = 30, TOTAL = 2676;", f"export const FPS = 30, TOTAL = {t['total']};")
    assert f"TOTAL = {t['total']}" in rest
    if pro:
        imports += 'import { ZERO, FACES } from "./cast3d.js";\n' + ('import { SETX } from "./story_sets.js";\n' if story else 'import { IOP, IOP_X } from "./io_pro.js";\n')
    body = open(os.path.join(web, "factory_story.js" if story else "factory_pro.js" if pro else "factory_body.js"), encoding="utf-8").read()
    open(os.path.join(web, "story.js"), "w", encoding="utf-8").write(imports + rest + "\n" + body + "\n" + open(os.path.join(web, "_tail.txt"), encoding="utf-8-sig").read())
    print("story.js built,", t["total"], "frames,", round(t["total"] / 30, 1), "s")


if __name__ == "__main__":
    step, rd, wd = sys.argv[1], sys.argv[2], sys.argv[3]
    y = load(rd)
    steps = {"lines": [cmd_lines], "tts": [cmd_tts], "voice": [cmd_voice], "story": [cmd_story], "all": [cmd_tts, cmd_voice, cmd_story]}[step]
    for s in steps:
        s(y, rd, wd)
