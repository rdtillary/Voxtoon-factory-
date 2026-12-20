#!/usr/bin/env python3
"""Music + detailed SFX for "Aakhri Kona" (all original synthesis). usage: python3 audio18.py <voice.wav> <outdir>
Mix rule (user, 2026-11-14): ambience beds sparse and low; spend the SFX budget on discrete actions between words."""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, creak, WOOD
from audio import low_hit, puff, tick, coin, murmur
from audio9 import voice_len, wood_clack, register, sparkle, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import laugh, ding, stamp, engine
from audio12 import horn, passby, hum, thunk, step, norm
from audio13 import brake, tock
from audio14 import dhol, shehnai, crow
from audio16 import pour, glass_tink
from audio17 import chalk

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 100.0


def cart_roll(r, dur, a=1.0):
    """hand-cart wheels on platform tiles: rolling rumble + tile-joint clicks + a squeak"""
    n = ns(dur); t = np.arange(n) / SR
    y = lp(r.standard_normal(n), 300) * 0.6 * (0.7 + 0.3 * smooth_noise(n, r, 6))
    for k in np.arange(0.12, dur - 0.05, 0.42):
        c = thunk(r, 0.4); i = ns(k); y[i:i + len(c)] += c[:n - i] * 0.5
    y += creak(dur, r, 4, 6, WOOD, rough=0.4, noise=0.02)[:n] * 0.25
    return fades(y * a, 0.08, 0.15)


def train_roll(r, dur, a=1.0, slow=False):
    """coaches on rails: low rumble + clack-clack pairs"""
    n = ns(dur); t = np.arange(n) / SR
    y = lp(r.standard_normal(n), 180) * 0.8
    gap = 0.55
    k = 0.1
    while k < dur - 0.1:
        for d in (0.0, 0.11):
            c = thunk(r, 0.6); i = ns(k + d)
            if i < n: y[i:i + len(c)] += c[:n - i] * 0.6
        k += gap * (1 + (1.2 * k / dur if slow else 0))
    return fades(y * a, 0.4, 0.4)


def music(N):
    r = rng(881)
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

    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    D_ = [62, 65, 69, 74]; Gm = [55, 58, 62, 67]; A7 = [57, 61, 64, 67]; Bb = [58, 62, 65, 70]; Dmaj = [62, 66, 69, 74]
    # hook: the lonely corner (hollow minor, a music box)
    pads(0, 185, [Am, F_], 0.45, warm=650); mel(6, 180, SAD, 0.05, "box", every=6)
    # the station master's rule: curious vibes, a hit on "एक को"
    pads(185, 337, [Dm, Am, Em, Am], 0.42, warm=850); mel(190, 330, CUR, 0.05, "vibes"); hit(306, 38, 0.3)
    # three rivals' tricks: comic plucks, a hit on each trick
    pads(337, 611, [D_, Bb, Gm, A7], 0.4, warm=900); arp(337, 611, [D_, Bb, Gm, A7], 0.75, sub=2, bright=0.6)
    for fr in (447, 498, 532): hit(fr, 41, 0.22)
    # the fourth pushes to the last corner; the others laugh
    pads(611, 808, [Am, Dm, F_, Em], 0.45, warm=700); arp(611, 728, [Am, Dm], 0.45, sub=1, bright=0.4); hit(744, 33, 0.3)
    # the waiting: cold, a lonely music box; dead stop on "क्यों?"
    pads(808, 1092, [Am, F_, Dm, Em], 0.45, warm=600); mel(812, 1088, SAD, 0.05, "box", -12, every=6)
    # 4:10 - the train is coming: rising plucks
    pads(1101, 1233, [G, C, Am, Dm], 0.42); arp(1106, 1233, [G, C, Am, Dm], 0.75, sub=2, bright=0.55); hit(1167, 43, 0.3)
    # the general coach stops in front of him: dhol groove through the rush and seventy cups
    pads(1233, 1655, [D_, Bb, C, A7], 0.45, warm=1000); arp(1260, 1655, [D_, Bb, C, A7], 1.0, sub=2, bright=0.65); dholak(1260, 1655, 0.9)
    for fr in (1447, 1585): place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(fr), 0.1)
    # the month-end accounts: curious, then the rivals' sad little notes
    pads(1655, 1979, [Dm, Gm, A7, Dm], 0.4, warm=850); mel(1660, 1800, CUR, 0.05, "vibes"); mel(1805, 1975, SAD, 0.045, "box", every=6)
    # the licence: full chord + cymbal, into warm real-life hope
    hit(1979, 38, 0.35); place(out, pan(cymbal(0.8, r, 2.0), 0.1), F(1979), 0.12)
    pads(1979, 2311, [C, G, Am, F_], 0.42); arp(2024, 2311, [C, G, Am, F_], 0.8, sub=2, bright=0.6); mel(2030, 2300, HOPE, 0.055, "glock")
    # the ending: same corner, every train; a shehnai line, button on "होकर"
    pads(2311, 2417, [D_, Gm, A7, D_], 0.42, warm=1100); arp(2311, 2417, [D_, Gm, A7, D_], 0.6, sub=1, bright=0.45)
    for (fr, m_, d) in [(2330, 74, 1.0), (2352, 77, 0.6), (2366, 79, 1.2), (2395, 77, 0.8)]: place(out, pan(shehnai(m2f(m_), d, r), 0.1), F(fr), 0.12)
    place(out, pad([m2f(x) for x in Dmaj], 1.4, 0.06, r, att=0.04, rel=1.0, warm=1100), F(2417), 0.7); place(out, pan(dhol(r), 0), F(2417), 0.8); place(out, pan(glock(m2f(86), 0.7, r, 1.0), 0.1), F(2417), 0.22)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(1092)):ns(F(1101))] = 0.05; k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.12)


