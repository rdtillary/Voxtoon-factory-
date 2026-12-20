#!/usr/bin/env python3
"""Music + detailed SFX for "Same Time Next Month" (original synthesis). usage: python3 audio23.py <voice.wav> <outdir>"""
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
from audio21 import knock, norm1, slam
from audio22 import sip, bell, clap

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 92.0


def buzz(dur, r, a=1.0):
    """hair clippers: 120 Hz hum + buzzy harmonics + a little noise"""
    t = tt(dur); y = sum(np.sin(2 * np.pi * 120 * k * t) / k for k in range(1, 9)) + 0.25 * bp(r.standard_normal(len(t)), 1500, 5000, 1)
    y *= 0.8 + 0.2 * np.sin(2 * np.pi * 7 * t)
    return fades(norm1(y) * a, 0.03, 0.06)


def snip(r, a=1.0):
    d = 0.08; t = tt(d); nz = r.standard_normal(len(t)); return fades(norm1(resbank(nz * np.exp(-t / 0.002), [(3200, 30, 1), (5200, 40, 0.6)]) * np.exp(-t / 0.02)) * a, 0.0005, 0.01)


def doorbell(r, a=1.0):
    d = 1.6; t = tt(d); y = sum(w * np.sin(2 * np.pi * f * t) * np.exp(-t / dec) for f, w, dec in [(1568, 1, 0.5), (2093, 0.6, 0.35), (3136, 0.3, 0.2), (1975, 0.4, 0.4)])
    return fades(norm1(y) * a, 0.002, 0.2)


def sizzle(dur, r, a=1.0):
    t = tt(dur); n = r.standard_normal(len(t)); y = hp(n, 3000) * (0.6 + 0.4 * (r.random(len(t)) > 0.995).astype(float).cumsum() % 2)
    return fades(norm1(y) * a, 0.2, 0.3)


def can_clank(r, a=1.0):
    d = 0.5; t = tt(d); nz = r.standard_normal(len(t)); return fades(norm1(resbank(nz * np.exp(-t / 0.003), [(900, 20, 1), (1700, 25, 0.6), (2600, 30, 0.4)]) * np.exp(-t / 0.12)) * a, 0.0005, 0.05)


def music(N):
    r = rng(2301)
    out = np.zeros((2, N))

    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4

    def walk(a, b, chords, lv):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 2, 1, 2][i % 4]] - 12), 0.7, r, dur=0.6, bright=0.25, pos=0.25), 0), t, 0.42 * lv); t += B; i += 1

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
    Fmaj7 = [53, 57, 60, 64]; Cmaj7 = [48, 52, 55, 59]; Am7 = [45, 48, 52, 55]; Dm7 = [50, 53, 57, 60]; G7 = [43, 47, 50, 53]; Em7 = [52, 55, 59, 62]
    # Brooklyn: warm jazz walk + brushes + vibes
    pads(0, 455, [Cmaj7, Am7, Dm7, G7], 0.36, warm=1100); walk(0, 455, [Cmaj7, Am7, Dm7, G7], 0.7); brushes(0, 455, 0.05); mel(4, 450, CUR, 0.04, "vibes", every=6); gl(123, 88, 0.15); gl(138, 91, 0.12)
    # the shutdown + the mullet
    pads(455, 630, [Dm7, Em7], 0.36, warm=800); pulse(455, 630, 38, 0.2, 0.5); hit(500, 33, 0.3); hit(630, 31, 0.35)
    place(out, pan(pluck(m2f(79), 0.5, r, dur=0.5, bright=0.8, pos=0.2), 0.2), F(632), 0.3); place(out, pan(pluck(m2f(74), 0.5, r, dur=0.5, bright=0.8, pos=0.2), 0.2), F(638), 0.25)
    # 18, Saturday, chair three: tender
    pads(645, 968, [Fmaj7, Cmaj7, Am7, G7], 0.4, warm=1000); mel(648, 965, HOPE, 0.045, "box", every=6)
    # the slam + $3,000
    hit(1014, 31, 0.45); pads(1014, 1105, [Fmaj7, G7], 0.4, warm=1200); gl(1047, 88, 0.25); gl(1052, 95, 0.2)
    pads(1105, 1265, [Cmaj7, Am7, Dm7, G7], 0.36, warm=1100); walk(1105, 1265, [Cmaj7, Am7, Dm7, G7], 0.6); brushes(1105, 1265, 0.05)
    # hands shake -> father
    pads(1265, 1429, [Am7, Fmaj7, Dm7, Em7], 0.44, warm=600); pulse(1265, 1429, 45, 0.18, 1.0); hit(1412, 33, 0.35)
    # flashback
    pads(1429, 1586, [Am, F_, Dm, Em], 0.42, warm=500); mel(1432, 1584, SAD, 0.05, "box", every=6)
    # what he could do: haircuts
    pads(1586, 1792, [Fmaj7, Cmaj7, Dm7, G7], 0.4, warm=1000); mel(1590, 1790, HOPE, 0.045, "glock", every=6)
    # "I've known since I was 12": swell
    pads(1792, 1938, [Am7, Fmaj7, Cmaj7, G7], 0.48, warm=1200); mel(1795, 1935, SAD, 0.04, "box", every=6)
    # DEAD SILENT 1938-2005: nothing
    pads(2005, 2194, [Fmaj7, Am7, Dm7, Em7], 0.36, warm=700); mel(2050, 2190, SAD, 0.04, "box", every=8)
    # the fade, the cash back, the honest thing: rising
    pads(2194, 2381, [Fmaj7, G7, Em7, Am7], 0.44, warm=1200); pulse(2194, 2381, 41, 0.14, 1.0); gl(2234, 88, 0.15)
    # "Free. Same as always. Same time next month, son."
    pads(2381, 2461, [Cmaj7, Fmaj7], 0.48, warm=1300); gl(2381, 84, 0.18)
    place(out, pad([m2f(x) for x in [48, 55, 60, 64, 67]], 1.6, 0.06, r, att=0.03, rel=1.2, warm=1300), F(2455), 0.7); hit(2455, 36, 0.3); gl(2455, 84, 0.25); gl(2459, 91, 0.2)
    ir = make_ir(1.4, 7, hf=1.3); out = out + 0.16 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(1938)):ns(F(2005))] *= 0.0; k = ns(0.05); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.3)


