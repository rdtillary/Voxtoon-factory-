#!/usr/bin/env python3
"""Music + detailed SFX for "Jam Cones" (all original synthesis). usage: python3 audio12.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, applause, hurrah, creak, WOOD
from audio import rustle, low_hit, puff, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, phone_buzz, sparkle, bills, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import woof, barks, pant, paper_slap, flutter, slurp, sneaker_scuff, latch, hinge
from audio11 import engine, laugh, crackle, ding, twang

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 104.0
norm = lambda y, a=1.0: y / (np.abs(y).max() + 1e-9) * a


def horn(r, dur=0.35, f0=400, a=1.0):
    """car horn: two reedy tones a third apart"""
    t = tt(dur); y = np.zeros(len(t))
    for f in (f0, f0 * 1.26):
        s = ((phase(f * (1 + 0.004 * np.sin(2 * np.pi * 6 * t))) / (2 * np.pi)) % 1) * 2 - 1
        y += np.tanh(s * 2.5)
    y = resbank(y, [(f0 * 2, 3, 1.0), (f0 * 4.2, 4, 0.7), (2800, 5, 0.3)])
    return fades(norm(y, a), 0.008, 0.04)


def sputter(r, dur, a=1.0):
    """engine coughing and slowing to nothing"""
    n = ns(dur); t = np.arange(n) / SR; u = t / dur
    f = 38 * (1 - 0.75 * u ** 1.5)
    ph = phase(f); saw = ((ph / (2 * np.pi)) % 1) * 2 - 1
    gate = (np.sin(ph * 0.5) > -0.2 - 0.6 * u).astype(float)
    y = lp(saw, 420, 2) * gate + 0.35 * lp(r.standard_normal(n), 700) * gate
    return fades(y * (1 - 0.6 * u) * a, 0.05, 0.12)


def bang(r, a=1.0):
    d = 0.7; t = tt(d); nz = r.standard_normal(len(t))
    y = np.sin(phase(95 * (1 + 1.2 * np.exp(-t / 0.015)))) * np.exp(-t / 0.09) * 1.4 + bp(nz, 400, 5000, 1) * np.exp(-t / 0.03) + modal(d, [(310, 0.7, 0.12), (760, 0.4, 0.08)], r) * 0.5
    return fades(norm(y, a), 0, 0.1)


def hiss(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    y = bp(r.standard_normal(n), 2500, 9000, 1) * (0.55 + 0.45 * smooth_noise(n, r, 4)) * np.clip(t / 0.04, 0, 1) * np.exp(-t / (dur * 0.6))
    return fades(y * a, 0.0, 0.2)


def passby(r, dur=0.9, a=1.0):
    n = ns(dur); t = np.arange(n) / SR; u = t / dur
    env = np.exp(-((u - 0.45) / 0.2) ** 2)
    nz = r.standard_normal(n); y = lp(nz, 400, 1) * (1 - env) + lp(nz, 2000, 1) * env + 0.4 * np.sin(phase(120 * (1.25 - 0.5 * u)))
    return fades(y * env * a, 0.02, 0.05)


def wail(r, dur=0.9, base=520, a=1.0):
    """kid crying: wah-wah"""
    n = ns(dur); t = np.arange(n) / SR
    f = base * (1 + 0.18 * np.sin(2 * np.pi * 2.4 * t) - 0.1 * t / dur) * (1 + 0.02 * np.sin(2 * np.pi * 7 * t))
    src = ((phase(f) / (2 * np.pi)) % 1) * 2 - 1 + 0.25 * r.standard_normal(n)
    y = resbank(src, [(950, 4, 1.0), (1500, 5, 0.7), (3100, 6, 0.3)]) * (0.35 + 0.65 * np.sin(np.pi * ((t * 2.4) % 1)) ** 1.5)
    return fades(norm(y, a), 0.03, 0.08)


def hum(r, dur, f=60, a=1.0, die=None):
    n = ns(dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) + 0.25 * np.sin(2 * np.pi * 3 * f * t) + 0.15 * lp(r.standard_normal(n), 600)
    if die is not None:
        k = np.clip((t - die) / 0.45, 0, 1); ph = phase(f * (1 - 0.8 * k)); y = (np.sin(ph) + 0.5 * np.sin(2 * ph)) * (1 - k)
    return fades(y * a, 0.1, 0.1)


def beep(r, f=1760, dur=0.07, a=1.0):
    t = tt(dur); return fades(np.sin(2 * np.pi * f * t) * a, 0.004, 0.02)


def drip(r, a=1.0):
    d = 0.12; t = tt(d); return fades(np.sin(phase(900 * (1 + 1.4 * np.exp(-t / 0.012)))) * np.exp(-t / 0.03) * a, 0.001, 0.02)


def ice(r, dur=0.5, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.05:
        c = clink(r, f0=r.uniform(2200, 5200), dur=0.08, bright=0.9) * r.uniform(0.3, 1); i = ns(t); y[i:i + len(c)] += c[:len(y) - i]; t += r.exponential(0.035)
    return y * a


def thunk(r, a=1.0):
    d = 0.3; t = tt(d); nz = r.standard_normal(len(t))
    return fades((np.sin(phase(140 * (1 + 0.5 * np.exp(-t / 0.02)))) * np.exp(-t / 0.05) + bp(nz, 300, 2500, 1) * np.exp(-t / 0.015) * 0.6) * a, 0, 0.04)


def step(r, a=1.0):
    d = 0.1; t = tt(d); nz = r.standard_normal(len(t))
    return fades((bp(nz, 500, 3500, 1) * np.exp(-t / 0.012) + np.sin(phase(160)) * np.exp(-t / 0.02) * 0.6) * a, 0, 0.02)


def gull(r, a=1.0):
    y = np.zeros(ns(1.1))
    for k in range(3):
        d = 0.26; t = tt(d); f = 1500 * (1 + 0.35 * np.sin(np.pi * t / d)) * r.uniform(0.9, 1.1)
        v = bp(np.sign(np.sin(phase(f))) * 0.5 + np.sin(phase(f)), 900, 5000, 1) * np.sin(np.pi * t / d) ** 2; i = ns(k * 0.33); y[i:i + len(v)] += v
    return fades(norm(y, a), 0.01, 0.05)


def waves(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    return fades(lp(r.standard_normal(n), 1400, 1) * (0.45 + 0.55 * np.sin(2 * np.pi * 0.22 * t) ** 2) * a, 0.3, 0.3)


def truck_jingle(r, dur, a=1.0, wobble=0.0):
    """the truck's own chime: a little original music-box tune; wobble > 0 = dying tape"""
    tune = [76, 79, 84, 79, 81, 77, 74, 77, 79, 76, 72, 76, 74, 71, 67, 71]
    y = np.zeros(ns(dur + 1.5)); t = 0.0; i = 0
    while t < dur:
        k = t / dur; f = m2f(tune[i % 16]) * (1 - wobble * k * k * 0.5); v = musicbox(f, 0.5, r, 0.7)
        j = ns(t); y[j:j + len(v)] += v[:len(y) - j]; t += 0.17 * (1 + wobble * k * 1.5); i += 1
    return fades(y[:ns(dur)] * a, 0.02, 0.15)


