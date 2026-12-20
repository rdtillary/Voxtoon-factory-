#!/usr/bin/env python3
"""Music + detailed SFX for "Pumpkin Smash" (all original synthesis). usage: python3 audio11.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, crickets, breeze, babble, applause, hurrah, creak, stick_slip, hammer_hit, WOOD, CHAIN
from audio import rustle, low_hit, puff, jingle, tick, coin, murmur
from audio9 import voice_len, kick, wood_clack, register, phone_buzz, sparkle, bills, keyboard, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN
from sfx10 import woof, barks, pant, paws, latch, hinge, paper_slap, flutter, grass_step, porch_step, grass_land, slurp, cup_clink, flap_clack, sneaker_scuff, phone_rattle

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 102.0


# ---------------------------------------------------------------- new synths
def smash(r, size=1.0, a=1.0):
    """pumpkin smash: hollow thump + wet crunch + rind crack + splatter droplets + seeds"""
    d = 0.9 + 0.5 * size; t = tt(d); n = len(t); nz = r.standard_normal(n)
    thump = np.sin(phase(70 / (0.6 + 0.4 * size) * (1 + 0.8 * np.exp(-t / 0.02)))) * np.exp(-t / (0.08 + 0.06 * size)) * 1.3
    crunch = bp(nz, 300, 3000, 2) * np.exp(-t / (0.05 + 0.03 * size)) * (0.6 + 0.4 * (r.random(n) > 0.6)) * 1.1
    crack = bp(nz, 1500, 7000, 1) * np.exp(-t / 0.008) * 0.8
    wet = np.zeros(n)
    for _ in range(int(25 + 40 * size)):
        i = int(r.uniform(0.01, 0.4 + 0.3 * size) * SR); c = bp(r.standard_normal(ns(0.03)), r.uniform(600, 2400), r.uniform(2600, 6000), 1) * np.exp(-tt(0.03) / r.uniform(0.004, 0.01)) * r.uniform(0.2, 0.7)
        wet[i:i + len(c)] += c[:n - i]
    y = thump + crunch + crack + wet * 0.8
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.0, 0.1)


def oink(r, a=1.0):
    d = 0.32; t = tt(d); f = 180 * (1 + 0.3 * np.sin(np.pi * t / d)) * r.uniform(0.85, 1.15)
    src = ((phase(f) / (2 * np.pi)) % 1) * 2 - 1 + 0.6 * r.standard_normal(len(t))
    y = resbank(src, [(450, 4, 1.0), (1100, 5, 0.6), (2400, 7, 0.2)]) * np.clip(t / 0.02, 0, 1) * np.exp(-t / 0.12)
    y *= 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 38 * t))
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.005, 0.03)


def trumpet(r, a=1.0):
    d = 1.3; t = tt(d); u = t / d
    f = 330 + 260 * np.sin(np.pi * np.clip(u * 1.5, 0, 1)) - 80 * u
    src = ((phase(f) / (2 * np.pi)) % 1) * 2 - 1
    src = np.tanh(src * 3) + 0.2 * r.standard_normal(len(t))
    y = resbank(src, [(700, 3, 1.0), (1600, 4, 0.8), (3000, 6, 0.4)]) * np.clip(t / 0.06, 0, 1) * np.clip((d - t) / 0.3, 0, 1)
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.01, 0.1)


def buzzfly(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    f = 210 + 40 * smooth_noise(n, r, 3)
    y = np.sign(np.sin(phase(f))) * 0.5 + np.sin(phase(f * 2)) * 0.3
    am = 0.4 + 0.6 * (0.5 + 0.5 * smooth_noise(n, r, 1.5)) ** 2
    return fades(bp(y, 300, 3000, 1) * am * a, 0.1, 0.2)


def engine(r, dur, rpm=1.0, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    f = 32 * rpm * (1 + 0.03 * np.sin(2 * np.pi * 0.7 * t))
    y = ((phase(f) / (2 * np.pi)) % 1) * 2 - 1
    y = lp(y, 380, 2) + 0.3 * lp(r.standard_normal(n), 500) * (0.5 + 0.5 * np.sin(phase(f)))
    return fades(y * a, 0.2, 0.3)


def hydraulic(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    f = 600 + 300 * t / dur
    y = np.sin(phase(f)) * 0.4 + bp(r.standard_normal(n), 800, 3000, 1) * 0.3
    return fades(y * a, 0.08, 0.15)


def twang(r, a=1.0):
    d = 0.8; t = tt(d); f = 95 * (1 + 0.5 * np.exp(-t / 0.05))
    y = np.sin(phase(f)) * np.exp(-t / 0.18) + 0.4 * np.sin(phase(f * 2.01)) * np.exp(-t / 0.1)
    return fades(y * a, 0.002, 0.05)


def stretch(r, dur, a=1.0):
    return creak(dur, r, 30, 90, [(180, 10, 1.0), (420, 12, 0.6), (900, 14, 0.3)], rough=0.35, noise=0.06) * a


def swing(r, a=1.0):
    return whoosh(0.35, r, 0.12, 250, 3000, 0.9, 0.08) * a


def stamp(r, a=1.0):
    d = 0.4; t = tt(d); nz = r.standard_normal(len(t))
    return fades((np.sin(phase(90)) * np.exp(-t / 0.05) + bp(nz, 200, 2000, 1) * np.exp(-t / 0.02) * 0.8 + modal(d, [(380, 0.8, 0.04)], r) * 0.6) * a, 0, 0.05)


def ring(r, dur=1.4, a=1.0):
    n = ns(dur); t = np.arange(n) / SR; on = ((t % 0.5) < 0.32).astype(float)
    y = (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 1320 * t) * 0.6) * on * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t) ** 2)
    return fades(lp(y, 4000) * a, 0.01, 0.05)


def crackle(r, dur, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.02:
        c = bp(r.standard_normal(ns(0.015)), 1500, 8000, 1) * np.exp(-tt(0.015) / 0.003) * r.uniform(0.2, 1); i = ns(t); y[i:i + len(c)] += c[:len(y) - i]; t += r.exponential(0.06)
    return y * a


def laugh(r, base=230, a=1.0, n=5):
    y = np.zeros(ns(n * 0.16 + 0.3))
    for k in range(n):
        d = 0.12; t = tt(d); f = base * r.uniform(0.9, 1.15) * (1 - 0.15 * t / d)
        src = ((phase(f) / (2 * np.pi)) % 1) * 2 - 1 + 0.5 * r.standard_normal(len(t))
        v = resbank(src, [(800, 4, 1.0), (1300, 5, 0.6)]) * np.sin(np.pi * t / d) ** 2
        i = ns(k * r.uniform(0.13, 0.17)); y[i:i + len(v)] += v
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.01, 0.05)


def shovel(r, a=1.0):
    d = 0.35; t = tt(d); nz = r.standard_normal(len(t))
    return fades((bp(nz, 400, 4000, 1) * np.clip(t / 0.05, 0, 1) * np.exp(-t / 0.12) + modal(d, [(900, 0.4, 0.03), (2100, 0.3, 0.02)], r) * 0.4) * a, 0, 0.05)


def munch(r, dur, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.1:
        c = smash(r, 0.15, 0.4)[:ns(0.12)]; i = ns(t); y[i:i + len(c)] += c[:len(y) - i]; t += r.uniform(0.12, 0.25)
    return y * a


def ding(r, a=1.0):
    return sparkle(r, 1.0, 88) * a


# ---------------------------------------------------------------- music (kept low in the mix)
def music(N):
    r = rng(171)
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

    pads(0, 153, [Am, F_], 0.55, warm=650); mel(4, 150, SAD, 0.06, "box", every=6); place(out, pan(timpani(m2f(33), 0.7, r, 2.0), 0), F(142), 0.35)
    pads(153, 221, [C, G], 0.45); arp(153, 205, [C, G], 0.8); mel(155, 204, HOPE, 0.07, "glock")
    pads(221, 361, [Dm, Am], 0.5, warm=700); for_ = [place(out, pan(timpani(m2f(36), 0.6, r, 1.0), 0), F(fr), 0.3) for fr in (310, 347)]
    pads(361, 690, [Am, Em, F_, Dm], 0.55, warm=650); mel(365, 500, SAD, 0.06, "box", -12, every=5); arp(505, 690, [Am, Dm], 0.4, sub=1, bright=0.3)
    pads(690, 740, [Am], 0.4, warm=600)
    pads(760, 970, [G, C, Am, Dm], 0.35); arp(760, 970, [G, C, Am, Dm], 0.75, sub=2, bright=0.6); mel(818, 958, CUR, 0.06, "vibes"); drums(880, 958, 0.45, snare_on=False)
    place(out, pan(cymbal(0.8, r, 2.0), 0), F(959), 0.14)
    pads(970, 1184, [C, G, Am, F_], 0.45); arp(970, 1184, [C, G, Am, F_], 0.9, sub=2, bright=0.6); drums(970, 1184, 0.7)
    pads(1184, 1676, [C, G, Am, F_], 0.45); arp(1184, 1676, [C, G, Am, F_], 1.0, sub=2, bright=0.65); drums(1184, 1676, 0.9); mel(1186, 1670, WIN, 0.07, "glock")
    for fr in (1297, 1390): place(out, pan(cymbal(0.8, r, 2.2), 0.1), F(fr), 0.12)
    pads(1676, 1800, [F_, G, C], 0.45); arp(1676, 1800, [F_, G, C], 1.0); drums(1676, 1800, 0.9)
    place(out, pan(pluck(m2f(48), 0.9, r, dur=1.2, bright=0.4), 0), F(1802), 0.7); place(out, pan(glock(m2f(84), 0.7, r, 1.2), 0.1), F(1802), 0.25); place(out, pan(cymbal(0.9, r, 2.0), 0), F(1802), 0.12)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(738)):ns(F(762))] = 0.08; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")   # dead stop on the smash
    return fades(out * g[None, :], 0.0, 0.2)


# ---------------------------------------------------------------- detailed SFX cue sheet
def sfx(N):
    r = rng(173)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # hook / aerial / rot / farm
    W(breeze(F(153), r, 0.8, bright=800), 0, 0.035); P(buzzfly(r, 1.2), 0, 0.012, 0.4)
    P(whoosh(0.5, r, 0.35, 300, 2500, 0.8, 0.12), 35, 0.06); W(breeze(0.95, r, 1.6, gust=0.5, bright=1600), 37, 0.05)
    P(buzzfly(r, 0.9), 65, 0.05, 0.2); P(buzzfly(r, 0.9), 68, 0.04, -0.3); P(smash(r, 0.1, 0.4)[:ns(0.3)], 72, 0.03)
    P(creak(0.6, r, 50, 80, WOOD, rough=0.25), 100, 0.03, -0.3); P(barks(r, "collie", 1, gap=0.3)[:ns(0.5)] * 0.4, 118, 0.03, -0.4); P(low_hit(r, 0.5), 142, 0.05)
    # golden memory + Halloween night
    W(bird_chirps(F(205) - F(153), r, 0.7), 153, 0.025); P(rustle(r, 0.3), 157, 0.04); P(wood_clack(r, 0.5), 160, 0.025)
    W(crickets(F(221) - F(205), r), 205, 0.02); P(crackle(r, 0.6), 206, 0.03); P(porch_step(r, 0.5), 212, 0.015)
    # the call, the office, the stamp, the shock
    P(ring(r, 0.5), 221, 0.04, 0.2); P(rustle(r, 0.25), 225, 0.04)
    t = tt(F(339) - F(248)); W(fades(lp(colored(len(t), r, 0.6), 1200), 0.1, 0.1), 248, 0.008); P(keyboard(1.0, r), 250, 0.015, 0.4)
    P(whoosh(0.2, r, 0.2, 600, 4000, 0.8, 0.03), 307, 0.05); P(stamp(r), 312, 0.08); P(paper_slap(r, 0.5), 313, 0.04)
    P(whoosh(0.3, r, 0.3, 500, 3500, 0.8, 0.05), 337, 0.05); P(low_hit(r, 0.6), 347, 0.05)
    # the watcher: Halloween night -> days -> grey; passers, ticking, the sign being repainted
    W(crickets(F(400) - F(361), r), 361, 0.02); P(crackle(r, 1.2), 361, 0.015)
    W(breeze(F(505) - F(400), r, 0.9), 400, 0.03)
    for i in range(7): P(whoosh(0.3, r, 0.25, 500, 3500, 0.8, 0.05), 380 + i * 16 + 4, 0.05, (-0.6, 0.6)[i % 2]); P(grass_step(r, 0.6), 382 + i * 16, 0.02)
    for kk in range(24): P(tick(r), 362 + kk * 6, 0.02, -0.3)
    for fr in (401, 449): P(wood_clack(r, 0.6), fr, 0.04, -0.3); P(rustle(r, 0.2), fr + 2, 0.03, -0.3)
    # rot: flies, squelch; the disposal bill
    W(breeze(F(583) - F(505), r, 0.6, bright=700), 505, 0.025)
    for k in range(5): P(buzzfly(r, 1.4), 505 + k * 15, 0.035, r.uniform(-0.6, 0.6))
    for fr in (520, 538, 560): P(smash(r, 0.12, 0.5)[:ns(0.25)], fr, 0.03)
    P(rustle(r, 0.2), 552, 0.04); P(paper_slap(r), 583, 0.06); P(low_hit(r, 0.4), 604, 0.04)
    # kitchen at night, the banker, empty pockets
    t = tt(F(646) - F(618)); W(fades(lp(colored(len(t), r, 1.0), 200), 0.1, 0.1), 618, 0.01)
    for kk in range(5): P(tick(r), 620 + kk * 6, 0.035, 0.3)
    P(creak(0.5, r, 70, 110, WOOD, rough=0.25), 626, 0.025); P(flutter(r, 0.3), 632, 0.03)
    P(fades(lp(colored(ns(0.7), r, 0.6), 1500), 0.1, 0.1), 646, 0.02); P(clink(r, f0=1600, dur=0.5, bright=0.4), 650, 0.04); P(clink(r, f0=5600, dur=0.4, bright=0.9), 652, 0.02)
    P(rustle(r, 0.35), 671, 0.05); P(puff(r, 0.6), 677, 0.03)
    for kk in range(4): P(tick(r), 670 + kk * 6, 0.03, 0.3)
    # ONE TAKE: dusk porch, the smash, the whip, the roof, the throws, the walk, the hit, the idea
    W(crickets(F(970) - F(690), r), 690, 0.018); W(bird_chirps(F(740) - F(690), r, 0.3), 690, 0.01)
    P(creak(0.6, r, 60, 90, WOOD, rough=0.2), 694, 0.025); P(slurp(r), 704, 0.04); P(cup_clink(r, 0.4), 716, 0.02)
    P(whoosh(0.4, r, 0.4, 300, 2500, 0.8, 0.1), 728, 0.06, 0.4); P(smash(r, 1.0), 740, 0.12, 0.3)
    P(barks(r, "collie", 3, gap=0.2), 743, 0.07, -0.2); P(cup_clink(r, 0.6), 746, 0.04); P(paws(r, 0.5, 8, wood=True), 745, 0.03, -0.2)
    P(whoosh(0.7, r, 0.5, 250, 3000, 0.8, 0.15), 748, 0.08)
    P(laugh(r, 260, 1.0, 6), 790, 0.04, 0.3); P(laugh(r, 330, 1.0, 5), 800, 0.035, 0.4)
    for fr0, fr1, pn in ((818, 840, 0.3), (835, 858, 0.5), (855, 880, 0.2)): P(sneaker_scuff(r, 0.6), fr0 - 4, 0.025, pn); P(whoosh(0.5, r, 0.4, 300, 2600, 0.8, 0.1), fr0 + 2, 0.05, pn); P(smash(r, 0.9), fr1, 0.1, pn)
    P(laugh(r, 250, 1.0, 7), 842, 0.05, 0.3); P(hurrah(r, 300, 1.0, kid=True), 860, 0.03, 0.4); P(laugh(r, 320, 1.0, 6), 882, 0.05, 0.4); P(laugh(r, 270, 1.0, 8), 892, 0.06, 0.3)
    for k in range(2): P(porch_step(r), 860 + k * 6, 0.05, -0.4)
    for k in range(9): P(grass_step(r), 872 + k * 6, 0.04, -0.3 + k * 0.03)
    P(whoosh(0.6, r, 0.45, 300, 2600, 0.8, 0.1), 940, 0.06, 0.2); P(smash(r, 0.55), 959, 0.1); P(low_hit(r, 0.4), 959, 0.04)
    P(laugh(r, 280, 1.0, 6), 962, 0.05, 0.4); P(ding(r), 963, 0.06)
    # FOUND FOOTAGE: Jaz's phone - swings, smashes, laughs, mic handling
    P(fades(bp(r.standard_normal(ns(F(96))), 200, 3000, 1) * 0.3, 0.05, 0.1), 970, 0.01)
    for fr in (1004, 1036, 1048): P(swing(r), fr - 4, 0.06)
    for fr, s in ((1009, 0.8), (1040, 1.0), (1052, 0.6)): P(smash(r, s), fr, 0.1, r.uniform(-0.3, 0.3))
    for fr in (1012, 1043, 1056): P(laugh(r, r.uniform(240, 330), 1.0, 6), fr, 0.06, r.uniform(-0.5, 0.5))
    P(hurrah(r, 260, 1.0, kid=True), 1042, 0.04); P(rustle(r, 0.3), 1030, 0.03)
    # hammer + the sign + the dive into the jack-o'-lantern
    W(breeze(F(1184) - F(1066), r, 0.6), 1066, 0.02)
    for fr in (1076, 1080, 1086, 1092): P(hammer_hit(r, 0.7), fr, 0.05, 0.2)
    P(creak(0.4, r, 70, 120, WOOD, rough=0.2), 1095, 0.02)
    for fr in (1127, 1159): P(wood_clack(r, 0.6), fr, 0.05); P(rustle(r, 0.2), fr + 1, 0.03)
    P(whoosh(0.7, r, 0.5, 250, 2600, 0.8, 0.2), 1160, 0.08); P(crackle(r, 0.4), 1172, 0.03)
    # montage
    W(babble(F(1312) - F(1184), r, 210, 1.0), 1184, 0.02)
    P(swing(r), 1190, 0.07); P(smash(r, 0.9), 1196, 0.12); P(hurrah(r, 220, 1.0), 1198, 0.03)
    P(swing(r), 1208, 0.07); P(smash(r, 1.1), 1214, 0.12); P(low_hit(r, 0.4), 1214, 0.03); P(hurrah(r, 200, 1.0), 1216, 0.03)
    P(stretch(r, 0.55), 1224, 0.05); P(twang(r), 1242, 0.08); P(whoosh(0.4, r, 0.35, 400, 3500, 0.8, 0.05), 1243, 0.07); P(laugh(r, 340, 1.0, 5), 1244, 0.04, 0.3)
    P(engine(r, F(1312) - F(1252), 1.0), 1252, 0.03, 0.3); P(hydraulic(r, F(1276) - F(1252)), 1252, 0.04, 0.3); P(clink(r, f0=900, dur=0.5, bright=0.4), 1283, 0.05, 0.3)
    P(whoosh(0.5, r, 0.45, 200, 2000, 0.8, 0.1), 1284, 0.07); P(smash(r, 2.0), 1297, 0.16); P(low_hit(r, 1.0), 1297, 0.08); W(applause(1.2, r), 1299, 0.05); P(hurrah(r, 210, 1.0), 1300, 0.05)
    # the first weekend: crowd, car doors, counter, cash
    W(babble(F(1487) - F(1312), r, 200, 1.0), 1312, 0.025); W(murmur(F(1487) - F(1312), r), 1312, 0.02)
    for fr in (1318, 1330, 1352): P(wood_clack(r, 0.4), fr, 0.025, r.uniform(-0.7, 0.7))
    for fr in range(1343, 1392, 2): P(flap_clack(r), fr, 0.025, 0.3)
    P(bills(r, 1.0), 1402, 0.04); P(register(r), 1420, 0.06)
    P(register(r, 0.7), 1446, 0.04); P(laugh(r, 240, 1.0, 6), 1460, 0.05, 0.2); P(smash(r, 0.6), 1470, 0.04, -0.6)
    # pieces -> pigs -> zoo
    P(engine(r, F(1544) - F(1487), 0.9), 1487, 0.02, 0.5)
    for fr in range(1491, 1544, 18): P(shovel(r), fr, 0.05); P(smash(r, 0.15, 0.6)[:ns(0.2)], fr + 5, 0.03)
    for fr in (1546, 1551, 1557, 1563, 1569): P(oink(r), fr, 0.06, r.uniform(-0.6, 0.6))
    P(munch(r, 1.0), 1546, 0.04); P(laugh(r, 200, 1.0, 5), 1552, 0.035, 0.4)
    W(bird_chirps(F(1611) - F(1575), r, 0.6), 1575, 0.02); P(rustle(r, 0.3), 1580, 0.03); P(trumpet(r), 1592, 0.07); P(munch(r, 0.6), 1603, 0.04); P(hurrah(r, 260, 1.0, kid=True), 1596, 0.025)
    # paid twice
    P(bills(r, 0.6), 1612, 0.05); P(clink(r, f0=2600, dur=0.3, bright=0.6), 1619, 0.05); P(register(r), 1629, 0.06); P(ding(r, 0.8), 1631, 0.04)
    # finale: the festival
    W(babble(F(1812) - F(1676), r, 210, 1.0), 1676, 0.03); W(applause(2.5, r), 1690, 0.03)
    for fr in (1690, 1720): P(twang(r), fr, 0.05, 0.5); P(whoosh(0.4, r, 0.3, 400, 3500, 0.8, 0.05), fr + 1, 0.04, 0.5)
    for fr in (1700, 1725, 1745): P(smash(r, 0.9), fr, 0.08, r.uniform(-0.6, 0.6)); P(hurrah(r, 220, 1.0), fr + 2, 0.025)
    P(swing(r), 1796, 0.07); P(smash(r, 1.2), 1800, 0.13); P(laugh(r, 230, 1.0, 6), 1802, 0.05)
    return fades(out, 0.005, 0.15)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
