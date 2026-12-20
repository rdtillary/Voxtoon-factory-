#!/usr/bin/env python3
"""Music + detailed SFX for "Do Karod" (all original synthesis). usage: python3 audio19.py <voice.wav> <outdir>
Mix rule (user, 2026-11-14): ambience beds sparse and low; spend the SFX budget on discrete actions between words."""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, crickets, WOOD
from audio import low_hit, puff, tick, coin, murmur
from audio9 import voice_len, wood_clack, register, sparkle, bills, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import laugh, ding, stamp, engine
from audio12 import horn, passby, hum, beep, thunk, step, norm
from audio13 import brake, tock
from audio14 import dhol, shehnai, crow, gate_creak
from audio16 import glass_tink

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0


def buzz(r, dur, a=1.0):
    """flies: a wobbling thin buzz"""
    n = ns(dur); t = np.arange(n) / SR; f0 = 210 + 30 * np.sin(2 * np.pi * 3.1 * t) + 20 * smooth_noise(n, r, 4)
    y = np.sin(phase(f0)) * (0.5 + 0.5 * smooth_noise(n, r, 9)) + 0.3 * np.sin(phase(f0 * 2))
    return fades(bp(y, 150, 1200, 1) * a, 0.1, 0.2)


def nozzle(r, a=1.0):
    d = 0.18; t = tt(d); return fades((bp(r.standard_normal(len(t)), 800, 4000, 1) * np.exp(-t / 0.03) + np.sin(phase(900 * np.ones(len(t)))) * np.exp(-t / 0.04) * 0.4) * a, 0, 0.03)


def fuel(r, dur, a=1.0):
    n = ns(dur); return fades(bp(r.standard_normal(n), 300, 2400, 1) * (0.7 + 0.3 * smooth_noise(n, r, 6)) * a, 0.08, 0.15)


def sack(r, a=1.0):
    d = 0.35; t = tt(d); return fades((lp(r.standard_normal(len(t)), 500) * np.exp(-t / 0.06) * 1.2 + bp(r.standard_normal(len(t)), 600, 3000, 1) * np.exp(-t / 0.03) * 0.4) * a, 0, 0.05)


