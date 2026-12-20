#!/usr/bin/env python3
"""Music + detailed SFX for "Knock Twice" (all original synthesis). usage: python3 audio21.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import low_hit, puff, tick, coin, murmur
from audio9 import voice_len, wood_clack, sparkle, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import ding, engine
from audio12 import passby, hum, beep, thunk, step
from audio13 import brake, tock

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0


def knock(r, a=1.0):
    """one knuckle rap on a wooden door: a short resonant thud + a click"""
    d = 0.25; t = tt(d); nz = r.standard_normal(len(t))
    y = resbank(nz * np.exp(-t / 0.004), [(180, 14, 1.0), (420, 18, 0.6), (900, 24, 0.3)]) * np.exp(-t / 0.05) + bp(nz, 1500, 5000, 1) * np.exp(-t / 0.006) * 0.4
    return fades(norm1(y) * a, 0.0005, 0.03)


def norm1(y): return y / max(1e-9, np.abs(y).max())


def slam(r, a=1.0):
    d = 0.9; t = tt(d); nz = r.standard_normal(len(t))
    y = lp(nz, 260) * np.exp(-t / 0.12) * 1.4 + bp(nz, 400, 3000, 1) * np.exp(-t / 0.03) + 0.4 * np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.2)
    return fades(norm1(y) * a, 0.001, 0.1)


def crash(r, a=1.0):
    """door kicked in: boom + splintering wood crackle"""
    d = 1.3; t = tt(d); nz = r.standard_normal(len(t)); y = lp(nz, 200) * np.exp(-t / 0.18) * 1.5 + bp(nz, 600, 5000, 1) * np.exp(-t / 0.08)
    for i in range(14): k = r.uniform(0.02, 0.6); j = ns(k); c = bp(r.standard_normal(ns(0.03)), 1500, 7000, 1) * np.exp(-np.arange(ns(0.03)) / SR / 0.006); y[j:j + len(c)] += c[:len(y) - j] * 0.6
    return fades(norm1(y) * a, 0.001, 0.15)


def heartbeat_beep(r, a=1.0):
    d = 0.14; t = tt(d); return fades(np.sin(2 * np.pi * 1000 * t) * a, 0.005, 0.04)


def music(N):
    r = rng(1301)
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
    D_ = [62, 65, 69, 74]; A7 = [57, 61, 64, 67]; Gm = [55, 58, 62, 67]; Dmaj = [62, 66, 69, 74]; Bb = [58, 62, 65, 70]
    pads(0, 183, [C, G, Am, F_], 0.42, warm=1000); mel(4, 180, HOPE, 0.05, "box", every=6)
    pads(183, 287, [Am, F_], 0.42, warm=700); mel(186, 284, SAD, 0.045, "box", every=6)
    arp(287, 427, [D_, A7], 0.5, sub=2, bright=0.6); pads(287, 427, [D_, A7], 0.34)
    pads(427, 703, [D_, Gm, A7, D_], 0.36, warm=900); arp(430, 700, [D_, Gm, A7, D_], 0.55, sub=2, bright=0.7); hit(688, 38, 0.3)
    pads(703, 1004, [Am, Dm, Em, Am], 0.4, warm=650); pulse(763, 1004, 45, 0.22, 1.0); pulse(940, 1004, 57, 0.18, 0.5); hit(1004, 31, 0.45)
    pads(1087, 1234, [Am, F_, Dm, Em], 0.42, warm=560)
    pads(1234, 1401, [F_, C, Am, G], 0.4, warm=900); mel(1240, 1398, CUR, 0.045, "vibes")
    pads(1401, 1553, [Am, F_, C, G], 0.42, warm=600); mel(1404, 1550, SAD, 0.05, "box", every=6); hit(1585, 33, 0.3)
    pads(1601, 1914, [F_, C, Dm, Bb], 0.42, warm=1000); mel(1604, 1910, HOPE, 0.05, "box", every=6)
    place(out, pan(glock(m2f(84), 0.6, r, 1.0), 0.2), F(1889), 0.2); place(out, pan(glock(m2f(88), 0.6, r, 1.0), 0.2), F(1897), 0.18)
    pads(1914, 1969, [Am, F_], 0.4, warm=700)
    pads(1969, 2056, [C, G], 0.4, warm=1000); arp(1972, 2056, [C, G], 0.6, sub=2, bright=0.6)
    for fr in (2056, 2077, 2099): hit(fr, 38 if fr != 2099 else 41, 0.3)
    pads(2112, 2364, [F_, C, Am, G], 0.42, warm=1000); mel(2160, 2240, HOPE, 0.06, "glock"); mel(2275, 2360, SAD, 0.045, "box", every=6)
    pads(2364, 2465, [D_, Bb, C, A7], 0.44, warm=1100); arp(2364, 2465, [D_, Bb, C, A7], 0.85, sub=2, bright=0.6); brushes(2364, 2465, 0.06)
    place(out, pad([m2f(x) for x in Dmaj], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2474), 0.7); hit(2474, 38, 0.35); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(2474), 0.22)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(1004)):ns(F(1087))] *= 0.25; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.12)


def sfx(N):
    r = rng(1303)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    W(bird_chirps(F(183), r, 0.5), 0, 0.01); W(breeze(F(183), r, 0.5, bright=800), 0, 0.008)
    for fr in (57, 67, 110, 118, 150, 158): P(knock(r), fr, 0.035, -0.2)
    P(pen_scratch(r, 0.8), 252, 0.035)
    P(engine(r, F(427) - F(287), 0.6, 1.0), 287, 0.035, 0.3); P(brake(r, 0.5), 326, 0.025); P(thunk(r, 0.6), 352, 0.04); P(passby(r, 1.6), 380, 0.04, -0.5)
    P(clink(r, f0=2200, dur=0.2, bright=0.5), 450, 0.02)
    P(slam(r), 688, 0.07); P(whoosh(0.3, r, 0.4, 500, 3000, 0.8, 0.1), 686, 0.03)
    for i, fr in enumerate(range(704, 762, 10)): P(tock(r, i % 2 == 0), fr, 0.03)
    for fr in (767, 775, 814, 819): P(knock(r), fr, 0.06, -0.2)
    W(babble(F(866) - F(840), r, 300, 1.0), 840, 0.012)
    P(whoosh(0.4, r, 0.6, 300, 3200, 0.8, 0.1), 866, 0.05); P(whoosh(0.4, r, 0.6, 300, 3200, 0.8, 0.1), 920, 0.05)
    for fr in range(944, 990, 12): P(step(r, 0.6), fr, 0.035)
    P(crash(r), 1004, 0.09); P(puff(r, 1.0), 1008, 0.04)
    P(thunk(r, 0.7), 1092, 0.04); P(clink(r, f0=900, dur=0.4, bright=0.3), 1096, 0.03)
    for fr in range(1150, 1601, 22): P(heartbeat_beep(r), fr, 0.012, 0.4)
    for fr in range(1610, 1914, 34): P(heartbeat_beep(r), fr, 0.01, 0.4)
    W(crickets(F(1914) - F(1601), r), 1601, 0.006)
    for fr in range(1452, 1500, 12): P(step(r, 0.5), fr, 0.03)
    P(paper_slap(r, 0.3), 1470, 0.02); P(paper_slap(r, 0.3), 1510, 0.02)
    P(sparkle(r, 0.6), 1889, 0.03)
    P(thunk(r, 0.4), 1945, 0.03); P(creak(0.3, r, 80, 120, WOOD, rough=0.3), 1950, 0.02)
    P(knock(r), 2005, 0.04, 0.4); P(knock(r), 2015, 0.04, 0.4); P(creak(0.4, r, 70, 110, WOOD, rough=0.3), 2030, 0.03)
    for fr in range(2034, 2056, 11): P(step(r, 0.5), fr, 0.03)
    P(wood_clack(r, 0.5), 2081, 0.05); P(clink(r, f0=1600, dur=0.15, bright=0.8), 2099, 0.02); P(puff(r, 0.4), 2103, 0.03)
    P(sparkle(r, 1.0), 2195, 0.04); P(sparkle(r, 0.8), 2250, 0.03)
    for i, fr in enumerate(range(2419, 2459, 10)): P(tock(r, i % 2 == 0), fr, 0.03)
    for fr in range(2366, 2416, 13): P(wood_clack(r, 0.3), fr, 0.02)
    P(knock(r), 2465, 0.06, -0.2); P(knock(r), 2473, 0.06, -0.2); P(creak(0.4, r, 70, 110, WOOD, rough=0.3), 2476, 0.03)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
