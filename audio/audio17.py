#!/usr/bin/env python3
"""Music + detailed SFX for "Bees Khaatein" (all original synthesis). usage: python3 audio17.py <voice.wav> <outdir>
Mix rule (user, 2026-11-14): ambience beds sparse and low; spend the SFX budget on discrete actions between words."""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, hammer_hit, WOOD
from audio import rustle, low_hit, puff, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, sparkle, bills, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import paper_slap, flutter, latch, hinge, pen_scratch, barks, pant
from audio11 import laugh, ding, stamp, engine, crackle
from audio12 import horn, passby, hum, beep, thunk, step, zip_, norm
from audio14 import dhol, shehnai, crow, sizzle, bubble
from audio16 import door_slam

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 100.0


def snore(r, dur, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 1.0:
        d = 1.2; tt_ = tt(d); f0 = 70 * (1 + 0.1 * np.sin(np.pi * tt_ / d)); src = (((phase(f0) / (2 * np.pi)) % 1) * 2 - 1) + 0.5 * r.standard_normal(len(tt_))
        v = resbank(src, [(300, 3, 1.0), (700, 4, 0.5)]) * np.sin(np.pi * tt_ / d) ** 2; i = ns(t); y[i:i + len(v)] += v[:len(y) - i]; t += 2.4 + r.uniform(-0.2, 0.3)
    return fades(norm(y, a), 0.1, 0.1)


def truck_brake(r, a=1.0):
    d = 1.4; t = tt(d); sq = np.sin(phase(1500 - 300 * t / d)) * np.exp(-t / 0.3) * 0.3
    h = bp(r.standard_normal(len(t)), 1800, 8000, 1) * np.clip((t - 0.3) / 0.05, 0, 1) * np.exp(-np.clip(t - 0.3, 0, 9) / 0.35)
    return fades((sq + h) * a, 0.01, 0.1)


def diesel(r, dur, a=1.0):
    return engine(r, dur, 0.55, a)


def car_door(r, a=1.0):
    d = 0.4; t = tt(d); nz = r.standard_normal(len(t))
    return fades(norm(np.sin(phase(110 * (1 + 0.6 * np.exp(-t / 0.015)))) * np.exp(-t / 0.08) + bp(nz, 300, 3000, 1) * np.exp(-t / 0.02) * 0.6, a), 0, 0.04)


def splash(r, a=1.0):
    d = 0.7; t = tt(d); return fades(bp(r.standard_normal(len(t)), 600, 7000, 1) * np.exp(-t / 0.18) * a, 0.005, 0.05)


def chalk(r, a=1.0):
    d = 0.18; t = tt(d); return fades(bp(r.standard_normal(len(t)), 1500, 6000, 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 90 * t))) * np.sin(np.pi * t / d) * a, 0.005, 0.02)


def rope_creak(r, a=1.0):
    return creak(0.5, r, 50, 80, [(220, 8, 1.0), (520, 10, 0.5)], rough=0.3, noise=0.06) * a


def music(N):
    r = rng(771)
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

    def dholak(a, b, lv=1.0):
        t, i = F(a), 0; pat = [(0, 0), (0.75, 1), (1.0, 0), (1.5, 1), (2.0, 0), (2.75, 1), (3.0, 0), (3.5, 1)]
        while t < F(b) - 0.1:
            for (x, hi) in pat:
                ts = t + x * B
                if ts < F(b) - 0.05: place(out, pan(dhol(r, bool(hi)), -0.15 if hi else 0.1), ts, (0.3 if hi else 0.5) * lv)
            t += B * 4

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    D_ = [62, 65, 69, 74]; Gm = [55, 58, 62, 67]; A7 = [57, 61, 64, 67]; Bb = [58, 62, 65, 70]
    # dawn: warm, curious
    pads(0, 189, [D_, Gm], 0.4, warm=1000); mel(4, 186, CUR, 0.05, "vibes")
    # sinking: hollow minor; the AC restaurant's glitzy bit (comic)
    pads(189, 547, [Am, F_, Dm, Em], 0.48, warm=620); mel(192, 300, SAD, 0.05, "box", every=6); arp(240, 377, [Am, Dm], 0.5, sub=2, bright=0.6); hit(523, 33, 0.35)
    # the board + Khanna mocks
    pads(547, 833, [D_, Bb, Gm, A7], 0.42, warm=900); arp(547, 833, [D_, Bb, Gm, A7], 0.7, sub=2, bright=0.5); hit(760, 38, 0.28)
    # the night one take: low, warm, slightly tense under Kamla
    pads(833, 1181, [Dm, Am, F_, Em], 0.45, warm=700); mel(840, 1170, SAD, 0.05, "box", -12, every=6)
    # fifteen nights: building
    pads(1181, 1290, [G, C, Am, Dm], 0.42); arp(1186, 1290, [G, C, Am, Dm], 0.7, sub=2, bright=0.55); hit(1262, 43, 0.32)
    # the morning: hope -> the cars stop -> "क्यों?"
    pads(1290, 1547, [C, G, Am, F_], 0.42); arp(1330, 1547, [C, G, Am, F_], 0.85, sub=2, bright=0.6); mel(1336, 1540, HOPE, 0.06, "glock")
    # the highway rule: the dhol comes in, full band to the paid installment
    pads(1556, 2080, [D_, Bb, C, A7], 0.45, warm=1000); arp(1556, 2080, [D_, Bb, C, A7], 1.0, sub=2, bright=0.65); dholak(1556, 2080, 0.9)
    for fr in (1822, 1989): place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(fr), 0.1)
    # real life + the callback: warm, a shehnai line, button on the last word
    pads(2080, 2459, [D_, Gm, A7, D_], 0.42, warm=1100); arp(2080, 2459, [D_, Gm, A7, D_], 0.6, sub=1, bright=0.45)
    for (fr, m_, d) in [(2380, 74, 1.0), (2400, 77, 0.6), (2412, 79, 1.2), (2440, 77, 0.8)]: place(out, pan(shehnai(m2f(m_), d, r), 0.1), F(fr), 0.12)
    place(out, pad([m2f(x) for x in D_], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2459), 0.7); place(out, pan(dhol(r), 0), F(2459), 0.8); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(2459), 0.22)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(1547)):ns(F(1556))] = 0.05; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.12)