def music(N):
    r = rng(991)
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
        t = F(a); pat = [(0, 0), (0.75, 1), (1.0, 0), (1.5, 1), (2.0, 0), (2.75, 1), (3.0, 0), (3.5, 1)]
        while t < F(b) - 0.1:
            for (x, hi) in pat:
                ts = t + x * B
                if ts < F(b) - 0.05: place(out, pan(dhol(r, bool(hi)), -0.15 if hi else 0.1), ts, (0.3 if hi else 0.5) * lv)
            t += B * 4

    def pulse(a, b, note, lv):
        t = F(a)
        while t < F(b) - 0.1: place(out, pan(pluck(m2f(note), 0.7, r, dur=0.4, bright=0.2, pos=0.3), 0), t, lv); t += B

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    D_ = [62, 65, 69, 74]; Gm = [55, 58, 62, 67]; A7 = [57, 61, 64, 67]; Bb = [58, 62, 65, 70]; Dmaj = [62, 66, 69, 74]; Cm = [60, 63, 67, 72]; Fm = [53, 56, 60, 65]
    # 1 the promise: hollow minor, music box; hits on "घर उसका" and "मेहमान"; dead stop on the silence
    pads(0, 415, [Am, F_, Dm, Em], 0.45, warm=650); mel(6, 410, SAD, 0.05, "box", every=6); hit(297, 33, 0.3); hit(378, 31, 0.3)
    pads(467, 777, [Dm, Am, Em, Am], 0.42, warm=700); mel(640, 772, SAD, 0.05, "box", -12, every=6)
    # 2 Ramesh: steady, safe major plucks
    pads(777, 1308, [C, G, Am, F_], 0.4); arp(790, 1308, [C, G, Am, F_], 0.7, sub=2, bright=0.5)
    # 3 Suresh: curious vibes; comic plucks under the taunt; mystery pad on "what had he seen"
    pads(1308, 1930, [Dm, Gm, A7, Dm], 0.4, warm=900); mel(1312, 1620, CUR, 0.05, "vibes"); arp(1623, 1744, [Dm, A7], 0.55, sub=2, bright=0.65); hit(1539, 38, 0.22); mel(1822, 1925, SAD, 0.045, "vibes", 12, every=6)
    # 4 year 1: the dhol groove - the pump runs
    pads(1930, 2233, [D_, Bb, C, A7], 0.44, warm=1000); arp(1940, 2233, [D_, Bb, C, A7], 0.9, sub=2, bright=0.65); dholak(1966, 2233, 0.85)
    # the year-end sweat: tension pulse, dead stop on "ऐसा कैसे?"
    pads(2233, 2494, [Am, Fm, Am, Em], 0.44, warm=600); pulse(2233, 2494, 45, 0.25); hit(2340, 33, 0.3)
    pads(2505, 2887, [Dm, Gm, Dm, A7], 0.4, warm=800); mel(2510, 2880, CUR, 0.045, "vibes")
    # 5 the cold storage fills - hope; then the bill - tension
    pads(2887, 3073, [C, G, F_, C], 0.42); arp(2890, 3073, [C, G, F_, C], 0.8, sub=2, bright=0.6); hit(3073, 33, 0.28)
    pads(3073, 3381, [Am, Fm, Em, Am], 0.42, warm=650); pulse(3117, 3381, 45, 0.2)
    # 6 year 2: gloom; the transporter's deal over an ominous pulse
    pads(3381, 4143, [Cm, Fm, Gm, Cm], 0.44, warm=600); pulse(3447, 3831, 36, 0.22); dholak(3542, 3831, 0.35); hit(3945, 31, 0.3); hit(4090, 33, 0.25)
    pads(4143, 5157, [Am, F_, Dm, Em], 0.44, warm=580); mel(4148, 5150, SAD, 0.045, "box", -12, every=6); hit(4327, 31, 0.35); arp(5040, 5157, [Dm, A7], 0.5, sub=2, bright=0.6)
    # the question to the viewer: suspended
    pads(5157, 5424, [Dm, Dm, Gm, A7], 0.4, warm=700)
    # 7 year 3: the lonely night, then the realisation rises
    pads(5424, 5677, [Am, F_], 0.42, warm=600); mel(5560, 5670, SAD, 0.05, "box", every=6)
    pads(5677, 6080, [F_, G, Am, C], 0.42, warm=900); arp(5680, 6080, [F_, G, Am, C], 0.55, sub=2, bright=0.5); hit(6073, 38, 0.3)
    # the comeback: groove, full band on "twelve months", the bank deal, the weapon
    pads(6080, 7278, [D_, Bb, C, A7], 0.44, warm=1100); arp(6080, 7278, [D_, Bb, C, A7], 1.0, sub=2, bright=0.65); dholak(6214, 7278, 0.85)
    for fr in (6376, 6489, 7123): place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(fr), 0.1)
    mel(7130, 7270, HOPE, 0.06, "glock")
    # 8 year 4: Ramesh's trouble
    pads(7278, 7808, [Cm, Fm, Gm, Cm], 0.42, warm=650); pulse(7290, 7808, 36, 0.2); hit(7455, 33, 0.25)
    # 9 year 5: the verdict; page two turns the room; silence; Bauji's words with a shehnai line
    pads(7808, 8221, [Dm, Gm, A7, Dm], 0.42, warm=800); hit(8204, 38, 0.3)
    pads(8221, 8567, [D_, Gm, A7, D_], 0.42, warm=1000); arp(8230, 8567, [D_, Gm, A7, D_], 0.6, sub=1, bright=0.45)
    pads(8622, 9212, [Dm, Bb, Gm, A7], 0.4, warm=1000)
    for (fr, m_, d) in [(8650, 74, 1.4), (8700, 77, 0.8), (8740, 79, 1.6), (8829, 81, 1.2), (8870, 79, 1.0), (8910, 77, 1.8), (9130, 74, 1.4), (9170, 77, 1.6)]: place(out, pan(shehnai(m2f(m_), d, r), 0.1), F(fr), 0.11)
    hit(9064, 31, 0.32)
    # 10 real life and the lesson; button on the last word
    pads(9212, 9963, [C, G, Am, F_], 0.42); arp(9220, 9963, [C, G, Am, F_], 0.75, sub=2, bright=0.55); mel(9670, 9850, HOPE, 0.05, "glock")
    pads(9963, 10248, [D_, Gm, A7, D_], 0.42, warm=1100); arp(9963, 10248, [D_, Gm, A7, D_], 0.6, sub=1, bright=0.45)
    place(out, pad([m2f(x) for x in Dmaj], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(10248), 0.7); place(out, pan(dhol(r), 0), F(10248), 0.8); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(10248), 0.22)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N)
    for a, b in [(415, 467), (2494, 2505), (8567, 8622)]: g[ns(F(a)):ns(F(b))] = 0.05
    k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.12)


