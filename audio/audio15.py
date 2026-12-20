#!/usr/bin/env python3
"""Music + detailed SFX for "Milk at the Back" (all original synthesis). usage: python3 audio15.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, WOOD
from audio import rustle, low_hit, puff, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, phone_buzz, sparkle, bills, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import barks, pant, paper_slap, flutter, latch, hinge, pen_scratch, sneaker_scuff, phone_rattle
from audio11 import engine, laugh, ding, stamp
from audio12 import horn, passby, hum, beep, thunk, step, zip_, norm
from audio13 import tock, door
from audio14 import scooter

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 104.0


def bell(r, a=1.0):
    """shop-door bell: two small brass bells"""
    y = np.zeros(ns(1.2))
    for k, f0 in enumerate((2350, 2780)):
        v = modal(1.0, [(f0, 1.0, 0.35), (f0 * 2.76, 0.4, 0.15), (f0 * 5.4, 0.15, 0.06)], r); i = ns(k * 0.06); y[i:i + len(v)] += v[:len(y) - i]
    return norm(y, a)


def glass_door(r, a=1.0):
    """cooler door: suction pop + glass rattle"""
    d = 0.4; t = tt(d); nz = r.standard_normal(len(t))
    return fades((bp(nz, 300, 2500, 1) * np.exp(-t / 0.02) + modal(d, [(1900, 0.4, 0.06), (3300, 0.25, 0.04)], r) * 0.6 + np.sin(phase(120)) * np.exp(-t / 0.03) * 0.5) * a, 0, 0.05)


def jug_down(r, a=1.0):
    d = 0.25; t = tt(d); return fades((np.sin(phase(180 * (1 + 0.4 * np.exp(-t / 0.01)))) * np.exp(-t / 0.04) + bp(r.standard_normal(len(t)), 500, 2500, 1) * np.exp(-t / 0.015) * 0.5) * a, 0, 0.03)


def crinkle(r, dur=0.4, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.02:
        c = bp(r.standard_normal(ns(0.02)), 2500, 9000, 1) * np.exp(-tt(0.02) / 0.004) * r.uniform(0.3, 1); i = ns(t); y[i:i + len(c)] += c[:len(y) - i]; t += r.exponential(0.018)
    return y * a


def scan(r, a=1.0):
    return beep(r, 2480, 0.09, 1.0) * a


def cane_tap(r, a=1.0):
    d = 0.12; t = tt(d); return fades((bp(r.standard_normal(len(t)), 800, 5000, 1) * np.exp(-t / 0.01) + modal(d, [(1200, 0.4, 0.03)], r) * 0.4) * a, 0, 0.02)


def fridge_hum(r, dur, a=1.0):
    return hum(r, dur, 60, a)


def music(N):
    r = rng(571)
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

    def drums(a, b, lv, snare_on=True):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            if i % 4 in (0, 2): place(out, pan(kick(r), 0), t, 0.5 * lv)
            if snare_on and i % 4 in (1, 3): place(out, pan(brush(0.6, r, 0.3), 0.05), t, 0.35 * lv)
            place(out, pan(brush(0.3, r, 0.12), 0.3), t + B / 2, 0.14 * lv)
            t += B; i += 1

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    # the sneaky plan: curious pizzicato
    pads(0, 170, [Dm, Am], 0.4, warm=900); arp(0, 170, [Dm, Am], 0.6, sub=2, bright=0.5); mel(60, 168, CUR, 0.05, "vibes")
    # dying store, the giant, rent: hollow minor
    pads(170, 376, [Am, F_], 0.5, warm=620); mel(176, 372, SAD, 0.06, "box", every=6); hit(261, 33, 0.35); hit(345, 33, 0.25)
    # the old routine: light plucks
    pads(376, 542, [C, G], 0.42); arp(376, 542, [C, G], 0.75)
    # the milk is gone: tense
    pads(542, 960, [Dm, Am, Em], 0.48, warm=700); arp(612, 960, [Dm, Am], 0.4, sub=1, bright=0.35); hit(612, 36, 0.3)
    # a week of complaints, savings drop: music box
    pads(960, 1141, [Am, Em, F_, Dm], 0.5, warm=620); mel(964, 1138, SAD, 0.07, "box", -12, every=6); hit(1102, 33, 0.35)
    # the receipts: the penny drops
    pads(1141, 1194, [F_, G], 0.4); place(out, pan(glock(m2f(84), 0.6, r, 1.0), 0.1), F(1176), 0.2)
    # the walk to the milk: groove with brushes
    pads(1194, 1449, [C, G, Am, F_], 0.42); arp(1194, 1449, [C, G, Am, F_], 0.9, sub=2, bright=0.6); drums(1210, 1449, 0.6); mel(1196, 1440, HOPE, 0.06, "glock")
    # $4 -> $19, the dime, the drawer: full band
    pads(1449, 1709, [C, G, Am, F_], 0.45); arp(1449, 1709, [C, G, Am, F_], 1.0, sub=2, bright=0.65); drums(1449, 1709, 0.85); mel(1450, 1700, WIN, 0.07, "glock"); hit(1549, 43, 0.25)
    # three months later: triumph; the copycat
    pads(1709, 1838, [F_, G, C, Am], 0.48); arp(1709, 1838, [F_, G, C, Am], 1.0); drums(1709, 1838, 0.9); place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(1756), 0.12)
    # the big-store truth: curious, wider
    pads(1838, 2057, [Dm, Bb := [58, 62, 65, 70], C, A7 := [57, 61, 64, 67]], 0.42, warm=950); arp(1838, 2057, [Dm, Bb, C, A7], 0.7, sub=2, bright=0.5); mel(1840, 2050, CUR, 0.05, "vibes")
    # the question: hopeful, button on "your"
    pads(2057, 2141, [F_, G], 0.42); arp(2057, 2141, [F_, G], 0.7)
    place(out, pad([m2f(x) for x in C], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2141), 0.7); place(out, pan(pluck(m2f(48), 0.9, r, dur=1.0, bright=0.4), 0), F(2141), 0.6); place(out, pan(glock(m2f(84), 0.7, r, 1.0), 0.1), F(2141), 0.25)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(612)):ns(F(624))] = 0.05; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.1)


def sfx(N):
    r = rng(573)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    roomtone = lambda a, b, lv=0.012: (W(fades(lp(colored(ns(F(b) - F(a)), r, 0.6), 700), 0.05, 0.05), a, lv), P(fridge_hum(r, F(b) - F(a)), a, lv * 0.6, 0.5))
    def walk(a, b, every=8, lv=0.035, pn=0.0):
        for fr in range(a, b, every): P(step(r, 0.7), fr, lv, pn)
    # 1-2 the hook: cooler door, jugs clink into the crate, the crate lifted; footsteps; the dog food bags
    roomtone(0, 376); P(glass_door(r), 4, 0.06, 0.4)
    for fr in (8, 12, 16): P(clink(r, f0=r.uniform(900, 1300), dur=0.2, bright=0.4), fr, 0.04, 0.4); P(jug_down(r), fr + 1, 0.03, 0.4)
    P(thunk(r, 0.6), 24, 0.04, 0.4); P(glass_door(r, 0.7), 34, 0.04, 0.5)
    walk(68, 134, 9, 0.04)
    for fr in range(70, 134, 18): P(clink(r, f0=1100, dur=0.15, bright=0.4), fr, 0.015)
    P(thunk(r, 0.8), 146, 0.06); P(rustle(r, 0.4), 150, 0.05); P(crinkle(r, 0.5), 152, 0.03); P(pant(r, 0.8, 4.5), 152, 0.03, -0.3)
    # 3-4 the dying store; the giant down the road; the landlord's cane
    W(breeze(F(310) - F(170), r, 0.8, gust=0.4, bright=900), 170, 0.04); P(rustle(r, 0.5), 186, 0.03, 0.5); P(creak(0.6, r, 50, 80, WOOD, rough=0.25), 205, 0.025, -0.3)
    P(whoosh(1.2, r, 0.6, 200, 2400, 0.8, 0.3), 248, 0.08); W(murmur(F(310) - F(270), r), 270, 0.03)
    for fr in (272, 290): P(horn(r, 0.2, 440), fr, 0.02, 0.6)
    for fr in (330, 334, 338, 342): P(cane_tap(r), fr, 0.05, -0.3)
    P(paper_slap(r), 346, 0.07); P(low_hit(r, 0.4), 358, 0.04)
    # 6-7 Tina: door bell, steps, cooler, the jug, the till; the inserts
    P(bell(r), 378, 0.06, 0.4); P(door(r, 0.4), 376, 0.03, 0.4); walk(380, 410, 7, 0.04, 0.3); P(glass_door(r), 412, 0.05, 0.4); P(jug_down(r, 0.6), 420, 0.04, 0.4); P(glass_door(r, 0.6), 426, 0.03, 0.4)
    walk(430, 454, 7, 0.04, -0.2); P(pant(r, 0.6, 3.0), 380, 0.02, 0.6)
    P(sparkle(r, 0.6), 455, 0.04); P(wood_clack(r, 0.5), 480, 0.05); P(clink(r, f0=2400, dur=0.2, bright=0.6), 481, 0.03)
    for fr in range(502, 528, 3): P(tock(r, True, 0.7), fr, 0.03)
    P(beep(r, 2093, 0.07), 528, 0.05); P(scan(r), 532, 0.04, -0.3); P(bell(r, 0.7), 537, 0.04, 0.4)
    # 8 the next morning: bells, voices rising; the empty cooler; furious
    P(bell(r), 548, 0.06, 0.2); walk(550, 606, 8, 0.04); P(bell(r, 0.8), 566, 0.04, 0.2)
    P(glass_door(r), 610, 0.06); P(low_hit(r, 0.6), 613, 0.05)
    W(babble(F(662) - F(627), r, 210, 1.0), 627, 0.04); P(puff(r, 0.8), 640, 0.04)
    # 9 Mrs Hollis: the cane waving, tapping the counter, then the cooler glass
    for fr in range(666, 712, 5): P(whoosh(0.15, r, 0.3, 600, 4000, 0.8, 0.02), fr, 0.03, -0.3)
    for fr in (700, 704, 708): P(cane_tap(r), fr, 0.06, -0.3)
    for fr in range(790, 824, 12): P(cane_tap(r), fr, 0.05, 0.4); P(clink(r, f0=2800, dur=0.2, bright=0.7), fr + 1, 0.025, 0.4)
    # 10 Linda: a sigh
    P(puff(r, 0.9), 830, 0.05); P(rustle(r, 0.3), 870, 0.03)
    # 11 THE WATCHER: cafe ambience, cups, the street, bells and slammed doors all week, Tony storms off
    W(murmur(F(1064) - F(960), r), 960, 0.025); W(breeze(F(1064) - F(960), r, 0.5, bright=800), 960, 0.02)
    for fr in (964, 1000, 1040): P(clink(r, f0=1800, dur=0.3, bright=0.5), fr, 0.03, -0.5)
    for j in range(6): t0 = 962 + j * 9; P(bell(r, 0.6), t0 + 12, 0.025, 0.3); P(door(r, 0.5), t0 + 26, 0.025, 0.3)
    for fr in (975, 1010, 1046): P(passby(r, 0.8), fr, 0.04, r.uniform(-0.7, 0.7))
    P(scooter(r), 990, 0.03, 0.5); P(door(r), 1030, 0.05, 0.3); P(bell(r), 1031, 0.04, 0.3); walk(1034, 1064, 6, 0.04, -0.5)
    # 12 the savings app
    P(phone_buzz(0.4), 1065, 0.05)
    for fr in range(1070, 1102, 3): P(tock(r, True, 0.6), fr, 0.025)
    P(low_hit(r, 0.7), 1102, 0.06); P(beep(r, 880, 0.15), 1103, 0.03)
    # 13 night: the till, receipts, a crinkle, the dive (whoosh into white)
    roomtone(1141, 1194, 0.01); P(crinkle(r, 0.6), 1146, 0.04); P(paper_slap(r, 0.4), 1158, 0.03); P(puff(r, 0.7), 1168, 0.03); P(whoosh(0.7, r, 0.7, 300, 3500, 0.8, 0.1), 1172, 0.08); P(sparkle(r, 0.9), 1186, 0.05)
    # 14 ONE TAKE: bell, steps on tile, a grab at every shelf (box rattle, chip-bag crinkle, bread rustle, freezer lid), the milk, a happy dog
    roomtone(1194, 1449, 0.012); P(bell(r), 1196, 0.06, 0.3); P(door(r, 0.5), 1240, 0.03, 0.3)
    walk(1198, 1282, 8, 0.045); walk(1296, 1312, 8, 0.04); walk(1322, 1342, 8, 0.04); walk(1350, 1366, 8, 0.04); walk(1376, 1420, 8, 0.04, -0.3)
    P(rustle(r, 0.3), 1288, 0.05, 0.4); P(thunk(r, 0.4), 1291, 0.03, 0.4)
    P(crinkle(r, 0.5), 1314, 0.06, -0.3)
    P(rustle(r, 0.4), 1344, 0.05, -0.2); P(paper_slap(r, 0.3), 1347, 0.02, -0.2)
    P(glass_door(r, 0.6), 1368, 0.05, -0.4); P(clink(r, f0=900, dur=0.2, bright=0.3), 1373, 0.03, -0.4)
    P(glass_door(r), 1426, 0.05, -0.5); P(jug_down(r, 0.7), 1432, 0.05, -0.5); P(pant(r, 1.0, 5.0), 1420, 0.03, -0.6); P(barks(r, "corgi", 1, gap=0.2), 1438, 0.04, -0.6)
    # 15-17 the receipts, the dime, the drawer
    P(paper_slap(r, 0.6), 1450, 0.05)
    for fr in range(1527, 1547, 4): P(tock(r, True, 0.7), fr, 0.03)
    P(register(r), 1549, 0.07); P(coin(r), 1605, 0.06)
    for fr in range(1630, 1664, 6): P(scan(r), fr, 0.04, -0.3); P(crinkle(r, 0.15), fr + 2, 0.02, -0.3)
    P(register(r, 0.8), 1667, 0.06)
    for fr in range(1670, 1700, 3): P(bills(r, 0.15), fr, 0.025)
    P(coin(r), 1696, 0.04)
    # 18 three months later: bells ringing, a busy street, the PAID stamp, MegaMart's sign going up, a husky
    W(murmur(F(1742) - F(1709), r), 1709, 0.03)
    for fr in (1712, 1720, 1730, 1738): P(bell(r, 0.6), fr, 0.03, 0.4)
    P(stamp(r), 1756, 0.1); P(low_hit(r, 0.5), 1756, 0.05)
    W(murmur(F(1838) - F(1776), r), 1776, 0.025); P(rustle(r, 0.4), 1790, 0.04); P(thunk(r, 0.5), 1812, 0.05); P(barks(r, "husky", 1, gap=0.2), 1818, 0.04, 0.4)
    # 19 FOUND FOOTAGE in MegaMart: phone mic, big-store hum, a tannoy chime, trolley wheels, the zoom
    P(fades(bp(r.standard_normal(ns(F(219))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1838, 0.012); W(murmur(F(2057) - F(1838), r), 1838, 0.03); P(hum(r, F(2057) - F(1838), 120), 1838, 0.008)
    P(bell(r, 0.5), 1870, 0.02)
    for fr in (1880, 1960, 2020): P(lp(r.standard_normal(ns(1.2)), 900, 1) * 0.4, fr, 0.02, r.uniform(-0.5, 0.5))
    P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1940, 0.06); P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 2000, 0.05)
    # 20 the ending: the basket lifted, everything in it rattles
    roomtone(2057, 2148, 0.01); P(rustle(r, 0.4), 2104, 0.05); P(crinkle(r, 0.4), 2110, 0.04); P(clink(r, f0=1100, dur=0.2, bright=0.4), 2118, 0.03); P(pant(r, 1.0, 5.0), 2060, 0.02, -0.4); P(ding(r, 0.8), 2141, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