def sfx(N):
    r = rng(883)
    out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # 1 hook: an empty platform - wind, the cart rolled into the corner, a crow
    W(breeze(F(185), r, 0.5, bright=800), 0, 0.012); P(cart_roll(r, 2.6), 14, 0.05, 0.2); P(thunk(r, 0.6), 100, 0.05); P(crow(r), 66, 0.03, -0.4); P(puff(r, 0.6), 150, 0.03)
    # 2 the station master: footsteps, a whistle-ish ding, the notice nailed up
    for fr in (190, 204, 218, 232): P(step(r, 0.6), fr, 0.04, -0.2)
    P(paper_slap(r, 0.6), 274, 0.06); P(wood_clack(r, 0.5), 282, 0.04); P(stamp(r, 0.6), 306, 0.05); P(sparkle(r, 0.8), 316, 0.03)
    # 3 the tricks: chalk on the price board, a big cup set down, kulhads clinking
    P(chalk(r), 440, 0.05); P(chalk(r), 448, 0.05); P(chalk(r), 456, 0.04)
    P(thunk(r, 0.7), 498, 0.05); P(glass_tink(r), 505, 0.03)
    for fr in (552, 560, 568): P(clink(r, f0=r.uniform(900, 1300), dur=0.25, bright=0.3), fr, 0.04, r.uniform(-0.4, 0.4))
    P(sparkle(r, 0.8), 578, 0.03)
    # 4 the push: cart wheels the length of the platform
    P(cart_roll(r, 3.6), 640, 0.055, 0.1); P(thunk(r, 0.7), 724, 0.05)
    # 5 the laugh
    P(laugh(r, 190, 1.0, 7), 742, 0.05, -0.3); P(laugh(r, 250, 1.0, 5), 750, 0.04, 0.3); P(laugh(r, 300, 1.0, 4), 758, 0.03, 0.0)
    # 6 the watcher: the crowd at the cheap stall (far), clinks; the corner is silent
    W(murmur(F(937) - F(808), r), 808, 0.012)
    for fr in (870, 882, 900, 918): P(glass_tink(r), fr, 0.02, r.uniform(-0.6, -0.1))
    P(coin(r), 892, 0.025, -0.4); P(crow(r), 960, 0.025, 0.4); W(breeze(F(1031) - F(937), r, 0.4, bright=700), 937, 0.01)
    # 7 not one cup: a fly-quiet sigh; the clock ticks
    P(puff(r, 0.7), 1024, 0.04)
    for k, fr in enumerate(range(1032, 1100, 15)): P(tock(r, k % 2 == 0), fr, 0.05)
    # 8 4:10 - the dive, the horn, the train rolls in and brakes
    P(whoosh(1.0, r, 0.6, 200, 3200, 0.8, 0.2), 1102, 0.07); P(horn(r, 0.9, 300), 1150, 0.04, -0.5)
    P(train_roll(r, F(1240) - F(1155), slow=True), 1155, 0.06); P(brake(r, 0.8), 1220, 0.05, 0.2); P(hum(r, F(1477) - F(1236), 70), 1236, 0.012)
    # 9 the one take: the coach door, voices from the windows, hands out
    P(thunk(r, 0.6), 1262, 0.04, 0.3); W(murmur(F(1477) - F(1400), r), 1400, 0.018)
    for fr in (1430, 1440, 1452, 1462): P(babble(0.5, r, r.uniform(160, 260), 1.0), fr, 0.02, r.uniform(-0.6, 0.6))
    # 10 found footage: pouring, glasses handed up, coins
    P(pour(r, 0.9), 1480, 0.04); P(glass_tink(r), 1500, 0.035, 0.2); P(pour(r, 0.7), 1505, 0.035); P(glass_tink(r), 1516, 0.035, -0.2)
    for fr in (1525, 1533, 1548, 1556): P(coin(r), fr, 0.03, r.uniform(-0.4, 0.4))
    # 11 seventy cups, the margin
    for fr in range(1563, 1585, 3): P(tick(r), fr, 0.03)
    P(register(r), 1585, 0.06); P(coin(r), 1600, 0.04); P(coin(r), 1616, 0.035); P(pen_scratch(r, 0.4), 1628, 0.04); P(coin(r), 1642, 0.035)
    # 12 month end: pages turned, the ledger, the hisaab card
    P(flutter(r, 0.6), 1658, 0.05); P(pen_scratch(r, 0.6), 1711, 0.04); P(paper_slap(r, 0.6), 1730, 0.06); P(pen_scratch(r, 0.4), 1774, 0.04)
    # 13 the rivals: one rupee, empty kulhads, a loss
    P(coin(r, 0.6), 1855, 0.035); P(clink(r, f0=1000, dur=0.3, bright=0.3), 1898, 0.035); P(low_hit(r, 0.5), 1959, 0.05)
    # 14 the licence
    P(stamp(r), 1979, 0.09); P(sparkle(r, 1.0), 1985, 0.05); P(laugh(r, 230, 1.0, 3), 2000, 0.02, 0.4)
    # 15 real life: trains pass, the general coach crowd
    W(breeze(F(2218) - F(2024), r, 0.4, bright=800), 2024, 0.008); P(train_roll(r, 2.4), 2070, 0.04, -0.3); P(horn(r, 0.6, 330), 2090, 0.025, 0.4)
    W(murmur(F(2218) - F(2180), r), 2180, 0.015)
    # 16 the pour, the place
    P(pour(r, 1.0), 2222, 0.045); P(glass_tink(r), 2245, 0.035); P(whoosh(0.6, r, 0.5, 300, 3000, 0.8, 0.1), 2286, 0.06)
    # 17 the ending: every train - horn, brakes, voices, a glass handed up, the button
    P(horn(r, 0.8, 300), 2340, 0.035, -0.4); P(train_roll(r, F(2372) - F(2340), slow=True), 2340, 0.045); P(brake(r, 0.7), 2362, 0.04, 0.2)
    W(murmur(F(2417) - F(2372), r), 2372, 0.015); P(glass_tink(r), 2407, 0.035); P(ding(r, 0.8), 2417, 0.05)
    return fades(out, 0.005, 0.1)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
