#!/usr/bin/env python3
"""Music + detailed SFX for "Locker 217" (all original synthesis). usage: python3 audio20.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import low_hit, puff, tick, coin, murmur
from audio9 import voice_len, wood_clack, register, sparkle, bills, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch, barks
from audio11 import laugh, ding, stamp, engine
from audio12 import horn, passby, hum, beep, thunk, step, zip_
from audio13 import tock
from audio14 import crow

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 104.0


def rollup(r, dur, a=1.0):
    """a corrugated roll-up door: rattling slats + a ratchet tick, then the clunk at the top"""
    n = ns(dur); t = np.arange(n) / SR
    y = bp(r.standard_normal(n), 400, 3200, 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 18 * t))) * 0.6 + lp(r.standard_normal(n), 300) * 0.5
    c = thunk(r, 1.0); i = n - len(c); y[max(0, i):] += c[:n - max(0, i)] * 1.2
    return fades(y * a, 0.05, 0.05)


def ring(r, a=1.0):
    d = 1.0; t = tt(d); env = ((t % 0.5) < 0.35).astype(float)
    return fades((np.sin(2 * np.pi * 1350 * t) + 0.6 * np.sin(2 * np.pi * 1700 * t)) * env * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * a, 0.005, 0.05)


def neon(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 120 * t) * 0.5 + bp(r.standard_normal(n), 2000, 6000, 1) * 0.3 * (smooth_noise(n, r, 20) > 0.3)
    return fades(y * a, 0.02, 0.1)


def music(N):
    r = rng(1201)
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

    def pulse(a, b, note, lv):
        t = F(a)
        while t < F(b) - 0.1: place(out, pan(pluck(m2f(note), 0.7, r, dur=0.4, bright=0.2, pos=0.3), 0), t, lv); t += B

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    D_ = [62, 65, 69, 74]; Bb = [58, 62, 65, 70]; A7 = [57, 61, 64, 67]; Gm = [55, 58, 62, 67]; Dmaj = [62, 66, 69, 74]
    pads(0, 187, [Am, F_], 0.44, warm=650); mel(4, 184, SAD, 0.05, "box", every=6)
    pads(187, 388, [Am, F_, Dm, Em], 0.42, warm=580); mel(190, 384, SAD, 0.045, "box", -12, every=6); hit(354, 33, 0.28)
    pads(388, 709, [Dm, Am, Em, Am], 0.4, warm=800); pulse(462, 529, 45, 0.25); arp(392, 529, [Dm, Am], 0.55, sub=2, bright=0.55); hit(545, 38, 0.25)
    arp(709, 837, [D_, A7], 0.6, sub=2, bright=0.7); pads(709, 837, [D_, A7], 0.36)
    hit(842, 36, 0.25); hit(868, 31, 0.4); place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(868), 0.1)
    pads(876, 1065, [Am, F_, Dm, Am], 0.42, warm=560)
    pads(1065, 1369, [F_, C, Am, G], 0.42, warm=1000); mel(1068, 1364, HOPE, 0.05, "box", every=6)
    pads(1369, 1447, [C, G, Am, F_], 0.42); arp(1372, 1447, [C, G, Am, F_], 0.6, sub=2, bright=0.5)
    pads(1447, 1662, [D_, Bb, C, A7], 0.44, warm=1100); arp(1447, 1662, [D_, Bb, C, A7], 0.9, sub=2, bright=0.65); brushes(1495, 1662, 0.06)
    place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(1601), 0.12); mel(1605, 1660, HOPE, 0.06, "glock")
    pads(1662, 1839, [Dm, Gm, A7, Dm], 0.38, warm=900); mel(1665, 1835, CUR, 0.045, "vibes")
    pads(1839, 1971, [D_, Bb, C, A7], 0.44, warm=1100); arp(1839, 1971, [D_, Bb, C, A7], 0.9, sub=2, bright=0.65); brushes(1839, 1971, 0.06)
    place(out, pad([m2f(x) for x in Dmaj], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(1972), 0.7); hit(1972, 38, 0.4); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(1972), 0.22)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    return fades(out, 0.0, 0.12)


def sfx(N):
    r = rng(1203)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    W(murmur(F(108), r), 0, 0.01); P(bills(r, 0.5), 14, 0.05); P(bills(r, 0.4), 39, 0.04)
    P(flutter(r, 0.4), 112, 0.04)
    P(whoosh(0.6, r, 0.4, 300, 2000, 0.8, 0.1), 188, 0.04)
    for fr in range(196, 240, 14): P(step(r, 0.5), fr, 0.035)
    P(passby(r, 1.4), 205, 0.02, 0.6)
    P(zip_(r, 0.7), 250, 0.05); P(zip_(r, 0.6), 262, 0.04); P(thunk(r, 0.4), 268, 0.03)
    for i, fr in enumerate(range(298, 388, 18)): P(tock(r, i % 2 == 0), fr, 0.03)
    for fr in range(300, 350, 10): P(bills(r, 0.25), fr, 0.03)
    P(puff(r, 0.6), 372, 0.04)
    P(rollup(r, 1.4), 392, 0.06); W(murmur(F(709) - F(392), r), 392, 0.012)
    for fr in range(462, 529, 10): P(tick(r), fr, 0.035, 0.4)
    P(beep(r, 1600, 0.2), 529, 0.03, 0.4); P(whoosh(0.4, r, 0.4, 600, 3000, 0.8, 0.1), 529, 0.04); P(whoosh(0.5, r, 0.6, 300, 3200, 0.8, 0.1), 546, 0.06)
    P(puff(r, 0.4), 650, 0.03)
    P(laugh(r, 150, 1.0, 7), 744, 0.06, 0.3)
    P(whoosh(0.3, r, 0.4, 600, 3000, 0.8, 0.1), 840, 0.04); P(wood_clack(r, 0.9), 868, 0.08); P(stamp(r, 0.6), 870, 0.04)
    for fr in range(880, 912, 7): P(creak(0.25, r, 40, 70, WOOD, rough=0.4), fr, 0.03)
    P(thunk(r, 0.8), 912, 0.06); P(puff(r, 1.0), 914, 0.05)
    P(clink(r, f0=420, dur=0.6, bright=0.2), 940, 0.04, -0.3); P(clink(r, f0=360, dur=0.6, bright=0.2), 964, 0.04, 0.3)
    P(clink(r, f0=1800, dur=0.2, bright=0.6), 1020, 0.04); P(flutter(r, 0.4), 1047, 0.04)
    P(flutter(r, 0.3), 1081, 0.04); P(flutter(r, 0.3), 1097, 0.04); P(paper_slap(r, 0.4), 1149, 0.04)
    for i, fr in enumerate(range(1166, 1178, 2)): P(beep(r, 900 + 120 * (i % 4), 0.05), fr, 0.025)
    P(ring(r, 0.6), 1180, 0.025); P(whoosh(0.4, r, 0.6, 300, 3200, 0.8, 0.1), 1186, 0.05)
    W(breeze(F(1291) - F(1217), r, 0.6, bright=700), 1217, 0.012); P(crow(r), 1250, 0.025, -0.5); P(passby(r, 1.6), 1235, 0.02)
    P(engine(r, F(1408) - F(1369), 0.6, 1.0), 1369, 0.04); P(passby(r, 1.0), 1390, 0.03)
    P(barks(r, "beagle", 2, gap=0.25), 1412, 0.03, 0.3); P(thunk(r, 0.5), 1440, 0.03)
    P(flutter(r, 0.4), 1450, 0.04); P(ring(r, 1.0), 1472, 0.03); P(thunk(r, 0.3), 1481, 0.02)
    P(neon(r, 1.0), 1505, 0.03); P(hum(r, 1.4, 120), 1520, 0.012)
    for fr in range(1545, 1580, 14): P(step(r, 0.4), fr, 0.025)
    P(pen_scratch(r, 0.6), 1590, 0.035); P(paper_slap(r, 0.5), 1601, 0.04); P(sparkle(r, 1.0), 1612, 0.04)
    W(crickets(F(1700) - F(1662), r), 1662, 0.008)
    for fr in (1712, 1738, 1764): P(clink(r, f0=2400, dur=0.2, bright=0.6), fr, 0.03)
    for fr in range(1795, 1835, 9): P(step(r, 0.4), fr, 0.025, r.uniform(-0.4, 0.4))
    W(murmur(F(1902) - F(1839), r), 1839, 0.014); P(rollup(r, 1.0), 1842, 0.03)
    for fr in range(1852, 1900, 12): P(step(r, 0.5), fr, 0.03)
    P(whoosh(0.4, r, 0.4, 600, 3000, 0.8, 0.1), 1937, 0.04); P(ding(r, 0.8), 1972, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
