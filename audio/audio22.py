#!/usr/bin/env python3
"""Music + detailed SFX for "Ice King" (all original synthesis). usage: python3 audio22.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, pan, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import low_hit, puff, tick, coin
from audio9 import voice_len, wood_clack, sparkle, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import ding
from audio12 import thunk, step
from audio13 import tock
from audio21 import knock, norm1

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 100.0


def waves(dur, r, a=1.0):
    """sea bed: slow swells of filtered noise"""
    t = tt(dur); n = r.standard_normal(len(t))
    sw = 0.55 + 0.45 * np.sin(2 * np.pi * t / 4.3 + r.uniform(0, 6)) * np.sin(2 * np.pi * t / 7.1)
    y = lp(n, 700) * sw + bp(n, 1200, 4000, 1) * 0.25 * sw ** 3
    return fades(norm1(y) * a, 0.4, 0.4)


def ice_thud(r, a=1.0):
    """an ice block set down: dull thud + glassy tick"""
    d = 0.4; t = tt(d); nz = r.standard_normal(len(t))
    y = lp(nz, 300) * np.exp(-t / 0.05) * 1.2 + resbank(nz * np.exp(-t / 0.003), [(2400, 30, 0.6), (3700, 40, 0.4)]) * np.exp(-t / 0.04)
    return fades(norm1(y) * a, 0.0005, 0.05)


def drip(r, a=1.0):
    d = 0.18; t = tt(d); f = 900 + 1400 * np.exp(-t / 0.02)
    return fades(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.04) * a, 0.001, 0.03)


def sip(r, a=1.0):
    d = 0.35; t = tt(d); nz = r.standard_normal(len(t))
    return fades(norm1(bp(nz, 500, 2200, 1) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * np.exp(-t / 0.15)) * a, 0.02, 0.06)


def bell(r, f0=440, a=1.0):
    d = 2.2; t = tt(d); y = sum(w * np.sin(2 * np.pi * f0 * k * t) * np.exp(-t / (1.2 / k ** 0.6)) for k, w in [(1, 1), (2.41, 0.5), (3.9, 0.3), (5.4, 0.15)])
    return fades(norm1(y) * a, 0.002, 0.3)


def clap(r, a=1.0):
    d = 0.08; t = tt(d); return fades(norm1(bp(r.standard_normal(len(t)), 900, 5000, 1) * np.exp(-t / 0.012)) * a, 0.0005, 0.01)


def music(N):
    r = rng(2201)
    out = np.zeros((2, N))

    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4

    def arp(a, b, chords, lv, sub=2, bright=0.5):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 2, 1, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.5, bright=bright, pos=0.18), -0.25 + 0.5 * (i % 2)), t, 0.3 * lv)
            if i % (sub * 4) == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.9, bright=0.25, pos=0.25), 0), t, 0.45 * lv)
            t += B / sub; i += 1

    def mel(a, b, notes, lv, inst="box", sh=0, every=4):
        j = 0
        while F(a) + j * B * every < F(b) - 0.4:
            for (x, d, m) in notes:
                ts = F(a) + j * B * every + x * B
                if ts >= F(b) - 0.1: continue
                fn = {"box": lambda f: musicbox(f, 0.5, r, 1.4), "glock": lambda f: glock(f, 0.5, r, 1.0), "vibes": lambda f: vibes(f, 0.5, r, 1.4)}[inst]
                place(out, pan(fn(m2f(m + sh)), 0.15), ts, lv)
            j += 1

    def brushes(a, b, lv):
        t, i = F(a), 0
        while t < F(b) - 0.05: place(out, pan(brush(0.5, r, 0.25), 0.2 * (i % 2 * 2 - 1)), t, lv * (1.0 if i % 2 else 0.6)); t += B / 2; i += 1

    def pulse(a, b, note, lv, step_=1.0):
        t = F(a)
        while t < F(b) - 0.1: place(out, pan(pluck(m2f(note), 0.7, r, dur=0.4, bright=0.2, pos=0.3), 0), t, lv); t += B * step_

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    gl = lambda fr, n=84, lv=0.2: place(out, pan(glock(m2f(n), 0.6, r, 1.0), 0.2), F(fr), lv)
    D_ = [62, 65, 69, 74]; A7 = [57, 61, 64, 67]; Gm = [55, 58, 62, 67]; Dmaj = [62, 66, 69, 74]; Bb = [58, 62, 65, 70]; Emaj = [64, 68, 71, 76]
    # hook: the bold voyage
    pads(0, 462, [D_, Bb, C, A7], 0.38, warm=1000); arp(0, 462, [D_, Bb, C, A7], 0.6, sub=2, bright=0.6); hit(55, 38, 0.3); hit(235, 33, 0.3); hit(428, 38, 0.3)
    # Boston 1806: cold, then hopeful
    pads(462, 673, [Am, F_, Dm, Em], 0.42, warm=650); mel(466, 670, SAD, 0.045, "box", every=6)
    pads(673, 782, [F_, C, G, C], 0.4, warm=1000); mel(676, 780, HOPE, 0.05, "glock"); gl(752, 88, 0.2)
    # voyage + arrival
    pads(782, 892, [D_, A7], 0.36); arp(782, 892, [D_, A7], 0.7, sub=2, bright=0.6); brushes(782, 892, 0.05)
    pads(892, 979, [C, G, F_, C], 0.42, warm=1200); gl(892, 84, 0.22); gl(930, 88, 0.2)
    # the problem nobody thought of: curious, then comic
    pads(979, 1122, [Am, F_], 0.38, warm=800); mel(982, 1100, CUR, 0.045, "vibes"); hit(1104, 31, 0.4)
    pads(1122, 1369, [F_, C, Dm, G], 0.34, warm=900); pulse(1122, 1369, 53, 0.18, 0.5)
    # the melt, the debt, the laughter
    pads(1369, 1570, [Am, F_, Dm, Em], 0.44, warm=560); mel(1372, 1568, SAD, 0.05, "box", every=6)
    pads(1570, 1636, [Am], 0.3, warm=480)
    pads(1636, 1699, [F_, G], 0.38, warm=900); pulse(1640, 1699, 55, 0.2, 0.5); gl(1669, 91, 0.22)
    # FREE: the groove montage
    pads(1699, 2326, [C, G, Am, F_], 0.38, warm=1200); arp(1699, 2326, [C, G, Am, F_], 0.7, sub=2, bright=0.7); brushes(1699, 2326, 0.06); mel(1780, 2320, HOPE, 0.04, "glock", every=8)
    gl(1779, 91, 0.25)
    # the craziest bet + the long voyage
    pads(2326, 2429, [Dm, Bb], 0.42, warm=700); pulse(2330, 2429, 50, 0.2, 1.0)
    pads(2429, 2805, [D_, Bb, C, A7], 0.4, warm=1000); arp(2429, 2805, [D_, Bb, C, A7], 0.75, sub=2, bright=0.6); brushes(2482, 2805, 0.05); hit(2444, 38, 0.3); hit(2591, 33, 0.3); hit(2735, 41, 0.25); hit(2752, 41, 0.25)
    # Calcutta: the joke -> 100 tons -> the crowd
    pads(2805, 2894, [D_, D_], 0.34, warm=800); pulse(2805, 2894, 50, 0.2, 0.5)
    pads(2894, 3104, [Dmaj, Gm, A7, Dmaj], 0.42, warm=1200); arp(2894, 3104, [Dmaj, Gm, A7, Dmaj], 0.7, sub=2, bright=0.7); hit(3029, 31, 0.45); gl(3007, 88, 0.2)
    pads(3104, 3165, [Am, Em], 0.36, warm=900); mel(3106, 3162, CUR, 0.05, "vibes")
    # ballast: tense sea -> the reveal
    pads(3165, 3397, [Dm, A7], 0.42, warm=600); pulse(3165, 3397, 45, 0.24, 1.0); hit(3270, 33, 0.3); hit(3320, 31, 0.3)
    pads(3397, 3502, [Dmaj, G], 0.44, warm=1300); gl(3398, 86, 0.25); gl(3437, 90, 0.2); arp(3424, 3502, [Dmaj, G], 0.6, sub=2, bright=0.7)
    # profit, ice houses, the name, the crown
    pads(3502, 3896, [C, G, Am, F_], 0.42, warm=1300); arp(3502, 3896, [C, G, Am, F_], 0.8, sub=2, bright=0.75); brushes(3502, 3896, 0.06)
    for fr in (3683, 3698, 3719): gl(fr, 88, 0.2)
    place(out, pad([m2f(x) for x in Emaj], 1.2, 0.06, r, att=0.04, rel=1.0, warm=1300), F(3896), 0.7); hit(3896, 40, 0.4); gl(3909, 88, 0.3); gl(3913, 95, 0.22)
    # every winter: warm finale + button on the wink
    pads(3929, 4128, [C, F_, G, C], 0.44, warm=1100); mel(3932, 4090, HOPE, 0.05, "glock", every=6)
    place(out, pad([m2f(x) for x in [60, 64, 67, 72]], 1.6, 0.06, r, att=0.03, rel=1.2, warm=1200), F(4099), 0.75); hit(4099, 36, 0.35); gl(4099, 84, 0.25); gl(4103, 91, 0.2)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    return fades(out, 0.0, 0.25)


def sfx(N):
    r = rng(2203)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # beds (sparse, low)
    W(breeze(F(134), r, 0.6, bright=700), 0, 0.012); W(waves(F(462) - F(134), r), 134, 0.018)
    W(breeze(F(782) - F(462), r, 0.7, bright=600), 462, 0.012)
    W(waves(F(979) - F(782), r), 782, 0.016)
    W(bird_chirps(F(1570) - F(979), r, 0.5), 979, 0.008); W(breeze(F(1570) - F(979), r, 0.4, bright=900), 979, 0.008)
    W(crickets(F(1699) - F(1570), r), 1570, 0.006)
    W(bird_chirps(F(2326) - F(1699), r, 0.5), 1699, 0.007)
    W(breeze(F(2591) - F(2326), r, 0.7, bright=600), 2326, 0.012)
    W(waves(F(2805) - F(2693), r), 2693, 0.016)
    W(babble(F(3165) - F(2805), r, 260, 1.0), 2805, 0.008)
    W(waves(F(3502) - F(3165), r), 3165, 0.02)
    W(babble(F(3929) - F(3502), r, 260, 1.0), 3502, 0.007)
    W(breeze(F(4128) - F(3929), r, 0.7, bright=600), 3929, 0.012)
    # 1. the hook
    P(clink(r, f0=1800, dur=0.15, bright=0.6), 18, 0.02); P(ice_thud(r), 26, 0.05); P(sparkle(r, 0.6), 30, 0.025)
    P(pen_scratch(r, 0.6), 56, 0.035)
    P(creak(0.5, r, 70, 110, WOOD, rough=0.3), 96, 0.03); P(ice_thud(r), 104, 0.05); P(sparkle(r, 0.6), 112, 0.03)
    P(creak(0.8, r, 60, 90, WOOD, rough=0.3), 300, 0.025); P(creak(0.8, r, 60, 90, WOOD, rough=0.3), 360, 0.02)
    P(puff(r, 0.5), 283, 0.03)
    P(whoosh(0.5, r, 0.5, 200, 1500, 0.8, 0.1), 398, 0.04); P(whoosh(0.3, r, 0.4, 400, 3000, 0.8, 0.1), 428, 0.04); P(ice_thud(r), 436, 0.06); P(puff(r, 0.6), 437, 0.04); P(drip(r), 441, 0.02)
    # 2. Boston 1806
    P(paper_slap(r, 0.5), 472, 0.035)
    for fr in range(523, 562, 13): P(step(r, 0.5), fr, 0.03)
    for i, fr in enumerate(range(706, 728, 3)): P(coin(r, 0.8), fr, 0.025, 0.2 * (i % 2 * 2 - 1))
    P(sparkle(r, 0.8), 712, 0.03); P(thunk(r, 0.8), 752, 0.05); P(sparkle(r, 0.7), 768, 0.03)
    P(flutter(r, 0.4), 783, 0.03); P(whoosh(0.3, r, 0.5, 400, 3200, 0.8, 0.1), 907, 0.05)
    P(creak(0.4, r, 70, 110, WOOD, rough=0.3), 922, 0.035); P(thunk(r, 0.5), 930, 0.035); P(sparkle(r, 0.9), 932, 0.035)
    # 3. Martinique
    P(ding(r, 0.6), 1104, 0.035); P(low_hit(r, 0.5), 1104, 0.03)
    P(tick(r, 0.8), 1186, 0.03); P(clink(r, f0=2600, dur=0.1, bright=0.7), 1188, 0.02); P(puff(r, 0.5), 1206, 0.03)
    P(whoosh(0.6, r, 0.3, 200, 1200, 0.8, 0.1), 1272, 0.025); P(whoosh(0.5, r, 0.3, 200, 1200, 0.8, 0.1), 1288, 0.02)
    for fr in range(1416, 1487, 9): P(drip(r), fr, 0.018, (fr % 3 - 1) * 0.3)
    P(pen_scratch(r, 0.9), 1490, 0.03); P(paper_slap(r, 0.4), 1500, 0.02)
    W(babble(F(1570) - F(1524), r, 300, 1.2), 1524, 0.012)
    # 4. the idea
    P(ding(r, 0.7), 1669, 0.035)
    # 5. FREE
    P(whoosh(0.3, r, 0.4, 300, 2500, 0.8, 0.1), 1741, 0.04); P(wood_clack(r, 0.5), 1744, 0.04); P(sparkle(r, 1.0), 1779, 0.04); P(ding(r, 0.5), 1780, 0.025)
    W(babble(F(1858) - F(1794), r, 300, 1.1), 1794, 0.012); P(ice_thud(r, 0.6), 1808, 0.03)
    P(clink(r, f0=2200, dur=0.15, bright=0.6), 1849, 0.02); P(sip(r), 1858, 0.04); P(clink(r, f0=2600, dur=0.1), 1862, 0.015); P(sparkle(r, 0.8), 1872, 0.03)
    P(sparkle(r, 0.6), 1914, 0.025); P(sip(r, 0.6), 1933, 0.025); P(sip(r, 0.6), 1949, 0.02)
    P(clink(r, f0=1900, dur=0.2, bright=0.6), 1960, 0.025); P(clink(r, f0=2300, dur=0.2, bright=0.6), 1972, 0.02)
    P(sip(r), 1990, 0.035); P(clink(r, f0=2500, dur=0.1), 1994, 0.015); P(sip(r, 0.7), 2004, 0.03)
    P(thunk(r, 0.3), 2108, 0.03); P(sparkle(r, 0.6), 2112, 0.025); P(pen_scratch(r, 0.5), 2118, 0.02)
    P(clink(r, f0=2200, dur=0.15, bright=0.6), 2144, 0.02); P(sip(r), 2155, 0.04); P(sparkle(r, 0.7), 2172, 0.03)
    P(whoosh(0.8, r, 0.2, 2000, 6000, 0.8, 0.2, air=0.6), 2206, 0.012); P(puff(r, 0.6), 2239, 0.035)
    for i, fr in enumerate(range(2270, 2292, 5)): P(step(r, 0.4), fr, 0.025)
    for i, fr in enumerate((2300, 2304, 2308)): P(coin(r, 0.8), fr, 0.025)
    # 6. 1833 + the voyage
    P(paper_slap(r, 0.5), 2444, 0.035)
    for fr in (2488, 2504, 2518): P(ice_thud(r, 0.7), fr, 0.035)
    P(creak(0.9, r, 60, 90, WOOD, rough=0.3), 2530, 0.03); P(whoosh(1.0, r, 0.3, 200, 1200, 0.8, 0.2), 2540, 0.03)
    P(flutter(r, 0.4), 2592, 0.03); P(paper_slap(r, 0.3), 2657, 0.02)
    P(ding(r, 0.6), 2735, 0.03); P(ding(r, 0.6), 2752, 0.03)
    P(clink(r, f0=1700, dur=0.1), 2776, 0.015)
    # 7. Calcutta
    P(bell(r, 523, 1.0), 2928, 0.03); P(bell(r, 392, 1.0), 2950, 0.02)
    P(creak(0.4, r, 70, 110, WOOD, rough=0.3), 2978, 0.035); P(sparkle(r, 0.9), 2988, 0.035)
    P(pen_scratch(r, 0.4), 3008, 0.03); P(low_hit(r, 0.6), 3029, 0.04); P(puff(r, 0.6), 3029, 0.03)
    W(babble(F(3104) - F(3047), r, 300, 1.4), 3047, 0.02)
    for i, fr in enumerate(range(3049, 3086, 4)): P(step(r, 0.5), fr, 0.025, (i % 3 - 1) * 0.4)
    for fr in range(3086, 3104, 4): P(clap(r), fr, 0.02, ((fr // 4) % 3 - 1) * 0.4)
    P(sparkle(r, 0.5), 3146, 0.025)
    # 8. ballast
    P(creak(1.0, r, 50, 80, WOOD, rough=0.4), 3268, 0.04); P(creak(1.0, r, 50, 80, WOOD, rough=0.4), 3290, 0.035); P(whoosh(0.6, r, 0.4, 150, 900, 0.8, 0.2), 3270, 0.03)
    P(thunk(r, 0.9), 3320, 0.05); P(puff(r, 0.5), 3322, 0.03)
    P(whoosh(0.5, r, 0.6, 300, 3000, 0.8, 0.1), 3386, 0.05); P(sparkle(r, 1.0), 3398, 0.04); P(tock(r, True), 3437, 0.035); P(ice_thud(r, 0.6), 3450, 0.03)
    P(creak(1.0, r, 60, 90, WOOD, rough=0.2), 3460, 0.02)
    # 9. sold, profit, ice houses, the crown
    P(flutter(r, 0.3), 3506, 0.03); for_coins = [3522, 3525, 3528, 3531]
    for fr in for_coins: P(coin(r, 0.8), fr, 0.025)
    P(pen_scratch(r, 1.0), 3586, 0.025); P(sparkle(r, 0.7), 3618, 0.03)
    for fr in (3640, 3644, 3648, 3652, 3660): P(coin(r, 0.7), fr, 0.02)
    for fr in (3683, 3698, 3719): P(puff(r, 0.4), fr, 0.025)
    for fr in range(3752, 3796, 14): P(ice_thud(r, 0.5), fr, 0.02)
    P(sparkle(r, 0.6), 3756, 0.025); P(paper_slap(r, 0.5), 3834, 0.035)
    for fr in range(3866, 3896, 4): P(clap(r), fr, 0.025, ((fr // 4) % 3 - 1) * 0.4)
    P(whoosh(0.3, r, 0.5, 600, 4000, 0.8, 0.1), 3898, 0.04); P(clink(r, f0=2800, dur=0.3, bright=0.9), 3909, 0.035); P(sparkle(r, 1.0), 3910, 0.045)
    # 10. every winter
    for fr in (3960, 3995, 4030, 4065): P(ice_thud(r, 0.6), fr, 0.03)
    for i, fr in enumerate(range(3935, 4110, 15)): P(step(r, 0.4), fr, 0.02, (i % 3 - 1) * 0.3)
    P(sparkle(r, 0.8), 4099, 0.035)
    return fades(out, 0.005, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
