#!/usr/bin/env python3
"""Music + SFX stems for "Scrap Wood" (all original synthesis). usage: python3 audio9.py <voice.wav> <outdir>"""
import sys, subprocess
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, triangle, vibes, snare
from sfx_gen import clink, whoosh, bird_chirps, crickets, breeze, babble, applause, hammer_hit, hurrah
from audio import step, rustle, creak, low_hit, puff, jingle, tick, buzz, coin, murmur

FPS = 30.0
F = lambda f: f / FPS
BPM = 100.0
B = 60 / BPM


def voice_len(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return len(raw) // 4


def kick(r, a=1.0):
    t = tt(0.4)
    y = np.sin(phase(48 * (1 + 1.6 * np.exp(-t / 0.025)))) * np.exp(-t / 0.16)
    return fades(y * a, 0, 0.05)


def wood_clack(r, a=1.0):
    d = 0.25
    y = modal(d, [(820, 1.0, 0.03), (1460, 0.6, 0.02), (2300, 0.3, 0.012)], r)
    y += bp(r.standard_normal(ns(d)), 1500, 6000, 1) * np.exp(-tt(d) / 0.004) * 0.6
    return fades(y * a, 0, 0.03)


def sanding(r, dur, rate=3.2, a=1.0):
    n = ns(dur); t = np.arange(n) / SR
    env = (0.35 + 0.65 * np.abs(np.sin(np.pi * rate * t))) ** 1.5
    return fades(bp(r.standard_normal(n), 1800, 9000, 2) * env * a, 0.05, 0.08)


def door_bell(r, a=1.0):
    y = np.zeros(ns(1.4))
    for k, f0 in enumerate([2093, 2637, 2093, 3136]):
        c = modal(1.2, [(f0, 1.0, 0.5), (f0 * 2.76, 0.3, 0.2)], r) * (0.8 - 0.15 * k)
        i = ns(k * 0.07); y[i:i + len(c)] += c[:len(y) - i]
    return fades(y * a, 0, 0.1)


def register(r, a=1.0):
    y = np.zeros(ns(1.2))
    c = modal(1.0, [(1568, 1.0, 0.6), (3136, 0.4, 0.3), (4700, 0.2, 0.15)], r); y[ns(0.12):ns(0.12) + len(c)] += c[:len(y) - ns(0.12)]
    d = bp(r.standard_normal(ns(0.1)), 1000, 6000, 1) * np.exp(-tt(0.1) / 0.02); y[:len(d)] += d
    return fades(y * a, 0, 0.1)


def phone_buzz(dur, a=1.0):
    t = tt(dur)
    y = np.sin(2 * np.pi * 180 * t) * (np.sin(2 * np.pi * 1.6 * t) > 0) + 0.3 * np.sign(np.sin(2 * np.pi * 360 * t)) * (np.sin(2 * np.pi * 1.6 * t) > 0)
    return fades(lp(y, 1500) * a, 0.01, 0.05)


def sparkle(r, a=1.0, base=84):
    y = np.zeros(ns(1.2))
    for k, m in enumerate([0, 4, 7, 12]):
        c = glock(m2f(base + m), 0.5, r, 0.9); i = ns(k * 0.045); y[i:i + len(c)] += c[:len(y) - i]
    return y * a


def bills(r, dur=0.6, a=1.0):
    y = np.zeros(ns(dur))
    for k in range(int(dur * 22)):
        c = bp(r.standard_normal(ns(0.03)), 1800, 8000, 1) * np.exp(-tt(0.03) / 0.008); i = ns(k / 22 + r.uniform(0, 0.01))
        y[i:i + len(c)] += c[:len(y) - i] * r.uniform(0.5, 1)
    return y * a


def keyboard(dur, r, a=1.0):
    y = np.zeros(ns(dur)); t = 0.0
    while t < dur - 0.06:
        c = bp(r.standard_normal(ns(0.04)), 1500, 7000, 1) * np.exp(-tt(0.04) / 0.006); i = ns(t); y[i:i + len(c)] += c * r.uniform(0.4, 1)
        t += r.uniform(0.07, 0.22) if r.random() > 0.1 else r.uniform(0.4, 0.9)
    return y * a


def scratch_stop(r, a=1.0):
    t = tt(0.35)
    f = 900 * np.exp(-t / 0.1) + 120
    return fades(bp(np.sign(np.sin(phase(f))) * 0.5 + 0.5 * r.standard_normal(len(t)), 300, 5000, 1) * np.exp(-t / 0.12) * a, 0.002, 0.05)


# ---------------------------------------------------------------- music
C, G, Am, F_, Dm, Em = (48, 55, 64, 67), (43, 50, 59, 67), (45, 52, 60, 64), (41, 48, 57, 65), (50, 57, 62, 65), (40, 47, 55, 64)
HOPE = [(0, .5, 72), (.5, .5, 74), (1, .5, 76), (1.5, .5, 79), (2, 1, 76), (3, .5, 74), (3.5, .5, 72)]
SAD = [(0, 1, 76), (1, 1, 74), (2, 1, 72), (3, 1, 71), (4, 2, 69)]
CUR = [(0, .5, 67), (.5, .5, 72), (1, .5, 71), (1.5, .5, 67), (2, .5, 69), (2.5, .5, 72), (3, 1, 74)]
WIN = [(0, .5, 79), (.5, .5, 76), (1, .5, 79), (1.5, .5, 81), (2, 1, 79), (3, .5, 76), (3.5, .5, 74)]


def music(N):
    r = rng(91)
    out = np.zeros((2, N))
    END = N / SR

    def arp(a, b, chords, lv, sub=2, bright=0.5):
        t, i = F(a), 0
        step_ = B / sub
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            note = ch[[0, 2, 1, 3, 2, 1][i % 6]] + 12
            place(out, pan(pluck(m2f(note), 0.5, r, dur=0.5, bright=bright, pos=0.18), -0.25 + 0.5 * (i % 2)), t, 0.32 * lv)
            if i % (sub * 4) == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.9, bright=0.25, pos=0.25), 0), t, 0.5 * lv)
            t += step_; i += 1

    def pads(a, b, chords, lv, warm=1100):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            d = min(B * 4, F(b) - t)
            place(out, pad([m2f(x) for x in ch], d + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv)
            t += B * 4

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

    # 0-147 hook: hollow minor, one pulse
    pads(0, 150, [Am, F_], 0.7, warm=650)
    for fr in (0, 42): place(out, pan(timpani(m2f(33), 0.6, r, 1.6), 0), F(fr), 0.35)
    mel(4, 140, SAD, 0.06, "box", -12, every=6)
    # 150-314 hopeful town + tables
    pads(150, 314, [C, G, Am, F_], 0.45)
    arp(150, 314, [C, G, Am, F_], 0.9)
    mel(156, 312, HOPE, 0.07, "glock")
    # 314-544 six months -> bank -> rent: minor, thinning
    pads(314, 544, [Am, Em, F_, Dm], 0.6, warm=700)
    arp(314, 401, [Am, Em, F_, Dm], 0.5, sub=1, bright=0.3)
    mel(316, 400, SAD, 0.06, "box")
    place(out, pan(timpani(m2f(33), 0.7, r, 2.0), 0), F(433), 0.4)
    place(out, pan(low_hit(r, 1.0), 0), F(490), 0.2)
    # 544-883 curious: light plucks, builds, stops dead on "stopped"
    pads(544, 883, [G, C, Am, Dm], 0.3)
    arp(544, 883, [G, C, Am, Dm], 0.75, sub=2, bright=0.6)
    mel(560, 840, CUR, 0.06, "vibes")
    drums(746, 883, 0.35, snare_on=False)
    # 889-1165 night montage: warm, rising, hammer-time groove
    pads(889, 1165, [F_, C, G, Am], 0.4, warm=900)
    arp(889, 1165, [F_, C, G, Am], 0.8, sub=2)
    drums(975, 1165, 0.55)
    mel(975, 1160, HOPE, 0.06, "glock", 12)
    # 1165-1553 market -> cash -> factory: full groove
    pads(1165, 1553, [C, G, Am, F_], 0.45)
    arp(1165, 1553, [C, G, Am, F_], 1.0, sub=2, bright=0.65)
    drums(1165, 1553, 0.85)
    mel(1170, 1550, WIN, 0.07, "glock")
    for fr in (1238, 1441): place(out, pan(cymbal(0.7, r, 2.2), 0.1), F(fr), 0.12)
    # 1553-1600 tables never sold: drop to one music box line
    pads(1553, 1600, [Am], 0.4, warm=600)
    mel(1555, 1600, SAD[:3], 0.07, "box")
    # 1600-1652 trash made him rich: big hit and the full band
    place(out, pan(cymbal(0.9, r, 2.6), 0), F(1600), 0.18); place(out, pan(timpani(m2f(36), 0.9, r, 2.0), 0), F(1600), 0.5)
    pads(1600, 1652, [C, G], 0.55)
    arp(1600, 1652, [C, G], 1.0, sub=4, bright=0.7)
    drums(1600, 1652, 1.0)
    # 1652-end ending: light groove, button on the last word
    pads(1652, 1745, [F_, G, C], 0.35)
    arp(1652, 1745, [F_, G, C], 0.7, sub=2)
    drums(1652, 1745, 0.5)
    place(out, pan(pluck(m2f(48), 0.9, r, dur=1.2, bright=0.4), 0), F(1749), 0.7); place(out, pan(glock(m2f(84), 0.7, r, 1.2), 0.1), F(1749), 0.25)
    ir = make_ir(1.2, 7, hf=1.3)
    out = out + 0.14 * convolve_st(out, ir)
    # hard stop on the beat of silence after "he stopped" (883-889), then it comes back
    g = np.ones(N); i0, i1 = ns(F(883)), ns(F(889)); g[i0:i1] = 0.05
    k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.25)


