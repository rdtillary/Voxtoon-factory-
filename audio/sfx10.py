#!/usr/bin/env python3
"""Detailed SFX stem for "Paw Park": every on-screen action gets a sound, dogs bark the moment they appear.
usage: python3 sfx10.py <voice.wav> <outdir>  -> <outdir>/sfx.wav"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, resbank, reson, write_wav
from sfx_gen import clink, whoosh, bird_chirps, crickets, breeze, babble, applause, hurrah, creak, stick_slip, stroll_step, CHAIN, WOOD, SMALLMETAL
from audio import rustle, low_hit, puff, jingle, tick, coin, murmur
from audio9 import voice_len, wood_clack, register, phone_buzz, sparkle, bills

FPS = 30.0
F = lambda f: f / FPS

# ---------------------------------------------------------------- dogs
SIZE = {"golden": 1.0, "husky": 1.0, "dalmatian": 0.95, "poodle": 0.8, "beagle": 0.72, "bulldog": 0.78, "corgi": 0.62, "dachshund": 0.5, "pug": 0.45, "chihuahua": 0.3}


def woof(r, size=1.0, a=1.0):
    """one bark: glottal pulse train with a quick pitch rise/fall, two formants, breath noise; small dogs = short high yips"""
    d = 0.11 + 0.11 * size
    t = tt(d)
    f0 = (230 + 520 * (1 - size)) * r.uniform(0.92, 1.08)
    u = t / d
    f = f0 * (1 + 0.45 * np.sin(np.pi * np.clip(u * 1.6, 0, 1)) - 0.25 * u) * (1 + 0.02 * r.standard_normal(len(t)).cumsum() / 200)
    ph = phase(f) / (2 * np.pi)
    src = (ph % 1.0) * 2 - 1
    src += 0.35 * r.standard_normal(len(t))
    F1, F2, F3 = 620 + 500 * (1 - size), 1500 + 900 * (1 - size), 2800 + 800 * (1 - size)
    y = resbank(src, [(F1, 4, 1.0), (F2, 6, 0.7), (F3, 8, 0.35)])
    env = np.clip(t / 0.006, 0, 1) * np.exp(-np.maximum(0, t - 0.025 - 0.04 * size) / (0.03 + 0.03 * size))
    y = y * env
    y += bp(r.standard_normal(len(t)), 900, 5000, 1) * np.exp(-t / 0.02) * 0.25
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.002, 0.02)


def barks(r, breed, n=2, a=1.0, gap=0.2):
    s = SIZE.get(breed, 0.8)
    y = np.zeros(ns(n * (gap + 0.25) + 0.3))
    t = 0.0
    for k in range(n):
        b = woof(r, s, r.uniform(0.75, 1.0)); i = ns(t); y[i:i + len(b)] += b[:len(y) - i]
        t += gap * (0.6 + 0.4 * s) * r.uniform(0.85, 1.25)
    return y * a


def howl(r, a=1.0):
    d = 1.1; t = tt(d); u = t / d
    f = 430 + 220 * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - 60 * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
    src = (phase(f) / (2 * np.pi)) % 1.0 * 2 - 1 + 0.15 * r.standard_normal(len(t))
    y = resbank(src, [(500, 5, 1.0), (900, 6, 0.5), (2400, 8, 0.15)])
    env = np.clip(t / 0.12, 0, 1) * np.clip((d - t) / 0.3, 0, 1)
    return fades(y * env / (np.abs(y * env).max() + 1e-9) * a, 0.01, 0.1)


def pant(r, dur, rate=4.2, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    env = (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 3
    return fades(bp(r.standard_normal(n), 900, 4200, 2) * env * a, 0.05, 0.08)


def paws(r, dur, rate=7.0, wood=False, a=1.0, jingle_p=0.25):
    y = np.zeros(ns(dur + 0.3)); t = 0.0
    while t < dur:
        d = 0.06; tt_ = tt(d); nz = r.standard_normal(len(tt_))
        if wood: hit = bp(nz, 1500, 7000, 1) * np.exp(-tt_ / 0.004) * 0.9 + modal(d, [(r.uniform(500, 800), 0.5, 0.01)], r) * 0.5
        else: hit = lp(nz, 900, 2) * np.exp(-tt_ / 0.012) * 0.8 + bp(nz, 2000, 6000, 1) * np.exp(-tt_ / 0.006) * 0.2
        i = ns(t); y[i:i + len(hit)] += hit * r.uniform(0.5, 1.0)
        if r.random() < jingle_p: c = clink(r, f0=r.uniform(4800, 7000), dur=0.06, bright=0.9) * 0.25; y[i:i + len(c)] += c[:len(y) - i]
        t += (1 / rate) * r.uniform(0.6, 1.2) * (0.5 if r.random() < 0.5 else 1.0)
    return fades(y * a, 0.005, 0.05)


def tag_jingle(r, a=1.0):
    y = np.zeros(ns(0.4))
    for k in range(4):
        c = clink(r, f0=r.uniform(4200, 6800), dur=0.08, bright=0.9); i = ns(k * 0.05); y[i:i + len(c)] += c[:len(y) - i]
    return y * a


# ---------------------------------------------------------------- foley
def chainlink(r, dur, a=1.0, rate=60):
    x = stick_slip(dur, rate, r, 0.5)
    y = resbank(x, [(f * r.uniform(0.9, 1.1), q, g) for f, q, g in CHAIN]) * 0.8
    y += resbank(stick_slip(dur, rate * 0.4, r, 0.6) * 0.6, [(f * r.uniform(0.9, 1.1), q, g) for f, q, g in SMALLMETAL])
    n = len(y); env = np.clip(np.arange(n) / ns(0.03), 0, 1) * np.clip((n - np.arange(n)) / ns(0.15), 0, 1)
    return fades(y * env * a / (np.abs(y).max() + 1e-9), 0.004, 0.05)


def rail_clank(r, a=1.0):
    return fades(modal(0.8, [(620, 1.0, 0.25), (1710, 0.6, 0.12), (3300, 0.3, 0.06)], r) * a, 0.0, 0.1)


def grass_land(r, weight=1.0, a=1.0):
    d = 0.4; t = tt(d); nz = r.standard_normal(len(t))
    th = np.sin(phase(55 + 30 * (1 - weight))) * np.exp(-t / 0.06) * 1.0 + lp(nz, 300, 2) * np.exp(-t / 0.05) * 0.8
    gr = bp(nz, 1200, 7000, 1) * np.exp(-t / 0.05) * 0.35
    return fades((th * weight + gr) * a, 0.0, 0.05)


def grass_step(r, a=1.0):
    d = 0.22; t = tt(d); nz = r.standard_normal(len(t))
    return fades((lp(nz, 500, 2) * np.exp(-t / 0.02) + bp(nz, 1500, 7000, 1) * np.exp(-t / 0.04) * 0.4) * a, 0.0, 0.03)


def porch_step(r, a=1.0):
    return stroll_step(r, 0.4) * a


def latch(r, a=1.0):
    d = 0.15; t = tt(d)
    y = modal(d, [(2600, 1.0, 0.02), (4100, 0.6, 0.012)], r) + bp(r.standard_normal(len(t)), 2000, 8000, 1) * np.exp(-t / 0.003)
    y2 = np.zeros(ns(0.2)); y2[:len(y)] += y; c = modal(0.1, [(1800, 0.7, 0.015)], r); y2[ns(0.07):ns(0.07) + len(c)] += c
    return fades(y2 * a, 0, 0.02)


def hinge(r, dur=0.6, a=1.0):
    return creak(dur, r, 60, 150, WOOD, rough=0.2, noise=0.04) * a


def paper_slap(r, a=1.0):
    d = 0.18; t = tt(d); nz = r.standard_normal(len(t))
    return fades((bp(nz, 800, 6000, 1) * np.exp(-t / 0.012) + lp(nz, 250) * np.exp(-t / 0.02) * 0.6) * a, 0, 0.02)


def flutter(r, dur=0.5, a=1.0):
    n = ns(dur); m = (0.5 + 0.5 * np.sin(2 * np.pi * r.uniform(14, 20) * np.arange(n) / SR)) ** 2
    return fades(bp(r.standard_normal(n), 1200, 7000, 1) * m * a, 0.03, 0.05)


def pole_clank(r, a=1.0):
    return fades(modal(1.2, [(410, 1.0, 0.3), (1130, 0.7, 0.2), (2210, 0.5, 0.1), (3650, 0.3, 0.05)], r) * a, 0, 0.15)


def twig_bounce(r, a=1.0):
    d = 0.18; t = tt(d); nz = r.standard_normal(len(t))
    return fades((bp(nz, 1500, 8000, 1) * np.exp(-t / 0.02) * (0.5 + 0.5 * (r.random(len(t)) > 0.92)) + lp(nz, 400) * np.exp(-t / 0.015) * 0.3) * a, 0, 0.02)


def party_horn(r, a=1.0):
    d = 0.7; t = tt(d); f = 320 + 40 * np.clip(t / 0.1, 0, 1) - 20 * (t / d)
    src = np.sign(np.sin(phase(f))) + 0.4 * ((phase(f * 2) / (2 * np.pi)) % 1)
    y = resbank(src, [(900, 3, 1.0), (2200, 5, 0.5)]) * np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.1, 0, 1)
    y += bp(r.standard_normal(len(t)), 2000, 8000, 1) * 0.15 * np.exp(-t / 0.1)
    return fades(y / (np.abs(y).max() + 1e-9) * a, 0.005, 0.05)


def flap_clack(r, a=1.0):
    d = 0.06; t = tt(d)
    return fades((modal(d, [(1900, 1.0, 0.008), (3400, 0.6, 0.005)], r) + bp(r.standard_normal(len(t)), 2000, 8000, 1) * np.exp(-t / 0.003)) * a, 0, 0.01)


def pen_scratch(r, dur, a=1.0):
    n = ns(dur); m = (smooth_noise(n, r, 9) > 0.1).astype(float)
    return fades(bp(r.standard_normal(n), 2500, 9000, 2) * lp(m, 30) * a, 0.02, 0.05)


def slurp(r, a=1.0):
    d = 0.5; t = tt(d); m = (0.5 + 0.5 * smooth_noise(len(t), r, 25)) ** 3
    return fades(bp(r.standard_normal(len(t)), 400, 3000, 2) * m * a, 0.05, 0.1)


def cup_clink(r, a=1.0):
    return clink(r, f0=r.uniform(2600, 3400), dur=0.25, bright=0.5) * a


def espresso(r, dur=1.4, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    y = bp(r.standard_normal(n), 2500, 9000, 1) * (0.6 + 0.4 * np.sin(t * 11) ** 2) + lp(colored(n, r, 1.0), 300) * 0.6
    return fades(y * a, 0.08, 0.3)


def cup_thock(r, a=1.0):
    y = np.zeros(ns(0.8)); t0 = 0.0
    for g in (1.0, 0.45, 0.2, 0.08):
        c = modal(0.15, [(260, 1.0, 0.03), (690, 0.5, 0.015), (1500, 0.2, 0.008)], r) * g; i = ns(t0); y[i:i + len(c)] += c[:len(y) - i]; t0 += 0.09 * g + 0.02
    return y * a


def sneaker_scuff(r, a=1.0):
    d = 0.2; t = tt(d)
    return fades(bp(r.standard_normal(len(t)), 600, 3500, 1) * np.clip(t / 0.02, 0, 1) * np.exp(-t / 0.06) * a, 0, 0.02)


def phone_rattle(r, dur, a=1.0):
    n = ns(dur); t = np.arange(n) / SR; on = (np.sin(2 * np.pi * 1.6 * t) > 0).astype(float)
    y = (np.sin(2 * np.pi * 175 * t) + 0.5 * np.sign(np.sin(2 * np.pi * 350 * t))) * on
    y += resbank(stick_slip(dur, 120, r, 0.3) * on, [(f, q, g) for f, q, g in WOOD]) * 0.5
    return fades(lp(y, 2500) * a, 0.01, 0.05)


# ---------------------------------------------------------------- the cue sheet
def sfx(N):
    r = rng(211)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0):
        place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a):
        place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)

    # ===== 0-156 hook / aerial / bill / flag
    W(breeze(F(156), r, 0.7, bright=900), 0, 0.035)
    W(bird_chirps(F(108), r, 0.3), 0, 0.012)
    for fr in range(2, 50, 7): P(flutter(r, 0.18), fr, 0.03, 0.3)                      # the bill in the breeze
    P(whoosh(0.6, r, 0.35, 300, 2500, 0.8, 0.15), 47, 0.06)                               # cut up to the aerial
    W(breeze(1.1, r, 1.6, gust=0.5, bright=1600), 51, 0.05)                               # high wind
    P(whoosh(0.4, r, 0.3, 600, 4000, 0.8, 0.05), 80, 0.05)
    P(paper_slap(r), 97, 0.06); P(flutter(r, 0.3), 98, 0.04)
    P(creak(0.5, r, 50, 90, CHAIN, rough=0.3, noise=0.02), 118, 0.03)                     # the pin leans
    P(whoosh(0.35, r, 0.3, 300, 2000, 0.8, 0.05), 124, 0.06)
    P(pole_clank(r), 134, 0.07); P(grass_land(r, 0.4), 134, 0.07); P(flutter(r, 0.25), 135, 0.03)
    # ===== 156-217 city
    W(murmur(F(217) - F(156), r), 156, 0.012)
    for fr in (162, 176, 192): P(sneaker_scuff(r, 0.6), fr, 0.025, -0.2)                  # mayor shuffles, nervous
    for fr in (170, 171): P(tick(r), fr, 0.04, 0.3)                                        # clerk's pen clicks
    P(flutter(r, 0.25), 200, 0.03, 0.3)                                                    # clipboard page
    # ===== 217-312 tumbleweed, cart, dead grass
    W(breeze(F(312) - F(217), r, 1.3, gust=0.45, bright=1300), 217, 0.05)
    for k in range(6): P(twig_bounce(r), 217 + 4 + k * 9, 0.05, -0.3 + k * 0.12)           # tumbleweed bounces (|sin| period 9 f)
    P(creak(0.9, r, 40, 70, CHAIN, rough=0.3, noise=0.03), 238, 0.025, 0.4)                # rusty cart canopy in the wind
    for fr in range(268, 312, 5): P(rustle(r, 0.12), fr, 0.02, r.uniform(-0.5, 0.5))     # dry grass crackle
    # ===== 312-357 the shutter
    P(hinge(r, 0.9), 316, 0.04); P(hinge(r, 0.6), 330, 0.04)
    P(wood_clack(r), 337, 0.06); P(whoosh(0.2, r, 0.2, 500, 3000, 0.8, 0.03), 338, 0.04)
    P(wood_clack(r), 343, 0.09); P(low_hit(r, 0.6), 343, 0.05); P(wood_clack(r, 0.5), 347, 0.04); P(rustle(r, 0.5), 344, 0.04)
    # ===== 357-478 the sale
    for k in range(3): P(porch_step(r), 360 + k * 6, 0.03, 0.2)
    P(paper_slap(r, 0.5), 378, 0.03); P(rustle(r, 0.15), 380, 0.04)                        # hands meet
    for fr in range(382, 420, 6): P(rustle(r, 0.08), fr, 0.025)                            # handshake pumps
    P(flutter(r, 0.25), 388, 0.04, 0.2); P(flutter(r, 0.3), 400, 0.04, -0.2)               # dollar out, deed in
    P(coin(r, 0.6), 404, 0.02)
    for k in range(10): P(porch_step(r, 0.9), 434 + k * 4, 0.035, 0.3 + 0.05 * k)           # officials bolt across the porch
    for k in range(6): P(grass_step(r), 474 + k * 4, 0.03, 0.6)
    P(sneaker_scuff(r), 451, 0.04); P(puff(r, 0.6), 453, 0.03)                              # jump
    P(porch_step(r, 1.4), 470, 0.06); P(low_hit(r, 0.3), 470, 0.02)                         # landing on the porch
    # ===== 478-646 the office and the bills
    t = tt(F(790) - F(478)); W(fades(lp(colored(len(t), r, 1.0), 300), 0.1, 0.2), 478, 0.008)   # room tone
    P(creak(0.4, r, 80, 120, WOOD, rough=0.2), 482, 0.025)                                 # chair
    for fr in (499, 506, 515, 523): P(flutter(r, 0.17), fr, 0.03, -0.2); P(paper_slap(r), fr + 5, 0.05)
    for fr in (531, 552, 571): P(whoosh(0.18, r, 0.2, 800, 5000, 0.8, 0.03), fr, 0.05); P(paper_slap(r, 0.8), fr + 2, 0.05)
    for k in range(9): P(flap_clack(r), 597 + k * 1.1, 0.04)                                # adding machine
    P(clink(r, f0=1900, dur=0.5, bright=0.5), 606, 0.05); P(low_hit(r, 0.5), 606, 0.04)
    # ===== 646-790 the watcher: day birds / night crickets, clock
    W(bird_chirps(F(790) - F(646), r, 0.35), 646, 0.012); W(crickets(F(790) - F(646), r), 646, 0.008)
    for kk in range(24): P(tick(r), 650 + kk * 6, 0.025, -0.3)
    P(creak(0.6, r, 70, 110, WOOD, rough=0.25), 700, 0.02); P(creak(0.7, r, 60, 100, WOOD, rough=0.25), 760, 0.025)   # chair as he slumps
    # ===== 790-1110 ONE TAKE: door, porch, coffee, fence climbers, dogs
    W(bird_chirps(F(1110) - F(790), r, 0.8), 790, 0.022)
    P(latch(r), 790, 0.06, -0.2); P(hinge(r, 0.7), 791, 0.05, -0.2); P(wood_clack(r, 0.6), 814, 0.03, -0.2)   # door opens, swings shut
    for k in range(4): P(porch_step(r), 794 + k * 6, 0.05, -0.1)
    P(slurp(r), 822, 0.04); P(cup_clink(r, 0.4), 832, 0.02)
    P(whoosh(0.5, r, 0.4, 300, 3500, 0.8, 0.1), 832, 0.06)                                   # the whip to the fence
    # neighbour 1 + golden
    P(barks(r, "golden", 3, gap=0.22), 862, 0.07, 0.3)                                       # dog barking behind the fence before we see her climb
    P(chainlink(r, 0.4), 872, 0.06, 0.2); P(chainlink(r, 1.0, rate=45), 876, 0.05, 0.2)     # grab + climb rattle
    for fr in (879, 887): P(sneaker_scuff(r), fr, 0.04, 0.2)
    P(rail_clank(r), 888, 0.04, 0.2); P(grass_land(r, 0.8), 903, 0.07, 0.2)
    P(barks(r, "golden", 2), 892, 0.08, 0.25); P(tag_jingle(r), 896, 0.05, 0.25); P(chainlink(r, 0.3, rate=80), 898, 0.03, 0.25)
    P(grass_land(r, 0.5), 914, 0.05, 0.2); P(tag_jingle(r), 915, 0.04); P(paws(r, 2.3, 8), 915, 0.05, 0.1); P(barks(r, "golden", 2), 924, 0.07, 0.0)
    # neighbour 2 + dachshund (slow old man)
    P(barks(r, "dachshund", 4, gap=0.16), 918, 0.07, -0.1)
    P(chainlink(r, 1.6, rate=30), 918, 0.05, -0.1); P(rail_clank(r, 0.7), 932, 0.04, -0.1)
    for fr in (922, 929, 937): P(sneaker_scuff(r, 0.8), fr, 0.03, -0.1)
    P(grass_land(r, 0.7), 946, 0.07, -0.1); P(paws(r, 2.2, 11, jingle_p=0.4), 930, 0.04, -0.1)
    P(barks(r, "dachshund", 3, gap=0.15), 958, 0.07, 0.1)
    # neighbour 3 + dalmatian (the vault)
    P(barks(r, "dalmatian", 2), 942, 0.07, 0.3); P(chainlink(r, 0.7, rate=70), 946, 0.06, 0.3); P(rail_clank(r), 950, 0.05, 0.3)
    P(grass_land(r, 0.9), 961, 0.07, 0.3); P(tag_jingle(r), 954, 0.04, 0.3); P(grass_land(r, 0.6), 966, 0.06, 0.35)
    P(paws(r, 2.3, 8), 966, 0.05, 0.3); P(barks(r, "dalmatian", 3), 974, 0.07, 0.2)
    # dozens: the field fills with barks, a fence rattle for each sneaker-in, laughter murmur
    W(murmur(F(1110) - F(975), r), 975, 0.02)
    for i in range(6): P(chainlink(r, 0.5, rate=55), 980 + i * 8, 0.03, -0.6 + i * 0.2); P(grass_land(r, 0.4), 990 + i * 8, 0.025, -0.6 + i * 0.2)
    BR = list(SIZE.keys())
    for k, fr in enumerate(range(978, 1108, 7)): P(barks(r, BR[k % len(BR)], int(r.integers(1, 4))), fr, 0.05 * r.uniform(0.5, 1.0), r.uniform(-0.8, 0.8))
    P(howl(r), 1040, 0.04, -0.5)
    # ===== 1110-1211 FOUND FOOTAGE (phone mic: closer, rougher)
    P(fades(bp(r.standard_normal(ns(F(101))), 200, 3000, 1) * 0.3, 0.05, 0.1), 1110, 0.01)  # phone handling rumble
    W(babble(F(1211) - F(1110), r, 190, 1.0), 1110, 0.025)
    P(paws(r, 1.0, 10, jingle_p=0.4), 1110, 0.07, 0.2); P(barks(r, "corgi", 3, gap=0.17), 1118, 0.09, 0.2); P(pant(r, 2.2), 1140, 0.05, 0.1)
    P(barks(r, "poodle", 2), 1150, 0.05, -0.2); P(barks(r, "chihuahua", 4, gap=0.12), 1160, 0.06, -0.5)
    P(howl(r), 1168, 0.07, -0.2)                                                             # the begging husky "talks"
    P(rustle(r, 0.3), 1166, 0.04)                                                            # phone zoom fumble
    P(hurrah(r, 210, 1.0), 1176, 0.03); P(barks(r, "beagle", 3), 1188, 0.06, 0.4); P(barks(r, "chihuahua", 3, gap=0.1), 1200, 0.05, -0.5)
    # ===== 1211-1294 flag swap, ball, cup dive, park reveal
    W(breeze(F(1258) - F(1211), r, 0.6), 1211, 0.025)
    P(creak(0.4, r, 60, 120, CHAIN, rough=0.3), 1222, 0.04); P(pole_clank(r, 0.6), 1234, 0.05); P(flutter(r, 0.4), 1236, 0.04)
    P(paws(r, 0.45, 10), 1236, 0.06, 0.4); P(tag_jingle(r), 1246, 0.05, 0.2); P(barks(r, "golden", 1), 1240, 0.05, 0.3)
    P(cup_thock(r), 1250, 0.09); P(whoosh(0.6, r, 0.5, 250, 2600, 0.8, 0.2), 1246, 0.1); P(low_hit(r, 0.4), 1257, 0.04)
    P(whoosh(0.9, r, 0.5, 300, 3000, 0.8, 0.2), 1260, 0.09)
    W(bird_chirps(F(1612) - F(1262), r, 0.9), 1262, 0.025); W(babble(F(1459) - F(1262), r, 200, 1.0), 1262, 0.018)
    for k, fr in enumerate(range(1264, 1294, 5)): P(barks(r, BR[(k + 3) % len(BR)], int(r.integers(1, 3))), fr, 0.045, r.uniform(-0.8, 0.8))
    # ===== 1294-1459 tag, signups, cash
    P(tag_jingle(r), 1296, 0.07); P(pant(r, 1.3), 1294, 0.05); P(barks(r, "golden", 1), 1322, 0.05)
    for fr in range(1336, 1372, 2): P(flap_clack(r), fr, 0.03, 0.3)                        # members counter rolls
    P(pen_scratch(r, 1.1), 1340, 0.03)
    for k, fr in enumerate((1338, 1352, 1366, 1384, 1402, 1420)): P(barks(r, ["beagle", "dalmatian", "corgi", "pug", "golden", "dachshund"][k], int(r.integers(1, 3))), fr, 0.04, r.uniform(-0.7, 0.2))
    P(bills(r, 1.2), 1390, 0.04); P(register(r), 1412, 0.06)
    P(paws(r, 0.55, 9, jingle_p=0.4), 1430, 0.06, 0.5); P(paper_slap(r, 0.6), 1449, 0.05); P(barks(r, "bulldog", 2), 1452, 0.07, 0.3)
    # ===== 1459-1553 the cafe
    W(murmur(F(1553) - F(1459), r), 1459, 0.02)
    P(paws(r, 2.6, 8), 1470, 0.03, -0.4); P(barks(r, "corgi", 2), 1490, 0.05, -0.3)
    for fr in (1480, 1505, 1532): P(cup_clink(r), fr, 0.03, r.uniform(-0.5, 0.5))
    P(espresso(r, 1.2), 1515, 0.03, 0.2); P(barks(r, "poodle", 1), 1520, 0.04, -0.6); P(barks(r, "chihuahua", 2, gap=0.1), 1540, 0.04, 0.6)
    # ===== 1553-1612 the party
    W(murmur(F(1612) - F(1553), r), 1553, 0.025)
    P(party_horn(r), 1560, 0.04, -0.3); P(party_horn(r), 1574, 0.035, 0.4)
    P(barks(r, "pug", 3, gap=0.13), 1586, 0.08); P(barks(r, "dalmatian", 1), 1594, 0.05, 0.3); P(barks(r, "golden", 1), 1600, 0.05, -0.3)
    W(applause(F(1612) - F(1576), r), 1576, 0.05); P(hurrah(r, 220, 1.0), 1586, 0.03); P(puff(r), 1588, 0.06); P(party_horn(r), 1590, 0.05)
    # ===== 1612-1747 the call, the developer
    P(phone_rattle(r, 0.45), 1614, 0.06)
    P(rustle(r, 0.3), 1626, 0.04); P(tick(r), 1636, 0.04)                                   # picks up, taps answer
    t = tt(F(1747) - F(1644)); W(fades(lp(colored(len(t), r, 0.6), 1200), 0.2, 0.2), 1644, 0.008)   # office air
    P(whoosh(0.3, r, 0.3, 500, 4000, 0.8, 0.05), 1691, 0.06); P(paper_slap(r), 1694, 0.06); P(flutter(r, 0.3), 1696, 0.03)
    P(clink(r, f0=5200, dur=0.4, bright=0.9), 1722, 0.02)                                   # monocle glint
    # ===== 1747-1830 ending: golden snatches the check
    W(bird_chirps(F(1830) - F(1747), r, 0.6), 1747, 0.02)
    P(pant(r, 1.6), 1752, 0.05, 0.3); P(barks(r, "golden", 1), 1798, 0.07, 0.3); P(tag_jingle(r), 1800, 0.05, 0.3)
    P(sneaker_scuff(r), 1806, 0.03); P(paper_slap(r, 0.7), 1814, 0.06); P(flutter(r, 0.4), 1815, 0.05); P(whoosh(0.3, r, 0.3, 400, 3000, 0.8, 0.05), 1814, 0.05)
    P(paws(r, 0.5, 10, jingle_p=0.5), 1815, 0.06, 0.5); P(barks(r, "golden", 2), 1820, 0.06, 0.6)
    for fr in range(1760, 1826, 13): P(barks(r, BR[(fr // 13) % len(BR)], 1), fr, 0.025, r.uniform(-0.8, 0.8))
    return fades(out, 0.005, 0.15)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    s = sfx(N)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("sfx written", N / SR, "s")
