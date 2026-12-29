#!/usr/bin/env python3
"""Reel factory sound: music (scrap-style instruments) follows each line's mood; SFX (sound-effects skill masters) are cued
from the plan (shots, stamps, board, timer, chaos, shouts). Then mixes with the voice.
usage: factory_audio.py <work dir>     (needs work/plan.json, work/vo.wav) -> work/out/mix.wav, work/out/final_audio.wav"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dsp import SR, ns, rng, pan, place, fades, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, brush, vibes
from audio9 import voice_len, HOPE, SAD, CUR

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0
MASTERS = os.path.join(HERE, "masters")

KIND = {"sad": "sad", "tense": "cur", "calm": "cur", "chaos": "chaos", "shock": "stop", "hope": "hope", "happy": "groove"}


def kind_of(l, last):
    if l.get("music"):
        return l["music"]
    if last or str(l["shot"]).startswith("end_screen"):
        return "groove"
    m = str(l.get("mood", "calm"))
    if m.startswith("watch"):
        return "hope"
    if any(v == "shout" for v in (l.get("act") or {}).values()):
        return "chaos"
    return KIND.get(m, "cur")


def music(N, P):
    r = rng(5101); out = np.zeros((2, N))
    def pads(a, b, chords, lv, warm=900):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4
    def pulse(a, b, note, lv, step_=0.5):
        t = F(a)
        while t < F(b) - 0.1: place(out, pan(pluck(m2f(note), 0.7, r, dur=0.4, bright=0.2, pos=0.3), 0), t, lv); t += B * step_
    def mel(a, b, notes, lv, inst="box", sh=0, every=4):
        j = 0
        while F(a) + j * B * every < F(b) - 0.4:
            for (x, d, m) in notes:
                ts = F(a) + j * B * every + x * B
                if ts >= F(b) - 0.1: continue
                fn = {"box": lambda f: musicbox(f, 0.5, r, 1.4), "glock": lambda f: glock(f, 0.5, r, 1.0), "vibes": lambda f: vibes(f, 0.5, r, 1.4)}[inst]
                place(out, pan(fn(m2f(m + sh)), 0.15), ts, lv)
            j += 1
    def jig(a, b, chords, lv, bright=0.7):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 1, 2, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.35, bright=bright, pos=0.15), -0.3 + 0.6 * (i % 2)), t, 0.28 * lv)
            if i % 6 == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.6, bright=0.3, pos=0.25), 0), t, 0.45 * lv)
            t += B / 3 * 2; i += 1
    def brushes(a, b, lv):
        t, i = F(a), 0
        while t < F(b) - 0.05: place(out, pan(brush(0.5, r, 0.25), 0.2 * (i % 2 * 2 - 1)), t, lv * (1.0 if i % 2 else 0.6)); t += B / 2; i += 1
    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    gl = lambda fr, n=84, lv=0.2: place(out, pan(glock(m2f(n), 0.6, r, 1.0), 0.2), F(fr), lv)
    Am = [45, 52, 57, 60]; Fm = [41, 48, 53, 57]; Dm = [50, 53, 57, 62]; E7 = [40, 47, 52, 56]
    C_ = [48, 55, 60, 64]; G_ = [43, 50, 55, 59]; F_ = [41, 48, 53, 57]
    L = P["lines"]; total = P["total"]
    secs = []  # merge lines with the same music kind
    for i, l in enumerate(L):
        k = kind_of(l, i == len(L) - 1)
        a = 0 if i == 0 else l["a"] - 3
        b = total if i == len(L) - 1 else L[i + 1]["a"] - 3
        if secs and secs[-1][0] == k: secs[-1][2] = b
        else: secs.append([k, a, b])
    gate = np.ones(N)
    for k, a, b in secs:
        if k == "sad": pads(a, b, [Am, Fm, Dm, E7], 0.36, warm=700); mel(a + 10, b - 5, SAD, 0.05, "box", -12, every=6)
        elif k == "cur": pads(a, b, [Am, Dm, Fm, E7], 0.32, warm=900); pulse(a, b, 45, 0.16); mel(a + 10, b - 5, CUR, 0.04, "vibes")
        elif k == "chaos": pads(a, b, [Dm, E7, Am, E7], 0.36, warm=1200); pulse(a, b, 45, 0.22, 0.25); brushes(a, b, 0.05)
        elif k == "stop":  # dead stop on the punch, then a low sad bed
            hit(a + 6, 31, 0.45); gate[ns(F(a)):ns(F(a + 6))] = 0.0; pads(a + 14, b, [Am], 0.3, warm=600)
        elif k == "hope": pads(a, b, [C_, G_, Am, F_], 0.36, warm=1200); mel(a + 10, b - 5, HOPE, 0.045, "glock", every=6); gl(a + 4, 88, 0.2)
        elif k == "groove":
            pads(a, b, [C_, F_, G_, C_], 0.4, warm=1400); jig(a, b - 20, [C_, F_, G_, C_], 0.8); brushes(a, b - 20, 0.06)
    # button on the end card's last word
    eb = total - 60
    place(out, pad([m2f(x) for x in [48, 55, 64, 67]], 1.4, 0.06, r, att=0.03, rel=1.0, warm=1300), F(eb), 0.6); hit(eb, 36, 0.3); gl(eb, 84, 0.25); gl(eb + 4, 91, 0.2)
    for fr in [s for s in stamp_frames(P) if s[1] == "in"]: gl(fr[0], 91, 0.22)
    if P.get("ticketAt", -1) >= 0: hit(P["ticketAt"], 33, 0.35)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    k = ns(0.04); gate = np.convolve(gate, np.ones(k) / k, "same")
    return fades(out * gate[None, :], 0.0, 0.4)


def stamp_frames(P):
    out = []
    for l in P["lines"]:
        for who, kind in (l.get("stamp") or {}).items():
            if who != "ticket": out.append((l["a"] + 8, "in" if kind == "in" else "out"))
    return out


_cache = {}
def S(name, v=1):
    key = (name, v)
    if key not in _cache:
        f = os.path.join(MASTERS, f"{name}_{v:02d}.wav")
        if not os.path.exists(f): f = os.path.join(MASTERS, f"{name}_01.wav")
        x, sr = sf.read(f, always_2d=True); assert sr == SR, sr
        _cache[key] = x.T.astype(np.float64)
    return _cache[key]


def sfx(N, P):
    out = np.zeros((2, N)); n = {}
    def Pl(name, fr, db, pn=0.0, v=None):
        if fr < 0 or F(fr) * SR >= N: return
        if v is None:
            n[name] = n.get(name, 0) + 1; cnt = len([x for x in os.listdir(MASTERS) if x.startswith(name + "_")]) or 1; v = (n[name] - 1) % cnt + 1
        x = S(name, v); x = pan(x[0], pn) if x.shape[0] == 1 else x
        place(out, x, F(fr), 10 ** (db / 20))
    L, beats, total = P["lines"], P["beats"], P["total"]
    station = lambda s: str(s).startswith(("station", "ticket", "gate"))
    for fr, name, db in P.get("sfx", []): Pl(name, fr, db)  # own cues of the reel (yaml "sfx:")
    pro = bool(P.get("pro"))
    # whooshes on every shot change (long when the drone changes place)
    for i in range(1, len(beats)):
        if P.get("whoosh") == "own": break  # the reel places its own soft "air" cues
        if beats[i]["shot"] == beats[i - 1]["shot"]: continue
        far = station(beats[i]["shot"]) != station(beats[i - 1]["shot"])
        Pl("whoosh_long" if far else "whoosh_short", beats[i]["a"] - (12 if pro else 6), -8 if far else -18 if pro else -11)  # pro room: soft, the camera moves in the pauses
    # station ambience while we are at the station
    st_beats = [b for b in beats if station(b["shot"])]
    if st_beats:
        e = max(b["b"] for b in st_beats)
        Pl("birds", st_beats[0]["a"], -20, v=1); Pl("murmur_m1", st_beats[0]["a"], -24, -0.4)
        if e > 120: Pl("birds", st_beats[0]["a"] + 120, -22, v=2); Pl("murmur_m3", st_beats[0]["a"] + 60, -25, 0.4)
        if beats[0]["shot"] and station(beats[0]["shot"]): Pl("train_horn", 6, -12); Pl("train_pass", 20, -12)
    for b in beats:
        if b["shot"] == "station_clock":
            for i, fr in enumerate(range(b["a"] + 4, b["b"], 15)): Pl("clock_tick" if i % 2 == 0 else "clock_tock", fr, -8)
        if b["shot"] == "station_crowd":
            for fr in range(b["a"], b["b"], 14): Pl("step", fr, -14, 0.2)
    if P.get("ticketAt", -1) >= 0:
        t = P["ticketAt"]; Pl("stamp", t, 0); Pl("paper_slap", t + 2, -10); Pl("heartbeat", t + 24, -6); Pl("heartbeat", t + 46, -8)
    prev_loud = False
    for i, l in enumerate(L):
        acts = list((l.get("act") or {}).values()); a, b = l["a"], l["b2"]
        if l.get("timer"):
            for fr in range(a + 6, b, 8): Pl("clock_tick", fr, -14)
        if l.get("mood") == "chaos":  # five voices over each other
            for name, db, pn, d in (("gd_c7", -6, 0.1, 0), ("gd_m1", -10, -0.6, 12), ("gd_m2", -10, 0.6, 27), ("gd_m3", -13, -0.3, 6), ("gd_m4", -11, 0.35, 39)):
                x = S(name); Ln = min(x.shape[1], int((F(b) - F(a + d)) * SR))
                if Ln <= SR // 4: continue
                y = x[:, :Ln].copy(); k = int(0.25 * SR); y[:, -k:] *= np.linspace(1, 0, k)
                place(out, pan(y[0], pn), F(a + d), 10 ** (db / 20))
        if "shout" in acts: Pl("table_slam", a, -4); Pl("thunk", a + 6, -8)
        if "scared" in acts: Pl("heartbeat", a + 18, -6); Pl("heartbeat", a + 40, -6)
        if pro: continue
        if l.get("mood") == "shock" and prev_loud and "shout" not in acts: Pl("record_scratch", a - 8, -3)
        if "happy" in acts or l.get("mood") == "hope": Pl("sparkle", a + 4, -12)
        prev_loud = l.get("mood") == "chaos" or "shout" in acts
    for fr, kind in stamp_frames(P):
        if kind == "out": Pl("stamp", fr, 0, -0.2); Pl("low_boom", fr, -2)
        else:
            for i, d in enumerate((-12, -8, -3, 1)): Pl("puff", fr + d, -16, -0.3 + 0.2 * i)
            Pl("ding", fr, -8); Pl("sparkle", fr + 2, -12)
    if pro: return fades(out, 0.005, 0.3)
    for fr, k in P.get("boards", []): Pl("chalk", fr, -10); Pl("ding", fr + 20, -14)
    eb = next((b["a"] for b in beats if str(b["shot"]).startswith("end_screen")), None)
    if eb is not None: Pl("sparkle", eb + 10, -9)
    Pl("thunk", total - 60, -8); Pl("sparkle", total - 58, -10)
    return fades(out, 0.005, 0.3)


if __name__ == "__main__":
    wd = os.path.abspath(sys.argv[1]); od = os.path.join(wd, "out"); os.makedirs(od, exist_ok=True)
    P = json.load(open(os.path.join(wd, "plan.json"), encoding="utf-8"))
    voice = os.path.join(wd, "vo.wav")
    N = voice_len(voice)
    m = music(N, P); s = sfx(N, P)
    write_wav(f"{od}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{od}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    env = dict(os.environ, MUSDB="22", SFXDB="12", SFXPK="0.45", DUCK="8")
    subprocess.run([sys.executable, os.path.join(HERE, "mix.py"), voice, f"{od}/music.wav", f"{od}/sfx.wav", f"{od}/mix.wav"], check=True, env=env, cwd=HERE)
    subprocess.run([sys.executable, os.path.join(HERE, "finish_audio.py"), f"{od}/mix.wav", f"{od}/final_audio.wav"], check=True, cwd=HERE)
