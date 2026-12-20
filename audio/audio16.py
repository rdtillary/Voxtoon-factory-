#!/usr/bin/env python3
"""Music + detailed SFX for "The Free Bottle" (all original synthesis). usage: python3 audio16.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import rustle, low_hit, puff, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, sparkle, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import paper_slap, flutter, latch, hinge, pen_scratch, porch_step, sneaker_scuff
from audio11 import laugh, ding, stamp
from audio12 import passby, hum, beep, thunk, step, zip_, norm
from audio15 import bell, crinkle

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0


def knock(r, a=1.0):
    d = 0.18; t = tt(d); nz = r.standard_normal(len(t))
    return fades((np.sin(phase(150 * (1 + 0.6 * np.exp(-t / 0.01)))) * np.exp(-t / 0.035) + bp(nz, 400, 3000, 1) * np.exp(-t / 0.01) * 0.6 + modal(d, [(310, 0.5, 0.05)], r) * 0.4) * a, 0, 0.02)


def door_slam(r, a=1.0):
    d = 1.0; t = tt(d); nz = r.standard_normal(len(t))
    y = np.sin(phase(70 * (1 + 0.8 * np.exp(-t / 0.02)))) * np.exp(-t / 0.12) * 1.4 + bp(nz, 200, 3000, 1) * np.exp(-t / 0.04) * 0.9 + modal(d, [(180, 0.6, 0.3), (410, 0.4, 0.2), (2400, 0.2, 0.05)], r) * 0.5
    return fades(norm(y, a), 0, 0.1)


def hoof(r, dur, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0; i = 0
    while t < dur - 0.1:
        c = bp(r.standard_normal(ns(0.06)), 500, 3500, 1) * np.exp(-tt(0.06) / 0.012) + np.sin(phase(260)) * np.exp(-tt(0.06) / 0.015) * 0.5; j = ns(t); y[j:j + len(c)] += c[:len(y) - j] * (1.0 if i % 2 else 0.7); t += 0.12 if i % 2 else 0.2; i += 1
    return fades(y * a, 0.2, 0.3)


def spritz(r, a=1.0):
    d = 0.35; t = tt(d); return fades(bp(r.standard_normal(len(t)), 3000, 11000, 1) * np.exp(-t / 0.09) * a, 0.003, 0.05)


def pour(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    y = bp(r.standard_normal(n), 800, 4000, 1) * (0.6 + 0.4 * smooth_noise(n, r, 8)) + np.sin(phase(600 + 300 * t / dur)) * 0.15
    return fades(y * a, 0.05, 0.1)


def glass_tink(r, a=1.0):
    return clink(r, f0=r.uniform(2800, 4200), dur=0.3, bright=0.9) * a


def cork(r, a=1.0):
    d = 0.12; t = tt(d); return fades(np.sin(phase(700 * (1 - 0.5 * t / d))) * np.exp(-t / 0.03) * a, 0, 0.02)


def music(N):
    r = rng(671)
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
            place(out, pan(pluck(m2f(ch[[0, 2, 1, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.5, bright=bright, pos=0.18), -0.25 + 0.5 * (i % 2)), t, 0.32 * lv)
            if i % (sub * 4) == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.9, bright=0.25, pos=0.25), 0), t, 0.5 * lv)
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

    def waltz(a, b, chords, lv):
        """old-time parlour waltz: bass on 1, plucked chord on 2 and 3"""
        t, i = F(a), 0; bb = B * 0.75
        while t < F(b) - 0.05:
            ch = chords[(i // 3 // 2) % len(chords)]
            if i % 3 == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.8, bright=0.3, pos=0.25), 0), t, 0.5 * lv)
            else:
                for n in ch[1:]: place(out, pan(pluck(m2f(n), 0.45, r, dur=0.35, bright=0.45, pos=0.2), 0.2), t, 0.16 * lv)
            t += bb; i += 1

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    # 1880s: a parlour waltz with a music-box melody
    pads(0, 337, [C, G, Am, F_], 0.35, warm=900); waltz(0, 337, [C, G, Am, F_], 0.9); mel(2, 330, HOPE, 0.05, "box", every=6); hit(159, 33, 0.25)
    # the slam: dead stop, then low
    pads(337, 428, [Am, Em], 0.45, warm=620); hit(372, 31, 0.45)
    # the idea, at night: curious vibes
    pads(428, 620, [F_, G, C, Am], 0.4, warm=900); mel(450, 616, CUR, 0.05, "vibes"); place(out, pan(glock(m2f(84), 0.6, r, 1.0), 0.1), F(457), 0.2)
    # the tavern: comic plucks
    pads(620, 791, [Dm, Am], 0.4, warm=800); arp(620, 791, [Dm, Am], 0.7, sub=2, bright=0.5)
    # doors open, no sales: waltz again but minor
    pads(791, 1010, [Am, F_, Dm, Em], 0.42, warm=700); waltz(791, 1010, [Am, F_, Dm, Em], 0.8); mel(966, 1006, SAD, 0.06, "box", -12, every=6)
    # he notices: curious build
    pads(1010, 1209, [G, C, Am, Dm], 0.4); arp(1060, 1209, [G, C, Am, Dm], 0.7, sub=2, bright=0.55); mel(1066, 1205, CUR, 0.05, "vibes")
    # the craziest move, the company, the saleswomen: full band
    pads(1209, 1706, [C, G, Am, F_], 0.45); arp(1209, 1706, [C, G, Am, F_], 1.0, sub=2, bright=0.65)
    t, i = F(1286), 0
    while t < F(1706) - 0.05:
        if i % 4 in (0, 2): place(out, pan(kick(r), 0), t, 0.4)
        if i % 4 in (1, 3): place(out, pan(brush(0.6, r, 0.3), 0.05), t, 0.28)
        place(out, pan(brush(0.3, r, 0.12), 0.3), t + B / 2, 0.11); t += B; i += 1
    mel(1290, 1700, WIN, 0.06, "glock"); for_ = [place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(fr), 0.1) for fr in (1360, 1645)]
    # today: the museum, warm and wide
    pads(1706, 1969, [F_, C, G, Am], 0.42, warm=1000); arp(1706, 1969, [F_, C, G, Am], 0.6, sub=1, bright=0.45); hit(1955, 38, 0.3)
    # the callback: back to the parlour waltz, button on the last word
    pads(1969, 2047, [C, G], 0.38); waltz(1969, 2047, [C, G], 0.8)
    place(out, pad([m2f(x) for x in C], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2047), 0.7); place(out, pan(musicbox(m2f(84), 0.6, r, 1.6), 0.1), F(2047), 0.3); place(out, pan(pluck(m2f(48), 0.9, r, dur=1.0, bright=0.4), 0), F(2047), 0.55)
    ir = make_ir(1.3, 7, hf=1.3); out = out + 0.15 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(371)):ns(F(386))] = 0.04; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.1)


def sfx(N):
    r = rng(673)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    def street(a, b, lv=0.03):
        W(murmur(F(b) - F(a), r), a, lv * 0.7); W(breeze(F(b) - F(a), r, 0.5, bright=900), a, lv * 0.6)
        if b - a > 50: P(hoof(r, min(4.0, F(b) - F(a))), a + 6, lv * 0.7, -0.6)
    def walk(a, b, every=9, lv=0.035, pn=0.0):
        for fr in range(a, b, every): P(step(r, 0.7), fr, lv, pn)
    def climb(a, n=4, lv=0.04, pn=0.0):
        for k in range(n): P(porch_step(r, 0.7), a + k * 5, lv, pn)
    # 1 the hook: street, footsteps, the satchel jostling
    street(0, 115); walk(2, 63, 9, 0.04); for_ = [P(rustle(r, 0.15), fr, 0.02) for fr in range(6, 63, 18)]
    P(bird_chirps(2.0, r, 0.4), 10, 0.02, 0.5)
    # 2 the first bottle: a knock, the door, the bottle handed over, a spritz
    for fr in (66, 70, 74): P(knock(r), fr, 0.06, -0.1)
    P(latch(r), 82, 0.05); P(hinge(r, 0.6), 84, 0.04); P(glass_tink(r), 94, 0.04); P(cork(r), 104, 0.04); P(spritz(r), 108, 0.05); P(puff(r, 0.5), 112, 0.02)
    # 3 the ledger
    P(paper_slap(r, 0.5), 116, 0.05); P(flutter(r, 0.3), 120, 0.03); P(pen_scratch(r, 0.5), 137, 0.04); P(pen_scratch(r, 0.4), 154, 0.04); P(low_hit(r, 0.5), 159, 0.05)
    # 4 New York: the crane, horses and carts, a newsboy's bell, the paper
    street(176, 239, 0.04); P(hoof(r, 1.4), 178, 0.04, 0.4); P(whoosh(0.8, r, 0.4, 250, 2500, 0.8, 0.2), 178, 0.05); P(bell(r, 0.5), 196, 0.02, -0.6)
    P(paper_slap(r), 214, 0.07); P(flutter(r, 0.4), 216, 0.04); P(low_hit(r, 0.4), 218, 0.04)
    # 5 nobody buys: footsteps passing, each one a little sigh
    street(239, 337, 0.035)
    for j, t0 in enumerate((244, 270, 296, 318)): walk(t0, t0 + 34, 7, 0.035, -0.4 + j * 0.25)
    P(puff(r, 0.7), 323, 0.04)
    # 6 the knock, the slam
    for fr in (338, 342, 346): P(knock(r), fr, 0.07)
    P(latch(r), 352, 0.05); P(hinge(r, 0.4), 353, 0.04); P(door_slam(r), 371, 0.14); P(low_hit(r, 0.9), 371, 0.08); P(clink(r, f0=2600, dur=0.6, bright=0.8), 374, 0.03)
    P(puff(r, 0.8), 405, 0.03)
    # 7 into the attic at night: crickets, a window latch, pouring, corking, tinkling bottles
    W(crickets(F(521) - F(428), r), 428, 0.025); P(whoosh(0.8, r, 0.6, 250, 3000, 0.8, 0.15), 438, 0.08); P(hinge(r, 0.4), 448, 0.03)
    P(creak(0.5, r, 70, 110, WOOD, rough=0.25), 462, 0.03)
    for fr in range(470, 521, 16): P(pour(r, 0.25), fr, 0.04); P(cork(r), fr + 8, 0.04); P(glass_tink(r), fr + 10, 0.03)
    # 8-9 door after door; the pitch
    street(521, 620, 0.03)
    for t0 in (521, 545): climb(t0 - 1, 3, 0.04); P(knock(r), t0 + 2, 0.05); P(latch(r), t0 + 6, 0.04); P(glass_tink(r), t0 + 14, 0.03)
    P(glass_tink(r), 590, 0.03); P(spritz(r), 600, 0.04)
    # 10 the tavern: room, mugs, laughter
    W(babble(F(791) - F(620), r, 180, 1.0), 620, 0.03); P(clink(r, f0=900, dur=0.4, bright=0.3), 630, 0.05, 0.3); P(clink(r, f0=950, dur=0.4, bright=0.3), 660, 0.04, 0.3)
    P(laugh(r, 230, 1.0, 6), 650, 0.06, 0.3); P(laugh(r, 200, 1.0, 7), 690, 0.05, -0.2); P(wood_clack(r, 0.5), 710, 0.04); P(laugh(r, 240, 1.0, 5), 723, 0.05, 0.3)
    P(creak(0.5, r, 60, 90, WOOD, rough=0.25), 760, 0.03); P(puff(r, 0.8), 782, 0.04)
    # 11 ONE TAKE: doors, bottles handed over, steps down and up, the empty purse
    street(791, 1010, 0.03)
    P(glass_tink(r), 827, 0.04); P(spritz(r), 840, 0.04); P(paper_slap(r, 0.3), 862, 0.03); P(hinge(r, 0.3), 905, 0.03); P(latch(r), 912, 0.05)
    for k in range(4): P(porch_step(r, 0.7), 898 + k * 5, 0.04)
    walk(918, 930, 6, 0.04); climb(928, 3, 0.04); P(knock(r), 932, 0.05); P(latch(r), 934, 0.04); P(glass_tink(r), 945, 0.04); P(latch(r), 966, 0.05)
    P(rustle(r, 0.3), 968, 0.04)
    for fr in range(972, 1000, 4): P(coin(r), fr, 0.03, 0.2)
    P(low_hit(r, 0.4), 998, 0.04)
    # 12 THE WATCHER: the street across the road, carriages passing, women greeting him
    W(murmur(F(1209) - F(1010), r), 1010, 0.03); W(breeze(F(1209) - F(1010), r, 0.5, bright=800), 1010, 0.02)
    for fr in (1020, 1060, 1110, 1160, 1195): P(passby(r, 1.0), fr, 0.03, r.uniform(-0.7, 0.7)); P(hoof(r, 1.0), fr, 0.03, r.uniform(-0.6, 0.6))
    for t0 in (1040, 1088, 1140, 1178): walk(t0, t0 + 12, 6, 0.025, -0.4); P(laugh(r, 340, 1.0, 3), t0 + 14, 0.025); P(glass_tink(r), t0 + 20, 0.025)
    # 13 the satchel into the barrel; 14 the sign
    P(whoosh(0.4, r, 0.5, 300, 3000, 0.8, 0.08), 1238, 0.06); P(thunk(r), 1244, 0.08); P(paper_slap(r, 0.6), 1246, 0.04); P(low_hit(r, 0.5), 1244, 0.05)
    street(1286, 1385, 0.03); P(wood_clack(r, 0.6), 1336, 0.05); P(wood_clack(r, 0.6), 1346, 0.05); P(thunk(r, 0.8), 1360, 0.07); P(sparkle(r, 1.0), 1362, 0.06); P(bell(r), 1365, 0.04)
    # 15 he stops himself knocking
    for fr in (1388, 1398): P(knock(r, 0.8), fr, 0.04)
    P(rustle(r, 0.3), 1408, 0.03)
    # 16-17 her town: birds, a fence gate, a screen door, the sample case clasp, Rose's door
    W(bird_chirps(F(1706) - F(1444), r, 0.8), 1444, 0.03); W(breeze(F(1706) - F(1444), r, 0.6, bright=1000), 1444, 0.025)
    P(latch(r), 1470, 0.04); P(clink(r, f0=1600, dur=0.3, bright=0.6), 1482, 0.04); P(laugh(r, 380, 1.0, 4), 1504, 0.04, -0.3); P(laugh(r, 420, 1.0, 3), 1516, 0.03, -0.4)
    walk(1527, 1566, 8, 0.035); P(knock(r), 1566, 0.05); P(hinge(r, 0.5), 1570, 0.04); P(glass_tink(r), 1592, 0.04); P(spritz(r), 1598, 0.04)
    # 18 the chain grows; the town full of sample cases
    for fr in range(1616, 1656, 10): P(pen_scratch(r, 0.15), fr, 0.04); P(sparkle(r, 0.4), fr + 2, 0.02)
    P(whoosh(1.2, r, 0.5, 200, 2400, 0.8, 0.3), 1660, 0.06); W(babble(F(1706) - F(1662), r, 300, 1.0), 1662, 0.025)
    for fr in range(1664, 1704, 4): P(step(r, 0.5), fr, 0.02, r.uniform(-0.6, 0.6))
    # 19 FOUND FOOTAGE in the museum: phone mic, room hush, footsteps on wood, the zooms
    P(fades(bp(r.standard_normal(ns(F(219))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1706, 0.012); W(murmur(F(1925) - F(1706), r), 1706, 0.012); P(hum(r, F(1925) - F(1706), 50), 1706, 0.006)
    for fr in range(1710, 1920, 22): P(step(r, 0.6), fr, 0.02, r.uniform(-0.4, 0.4))
    P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1787, 0.05); P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1806, 0.04); P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1866, 0.04); P(beep(r, 1600, 0.05), 1904, 0.02)
    # 20 today: a car passing, the door, the catalogue
    P(passby(r, 1.4), 1925, 0.04, 0.5); P(latch(r), 1930, 0.04); P(paper_slap(r, 0.5), 1952, 0.05); P(sparkle(r, 0.8), 1955, 0.04)
    # 21 the ending: back in the 1880s, a knock, the first free bottle
    street(1969, 2057, 0.025); P(glass_tink(r), 1998, 0.04); P(spritz(r), 2011, 0.04); P(ding(r, 0.8), 2047, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
