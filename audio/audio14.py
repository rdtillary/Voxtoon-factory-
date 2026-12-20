#!/usr/bin/env python3
"""Music + detailed SFX for "Shaadi Hall" (all original synthesis). usage: python3 audio14.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, applause, hurrah, creak, crickets, WOOD
from audio import rustle, low_hit, puff, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, phone_buzz, sparkle, bills, C, G, Am, F_, Dm, Em, CUR, SAD
from sfx10 import paper_slap, flutter, latch, hinge, pen_scratch, party_horn, sneaker_scuff, porch_step
from audio11 import engine, laugh, ding, stamp, crackle
from audio12 import horn, passby, hum, beep, thunk, step, zip_, norm
from audio13 import tock

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 112.0


def dhol(r, hi=False, a=1.0):
    """two-headed dhol: deep bass head (dagga) or sharp treble slap (tilli)"""
    d = 0.5 if not hi else 0.18; t = tt(d); nz = r.standard_normal(len(t))
    if hi: y = bp(nz, 1200, 6000, 1) * np.exp(-t / 0.018) + np.sin(phase(420)) * np.exp(-t / 0.03) * 0.5
    else: y = np.sin(phase(70 * (1 + 0.9 * np.exp(-t / 0.03)))) * np.exp(-t / 0.16) * 1.3 + bp(nz, 150, 900, 1) * np.exp(-t / 0.02) * 0.4
    return fades(norm(y, a), 0.0005, 0.03)


def shehnai(f, dur, r, a=1.0):
    """nasal double-reed: buzzy source, strong formants, slow vibrato, a slide in"""
    t = tt(dur); fq = f * (1 - 0.04 * np.exp(-t / 0.05)) * (1 + 0.012 * np.sin(2 * np.pi * 5.6 * t) * np.clip(t / 0.25, 0, 1))
    src = np.tanh(3 * np.sin(phase(fq))) + 0.4 * (((phase(fq) / (2 * np.pi)) % 1) * 2 - 1) + 0.05 * r.standard_normal(len(t))
    y = resbank(src, [(1100, 5, 1.0), (2400, 6, 0.7), (3600, 8, 0.3)]) * np.clip(t / 0.04, 0, 1) * np.clip((dur - t) / 0.08, 0, 1)
    return fades(norm(y, a), 0.005, 0.03)


def crow(r, a=1.0):
    y = np.zeros(ns(1.0))
    for k in range(2):
        d = 0.28; t = tt(d); f = 520 * (1 - 0.15 * t / d); src = np.sign(np.sin(phase(f))) + 0.6 * r.standard_normal(len(t))
        v = resbank(src, [(900, 3, 1.0), (1700, 4, 0.7), (2600, 5, 0.3)]) * np.sin(np.pi * t / d) ** 0.6; i = ns(k * 0.38); y[i:i + len(v)] += v
    return fades(norm(y, a), 0.01, 0.05)


def gate_creak(r, dur, a=1.0):
    return creak(dur, r, 40, 70, [(420, 10, 1.0), (980, 12, 0.6), (2100, 14, 0.3)], rough=0.4, noise=0.05) * a


def clang(r, a=1.0):
    return norm(modal(1.2, [(310, 1.0, 0.4), (720, 0.6, 0.25), (1650, 0.35, 0.15), (2900, 0.2, 0.08)], r), a)


def switch(r, a=1.0):
    d = 0.08; t = tt(d); return fades((bp(r.standard_normal(len(t)), 1500, 7000, 1) * np.exp(-t / 0.006) + np.sin(phase(900)) * np.exp(-t / 0.01) * 0.4) * a, 0, 0.01)


def sizzle(r, dur, a=1.0):
    n = ns(dur); y = bp(r.standard_normal(n), 2500, 9000, 1) * (0.6 + 0.4 * smooth_noise(n, r, 9)); return fades(y * a, 0.1, 0.1)


def bubble(r, dur, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.1:
        d = 0.06; tt_ = tt(d); v = np.sin(phase(r.uniform(200, 500) * (1 + 1.5 * tt_ / d))) * np.sin(np.pi * tt_ / d); i = ns(t); y[i:i + len(v)] += v[:len(y) - i] * r.uniform(0.3, 1); t += r.exponential(0.09)
    return fades(y * a, 0.05, 0.05)


def scooter(r, dur=1.4, a=1.0):
    n = ns(dur); t = np.arange(n) / SR; u = t / dur; env = np.exp(-((u - 0.5) / 0.22) ** 2)
    f = 95 * (1.15 - 0.3 * u); y = (((phase(f) / (2 * np.pi)) % 1) * 2 - 1); y = lp(y, 1200, 2) + 0.3 * bp(r.standard_normal(n), 600, 3000, 1)
    return fades(y * env * a, 0.05, 0.05)


def firework(r, a=1.0):
    y = np.zeros(ns(1.6)); w = whoosh(0.5, r, 0.4, 600, 5000, 0.7, 0.05); y[:len(w)] += w * 0.6; c = crackle(r, 1.0); i = ns(0.5); y[i:i + len(c)] += c[:len(y) - i]; return y * a


def music(N):
    r = rng(471)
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

    def baraat(a, b, lv=1.0, reed=True):
        """the wedding band: dhol groove (dha . dhin dha . dhin) + a shehnai phrase in a raga-like mode"""
        t, i = F(a), 0; pat = [(0, 0), (0.75, 1), (1.0, 0), (1.5, 1), (2.0, 0), (2.75, 1), (3.0, 0), (3.25, 1), (3.5, 1)]
        while t < F(b) - 0.1:
            for (x, hi) in pat:
                ts = t + x * B
                if ts < F(b) - 0.05: place(out, pan(dhol(r, bool(hi)), -0.15 if hi else 0.1), ts, (0.35 if hi else 0.6) * lv)
            t += B * 4
        if reed:
            phrase = [(0, 1.5, 74), (1.5, 0.5, 75), (2, 1, 77), (3, 0.5, 79), (3.5, 0.5, 77), (4, 2, 75), (6, 1, 74), (7, 1, 72)]
            j = 0
            while F(a) + j * B * 8 < F(b) - 0.5:
                for (x, d, m) in phrase:
                    ts = F(a) + j * B * 8 + x * B
                    if ts + d * B < F(b): place(out, pan(shehnai(m2f(m), d * B * 0.95, r), 0.1), ts, 0.16 * lv)
                j += 1

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    D_ = [62, 65, 69, 74]; Gm = [55, 58, 62, 67]; A7 = [57, 61, 64, 67]; Bb = [58, 62, 65, 70]
    # hook: the wedding at full tilt ... cut dead on "next day"
    pads(0, 83, [D_, Gm], 0.4); baraat(0, 83, 1.0)
    # the next morning: hollow
    pads(83, 314, [Am, F_], 0.5, warm=620); mel(90, 310, SAD, 0.05, "box", every=6); hit(118, 33, 0.3)
    # the one take: the wedding night
    pads(314, 576, [D_, Gm, A7, D_], 0.42); baraat(314, 500, 0.9); arp(500, 576, [D_], 0.4, sub=1, bright=0.4)
    # panchang: curious
    pads(576, 683, [G, C], 0.4); mel(580, 680, CUR, 0.05, "vibes"); place(out, pan(glock(m2f(84), 0.6, r, 1.0), 0.1), F(658), 0.18)
    # 300 dark days and the bills
    pads(683, 1047, [Am, Em, F_, Dm], 0.5, warm=600); mel(690, 900, SAD, 0.05, "box", -12, every=6); arp(931, 1027, [Am, Dm], 0.35, sub=1, bright=0.3); hit(1027, 33, 0.36)
    # the real money: kitchen, terms
    pads(1047, 1259, [D_, Bb, Gm, A7], 0.42, warm=900); arp(1047, 1259, [D_, Bb, Gm, A7], 0.75, sub=2, bright=0.5); hit(1245, 38, 0.25)
    # the buffet
    pads(1259, 1396, [D_, Gm], 0.38); baraat(1259, 1396, 0.8, reed=True)
    # the other 300 days: light groove
    pads(1396, 1565, [C, G, Am, F_], 0.4); arp(1396, 1565, [C, G, Am, F_], 0.85, sub=2, bright=0.6)
    # the real secret: hush
    pads(1565, 1657, [Dm], 0.45, warm=700); place(out, pan(vibes(m2f(74), 0.5, r, 2.0), 0.1), F(1596), 0.12)
    # dates, demand, price: build to the full band
    pads(1657, 2008, [D_, Bb, C, A7], 0.45, warm=1000); arp(1657, 2008, [D_, Bb, C, A7], 0.95, sub=2, bright=0.6); mel(1700, 1850, CUR, 0.05, "glock", 12, every=4); baraat(1858, 2008, 0.7, reed=False)
    for fr in (1846, 1934): place(out, pan(cymbal(0.7, r, 1.8), 0.1), F(fr), 0.1)
    # the callback: wedding / next day
    pads(2008, 2088, [D_, Gm], 0.4); baraat(2008, 2088, 0.9); pads(2088, 2128, [Am], 0.45, warm=620)
    # the question; button on "बताओ"
    pads(2128, 2234, [D_, Gm, A7], 0.4); baraat(2128, 2230, 0.55, reed=False)
    place(out, pad([m2f(x) for x in D_], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2234), 0.7); place(out, pan(dhol(r), 0), F(2234), 0.9); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(2234), 0.25)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(83)):ns(F(92))] = 0.05; g[ns(F(1027)):ns(F(1034))] = 0.3; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.15)


def sfx(N):
    r = rng(473)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    crowd = lambda a, b, lv=0.03: (W(babble(F(b) - F(a), r, 230, 1.0), a, lv), W(murmur(F(b) - F(a), r), a, lv * 0.6))
    street = lambda a, b, lv=0.025: (W(breeze(F(b) - F(a), r, 0.6, bright=900), a, lv), [P(horn(r, 0.25, r.uniform(380, 520)), fr, 0.015, r.uniform(-0.8, 0.8)) for fr in range(a + 10, b, 47)])
    # 1-2 hook: the wedding crowd, a car door, firecrackers, the cane tap, the rate board
    crowd(0, 83, 0.035); P(firework(r), 4, 0.03, -0.5); P(thunk(r, 0.6), 18, 0.03, 0.6); P(clink(r, f0=1200, dur=0.3, bright=0.5), 30, 0.04, -0.2)
    for fr in range(2, 56, 9): P(step(r, 0.6), fr, 0.02, 0.3)
    P(wood_clack(r, 0.7), 57, 0.06); P(low_hit(r, 0.5), 57, 0.05)
    # 3-4 next morning: wind, a crow, a far dog; the board; the passer-by
    street(83, 177); P(crow(r), 90, 0.04, -0.4); P(crow(r), 140, 0.03, 0.5); P(wood_clack(r, 0.7), 118, 0.06); P(low_hit(r, 0.4), 118, 0.04)
    for fr in range(150, 177, 8): P(step(r, 0.7), fr, 0.035, -0.4 + (fr - 150) * 0.03)
    P(puff(r, 0.7), 168, 0.03)
    # 5 the empty hall: echoing room tone, a creak, a stacked chair ticking, crystals tinkling
    t = tt(F(314) - F(177)); W(fades(lp(colored(len(t), r, 0.6), 500), 0.08, 0.08), 177, 0.015)
    P(creak(0.6, r, 40, 70, WOOD, rough=0.3), 188, 0.03, -0.4); P(clink(r, f0=800, dur=0.3, bright=0.3), 209, 0.04, -0.5); P(clink(r, f0=900, dur=0.2, bright=0.3), 214, 0.03, -0.5)
    for i, fr in enumerate((232, 235, 239, 242)): P(clink(r, f0=4200 + i * 300, dur=0.4, bright=1.0), fr, 0.025, 0.2)
    # 6 the day spins round; Seth's footsteps
    for fr in range(246, 278, 2): P(tock(r, fr % 4 == 0, 0.7), fr, 0.025)
    P(whoosh(1.0, r, 0.4, 300, 2800, 0.8, 0.2), 246, 0.04); P(low_hit(r, 0.4), 256, 0.04)
    for fr in (284, 296): P(step(r, 0.6), fr, 0.03)
    P(rustle(r, 0.3), 300, 0.03)
    # 7 ONE TAKE: the full hall, applause at the stage, the whip, the lot (horns, a firework), round to the sign, whip to Seth
    crowd(314, 420, 0.04); W(applause(1.6, r), 360, 0.03); P(laugh(r, 280, 1.0, 4), 350, 0.02, 0.5)
    P(whoosh(0.5, r, 0.6, 300, 3200, 0.8, 0.1), 372, 0.08); crowd(410, 576, 0.03)
    for fr in (415, 428): P(horn(r, 0.25, r.uniform(380, 480)), fr, 0.03, r.uniform(-0.6, 0.6))
    P(whoosh(0.5, r, 0.6, 300, 3200, 0.8, 0.1), 438, 0.08); P(firework(r), 446, 0.05, 0.3); P(whoosh(0.4, r, 0.6, 300, 3200, 0.8, 0.1), 495, 0.08)
    P(clink(r, f0=1200, dur=0.3, bright=0.5), 520, 0.04, -0.2); P(puff(r, 0.6), 548, 0.03)
    # 8 the office: a fan, a page turned; each shubh day ticked on the panchang
    P(hum(r, F(683) - F(576), 50), 576, 0.008, 0.5); P(flutter(r, 0.4), 584, 0.04)
    for i, fr in enumerate(range(606, 660, 2)): P(tick(r), fr, 0.025, -0.3 + 0.02 * i)
    P(ding(r, 0.8), 658, 0.05)
    # 9 the gate swings shut and is padlocked; the lights go out; Bhola's torch in the dark
    street(683, 713, 0.02); P(gate_creak(r, 0.65), 686, 0.06); P(clang(r), 703, 0.08); P(clink(r, f0=2200, dur=0.3, bright=0.6), 707, 0.05); P(latch(r), 711, 0.08); P(low_hit(r, 0.4), 712, 0.05)
    t = tt(F(741) - F(713)); W(fades(lp(colored(len(t), r, 0.6), 500), 0.05, 0.05), 713, 0.015); P(hum(r, F(732) - F(713), 100, 1.0, die=F(730) - F(713) - 0.2), 713, 0.03)
    for fr in (718, 724, 730): P(switch(r), fr, 0.07, 0.4)
    W(crickets(F(778) - F(741), r), 741, 0.03); P(switch(r, 0.8), 742, 0.05, -0.3)
    for fr in range(746, 778, 10): P(step(r, 0.7), fr, 0.04, -0.3)
    # 10 the bills
    for fr in range(780, 817, 15): P(tock(r, (fr // 15) % 2 == 0), fr, 0.03, 0.4)
    P(puff(r, 0.9), 800, 0.05); P(flutter(r, 0.3), 806, 0.04); P(paper_slap(r), 818, 0.08); P(low_hit(r, 0.4), 818, 0.04)
    P(rustle(r, 0.3), 850, 0.04); P(paper_slap(r, 0.5), 855, 0.03); P(step(r), 857, 0.06); P(clink(r, f0=2400, dur=0.2, bright=0.6), 858, 0.03)
    P(paper_slap(r, 0.7), 866, 0.06); P(phone_buzz(0.5), 893, 0.06); P(beep(r, 1660, 0.08), 904, 0.05); P(low_hit(r, 0.5), 905, 0.05)
    # 11 the year's accounts: pen scratches, the red verdict
    for fr in (940, 955, 970, 985, 1000): P(pen_scratch(r, 0.35), fr, 0.035)
    P(stamp(r), 1027, 0.1); P(low_hit(r, 0.7), 1027, 0.06)
    # 12 through the kitchen doors: the hall, the doors swing, sizzling, bubbling, the ladle
    crowd(1047, 1090, 0.03); P(creak(0.4, r, 70, 110, WOOD, rough=0.25), 1063, 0.05); P(whoosh(0.8, r, 0.6, 250, 3000, 0.8, 0.15), 1064, 0.08); P(creak(0.3, r, 70, 110, WOOD, rough=0.25), 1098, 0.03)
    P(sizzle(r, F(1132) - F(1078)), 1078, 0.05); P(bubble(r, F(1132) - F(1080)), 1080, 0.04); P(engine(r, F(1132) - F(1078), 0.5), 1078, 0.015)
    for fr in range(1094, 1132, 9): P(clink(r, f0=1400, dur=0.2, bright=0.4), fr, 0.035, 0.3)
    # 13 the terms: paper slides across the desk; a tick per condition; the stamp
    P(rustle(r, 0.5), 1150, 0.05); P(paper_slap(r, 0.4), 1166, 0.04)
    for fr in (1175, 1191, 1210): P(pen_scratch(r, 0.15), fr, 0.06); P(tick(r), fr + 3, 0.04)
    P(stamp(r), 1245, 0.1)
    # 14 FOUND FOOTAGE at the buffet: phone mic, crowd, plates, ladles, the zoom
    P(fades(bp(r.standard_normal(ns(F(137))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1259, 0.012); crowd(1259, 1396, 0.04)
    for fr in range(1262, 1396, 11): P(clink(r, f0=r.uniform(1800, 3200), dur=0.2, bright=0.7), fr, 0.03, r.uniform(-0.5, 0.5))
    P(sizzle(r, F(1396) - F(1259)), 1259, 0.02, 0.4); P(laugh(r, 260, 1.0, 5), 1300, 0.03, -0.3); P(laugh(r, 320, 1.0, 4), 1340, 0.025, 0.4)
    P(whoosh(0.3, r, 0.5, 400, 3500, 0.8, 0.06), 1362, 0.07); P(bills(r, 0.6), 1368, 0.05); P(coin(r), 1380, 0.04)
    # 15 THE WATCHER: street, scooters, birds; a party horn, balloons, kitty laughs, the sale bell, the till
    W(breeze(F(1565) - F(1396), r, 0.6, bright=900), 1396, 0.025); W(bird_chirps(F(1565) - F(1396), r, 0.5), 1396, 0.02)
    for fr in (1404, 1452, 1500, 1540): P(scooter(r), fr, 0.04, r.uniform(-0.7, 0.7))
    for i in range(7): P(whoosh(0.3, r, 0.25, 500, 3500, 0.8, 0.05), 1400 + i * 22 + 4, 0.035, (-0.6, 0.6)[i % 2])
    P(party_horn(r), 1430, 0.05); P(laugh(r, 420, 1.0, 4), 1436, 0.03); P(clink(r, f0=600, dur=0.2, bright=0.3), 1440, 0.02)
    P(laugh(r, 300, 1.0, 6), 1450, 0.04, 0.3); P(laugh(r, 340, 1.0, 5), 1458, 0.035, -0.2)
    P(clink(r, f0=2600, dur=0.6, bright=0.8), 1472, 0.05); W(babble(F(1565) - F(1476), r, 220, 1.0), 1476, 0.02); P(register(r, 0.7), 1530, 0.05); P(coin(r), 1536, 0.04)
    # 16 the real secret
    P(low_hit(r, 0.5), 1566, 0.05); P(hum(r, F(1657) - F(1565), 50), 1565, 0.006); P(creak(0.4, r, 70, 110, WOOD, rough=0.25), 1580, 0.02)
    # 17-19 dates light up; the family queue; the price climbs
    P(paper_slap(r, 0.5), 1658, 0.05); P(sparkle(r, 0.8), 1664, 0.04)
    for fr in range(1702, 1744, 6): P(tick(r), fr, 0.035); P(sparkle(r, 0.4), fr, 0.015)
    crowd(1748, 1802, 0.04); P(bills(r, 0.5), 1760, 0.04); P(tock(r, True), 1790, 0.03)
    for fr in range(1812, 1846, 3): P(tock(r, True, 0.7), fr, 0.03)
    P(register(r), 1846, 0.07); P(ding(r, 0.7), 1848, 0.04)
    # 20 the cane on the wall; 21 the apps
    for fr in range(1897, 1930, 10): P(wood_clack(r, 0.5), fr, 0.05, -0.2)
    for fr in (1935, 1954, 1971): P(beep(r, 1660, 0.06), fr, 0.05); P(beep(r, 2093, 0.06), fr + 3, 0.04)
    for fr in range(1972, 1998, 3): P(tock(r, True, 0.6), fr, 0.025)
    # 22 the callback
    crowd(2008, 2088, 0.035); P(firework(r), 2012, 0.03, 0.5); P(clink(r, f0=1200, dur=0.3, bright=0.5), 2018, 0.04, -0.2); P(wood_clack(r, 0.7), 2047, 0.06); P(low_hit(r, 0.4), 2047, 0.04)
    street(2088, 2128); P(crow(r), 2095, 0.04, -0.4); P(wood_clack(r, 0.7), 2092, 0.06); P(low_hit(r, 0.4), 2092, 0.04)
    # 23 the two bills
    crowd(2128, 2242, 0.025); P(rustle(r, 0.4), 2186, 0.05, -0.3); P(flutter(r, 0.8), 2205, 0.06, 0.3); P(paper_slap(r, 0.4), 2214, 0.03, 0.3); P(laugh(r, 230, 1.0, 4), 2210, 0.02, -0.5); P(ding(r, 0.9), 2234, 0.05)
    return fades(out, 0.005, 0.12)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