def sfx(N):
    r = rng(993)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    def cal(fr): P(flutter(r, 0.5), fr, 0.05); P(paper_slap(r, 0.6), fr + 6, 0.05)
    # 1 the field, the papers, the money
    W(breeze(F(70), r, 0.5, bright=800), 0, 0.012); P(crow(r), 20, 0.025, -0.5); P(flutter(r, 0.5), 50, 0.05)
    for fr in (78, 90, 102): P(bills(r, 0.4), fr, 0.035)
    P(whoosh(0.5, r, 0.5, 300, 2400, 0.8, 0.1), 126, 0.06); P(paper_slap(r, 0.5), 150, 0.05)
    P(paper_slap(r, 0.4), 172, 0.04, -0.3); P(paper_slap(r, 0.4), 190, 0.04, 0.3); P(hum(r, F(467) - F(158), 90), 158, 0.008)
    P(wood_clack(r, 0.5), 243, 0.04); W(bird_chirps(F(30), r, 0.5), 297, 0.012)
    for i, fr in enumerate(range(416, 466, 15)): P(tock(r, i % 2 == 0), fr, 0.05)
    # 2 Ramesh: calculator, the form, the highway, the pump
    for fr in range(846, 880, 8): P(beep(r, 1800 + (fr % 3) * 200, 0.05), fr, 0.02)
    P(pen_scratch(r, 0.8), 950, 0.04); P(stamp(r), 990, 0.08)
    for fr in range(1010, 1110, 22): P(passby(r, 1.2), fr, 0.035, r.uniform(-0.7, 0.7))
    P(horn(r, 0.4, 330), 1060, 0.025, 0.5)
    P(nozzle(r), 1124, 0.05); P(fuel(r, 1.6), 1130, 0.02); P(bills(r, 0.5), 1178, 0.05); P(register(r), 1182, 0.04)
    W(bird_chirps(F(74), r, 0.5), 1234, 0.01); P(glass_tink(r), 1260, 0.03)
    # 3 Suresh: the mandi, the laugh, the blueprint, the taunt
    W(murmur(F(1461) - F(1308), r), 1308, 0.012)
    for fr in range(1312, 1352, 11): P(step(r, 0.5), fr, 0.03)
    P(sack(r), 1400, 0.04); P(sack(r), 1430, 0.035)
    P(laugh(r, 200, 1.0, 6), 1537, 0.05, -0.3); P(laugh(r, 270, 1.0, 5), 1541, 0.04, 0.3); P(laugh(r, 330, 1.0, 4), 1545, 0.03)
    P(flutter(r, 0.6), 1556, 0.05); P(laugh(r, 180, 1.0, 5), 1711, 0.04, 0.3)
    # 4 year 1: trucks, the counter, the office, the sweat
    cal(1932)
    P(engine(r, 3.0, 0.5, 1.0), 1968, 0.03); P(brake(r, 0.6), 1990, 0.03, -0.4); P(horn(r, 0.5, 300), 2030, 0.03, -0.3); P(nozzle(r), 2010, 0.04)
    for fr in range(2072, 2116, 4): P(tick(r), fr, 0.025)
    P(beep(r, 1600, 0.12), 2116, 0.03)
    W(murmur(F(2233) - F(2126), r), 2126, 0.01)
    P(flutter(r, 0.5), 2240, 0.04); P(pen_scratch(r, 0.6), 2290, 0.035); P(low_hit(r, 0.5), 2340, 0.05)
    P(tick(r), 2420, 0.03); P(tick(r), 2440, 0.03); P(low_hit(r, 0.6), 2494, 0.06)
    P(engine(r, 3.4, 0.45, 1.0), 2508, 0.03); P(fuel(r, 2.0), 2540, 0.015)
    for fr in (2620, 2655, 2690, 2715, 2740, 2765, 2790): P(tick(r), fr, 0.03)
    P(coin(r), 2848, 0.03)
    # 5 the cold storage fills: tractor, sacks, the chamber hum, rent, fans, the meter, the bill
    P(engine(r, 2.2, 0.7, 1.0), 2887, 0.035)
    for fr in (2900, 2915, 2930, 2945): P(sack(r), fr, 0.035, r.uniform(-0.4, 0.4))
    P(hum(r, F(3036) - F(2954), 60), 2954, 0.012); P(bills(r, 0.5), 3040, 0.05)
    P(hum(r, F(3117) - F(3073), 120), 3073, 0.03)
    P(whoosh(0.8, r, 0.6, 200, 3200, 0.8, 0.2), 3170, 0.07); P(hum(r, 2.6, 50), 3117, 0.02); P(paper_slap(r, 0.5), 3204, 0.05); P(stamp(r, 0.6), 3240, 0.06)
    P(creak(0.6, r, 60, 90, WOOD, rough=0.2), 3300, 0.03); P(creak(0.6, r, 60, 90, WOOD, rough=0.2), 3345, 0.03)
    # 6 year 2: the convoy, the deal, the months, the ledger, the trucks leave
    cal(3383)
    P(engine(r, 3.0, 0.4, 1.0), 3447, 0.035); for_brakes = [3470, 3486, 3502]
    for fr in for_brakes: P(brake(r, 0.6), fr, 0.03, r.uniform(-0.5, 0.5))
    P(horn(r, 0.5, 280), 3550, 0.025, -0.4); P(thunk(r, 0.7), 3807, 0.05); P(laugh(r, 160, 1.0, 5), 3812, 0.035)
    P(flutter(r, 0.4), 3855, 0.05); P(flutter(r, 0.4), 3876, 0.05)
    P(pen_scratch(r, 1.2), 3905, 0.035); P(low_hit(r, 0.5), 3945, 0.05)
    P(wood_clack(r, 0.7), 4034, 0.05); P(wood_clack(r, 0.7), 4042, 0.05)
    for fr in (4078, 4086, 4094, 4102): P(passby(r, 1.0), fr, 0.05, 0.3)
    P(horn(r, 0.6, 260), 4110, 0.03, 0.6)
    # the bad year: wind, the crash, the sums, the gate, flies, the dumping, gossip, the taunt
    W(breeze(F(4233) - F(4143), r, 0.7, bright=700), 4143, 0.015); P(low_hit(r, 0.4), 4150, 0.03)
    W(bird_chirps(F(60), r, 0.5), 4233, 0.012); P(whoosh(1.0, r, 0.6, 2400, 300, 0.8, 0.2), 4330, 0.05); P(low_hit(r, 0.6), 4377, 0.05)
    P(pen_scratch(r, 1.6), 4414, 0.035); P(stamp(r, 0.5), 4540, 0.05)
    W(breeze(F(4705) - F(4557), r, 0.6, bright=700), 4557, 0.012); P(crow(r), 4660, 0.03, 0.5)
    P(buzz(r, 3.0), 4708, 0.03); P(buzz(r, 2.0), 4800, 0.025, 0.3)
    for fr in range(4864, 4930, 10): P(sack(r), fr, 0.04, 0.2)
    P(buzz(r, 2.4), 4860, 0.02, -0.3); W(murmur(F(5040) - F(4936), r), 4936, 0.012); P(laugh(r, 180, 1.0, 6), 5027, 0.04, 0.3)
    for i, fr in enumerate(range(5160, 5376, 24)): P(tock(r, i % 2 == 0), fr, 0.04)
    for fr in range(5382, 5416, 4): P(tick(r), fr, 0.02)
    # year 3: the night, the realisation, the change, the bank, the receipt, the weapon
    cal(5433); P(whoosh(1.4, r, 0.7, 200, 3000, 0.8, 0.2), 5513, 0.06)
    W(crickets(F(5998) - F(5556), r), 5556, 0.008); P(hum(r, F(5998) - F(5556), 60), 5556, 0.012)
    P(sparkle(r, 1.0), 5677, 0.05); P(low_hit(r, 0.4), 6073, 0.04)
    for i, fr in enumerate((6100, 6114, 6128, 6142)): P(beep(r, 1400 + 200 * i, 0.08), fr, 0.03)
    for fr in range(6180, 6370, 18): P(wood_clack(r, 0.5), fr, 0.03, r.uniform(-0.5, 0.5))
    W(murmur(F(6376) - F(6200), r), 6200, 0.012); P(clink(r, f0=900, dur=0.4, bright=0.3), 6346, 0.04)
    for fr in range(6440, 6484, 5): P(tick(r), fr, 0.03)
    P(thunk(r, 0.6), 6596, 0.04); P(paper_slap(r, 0.5), 6650, 0.04); P(whoosh(0.4, r, 0.5, 400, 2400, 0.8, 0.1), 6725, 0.04); P(whoosh(0.4, r, 0.5, 400, 2400, 0.8, 0.1), 6748, 0.04)
    for fr in range(6790, 6840, 8): P(bills(r, 0.3), fr, 0.03)
    W(murmur(F(6940) - F(6846), r), 6846, 0.012); P(engine(r, 2.4, 0.6, 1.0), 6945, 0.03); P(sack(r), 7011, 0.04)
    P(stamp(r), 7108, 0.08); P(sparkle(r, 1.0), 7128, 0.04)
    # year 4: the new pump, the nozzle, credit again
    cal(7280); P(whoosh(1.4, r, 0.7, 200, 3000, 0.8, 0.2), 7372, 0.07); P(horn(r, 0.4, 360), 7440, 0.025, 0.4)
    P(nozzle(r), 7640, 0.05); P(pen_scratch(r, 1.4), 7680, 0.035)
    for fr in range(7768, 7804, 4): P(tick(r), fr, 0.025)
    # year 5: the gate, the gathering, the pages, the rent pings, silence, the flash
    cal(7810); P(gate_creak(r, 1.2), 7856, 0.04)
    W(bird_chirps(F(8021) - F(7905), r, 0.4), 7905, 0.01); W(murmur(F(8021) - F(7905), r), 7905, 0.008)
    P(paper_slap(r, 0.5), 8024, 0.04); P(flutter(r, 0.6), 8204, 0.05); P(paper_slap(r, 0.5), 8224, 0.04)
    for fr in (8500, 8520, 8540, 8556): P(ding(r, 0.5), fr, 0.025)
    W(crickets(F(8622) - F(8567), r), 8567, 0.008)
    P(whoosh(0.6, r, 0.6, 300, 3000, 0.8, 0.1), 9062, 0.06); P(buzz(r, 1.6), 9070, 0.02)
    # real life + the question
    P(whoosh(1.6, r, 0.6, 200, 2000, 0.8, 0.3), 9214, 0.05)
    for fr in range(9230, 9340, 30): P(passby(r, 1.2), fr, 0.025, r.uniform(-0.6, 0.6))
    W(crickets(F(9531) - F(9456), r), 9456, 0.008); P(buzz(r, 2.0), 9540, 0.02)
    W(murmur(F(9855) - F(9668), r), 9668, 0.01)
    for fr in (9700, 9760, 9820): P(wood_clack(r, 0.5), fr, 0.03)
    P(whoosh(0.4, r, 0.5, 400, 2400, 0.8, 0.1), 9880, 0.04); P(whoosh(0.4, r, 0.5, 400, 2400, 0.8, 0.1), 9905, 0.04)
    P(bills(r, 0.5), 10062, 0.05); P(hum(r, F(10200) - F(10101), 90), 10101, 0.008); P(ding(r, 0.8), 10248, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