def zip_(r, a=1.0):
    return whoosh(0.22, r, 0.3, 900, 6000, 0.8, 0.04) * a


# ---------------------------------------------------------------- music (kept very low in the mix)
def music(N):
    r = rng(271)
    out = np.zeros((2, N))

    def arp(a, b, chords, lv, sub=2, bright=0.5):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 2, 1, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.5, bright=bright, pos=0.18), -0.25 + 0.5 * (i % 2)), t, 0.32 * lv)
            if i % (sub * 4) == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.9, bright=0.25, pos=0.25), 0), t, 0.5 * lv)
            t += B / sub; i += 1

    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4

    def mel(a, b, notes, lv, inst="box", sh=0, every=4):
        j = 0
        while F(a) + j * B * every < F(b) - 0.4:
            for (x, d, m) in notes:
                ts = F(a) + j * B * every + x * B
                if ts >= F(b) - 0.1: continue
                fn = {"box": lambda f: musicbox(f, 0.5, r, 1.4), "glock": lambda f: glock(f, 0.5, r, 1.0), "vibes": lambda f: vibes(f, 0.5, r, 1.4)}[inst]
                place(out, pan(fn(m2f(m + sh)), 0.15), ts, lv)
            j += 1

    def drums(a, b, lv, snare_on=True):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            if i % 4 in (0, 2): place(out, pan(kick(r), 0), t, 0.5 * lv)
            if snare_on and i % 4 in (1, 3): place(out, pan(brush(0.6, r, 0.3), 0.05), t, 0.35 * lv)
            place(out, pan(brush(0.3, r, 0.12), 0.3), t + B / 2, 0.14 * lv)
            t += B; i += 1

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    # hook: hollow and minor; the irony of "luckiest"
    pads(0, 175, [Am, F_], 0.55, warm=650); mel(6, 88, SAD, 0.06, "box", every=6); hit(41, 33, 0.35); arp(92, 172, [Am, F_], 0.35, sub=1, bright=0.3)
    # the loan
    pads(175, 257, [Dm, Am], 0.5, warm=750); arp(175, 257, [Dm, Am], 0.5, sub=2, bright=0.4); hit(191); hit(208, 38, 0.25)
    # heat
    pads(257, 304, [Em], 0.5, warm=600)
    # the drive: hopeful
    pads(304, 386, [C, G], 0.45); arp(304, 386, [C, G], 0.85); mel(306, 384, HOPE, 0.07, "glock")
    # the middle of the highway ... dead stop on "died"
    pads(386, 465, [Am], 0.5, warm=600); arp(386, 462, [Am], 0.35, sub=1, bright=0.3)
    # honking, two miles, construction
    pads(481, 631, [Am, Dm], 0.5, warm=700); arp(481, 631, [Am, Dm], 0.5, sub=2, bright=0.35); hit(594, 36, 0.28)
    # freezer off, melting: one sad music box
    pads(631, 879, [Am, Em, F_, Dm], 0.5, warm=620); mel(640, 780, SAD, 0.06, "box", -12, every=6); hit(691, 33, 0.3); mel(790, 876, SAD, 0.07, "box", 0, every=6)
    # the look: curiosity builds
    pads(879, 1097, [G, C, Am, Dm], 0.38); arp(905, 1097, [G, C, Am, Dm], 0.7, sub=2, bright=0.55); mel(930, 1090, CUR, 0.06, "vibes"); drums(1010, 1097, 0.4, snare_on=False)
    place(out, pan(cymbal(0.7, r, 1.8), 0), F(1097), 0.12)
    # cooler, walking, ice cold: groove with brushes
    pads(1097, 1316, [C, G, Am, F_], 0.45); arp(1097, 1316, [C, G, Am, F_], 0.9, sub=2, bright=0.6); drums(1097, 1316, 0.75)
    # sold out, $900: full band
    pads(1316, 1466, [C, G, Am, F_], 0.45); arp(1316, 1466, [C, G, Am, F_], 1.0, sub=2, bright=0.65); drums(1316, 1466, 0.9); mel(1318, 1460, WIN, 0.07, "glock")
    place(out, pan(cymbal(0.8, r, 2.2), 0.1), F(1377), 0.12)
    # the sign: hush, then the penny drops
    pads(1466, 1576, [Dm, G], 0.42, warm=800); mel(1470, 1570, CUR, 0.06, "vibes"); hit(1556, 43, 0.3)
    # back the next morning; six months
    pads(1576, 1787, [F_, G, C, Am], 0.45); arp(1576, 1787, [F_, G, C, Am], 1.0); drums(1590, 1787, 0.9); mel(1672, 1780, WIN, 0.07, "glock")
    # the question: light, then a button on "ripoff?"
    pads(1787, 1888, [F_, G], 0.4); arp(1787, 1886, [F_, G], 0.7); drums(1787, 1880, 0.5, snare_on=False)
    place(out, pan(pluck(m2f(48), 0.9, r, dur=1.0, bright=0.4), 0), F(1891), 0.7); place(out, pan(glock(m2f(84), 0.7, r, 1.0), 0.1), F(1891), 0.25); place(out, pan(cymbal(0.9, r, 1.6), 0), F(1891), 0.12)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(463)):ns(F(482))] = 0.06; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")   # dead stop when the engine dies
    return fades(out * g[None, :], 0.0, 0.12)