def sfx(N):
    r = rng(773)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    def highway(a, b, lv=0.015):
        W(breeze(F(b) - F(a), r, 0.5, bright=800), a, lv)
        for fr in range(a + 12, b - 20, 60): P(passby(r, 1.4), fr, lv * 2.2, r.uniform(-0.8, 0.8))
    # 1 dawn: birds (low), the cot set down, rope creak, a dog
    W(bird_chirps(F(189), r, 0.5), 0, 0.012); P(rope_creak(r), 12, 0.04); P(thunk(r, 0.7), 24, 0.06); P(barks(r, "beagle", 1, gap=0.2), 60, 0.035, -0.3)
    # 2 night: crickets low, snores, Raju's chai glass, the lantern
    W(crickets(F(189) - F(76), r), 76, 0.012); P(snore(r, 3.6), 80, 0.04, -0.3); P(clink(r, f0=2400, dur=0.25, bright=0.6), 112, 0.03, 0.3); P(laugh(r, 220, 1.0, 3), 176, 0.025, 0.3); P(creak(0.3, r, 120, 180, WOOD, rough=0.3), 158, 0.02, -0.4)
    # 3 empty dhaba: a fly, a pan clink, a sigh
    P(sizzle(r, 1.0), 192, 0.015, -0.4); P(clink(r, f0=1200, dur=0.3, bright=0.4), 222, 0.03, -0.3); P(puff(r, 0.8), 230, 0.04)
    # 4-5 the AC restaurant: ribbon snip, cheer, confetti, car doors, a horn
    P(clink(r, f0=3200, dur=0.15, bright=0.9), 291, 0.05); P(sparkle(r, 1.0), 292, 0.05); P(laugh(r, 240, 1.0, 5), 294, 0.04)
    for fr in (318, 335, 352): P(car_door(r), fr, 0.04, r.uniform(-0.6, 0.6))
    P(horn(r, 0.25, 470), 344, 0.02, 0.6)
    # 6-7 the book, the kist
    P(pen_scratch(r, 0.5), 386, 0.04); P(paper_slap(r, 0.5), 421, 0.05); P(tick(r), 439, 0.04); P(paper_slap(r), 468, 0.06); P(low_hit(r, 0.6), 494, 0.05); P(stamp(r, 0.6), 523, 0.06)
    # 8-9 hammering the board in
    for fr in (552, 558, 564, 570): P(hammer_hit(r, 0.8), fr, 0.06, -0.2)
    P(wood_clack(r, 0.6), 607, 0.04); P(wood_clack(r, 0.6), 630, 0.04)
    # 10-11 Khanna laughs; dead cut
    P(laugh(r, 190, 1.0, 7), 697, 0.05, 0.3); P(laugh(r, 260, 1.0, 4), 707, 0.03, 0.5); P(low_hit(r, 0.5), 761, 0.05)
    P(diesel(r, F(833) - F(800)), 800, 0.04, -0.6); P(truck_brake(r), 818, 0.05, -0.4)
    # 12 ONE TAKE at night: plates, chai, eating, cots creaking, Kamla's scolding (no bed under her voice), chalk
    W(crickets(F(1181) - F(833), r), 833, 0.01)
    for fr in (848, 863, 880): P(clink(r, f0=r.uniform(1600, 2600), dur=0.3, bright=0.6), fr, 0.035, r.uniform(-0.4, 0.4))
    P(rope_creak(r), 925, 0.04); P(snore(r, 3.0), 935, 0.03, 0.4); P(whoosh(0.4, r, 0.5, 300, 3000, 0.8, 0.08), 925, 0.06)
    P(clink(r, f0=1100, dur=0.4, bright=0.3), 979, 0.04, -0.2); P(thunk(r, 0.6), 1038, 0.04)
    P(whoosh(0.4, r, 0.5, 300, 3000, 0.8, 0.08), 1083, 0.06); P(rope_creak(r), 1094, 0.04)
    for fr in (1150, 1158, 1166, 1174): P(chalk(r), fr, 0.04, 0.3)
    # 13 fifteen nights: each truck arriving (diesel + air brake), the chalk tally
    for i in range(10): t0 = 1186 + int(i * 6.6); P(truck_brake(r, 0.6), t0, 0.025, r.uniform(-0.6, 0.6))
    P(diesel(r, 2.4), 1186, 0.025); P(chalk(r), 1262, 0.05); P(chalk(r), 1270, 0.05)
    # 14 into the light; morning birds
    P(whoosh(1.2, r, 0.7, 200, 3200, 0.8, 0.2), 1300, 0.08); P(sparkle(r, 1.0), 1322, 0.05); W(bird_chirps(F(1556) - F(1326), r, 0.6), 1326, 0.012); P(crow(r), 1345, 0.03, -0.4)
    # 15-16 the family cars
    P(passby(r, 2.2), 1380, 0.04, -0.5); P(car_door(r, 0.6), 1504, 0.03); P(beep(r, 880, 0.08), 1500, 0.02)
    P(passby(r, 0.7), 1512, 0.04, 0.4); P(passby(r, 0.7), 1531, 0.04, -0.4); P(low_hit(r, 0.5), 1548, 0.06)
    # 17-18 the rule; the vlog: phone mic, tandoor, sizzling, plates
    for fr in (1560, 1570): P(car_door(r), fr, 0.04, 0.3)
    P(fades(bp(r.standard_normal(ns(F(83))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1640, 0.012); P(sizzle(r, F(1723) - F(1660)), 1660, 0.02, -0.3); P(bubble(r, 2.0), 1670, 0.02)
    for fr in (1665, 1690, 1712): P(clink(r, f0=r.uniform(1800, 2800), dur=0.3, bright=0.6), fr, 0.03, r.uniform(-0.5, 0.5))
    P(laugh(r, 210, 1.0, 5), 1700, 0.035, 0.2)
    # 19 a kilometre away: wind, a far truck horn
    W(breeze(F(1842) - F(1723), r, 0.6, bright=900), 1723, 0.012); P(horn(r, 0.5, 300), 1765, 0.025, -0.4); P(passby(r, 2.0), 1790, 0.03)
    # 20 bills, the paid stamp
    P(paper_slap(r, 0.5), 1843, 0.05); P(coin(r), 1861, 0.04); P(register(r), 1938, 0.06); P(bills(r, 0.5), 1942, 0.04); P(stamp(r), 1989, 0.09); P(low_hit(r, 0.5), 1989, 0.05)
    # 21 the empty lot: one car leaving, a fan
    P(passby(r, 1.4), 2042, 0.03, 0.5); P(hum(r, 1.4, 100), 2056, 0.012)
    # 22 real life: bath water
    W(bird_chirps(F(2190) - F(2080), r, 0.4), 2080, 0.01)
    for fr in range(2194, 2256, 16): P(splash(r), fr, 0.05, 0.2)
    P(laugh(r, 340, 1.0, 4), 2216, 0.03, 0.2)
    # 23 the board, the trucks
    P(wood_clack(r, 0.6), 2315, 0.05); P(horn(r, 0.4, 330), 2357, 0.04, -0.3); P(truck_brake(r, 0.6), 2362, 0.03)
    # 24 the ending: dawn, a snore, the chai glass, the dog
    W(bird_chirps(F(2479) - F(2373), r, 0.5), 2373, 0.012); P(snore(r, 3.0), 2380, 0.03, 0.4); P(clink(r, f0=2400, dur=0.25, bright=0.6), 2412, 0.035); P(barks(r, "beagle", 1, gap=0.2), 2440, 0.03, -0.3); P(ding(r, 0.8), 2459, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