def sfx(N):
    r = rng(2303)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    W(breeze(F(58), r, 0.5, bright=600), 0, 0.012); W(babble(F(58), r, 260, 0.8), 0, 0.006)
    for fr in range(4, 56, 16): P(step(r, 0.4), fr, 0.02, -0.3)
    # haircuts: buzz + snips
    for a, b in [(60, 100), (123, 153), (1270, 1376), (2194, 2234)]: P(buzz(F(b) - F(a), r), a, 0.018, 0.1)
    for fr in (1650, 1662, 1674, 1686): P(snip(r), fr, 0.03)
    P(coin(r, 0.6), 104, 0.02); P(coin(r, 0.6), 108, 0.02)
    P(whoosh(0.2, r, 0.4, 600, 3000, 0.8, 0.1), 160, 0.02)
    P(creak(0.4, r, 80, 120, WOOD, rough=0.3), 232, 0.02)
    P(wood_clack(r, 0.6), 302, 0.04); P(paper_slap(r, 0.3), 303, 0.02)
    for fr in (336, 363, 397): P(pen_scratch(r, 0.4), fr, 0.025)
    P(whoosh(0.25, r, 0.5, 400, 3200, 0.8, 0.1), 500, 0.04); for_snips = [510, 516]
    for fr in for_snips: P(snip(r), fr, 0.04)
    P(puff(r, 0.5), 632, 0.035); P(sparkle(r, 0.5), 634, 0.02)
    for fr in range(648, 690, 14): P(step(r, 0.45), fr, 0.025)
    P(paper_slap(r, 0.5), 693, 0.03); P(thunk(r, 0.8), 740, 0.05)
    P(doorbell(r), 761, 0.04); P(creak(0.5, r, 70, 110, WOOD, rough=0.3), 762, 0.025)
    for fr in range(770, 806, 12): P(step(r, 0.45), fr, 0.025)
    P(sparkle(r, 0.5), 818, 0.02); P(creak(0.6, r, 60, 90, WOOD, rough=0.2), 869, 0.03); P(flutter(r, 0.4), 878, 0.035)
    P(tick(r, 0.6), 940, 0.03)
    P(flutter(r, 0.3), 980, 0.025); P(slam(r, 0.7), 1014, 0.06); P(coin(r, 0.8), 1017, 0.03); P(coin(r, 0.7), 1021, 0.02)
    P(sparkle(r, 1.0), 1048, 0.035)
    P(pen_scratch(r, 1.0), 1106, 0.025); P(sparkle(r, 0.5), 1146, 0.02)
    W(sizzle(F(1228) - F(1186), r), 1186, 0.012)
    for fr in (1190, 1206, 1222): P(wood_clack(r, 0.3), fr, 0.02)
    for fr in (1236, 1252): P(coin(r, 0.7), fr, 0.025)
    P(low_hit(r, 0.5), 1412, 0.03)
    W(crickets(F(1586) - F(1429), r), 1429, 0.006)
    for fr in range(1432, 1478, 14): P(step(r, 0.45), fr, 0.025)
    P(flutter(r, 0.3), 1512, 0.02); P(can_clank(r), 1548, 0.04); P(can_clank(r, 0.5), 1556, 0.025)
    P(doorbell(r, 0.8), 1592, 0.025)
    P(sparkle(r, 0.6), 1700, 0.025)
    for fr in range(1742, 1790, 10): P(whoosh(0.3, r, 0.2, 300, 1500, 0.8, 0.1), fr, 0.008)
    P(paper_slap(r, 0.3), 1824, 0.02)
    P(thunk(r, 0.3), 2014, 0.03)
    W(babble(F(2150) - F(2103), r, 300, 1.2), 2103, 0.008)
    P(flutter(r, 0.4), 2156, 0.03)
    for fr in range(2160, 2192, 8): P(puff(r, 0.2), fr, 0.01)
    P(whoosh(0.3, r, 0.3, 800, 4000, 0.8, 0.1), 2222, 0.02)
    P(whoosh(0.8, r, 0.25, 200, 1200, 0.8, 0.2), 2242, 0.02); P(paper_slap(r, 0.2), 2268, 0.015)
    P(doorbell(r, 0.6), 2440, 0.015)
    return fades(out, 0.005, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