# ---------------------------------------------------------------- detailed SFX cue sheet (one line per on-screen action)
def sfx(N):
    r = rng(273)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    idle = lambda a, b, lv=0.02: P(engine(r, F(b) - F(a), 0.8), a, lv, -0.2)
    # 1-3 hook: steam, hazard clicks, the hood, the banner flapping
    W(breeze(F(175), r, 0.7, bright=900), 0, 0.03); idle(0, 175, 0.018)
    P(hiss(r, 1.3), 0, 0.06, -0.2)
    for fr in range(0, 90, 9): P(tick(r), fr, 0.03, 0.3)
    P(rustle(r, 0.25), 14, 0.03); P(thunk(r), 41, 0.09); P(bang(r, 0.8), 42, 0.1); P(hiss(r, 1.2), 43, 0.1); P(creak(0.4, r, 80, 140, WOOD, rough=0.2), 46, 0.03)
    P(flutter(r, 0.5), 66, 0.04, 0.2); P(flutter(r, 0.4), 78, 0.03, 0.3); P(hiss(r, 0.8), 70, 0.04, -0.4)
    # 4 crane: the jam, far horns, gulls, the sea
    P(whoosh(1.4, r, 0.5, 200, 1800, 0.8, 0.3), 92, 0.05); W(waves(r, F(175) - F(110)), 110, 0.02)
    for fr, f0, pn in ((104, 380, -0.5), (122, 440, 0.4), (139, 350, -0.2), (158, 410, 0.6)): P(horn(r, 0.3, f0), fr, 0.03, pn)
    P(gull(r), 128, 0.035, 0.5); P(gull(r), 160, 0.025, -0.4)
    # 5 the lender: marble room, cane tap, paper, pen, the keys at the lot
    t = tt(F(221) - F(175)); W(fades(lp(colored(len(t), r, 0.6), 900), 0.08, 0.08), 175, 0.01)
    P(clink(r, f0=1400, dur=0.4, bright=0.4), 178, 0.04, -0.3); P(sneaker_scuff(r, 0.5), 183, 0.02, 0.3)
    P(zip_(r), 189, 0.05); P(paper_slap(r), 191, 0.07); P(low_hit(r, 0.5), 192, 0.05); P(tick(r), 200, 0.04); P(rustle(r, 0.3), 203, 0.03); P(thunk(r, 0.8), 208, 0.07); P(clink(r, f0=2400, dur=0.3, bright=0.6), 209, 0.03)
    W(bird_chirps(F(257) - F(221), r, 0.6), 221, 0.025); P(flutter(r, 0.5), 222, 0.03); P(sparkle(r, 0.8), 224, 0.05)
    for fr in (230, 236, 242, 248): P(clink(r, f0=4200, dur=0.15, bright=0.9), fr, 0.03, 0.3); P(step(r), fr + 2, 0.03)
    P(laugh(r, 210, 1.0, 4), 238, 0.03)
    # 6 heat: cicada shimmer, the needle
    t = tt(F(304) - F(257)); cic = bp(r.standard_normal(len(t)), 4200, 7500, 2) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 42 * t))); W(fades(cic, 0.15, 0.15), 257, 0.012)
    P(whoosh(0.4, r, 0.3, 400, 3000, 0.8, 0.08), 267, 0.05); P(low_hit(r, 0.4), 270, 0.04)
    for fr in range(271, 291, 3): P(tick(r), fr, 0.03)
    P(ding(r, 0.7), 291, 0.04)
    # 7 the drive: engine, the truck's chime, gulls, the sign whooshing overhead, waves
    P(engine(r, F(386) - F(304), 1.4), 304, 0.04); W(truck_jingle(r, F(384) - F(304)), 304, 0.05); W(waves(r, F(386) - F(304)), 304, 0.02)
    for fr in (312, 331, 349, 368): P(passby(r, 0.7), fr, 0.035, (-0.6, 0.6)[(fr // 3) % 2])
    P(whoosh(0.5, r, 0.4, 300, 2500, 0.8, 0.1), 338, 0.06); P(gull(r), 322, 0.03, -0.5); P(gull(r), 360, 0.03, 0.4)
    # 8-9 the middle of the highway: the chime wobbles, the engine coughs... dies
    idle(386, 452, 0.02); W(truck_jingle(r, F(462) - F(392), 1.0, wobble=1.0), 392, 0.04)
    P(sputter(r, F(465) - F(412)), 412, 0.07)
    for fr in (418, 431, 442, 451, 458): P(thunk(r, 0.7), fr, 0.04)
    for fr in range(452, 465, 3): P(creak(0.15, r, 120, 180, WOOD, rough=0.3), fr, 0.02)
    P(bang(r), 465, 0.14); P(low_hit(r, 0.9), 465, 0.07); P(hiss(r, 1.6), 466, 0.1); P(clink(r, f0=900, dur=0.5, bright=0.4), 468, 0.04)
    for fr in (470, 479): P(tick(r), fr, 0.04, 0.3)
    # 10 honking
    P(horn(r, 0.38, 420), 481, 0.1, -0.2); P(horn(r, 0.3, 420), 488, 0.07, -0.2)
    P(horn(r, 0.42, 300), 493, 0.11, 0.2); P(barks(r, "golden", 2, gap=0.18), 496, 0.06, 0.3)
    for i, (fr, f0) in enumerate(((505, 360), (507, 470), (509, 330), (511, 410), (513, 500), (515, 380))): P(horn(r, 0.4, f0), fr, 0.07, -0.7 + i * 0.28)
    # 11 two miles of traffic: one long rush, horns falling behind; then the road works
    P(whoosh(2.6, r, 0.6, 150, 2400, 0.8, 0.4), 518, 0.09); idle(518, 594, 0.02)
    for i in range(10): P(horn(r, 0.25, r.uniform(300, 520)), 522 + i * 7, 0.035 * (1 - i * 0.06), r.uniform(-0.8, 0.8))
    P(low_hit(r, 0.5), 595, 0.05); P(engine(r, F(631) - F(594), 0.6), 594, 0.04, 0.4)
    for fr in range(596, 630, 5): P(bp(r.standard_normal(ns(0.09)), 800, 5000, 1) * np.exp(-tt(0.09) / 0.02), fr, 0.035, 0.5)   # jackhammer
    for fr in (600, 612, 624): P(beep(r, 1200, 0.18), fr, 0.03, 0.3)
    P(clink(r, f0=700, dur=0.4, bright=0.3), 606, 0.03, 0.5)
    # 12 through the serving window: whoosh, the freezer hum ... off
    P(whoosh(1.1, r, 0.6, 250, 3000, 0.8, 0.2), 636, 0.08); P(hum(r, F(692) - F(650), 60, 1.0, die=F(690) - F(650) - 0.2), 650, 0.06)
    for fr in (682, 686): P(beep(r, 880, 0.06), fr, 0.04)
    P(thunk(r, 0.8), 690, 0.07); P(low_hit(r, 0.6), 691, 0.05)
    # 13 the timer, the bin, the melting
    for fr in range(703, 734, 5): P(beep(r, 1760, 0.04), fr, 0.03)
    P(clink(r, f0=1800, dur=0.3, bright=0.5), 702, 0.04)
    P(hinge(r, 0.4), 734, 0.04); P(thunk(r, 0.6), 738, 0.04)
    for fr in (752, 760, 766, 771, 775, 778, 781): P(drip(r), fr, 0.05, r.uniform(-0.4, 0.4))
    P(puff(r, 0.5), 774, 0.03)
    # 14 the watcher: heat, cars rushing the other way, a wrench, the phone, drips
    W(breeze(F(879) - F(784), r, 0.5, bright=700), 784, 0.025)
    for fr in range(786, 878, 9): P(passby(r, 0.5), fr, 0.03, (-0.7, 0.7)[(fr // 9) % 2])
    for fr in (790, 797, 806): P(clink(r, f0=1100, dur=0.25, bright=0.5), fr, 0.035, 0.2)
    P(sneaker_scuff(r, 0.6), 814, 0.025); P(phone_buzz(0.4), 818, 0.03); P(beep(r, 480, 0.3), 832, 0.03); P(beep(r, 480, 0.3), 842, 0.03)
    for fr in (852, 862, 872): P(drip(r), fr, 0.05, -0.2)
    P(puff(r, 0.5), 849, 0.03)
    # 15 ONE TAKE: the whip, each car as we pass it
    idle(879, 1097, 0.015); W(breeze(F(1097) - F(879), r, 0.5, bright=800), 879, 0.02)
    P(drip(r), 886, 0.04, -0.2); P(rustle(r, 0.3), 900, 0.03)
    P(whoosh(0.6, r, 0.5, 300, 3200, 0.8, 0.12), 913, 0.09)
    for fr in (946, 958, 970, 982): P(flutter(r, 0.25), fr, 0.03, 0.2)          # Gary fanning himself
    P(pant(r, 0.8, 3.0), 986, 0.03, 0.2); P(horn(r, 0.2, 440), 972, 0.02, -0.7)
    P(wail(r, 0.9, 560), 1008, 0.05, 0.2); P(wail(r, 1.0, 640), 1020, 0.06, -0.1); P(wail(r, 0.8, 540), 1036, 0.05, 0.2); P(wail(r, 0.7, 620), 1046, 0.035, -0.2)
    P(pant(r, 1.2, 4.6), 1052, 0.05, 0.3); P(barks(r, "golden", 1), 1062, 0.04, 0.3)
    P(whoosh(1.0, r, 0.6, 200, 2000, 0.8, 0.3), 1068, 0.05)
    for fr in (1076, 1088): P(horn(r, 0.3, r.uniform(320, 480)), fr, 0.025, r.uniform(-0.6, 0.6))
    # 16 the cooler: grab, lid, ice, each ice cream dropping in
    P(zip_(r), 1097, 0.05); P(thunk(r), 1101, 0.07); P(ice(r, 0.4), 1103, 0.05); P(ding(r, 0.8), 1108, 0.05)
    P(hinge(r, 0.3), 1121, 0.04); P(ice(r, 1.4), 1122, 0.04)
    for i in range(12): P(thunk(r, 0.5), 1124 + i * 3, 0.035, -0.3 + i * 0.05); P(clink(r, f0=3000 + i * 150, dur=0.1, bright=0.9), 1125 + i * 3, 0.03)
    P(thunk(r), 1163, 0.06)
    # 17 walking car to car: steps on asphalt, ice rattling
    idle(1168, 1219, 0.015)
    for fr in range(1170, 1219, 7): P(step(r), fr, 0.05, -0.2 + (fr - 1170) * 0.008)
    P(ice(r, 1.5), 1170, 0.03)
    # 18 FOUND FOOTAGE: phone mic, the shout, the pan, the zoom, bills
    P(fades(bp(r.standard_normal(ns(F(97))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1219, 0.012)
    P(ice(r, 0.4), 1236, 0.04); P(ding(r, 0.7), 1247, 0.04)
    P(whoosh(0.35, r, 0.4, 400, 3500, 0.8, 0.08), 1259, 0.07); P(rustle(r, 0.3), 1262, 0.04)
    for fr in (1272, 1280, 1288): P(bills(r, 0.4), fr, 0.05, r.uniform(-0.4, 0.4))
    P(zip_(r), 1287, 0.05); P(horn(r, 0.15, 520), 1300, 0.03, 0.5); P(horn(r, 0.15, 520), 1304, 0.03, 0.5); P(laugh(r, 300, 1.0, 4), 1306, 0.03, -0.3)
    # 19 sold out: the dog, the kids, the empty cooler
    P(barks(r, "golden", 2, gap=0.2), 1316, 0.07, 0.2); P(slurp(r), 1322, 0.06, 0.2); P(pant(r, 0.5, 5), 1326, 0.04, 0.2)
    P(laugh(r, 420, 1.0, 5), 1335, 0.06, -0.2); P(hurrah(r, 380, 1.0, kid=True), 1340, 0.04, 0.2); P(slurp(r), 1346, 0.04)
    P(ice(r, 0.3), 1353, 0.04); P(zip_(r), 1357, 0.05); P(paper_slap(r), 1360, 0.08); P(low_hit(r, 0.5), 1361, 0.05)
    # 20 $900
    P(bills(r, 0.8), 1364, 0.04); P(register(r), 1377, 0.08); P(ding(r), 1380, 0.05)
    for fr in (1388, 1394, 1400, 1406): P(coin(r), fr, 0.03, r.uniform(-0.3, 0.3))
    # 21 a normal week: the beach, the clipboard
    W(waves(r, F(1466) - F(1414)), 1414, 0.035); P(gull(r), 1420, 0.04, 0.4); P(gull(r), 1448, 0.03, -0.5)
    P(paper_slap(r, 0.7), 1415, 0.05); P(tick(r), 1436, 0.03); P(tick(r), 1444, 0.03); P(zip_(r), 1451, 0.03); P(low_hit(r, 0.3), 1453, 0.04)
    # 22-23 the sign
    idle(1466, 1576, 0.012); W(bird_chirps(F(1576) - F(1466), r, 0.4), 1466, 0.02)
    for fr in (1468, 1475, 1482): P(step(r), fr, 0.04, -0.3)
    P(ice(r, 0.2), 1470, 0.02); P(rustle(r, 0.3), 1486, 0.03); P(ding(r, 0.8), 1499, 0.05); P(whoosh(0.8, r, 0.6, 300, 2500, 0.8, 0.15), 1503, 0.04)
    P(low_hit(r, 0.5), 1528, 0.05); P(creak(0.4, r, 60, 90, WOOD, rough=0.2), 1532, 0.02); P(slurp(r), 1548, 0.04, 0.5); P(thunk(r), 1556, 0.06); P(sparkle(r, 0.9), 1558, 0.05)
    # 24-25 next morning: birds, the awning, the chime back in tune, the sign planted, the same horns
    W(bird_chirps(F(1669) - F(1576), r, 0.8), 1576, 0.03); W(truck_jingle(r, F(1650) - F(1580)), 1580, 0.04); idle(1576, 1669, 0.012)
    P(flutter(r, 0.6), 1584, 0.04); P(latch(r), 1590, 0.04); P(ding(r, 0.8), 1601, 0.04)
    P(thunk(r), 1633, 0.08); P(wood_clack(r, 0.6), 1634, 0.05)
    P(low_hit(r, 0.5), 1651, 0.05)
    for fr, f0 in ((1652, 380), (1657, 460), (1662, 340)): P(horn(r, 0.3, f0), fr, 0.04, r.uniform(-0.6, 0.6))
    # 26 six months: the queue, the till, leaves, then snow and a cold wind
    W(babble(F(1787) - F(1669), r, 210, 1.0), 1669, 0.022); W(truck_jingle(r, F(1785) - F(1672)), 1672, 0.03)
    for fr in range(1672, 1786, 11): P(register(r, 0.6), fr, 0.035, 0.2); P(coin(r), fr + 4, 0.025, 0.3)
    for fr in range(1672, 1786, 8): P(passby(r, 0.4), fr, 0.02, (-0.7, 0.7)[(fr // 8) % 2])
    for fr in (1708, 1716, 1726, 1736): P(rustle(r, 0.4), fr, 0.03, r.uniform(-0.5, 0.5))
    W(breeze(F(1787) - F(1742), r, 1.2, gust=0.5, bright=1800), 1742, 0.04); P(slurp(r), 1764, 0.04)
    # 27 the first man who honked, now paying
    W(babble(F(1859) - F(1787), r, 200, 1.0), 1787, 0.015); W(bird_chirps(F(1859) - F(1787), r, 0.5), 1787, 0.02)
    P(step(r), 1792, 0.03); P(bills(r, 0.5), 1828, 0.06); P(register(r), 1841, 0.06)
    # 28 the question
    P(zip_(r), 1858, 0.05); P(low_hit(r, 0.4), 1860, 0.04); P(ice(r, 0.2), 1866, 0.02); P(whoosh(0.25, r, 0.4, 500, 3500, 0.8, 0.05), 1886, 0.05); P(ding(r), 1891, 0.07)
    return fades(out, 0.005, 0.08)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
