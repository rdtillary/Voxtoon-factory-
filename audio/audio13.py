#!/usr/bin/env python3
"""Music + detailed SFX for "Thirty Seconds" (all original synthesis). usage: python3 audio13.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, WOOD
from audio import rustle, low_hit, puff, tick, murmur
from audio9 import voice_len, kick, wood_clack, phone_buzz, sparkle, keyboard, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import pant, paper_slap, flutter, sneaker_scuff, latch, hinge, pen_scratch, party_horn
from audio11 import engine, laugh, ding, stamp
from audio12 import horn, hiss, passby, hum, beep, drip, thunk, step, zip_, norm

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0


def brake(r, a=1.0):
    """air brake: squeal + long hiss"""
    d = 1.3; t = tt(d); sq = np.sin(phase(1900 - 500 * t / d)) * np.exp(-t / 0.25) * 0.25
    h = bp(r.standard_normal(len(t)), 1800, 8000, 1) * np.clip((t - 0.25) / 0.05, 0, 1) * np.exp(-np.clip(t - 0.25, 0, 9) / 0.3)
    return fades((sq + h) * a, 0.01, 0.1)


def door(r, a=1.0):
    """folding bus door: pneumatic psst, rattle, clunk"""
    d = 0.9; t = tt(d); nz = r.standard_normal(len(t))
    y = bp(nz, 2500, 9000, 1) * np.exp(-t / 0.12) * 0.8 + bp(nz, 300, 1800, 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.clip(t / 0.1, 0, 1) * np.exp(-t / 0.35) * 0.5
    c = thunk(r, 1.0); i = ns(0.55); y[i:i + len(c)] += c[:len(y) - i]
    return fades(y * a, 0.005, 0.05)


def tock(r, hi=True, a=1.0):
    d = 0.06; t = tt(d); f = 2100 if hi else 1500
    return fades((np.sin(2 * np.pi * f * t) * np.exp(-t / 0.008) + bp(r.standard_normal(len(t)), 1500, 6000, 1) * np.exp(-t / 0.004) * 0.5) * a, 0.0005, 0.01)


def pound(r, a=1.0):
    """fist on a glass door: low boom + glass rattle"""
    d = 0.5; t = tt(d); nz = r.standard_normal(len(t))
    y = np.sin(phase(85 * (1 + 0.6 * np.exp(-t / 0.02)))) * np.exp(-t / 0.08) * 1.3 + bp(nz, 200, 1500, 1) * np.exp(-t / 0.02) * 0.7 + modal(d, [(620, 0.5, 0.1), (1340, 0.35, 0.07), (2900, 0.2, 0.05)], r) * 0.5
    return fades(norm(y, a), 0, 0.06)


def heart(r, a=1.0):
    d = 0.5; t = tt(d); y = np.sin(phase(58 * (1 + 0.5 * np.exp(-t / 0.02)))) * np.exp(-t / 0.06)
    y2 = np.sin(phase(52 * (1 + 0.5 * np.exp(-t / 0.02)))) * np.exp(-t / 0.05) * 0.7; i = ns(0.17); y[i:] += y2[:len(y) - i]
    return fades(y * a, 0.002, 0.05)


def rain(r, dur, a=1.0):
    n = ns(dur); return fades(bp(r.standard_normal(n), 1500, 9000, 1) * (0.7 + 0.3 * smooth_noise(n, r, 6)) * a, 0.05, 0.08)


def sniff(r, a=1.0):
    d = 0.28; t = tt(d); return fades(bp(r.standard_normal(len(t)), 900, 3500, 1) * np.sin(np.pi * t / d) ** 2 * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 9 * t))) * a, 0.01, 0.03)


def run_steps(r, dur, rate=6.0, a=1.0):
    y = np.zeros(ns(dur + 0.2)); t = 0.0
    while t < dur:
        c = step(r, r.uniform(0.7, 1.0)); i = ns(t); y[i:i + len(c)] += c[:len(y) - i]; t += 1 / rate * r.uniform(0.92, 1.08)
    return y[:ns(dur)] * a


def bell(r, a=1.0):
    return norm(modal(1.2, [(1568, 1.0, 0.5), (3136, 0.5, 0.3), (4704, 0.25, 0.2)], r), a)


def gurney(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    return fades((lp(r.standard_normal(n), 900, 1) * 0.6 + bp(r.standard_normal(n), 2500, 6000, 1) * 0.3 * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * t))) * a, 0.05, 0.1)


# ---------------------------------------------------------------- music (kept very low in the mix)
def music(N):
    r = rng(371)
    out = np.zeros((2, N))

    def arp(a, b, chords, lv, sub=2, bright=0.5):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 2, 1, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.5, bright=bright, pos=0.18), -0.25 + 0.5 * (i % 2)), t, 0.32 * lv)
            if i % (sub * 4) == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.9, bright=0.25, pos=0.25), 0), t, 0.5 * lv)
            t += B / sub; i += 1

    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4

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
    # the routine: curious, patient
    pads(0, 214, [C, Am], 0.45); arp(0, 214, [C, Am], 0.5, sub=1, bright=0.4); mel(110, 210, CUR, 0.05, "vibes")
    # the angry passengers: plucky, a little comic
    pads(214, 539, [Dm, Am], 0.4, warm=800); arp(214, 539, [Dm, Am], 0.8, sub=2, bright=0.6); drums(251, 539, 0.4, snare_on=False); hit(299, 38, 0.25); hit(445, 36, 0.25)
    # the boss ... dead stop on "done"
    pads(539, 650, [Am, Em], 0.5, warm=600); arp(599, 648, [Am], 0.35, sub=1, bright=0.3); hit(649, 33, 0.4)
    # next morning: he waits anyway
    pads(661, 832, [F_, G], 0.45, warm=900); mel(668, 830, CUR, 0.05, "glock", every=6)
    # the kid!
    pads(832, 1014, [C, G], 0.45); arp(832, 1014, [C, G], 0.95, sub=2, bright=0.65); drums(843, 1014, 0.6); mel(845, 1010, HOPE, 0.07, "glock")
    # the confrontation: tense, then his answer warms it
    pads(1014, 1155, [Dm, Am], 0.45, warm=700); arp(1060, 1155, [Dm, Am], 0.45, sub=1, bright=0.35)
    pads(1155, 1320, [F_, C], 0.5, warm=900); mel(1158, 1300, SAD, 0.05, "box", 0, every=6); hit(1321, 36, 0.32)
    # the kid stops coming; a whole year: one music box
    pads(1331, 1535, [Am, Em, F_, Dm], 0.5, warm=620); mel(1336, 1530, SAD, 0.07, "box", -12, every=6)
    # fifteen years later: warm, slower
    pads(1562, 1690, [C, G, Am, F_], 0.5, warm=1000); mel(1566, 1680, CUR, 0.05, "vibes", every=6)
    # (silence for the doors and the pounding), then the reunion swells
    pads(1771, 2048, [F_, G, C, Am], 0.55, warm=1000); arp(1874, 2048, [F_, G, C, Am], 0.6, sub=1, bright=0.45); mel(1880, 2040, HOPE, 0.06, "glock", every=6)
    # the year his mom drove him
    pads(2048, 2186, [Am, F_], 0.5, warm=700); mel(2052, 2180, SAD, 0.07, "box", 0, every=6)
    # the ER: a pulse, resolving on "life"
    pads(2186, 2303, [Am], 0.45, warm=650); arp(2186, 2303, [Am], 0.6, sub=2, bright=0.35); pads(2303, 2332, [C], 0.55); place(out, pan(glock(m2f(84), 0.6, r, 1.2), 0.1), F(2304), 0.2)
    # still on that bus; 45 seconds; tears
    pads(2332, 2574, [F_, G, C, Am], 0.55, warm=1000); arp(2332, 2570, [F_, G, C, Am], 0.8, sub=2, bright=0.55); drums(2340, 2519, 0.45, snare_on=False); mel(2338, 2565, WIN, 0.06, "glock", every=6)
    place(out, pad([m2f(x) for x in C], 1.6, 0.06, r, att=0.05, rel=1.0, warm=1100), F(2574), 0.7); place(out, pan(pluck(m2f(48), 0.9, r, dur=1.2, bright=0.4), 0), F(2574), 0.6); place(out, pan(glock(m2f(88), 0.6, r, 1.2), 0.1), F(2574), 0.22); place(out, pan(cymbal(0.5, r, 1.4), 0), F(2574), 0.06)
    ir = make_ir(1.4, 7, hf=1.3); out = out + 0.16 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(650)):ns(F(662))] = 0.05; g[ns(F(1690)):ns(F(1772))] = 0.04; k = ns(0.03); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.25)


# ---------------------------------------------------------------- detailed SFX cue sheet (one line per on-screen action)
def sfx(N):
    r = rng(373)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    idle = lambda a, b, lv=0.02, rpm=0.7: P(engine(r, F(b) - F(a), rpm), a, lv, 0.0)
    def clock(a, b, lv=0.035):
        for i, fr in enumerate(range(a, b, 15)): P(tock(r, i % 2 == 0), fr, lv)
    def arrive(fr_stop, fr_door, lv=1.0): P(brake(r), fr_stop - 22, 0.07 * lv); P(hiss(r, 0.5), fr_stop, 0.05 * lv); P(door(r), fr_door, 0.07 * lv)
    # 1-2 hook: the bus rolling, morning birds, it pulls in, air brakes, the door
    W(bird_chirps(F(214), r, 0.7), 0, 0.025); P(engine(r, F(94), 1.3), 0, 0.045); idle(94, 251)
    for fr in (10, 28, 44): P(creak(0.2, r, 100, 160, WOOD, rough=0.25), fr, 0.015, 0.3)
    arrive(94, 96)
    # 3 the dash clock: every second ticks
    clock(110, 176, 0.045); P(beep(r, 1320, 0.09), 144, 0.05)
    # 4 no one: a breeze through the shelter, one leaf, a far dog
    W(breeze(F(214) - F(176), r, 0.8, gust=0.4, bright=1200), 176, 0.04); P(rustle(r, 0.4), 186, 0.03, -0.4); P(creak(0.5, r, 50, 80, WOOD, rough=0.2), 196, 0.02, -0.3)
    # 5-6 the passengers: sighs, a foot tapping, Debra on the phone, the complaint forms
    W(murmur(F(280) - F(214), r), 214, 0.03); P(puff(r, 0.7), 216, 0.04, -0.3); P(puff(r, 0.6), 232, 0.03, 0.4)
    for fr in range(218, 250, 6): P(step(r, 0.5), fr, 0.03, 0.5)
    P(phone_buzz(0.3), 251, 0.03, -0.3); P(babble(F(280) - F(254), r, 330, 1.0), 254, 0.03, -0.3)
    for i in range(11): P(paper_slap(r, 0.5 + i * 0.04), 281 + int(i * 1.5), 0.04, -0.3 + i * 0.05)
    P(stamp(r), 298, 0.09); P(low_hit(r, 0.5), 299, 0.05)
    # 7 Apple Watch guy: sleeve, the watch chirps, three mornings (rain, snow), the twitch
    idle(324, 539, 0.015)
    P(rustle(r, 0.3), 344, 0.04, 0.3); P(beep(r, 2093, 0.05), 356, 0.045, 0.3)
    for fr in range(373, 386, 3): P(tock(r, True, 0.7), fr, 0.035, 0.3)
    P(zip_(r), 385, 0.05); W(rain(r, F(401) - F(386)), 386, 0.035); P(beep(r, 2093, 0.05), 388, 0.04, 0.3)
    P(zip_(r), 400, 0.05); W(breeze(F(413) - F(401), r, 1.2, gust=0.5, bright=2000), 401, 0.04); P(beep(r, 2093, 0.05), 403, 0.04, 0.3)
    P(zip_(r), 412, 0.05); P(creak(0.5, r, 140, 220, WOOD, rough=0.4), 432, 0.025); P(low_hit(r, 0.5), 445, 0.05)
    for fr in (441, 447, 453): P(tock(r, False, 0.8), fr, 0.03)
    # 8 the clock at 0:30 in sun, rain, snow
    P(beep(r, 1320, 0.09), 463, 0.05); W(bird_chirps(1.0, r, 0.6), 463, 0.02)
    P(beep(r, 1320, 0.09), 494, 0.05); W(rain(r, F(508) - F(493)), 493, 0.04)
    P(beep(r, 1320, 0.09), 509, 0.05); W(breeze(F(539) - F(508), r, 1.2, gust=0.5, bright=2000), 508, 0.04); P(low_hit(r, 0.4), 523, 0.04)
    # 9 the depot office: room tone, a fan, the clipboard, the pointing, the letter
    t = tt(F(661) - F(539)); W(fades(lp(colored(len(t), r, 0.6), 700), 0.08, 0.05), 539, 0.012); P(hum(r, F(649) - F(539), 100), 539, 0.01, 0.5)
    P(keyboard(0.8, r), 541, 0.012, -0.5); P(step(r, 0.7), 546, 0.03, 0.3); P(rustle(r, 0.3), 552, 0.03, 0.3); P(wood_clack(r, 0.5), 572, 0.04, -0.3)
    P(pen_scratch(r, 0.5), 584, 0.02, -0.3); P(thunk(r, 0.7), 610, 0.05); P(creak(0.4, r, 70, 110, WOOD, rough=0.25), 630, 0.02)
    P(zip_(r), 647, 0.05); P(paper_slap(r), 649, 0.09); P(stamp(r), 650, 0.1); P(low_hit(r, 0.8), 650, 0.07)
    # 10 next morning: birds, the bus pulls in, brakes, door
    W(bird_chirps(F(832) - F(661), r, 0.8), 661, 0.03); P(engine(r, F(712) - F(661), 1.2), 661, 0.04); idle(712, 1014)
    arrive(712, 714); P(creak(0.3, r, 80, 120, WOOD, rough=0.2), 732, 0.02)
    # 11 second 29: ticks, his watch
    clock(752, 796, 0.045); P(beep(r, 1320, 0.07), 775, 0.04)
    for fr in range(797, 832, 3): P(tock(r, True, 0.7), fr, 0.03, 0.3)
    # 12-13 the kid: sneakers from far to near, breath, the Pop-Tart crunch, papers flying out of the bag
    P(run_steps(r, F(856) - F(838), 6.5), 838, 0.025, -0.6); P(run_steps(r, F(908) - F(856), 6.5), 856, 0.05, -0.3); P(low_hit(r, 0.3), 843, 0.03)
    P(pant(r, 1.4, 5.5), 866, 0.03, -0.2)
    P(run_steps(r, F(941) - F(908), 6.5), 908, 0.08); P(flutter(r, 0.3), 912, 0.04); P(flutter(r, 0.3), 926, 0.04)
    P(run_steps(r, F(977) - F(941), 6.5), 941, 0.04); P(pant(r, 1.0, 5.5), 944, 0.05); P(bp(r.standard_normal(ns(0.12)), 1500, 6000, 1) * np.exp(-tt(0.12) / 0.03), 950, 0.04); P(bp(r.standard_normal(ns(0.1)), 1500, 6000, 1) * np.exp(-tt(0.1) / 0.03), 963, 0.03)
    P(run_steps(r, F(1014) - F(977), 6.5), 977, 0.06, 0.2); P(zip_(r), 978, 0.04)
    for fr in (981, 989, 997, 1005): P(flutter(r, 0.4), fr, 0.045, r.uniform(-0.5, 0.2)); P(paper_slap(r, 0.4), fr + 5, 0.02, -0.4)
    # 14 ONE TAKE in the bus: seat creak, standing, shoes up the aisle, the watch tapped, Walt's seat, the whip
    idle(1014, 1331, 0.018); W(murmur(F(1150) - F(1014), r), 1014, 0.02)
    for fr in (1020, 1028, 1036, 1044): P(tock(r, True, 0.8), fr, 0.03, 0.3)
    P(puff(r, 0.8), 1050, 0.04, 0.3); P(creak(0.5, r, 80, 130, WOOD, rough=0.3), 1062, 0.035, 0.3); P(rustle(r, 0.3), 1066, 0.03, 0.3)
    for fr in range(1076, 1100, 6): P(step(r), fr, 0.06, 0.2 - (fr - 1076) * 0.01)
    P(thunk(r, 0.6), 1102, 0.04); P(clink(r, f0=2600, dur=0.2, bright=0.7), 1112, 0.03); P(clink(r, f0=2600, dur=0.2, bright=0.7), 1118, 0.03)
    P(creak(0.5, r, 60, 90, WOOD, rough=0.25), 1152, 0.03, -0.3); P(rustle(r, 0.3), 1196, 0.02, -0.3)
    P(run_steps(r, 0.7, 6.5), 1292, 0.03, 0.5); P(step(r), 1306, 0.05, 0.5); P(step(r), 1312, 0.05, 0.5); P(pant(r, 0.5, 5.5), 1312, 0.03, 0.5)
    P(whoosh(0.4, r, 0.5, 300, 3200, 0.8, 0.08), 1312, 0.08); P(low_hit(r, 0.6), 1321, 0.06); P(laugh(r, 300, 1.0, 3), 1324, 0.025, -0.5)
    # 15 the corner, empty: wind, leaves; the clock runs past thirty
    W(breeze(F(1407) - F(1331), r, 1.0, gust=0.5, bright=1100), 1331, 0.045); idle(1331, 1535, 0.012)
    for fr in (1340, 1352, 1366): P(rustle(r, 0.5), fr, 0.035, r.uniform(-0.5, 0.5))
    clock(1380, 1407, 0.05); P(beep(r, 880, 0.12), 1380, 0.05)
    # 16 the watcher: a year - leaves, snow wind, birds return; passers whoosh by; the clock every morning
    W(breeze(F(1470) - F(1407), r, 1.1, gust=0.5, bright=1800), 1407, 0.04); W(bird_chirps(F(1535) - F(1478), r, 0.9), 1478, 0.03)
    for i in range(8): P(whoosh(0.3, r, 0.25, 500, 3500, 0.8, 0.05), 1412 + i * 15 + 4, 0.045, (-0.6, 0.6)[i % 2]); P(step(r, 0.6), 1414 + i * 15, 0.02, (-0.6, 0.6)[i % 2])
    for fr in range(1410, 1534, 10): P(tock(r, (fr // 10) % 2 == 0), fr, 0.03)
    for fr in (1440, 1480, 1520): P(door(r, 0.6), fr, 0.03)
    # 17 into the clock ... fifteen years ... the party banner, a balloon squeak, old bus rattles
    P(whoosh(1.0, r, 0.75, 200, 3200, 0.8, 0.2), 1536, 0.1); P(sparkle(r, 1.0), 1556, 0.06); P(whoosh(0.8, r, 0.2, 200, 2600, 0.8, 0.4), 1562, 0.07)
    idle(1562, 1690, 0.02); P(creak(0.3, r, 300, 500, WOOD, rough=0.5), 1582, 0.02, 0.4); P(party_horn(r), 1588, 0.035, 0.3)
    P(low_hit(r, 0.4), 1601, 0.04); P(creak(0.4, r, 70, 110, WOOD, rough=0.25), 1614, 0.025)
    W(crick(r, F(1771) - F(1652)), 1652, 0.02); P(brake(r, 0.8), 1640, 0.05); P(low_hit(r, 0.4), 1653, 0.04); P(bell(r), 1655, 0.04)
    # 18 the doors: psst, the leaves fold, clunk ... then fists on the glass, shoes skidding up
    P(door(r), 1676, 0.09); P(thunk(r), 1704, 0.07)
    P(run_steps(r, 0.9, 7), 1706, 0.05, 0.5); P(sneaker_scuff(r), 1730, 0.05, 0.4)
    for fr in (1735, 1744, 1756, 1764): P(pound(r), fr, 0.14); P(clink(r, f0=1800, dur=0.25, bright=0.5), fr + 1, 0.025)
    P(pant(r, 1.2, 5.5), 1738, 0.04, 0.3)
    # 19 the doors open on him: panting, a stethoscope swinging, laces on the step
    P(door(r), 1771, 0.08); P(low_hit(r, 0.4), 1772, 0.04); P(pant(r, F(1874) - F(1776), 4.6), 1776, 0.07)
    P(clink(r, f0=1500, dur=0.2, bright=0.4), 1790, 0.03); P(sneaker_scuff(r, 0.6), 1800, 0.03); P(clink(r, f0=1500, dur=0.2, bright=0.4), 1830, 0.025)
    P(puff(r, 0.9), 1858, 0.05)
    # 20 FOUND FOOTAGE: phone mic, a step up, the pan, a gasp, the zoom, a sniff
    P(fades(bp(r.standard_normal(ns(F(174))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1874, 0.012); idle(1874, 2048, 0.015)
    P(step(r), 1876, 0.05, 0.3); P(pant(r, 0.8, 4), 1880, 0.03, 0.3)
    P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1959, 0.05); P(puff(r, 1.0), 1976, 0.05, -0.3); P(creak(0.4, r, 60, 90, WOOD, rough=0.25), 1984, 0.03, -0.3)
    P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 1992, 0.04); P(whoosh(0.3, r, 0.4, 400, 3500, 0.8, 0.06), 2018, 0.04); P(zip_(r), 2026, 0.045)
    P(sniff(r), 2034, 0.05, -0.2); P(sniff(r), 2043, 0.04, 0.4)
    # 21-22 the year mom drove: a small car, autumn wind, the bus idling as they pass, a hand on glass
    P(engine(r, F(2186) - F(2048), 1.6), 2048, 0.035); W(breeze(F(2186) - F(2048), r, 0.8, gust=0.4, bright=1200), 2048, 0.03)
    P(clink(r, f0=3200, dur=0.15, bright=0.8), 2056, 0.02); P(passby(r, 1.2), 2108, 0.07); P(door(r, 0.6), 2118, 0.03, 0.4)
    for fr in range(2102, 2146, 15): P(tock(r, (fr // 15) % 2 == 0), fr, 0.025, 0.4)
    P(thunk(r, 0.4), 2150, 0.04); P(creak(0.3, r, 400, 600, WOOD, rough=0.5), 2156, 0.015); P(sniff(r, 0.8), 2170, 0.035)
    # 23 the ER: gurney wheels, running clogs, doors, the monitor - flat tone, compressions ... a beat
    W(murmur(F(2243) - F(2186), r), 2186, 0.02); P(gurney(r, F(2243) - F(2186)), 2186, 0.06); P(run_steps(r, F(2243) - F(2186), 6), 2186, 0.05); P(beep(r, 988, 0.12), 2200, 0.03, 0.4); P(beep(r, 988, 0.12), 2222, 0.03, 0.4)
    P(low_hit(r, 0.5), 2244, 0.05); P(fades(np.sin(2 * np.pi * 988 * tt(F(2303) - F(2246))) * 0.6, 0.02, 0.02), 2246, 0.035)
    for fr in range(2248, 2300, 8): P(thunk(r, 0.6), fr, 0.045)
    for fr in range(2250, 2300, 15): P(tock(r, True), fr, 0.03, 0.4)
    P(heart(r), 2303, 0.1); P(beep(r, 988, 0.1), 2304, 0.06); P(beep(r, 988, 0.1), 2318, 0.06); P(heart(r), 2317, 0.08); P(puff(r, 1.0), 2310, 0.05)
    # 24 Apple Watch guy, fifteen years on: the same sleeve, the same chirp, a sniff
    idle(2332, 2589, 0.015); P(rustle(r, 0.3), 2374, 0.04, 0.3); P(beep(r, 2093, 0.05), 2386, 0.045, 0.3); P(sniff(r), 2396, 0.05, 0.3)
    for fr in range(2409, 2436, 3): P(tock(r, True, 0.7), fr, 0.03, 0.3)
    # 25 forty-five seconds
    clock(2438, 2519, 0.045); P(beep(r, 1320, 0.09), 2481, 0.05); P(low_hit(r, 0.5), 2481, 0.05)
    # 26 the tears: a sniff, a sleeve, a hand on a shoulder, the door closing at last
    P(sniff(r), 2524, 0.05); P(rustle(r, 0.3), 2548, 0.04); P(sniff(r, 0.8), 2556, 0.04); P(thunk(r, 0.5), 2540, 0.03, 0.3); P(ding(r, 0.8), 2574, 0.05)
    return fades(out, 0.005, 0.2)


def crick(r, dur):
    from sfx_gen import crickets
    return crickets(dur, r)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
