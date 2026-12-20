#!/usr/bin/env python3
"""Music + detailed SFX for "Eleven" (original synthesis). usage: python3 audio24.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, fades, pan, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import low_hit, puff, tick, coin
from audio9 import voice_len, wood_clack, sparkle, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import ding
from audio12 import thunk, step
from audio21 import norm1, slam
from audio22 import sip, bell, clap
from audio23 import buzz, snip, can_clank

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 112.0


def pour(dur, r, a=1.0):
    t = tt(dur); n = r.standard_normal(len(t)); y = bp(n, 600, 3000, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) + 0.3 * np.sin(2 * np.pi * (300 + 500 * t / dur) * t)
    return fades(norm1(y) * a, 0.05, 0.1)


def shatter(r, a=1.0):
    d = 0.9; t = tt(d); nz = r.standard_normal(len(t)); y = hp(nz, 2500) * np.exp(-t / 0.15)
    for i in range(18): k = r.uniform(0.0, 0.6); j = ns(k); c = resbank(r.standard_normal(ns(0.05)) * np.exp(-np.arange(ns(0.05)) / SR / 0.004), [(r.uniform(3000, 7000), 40, 1)]); y[j:j + len(c)] += c[:len(y) - j] * 0.5
    return fades(norm1(y) * a, 0.0005, 0.1)


def music(N):
    r = rng(2401)
    out = np.zeros((2, N))
    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4
    def jig(a, b, chords, lv, bright=0.7):  # 6/8 feel: triplet plucks
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            nt = ch[[0, 1, 2, 3, 2, 1][i % 6]] + 12
            place(out, pan(pluck(m2f(nt), 0.5, r, dur=0.35, bright=bright, pos=0.15), -0.3 + 0.6 * (i % 2)), t, 0.28 * lv)
            if i % 6 == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.6, bright=0.3, pos=0.25), 0), t, 0.45 * lv)
            t += B / 3 * 2; i += 1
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
    D_ = [50, 54, 57, 62]; G_ = [43, 47, 50, 55]; A_ = [45, 49, 52, 57]; Bm = [47, 50, 54, 59]; Em7 = [52, 55, 59, 62]
    pads(0, 682, [D_, G_, A_, D_], 0.32, warm=1100); jig(0, 682, [D_, G_, A_, D_], 0.7); brushes(0, 682, 0.05); hit(284, 31, 0.35); hit(545, 38, 0.3); hit(577, 40, 0.25)
    pads(682, 787, [Bm, Em7], 0.32, warm=800); pulse(682, 787, 47, 0.2, 0.5)
    pads(787, 1009, [G_, D_, A_, Bm], 0.34, warm=900); mel(790, 1005, CUR, 0.04, "vibes")
    pads(1009, 1297, [Bm, G_, Em7, A_], 0.36, warm=800); pulse(1009, 1297, 47, 0.2, 0.5); hit(1270, 31, 0.4)
    pads(1297, 1480, [D_, G_, A_, D_], 0.34, warm=1100); jig(1297, 1480, [D_, G_, A_, D_], 0.85); brushes(1297, 1480, 0.06)
    # 1480-1550 silence
    pads(1550, 1871, [Bm, G_, D_, A_], 0.42, warm=600); mel(1553, 1868, SAD, 0.05, "box", every=6); gl(1841, 88, 0.2)
    pads(1871, 2192, [G_, D_, Em7, A_], 0.4, warm=1300); mel(1874, 2190, HOPE, 0.045, "glock", every=6); hit(2174, 38, 0.25)
    pads(2192, 2288, [D_, A_], 0.36, warm=1100); gl(2229, 91, 0.2)
    pads(2288, 2444, [D_, Bm, G_, A_], 0.5, warm=1400); mel(2290, 2440, HOPE, 0.05, "box", every=4); gl(2398, 88, 0.25)
    pads(2444, 2676, [D_, G_, A_, D_], 0.34, warm=1100); jig(2444, 2676, [D_, G_, A_, D_], 0.75); brushes(2444, 2676, 0.05)
    place(out, pad([m2f(x) for x in [50, 57, 62, 66]], 1.6, 0.06, r, att=0.03, rel=1.2, warm=1300), F(2656), 0.7); hit(2656, 38, 0.3); gl(2656, 86, 0.25); gl(2660, 93, 0.2)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(1480)):ns(F(1550))] *= 0.0; k = ns(0.04); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.3)


def sfx(N):
    r = rng(2403)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    W(babble(F(1480), r, 260, 1.0), 0, 0.008); W(babble(F(1871) - F(1550), r, 260, 0.6), 1550, 0.003); W(babble(F(2676) - F(2444), r, 260, 1.0), 2444, 0.007)
    W(babble(F(1431) - F(1297), r, 300, 1.6), 1297, 0.016)
    for fr in (20, 60): P(clink(r, f0=2400, dur=0.15, bright=0.6), fr, 0.015, 0.4)
    P(pour(1.0, r), 104, 0.03); P(sip(r), 160, 0.035); P(clink(r, f0=2000, dur=0.12), 180, 0.015)
    P(sparkle(r, 0.5), 213, 0.02)
    P(creak(0.6, r, 50, 80, WOOD, rough=0.4), 272, 0.04); P(wood_clack(r, 0.9), 284, 0.05); P(puff(r, 0.7), 285, 0.04)
    P(ding(r, 0.5), 320, 0.02); P(sparkle(r, 0.4), 352, 0.02)
    for i, fr in enumerate(range(384, 440, 5)): P(clink(r, f0=2600 + (i % 3) * 200, dur=0.08, bright=0.7), fr, 0.012, -0.2 + 0.04 * i)
    P(slam(r, 0.5), 545, 0.04); P(puff(r, 0.4), 504, 0.02)
    P(whoosh(0.3, r, 0.3, 600, 3000, 0.8, 0.1), 706, 0.02); for_b = [745, 752, 760]
    for fr in for_b: P(sip(r, 0.4), fr, 0.012)
    P(paper_slap(r, 0.4), 840, 0.03); P(flutter(r, 0.3), 805, 0.02)
    P(shatter(r), 952, 0.05)
    P(whoosh(0.25, r, 0.5, 400, 3000, 0.8, 0.1), 1046, 0.04); P(thunk(r, 0.5), 1050, 0.03)
    P(sparkle(r, 0.4), 1100, 0.02)
    P(low_hit(r, 0.8), 1262, 0.04); P(whoosh(0.4, r, 0.4, 200, 1200, 0.8, 0.2), 1258, 0.03)
    for fr in range(1365, 1410, 8): P(clink(r, f0=1800 + 100 * (fr % 3), dur=0.08), fr, 0.012, 0.3)
    P(clink(r, f0=1500, dur=0.3, bright=0.4), 1411, 0.03); P(sparkle(r, 0.6), 1412, 0.025)
    P(sip(r), 1460, 0.04); P(puff(r, 0.5), 1480, 0.025)
    P(whoosh(1.4, r, 0.15, 300, 1500, 0.8, 0.3), 1640, 0.015)
    P(flutter(r, 0.3), 1768, 0.02); P(paper_slap(r, 0.3), 1791, 0.015)
    W(bird_chirps(F(1946) - F(1871), r, 0.5), 1871, 0.006)
    P(clink(r, f0=1400, dur=0.2), 1985, 0.02)
    P(pour(1.4, r), 2092, 0.03); P(flutter(r, 0.3), 2081, 0.02); P(wood_clack(r, 0.5), 2174, 0.04)
    P(paper_slap(r, 0.4), 2196, 0.02); P(clink(r, f0=2800, dur=0.12), 2240, 0.015)
    P(bell(r, 784, 1.0), 2290, 0.02); P(bell(r, 659, 1.0), 2330, 0.015)
    for fr in range(2300, 2386, 13): P(step(r, 0.3), fr, 0.015)
    for fr in (2405, 2415, 2427): P(puff(r, 0.2), fr, 0.012)
    P(flutter(r, 0.3), 2420, 0.02)
    for fr in range(2448, 2484, 12): P(step(r, 0.4), fr, 0.02)
    P(creak(0.5, r, 50, 80, WOOD, rough=0.4), 2486, 0.035); P(wood_clack(r, 0.5), 2487, 0.03)
    P(clink(r, f0=2200, dur=0.2), 2563, 0.02); P(clink(r, f0=2600, dur=0.15), 2640, 0.02); P(sparkle(r, 0.6), 2645, 0.025)
    return fades(out, 0.005, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