# ---------------------------------------------------------------- sfx
def sfx(N):
    r = rng(97)
    out = np.zeros((2, N))
    P = lambda y, fr, a, pn=0.0: place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    Wd = lambda y, fr, a: place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # room tone in the shop (quiet), the hook
    Wd(fades(lp(colored(ns(F(150)), r, 1.0), 400), 0.2, 0.3), 0, 0.004)
    P(low_hit(r, 1.0), 42, 0.06); P(whoosh(0.4, r, 0.3, 400, 3000, 0.8, 0.1), 36, 0.05)
    # into the can: whoosh, then a hollow metal boom in the dark
    P(whoosh(0.7, r, 0.6, 250, 2600, 0.8, 0.2), 122, 0.12); P(clink(r, f0=420, dur=1.0, bright=0.3), 146, 0.08); P(low_hit(r, 1.0), 146, 0.08)
    # town: breeze, birds, leaves, footsteps, distant car
    Wd(breeze(F(214) - F(150), r, 1.0), 150, 0.05); Wd(bird_chirps(F(214) - F(150), r, 0.6), 150, 0.025)
    for k in range(8): P(step(r, 0.5), 156 + k * 8, 0.025, -0.3)
    # tables: sanding, tag pop
    P(sanding(r, F(314) - F(222)), 222, 0.05, -0.1); P(clink(r, f0=2600, dur=0.2, bright=0.7), 272, 0.05); P(puff(r), 272, 0.04)
    # six months: time-lapse whooshes for every passer-by, a clock ticking, winter wind
    for i in range(9): P(whoosh(0.35, r, 0.3, 500, 4000, 0.8, 0.05), 314 + i * 9 + 4, 0.06, (-0.5, 0.5)[i % 2])
    for k in range(int((401 - 316) / 6)): P(tick(r), 316 + k * 6, 0.03, 0.4)
    Wd(breeze(1.4, r, 1.2, gust=0.4, bright=1500), 345, 0.05)
    # bank: haptic + sting, gasp
    P(buzz(0.18), 404, 0.03); P(low_hit(r, 1.0), 433, 0.08); P(whoosh(0.3, r, 0.2, 600, 4000, 0.8, 0.05), 466, 0.05)
    # rent: door creak, paper, marker squeak circle
    P(creak(r, 0.7), 490, 0.05); P(rustle(r, 0.3), 503, 0.05)
    t = np.arange(ns(0.6)) / SR; sq = fades(bp(np.sign(np.sin(phase(1400 + 500 * np.sin(t * 9)))) * 0.4 + 0.3 * r.standard_normal(len(t)), 900, 6000, 1), 0.02, 0.05); P(sq, 519, 0.03)
    # one take: door + bell, footsteps, the pick-up, the "phone", the laugh stops
    P(creak(r, 0.5), 546, 0.04); P(door_bell(r), 548, 0.06)
    for k in range(10): P(step(r, 0.5), 552 + k * 8, 0.035, 0.1)
    for k in range(7): P(step(r, 0.4), 600 + k * 7, 0.025, 0.2)
    for k in range(5): P(step(r, 0.35), 658 + k * 8, 0.025, 0.2)
    P(wood_clack(r), 704, 0.06); P(wood_clack(r), 710, 0.03); P(rustle(r, 0.2), 744, 0.03)
    P(sanding(r, F(840) - F(560), 2.4), 560, 0.015, 0.4)
    P(scratch_stop(r), 879, 0.07)
    # night: crickets, distant car, then fly through the door
    Wd(crickets(F(975) - F(889) + 2.6, r), 889, 0.02)
    P(whoosh(0.9, r, 0.6, 250, 3000, 0.8, 0.2), 938, 0.12)
    # making: hammer, saw-ish rasp, a sparkle for each new thing
    for fr in range(978, 1052, 9): P(hammer_hit(r, 0.6), fr, 0.035, 0.1)
    for fr in (985, 1013, 1032): P(sparkle(r, 1.0, 84 if fr == 985 else 88 if fr == 1013 else 91), fr, 0.05); P(puff(r), fr, 0.03)
    # coin flip, tag snap
    P(coin(r, 1.0), 1068, 0.05); P(coin(r, 0.8), 1092, 0.05); P(clink(r, f0=3000, dur=0.4, bright=0.6), 1093, 0.03)
    P(wood_clack(r), 1140, 0.06); P(puff(r), 1140, 0.04); P(low_hit(r, 0.5), 1146, 0.04)
    # market: crowd babble, register dings, sold-out cheer + applause
    Wd(murmur(F(1271) - F(1165), r), 1165, 0.03); Wd(babble(F(1271) - F(1165), r, 180, 1.0), 1165, 0.015)
    for fr in range(1180, 1236, 9): P(coin(r, 0.6), fr, 0.03, 0.2); P(rustle(r, 0.15), fr + 3, 0.02)
    P(wood_clack(r), 1236, 0.06); Wd(applause(F(1271) - F(1238), r), 1238, 0.06); P(hurrah(r, 190, 1.0), 1240, 0.03)
    # cash at dusk: snow wind, bills riffle, register
    Wd(breeze(F(1349) - F(1271), r, 0.6, bright=700), 1271, 0.03)
    P(bills(r, 1.3), 1298, 0.04); P(register(r), 1319, 0.06)
    # treasure: sparkle on the heart
    P(rustle(r, 0.3), 1358, 0.04); P(sparkle(r, 1.0, 88), 1384, 0.05)
    # phone buzzes on the bench
    P(phone_buzz(0.7), 1419, 0.05); P(phone_buzz(0.5), 1445, 0.02)
    # factory: industrial hum, truck engine, bills
    Wd(fades(lp(colored(ns(F(1553) - F(1441)), r, 1.0), 220) * 1.2, 0.2, 0.3), 1441, 0.03)
    P(whoosh(0.5, r, 0.3, 300, 3000, 0.8, 0.1), 1438, 0.07)
    P(bills(r, 0.5), 1498, 0.05); P(register(r, 0.6), 1505, 0.03)
    # dust: clock and nothing else
    for k in range(8): P(tick(r), 1556 + k * 6, 0.03, -0.3)
    # rich: big hit + cheer + confetti
    P(low_hit(r, 1.0), 1600, 0.08); P(puff(r), 1621, 0.06); P(sparkle(r, 1.0, 91), 1621, 0.05); P(hurrah(r, 200, 1.0), 1622, 0.03)
    # office: keys, aircon, the wood "phone"
    Wd(fades(lp(colored(ns(F(1755) - F(1652)), r, 0.6), 1200), 0.2, 0.2), 1652, 0.006); P(keyboard(F(1755) - F(1652), r), 1652, 0.02, 0.4)
    P(wood_clack(r, 0.8), 1708, 0.04)
    return fades(out, 0.01, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
