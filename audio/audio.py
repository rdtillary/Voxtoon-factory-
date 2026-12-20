#!/usr/bin/env python3
"""Music + SFX stems for the Hindi short (all original synthesis). usage: python3 audio.py <voice> <outdir>"""
import sys, subprocess
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, fife, glock, musicbox, timpani, cymbal, brush, triangle
from sfx_gen import clink, whoosh, bird_chirps, crickets, breeze, splash_big

FPS = 30.0
F = lambda f: f / FPS


def voice_len(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return len(raw) // 4


# ================================================================ small synths
def step(r, a=0.5):
    t = tt(0.2)
    nz = r.standard_normal(len(t))
    return (lp(nz, 700, 2) * np.exp(-t / 0.022) * 1.2 + bp(nz, 1200, 5000, 1) * np.exp(-t / 0.012) * 0.3) * a


def car_pass(r, dur=2.0, a=1.0):
    n = ns(dur)
    t = np.arange(n) / SR
    env = np.exp(-((t - dur * 0.5) / (dur * 0.2)) ** 2)
    f0 = 90 * (1.18 - 0.36 * np.clip(t / dur, 0, 1))
    engine = np.sin(phase(f0)) + 0.5 * np.sin(2 * phase(f0)) + 0.25 * np.sin(3 * phase(f0))
    tyre = bp(colored(n, r, 0.6), 300, 2600, 1)
    return (engine * 0.45 + tyre * 1.1) * env * a


def rain_bed(dur, r, a=1.0):
    n = ns(dur)
    y = hp(colored(n, r, 0.25), 1400, 1) * (0.8 + 0.2 * smooth_noise(n, r, 4))
    drops = np.zeros(n)
    for _ in range(int(dur * 28)):
        i = r.integers(0, n - ns(0.03))
        c = bp(r.standard_normal(ns(0.03)), 1800, 7000, 1) * np.exp(-tt(0.03) / 0.006) * r.uniform(0.3, 1)
        drops[i: i + len(c)] += c
    return fades((y * 0.5 + drops) * a, 0.25, 0.3)


def jingle(r, a=1.0):
    y = np.zeros(ns(0.7))
    for k in range(7):
        c = clink(r, f0=r.uniform(3200, 6200), dur=0.14, bright=0.8) * r.uniform(0.35, 0.9)
        i = ns(0.02 + k * r.uniform(0.04, 0.09))
        y[i: i + len(c)] += c[: len(y) - i]
    return y * a


def rustle(r, dur=0.5, a=1.0):
    n = ns(dur)
    m = (0.5 + 0.5 * smooth_noise(n, r, 22)) ** 2
    return fades(bp(r.standard_normal(n), 1500, 9000, 1) * m * a, 0.02, 0.08)


def clang(r, a=1.0):
    d = 1.0
    t = tt(d)
    y = modal(d, [(310, 1.0, 0.28), (612, 0.7, 0.18), (1180, 0.5, 0.1), (2240, 0.3, 0.05)], r)
    y += bp(r.standard_normal(len(t)), 500, 5000, 1) * np.exp(-t / 0.012) * 0.9
    return fades(y * a, 0.0, 0.1)


def creak(r, dur=0.5, a=1.0):
    t = tt(dur)
    f = 240 + 70 * np.sin(t * 22)
    return fades(bp(np.sign(np.sin(phase(f))) + 0.4 * r.standard_normal(len(t)), 300, 2600, 1) * np.exp(-t / (dur * 0.5)) * a, 0.01, 0.05)


def scuff(r, a=1.0):
    t = tt(0.3)
    return fades(bp(r.standard_normal(len(t)), 500, 3500, 1) * np.clip(t / 0.03, 0, 1) * np.exp(-t / 0.08) * a, 0, 0.03)


def whine(r, a=1.0):
    t = tt(0.55)
    f = 720 + 340 * np.sin(np.clip(t / 0.55, 0, 1) * np.pi)
    return fades((np.sin(phase(f)) + 0.2 * np.sin(2 * phase(f))) * np.sin(np.clip(t / 0.55, 0, 1) * np.pi) ** 0.6 * a, 0.01, 0.05)


def puff(r, a=1.0):
    t = tt(0.3)
    return fades(bp(r.standard_normal(len(t)), 300, 2200, 1) * np.exp(-t / 0.07) * a, 0.005, 0.05)


def low_hit(r, a=1.0):
    t = tt(2.2)
    y = np.sin(phase(52 * (1 + 0.5 * np.exp(-t / 0.03)))) * np.exp(-t / 0.55) * 1.6
    y += lp(colored(len(t), r, 1), 240, 2) * np.exp(-t / 0.2) * 0.7
    return fades(y * a, 0, 0.3)


# ================================================================ extra synths
def dholak(kind, vel, r):
    d = 0.6
    t = tt(d)
    if kind == "L":
        y = modal(d, [(92, 1.0, 0.22), (148, 0.45, 0.12), (231, 0.18, 0.06)], r, glide=0.18, glide_tau=0.05)
        y += lp(r.standard_normal(len(t)), 300) * np.exp(-t / 0.01) * 0.6
    elif kind == "H":
        y = modal(d, [(540, 1.0, 0.07), (890, 0.55, 0.045), (1270, 0.32, 0.03), (1830, 0.15, 0.02)], r)
        y += bp(r.standard_normal(len(t)), 1500, 7000, 1) * np.exp(-t / 0.004) * 0.5
    else:
        y = modal(d, [(610, 0.6, 0.03), (980, 0.3, 0.02)], r) + bp(r.standard_normal(len(t)), 2000, 8000, 1) * np.exp(-t / 0.003) * 0.4
    return fades(y * vel, 0.0005, 0.05)


def murmur(dur, r, a=1.0):
    n = ns(dur)
    y = bp(colored(n, r, 0.8), 260, 1500, 1) * (0.6 + 0.4 * smooth_noise(n, r, 3))
    return fades(y * a, 0.15, 0.15)


def coin(r, a=1.0):
    return clink(r, f0=r.uniform(3400, 5200), dur=0.16, bright=0.8) * a


# ================================================================ music: homecoming folk -> sepia memory -> curious plan -> contractor -> reveal -> ghat devotion
CUTS = (160, 206, 251, 344, 405, 465, 525, 585, 615, 675, 720, 772, 822, 882, 942, 979, 1036, 1110, 1208, 1237, 1286, 1340, 1396, 1500, 1560, 1620, 1680, 1740, 1784, 1828)
MYST = [(0, 1, 69), (1, 1, 72), (2, 1, 71), (3, 1, 68), (4, 2, 69)]
WARM = [(0, 1, 72), (1, 1, 76), (2, 1, 79), (3, 1, 77), (4, 1, 76), (5, 1, 74), (6, 2, 72)]
FOLK = [(0, 0.5, 72), (0.5, 0.5, 74), (1, 0.5, 76), (1.5, 0.5, 74), (2, 1, 72), (3, 0.5, 69), (3.5, 0.5, 72)]
CURI = [(0, 0.5, 67), (0.5, 0.5, 71), (1, 0.5, 74), (1.5, 0.5, 71), (2, 1, 72), (3, 1, 69)]
BHAJ = [(0, 1, 69), (1, 0.5, 71), (1.5, 0.5, 72), (2, 1, 74), (3, 1, 72), (4, 1, 71), (5, 2, 69)]


def tick(r, a=1.0):
    t = tt(0.05)
    return fades(bp(r.standard_normal(len(t)), 2200, 7000, 1) * np.exp(-t / 0.008) * a, 0, 0.01)


def beep(f0=1000, d=0.12, a=1.0):
    t = tt(d)
    return fades(np.sin(2 * np.pi * f0 * t) * a, 0.005, 0.02)


def buzz(d=0.5, a=1.0):
    t = tt(d)
    y = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.5 + np.sin(2 * np.pi * 300 * t)
    return fades(lp(y, 900, 2) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t) ** 2) * a, 0.01, 0.03)


VOICE = None


def music(N):
    r = rng(53)
    out = np.zeros((2, N))
    beat = 60 / 100.0
    END = N / SR

    def tune(t0, notes, vel, stop=1e9, b=beat, inst="box", sh=0):
        for (x, d, m) in notes:
            ts = t0 + x * b
            if ts >= stop: continue
            if inst == "box": place(out, pan(musicbox(m2f(m + sh), vel, r, 1.6), 0.2), ts, 0.7)
            elif inst == "glock": place(out, pan(glock(m2f(m + sh), vel, r, 1.0), 0.2), ts, 0.6)
            elif inst == "fife": place(out, pan(fife(m2f(m + sh), d * b * 0.95, vel, r), 0.1), ts, 0.5)
            else: place(out, pan(pluck(m2f(m + sh), vel, r, dur=0.3, bright=0.6, pos=0.15), 0.12), ts, 0.9)

    def pulse(t0, t1, lv, roots, bt=beat):
        t, i = t0, 0
        while t < t1 - 0.05:
            place(out, pan(pluck(roots[(i // 4) % len(roots)], 0.5, r, dur=0.35, bright=0.3, pos=0.22), -0.05), t, 0.4 * lv); t += bt; i += 1

    def dhol(t0, t1, lv):
        t, i = t0, 0
        while t < t1 - 0.05:
            place(out, pan(dholak("dha" if i % 4 in (0, 3) else "na", 0.7, r), 0.0), t, 0.3 * lv)
            if i % 2: place(out, pan(dholak("ta", 0.5, r), 0.15), t + beat * 0.5, 0.2 * lv)
            t += beat; i += 1

    def folk(a, b, lv=1.0, notes=FOLK, roots=(48, 43, 45, 41), chord=(48, 55, 64), drums=True, inst2="pluck"):
        pulse(F(a), F(b), 0.5 * lv, tuple(m2f(x) for x in roots))
        if drums: dhol(F(a), F(b), lv)
        j = 0
        while F(a) + j * beat * 4 < F(b) - 0.5:
            tune(F(a) + 0.1 + j * beat * 4, notes, 0.15 * lv, F(b), inst=inst2 if j % 2 else "box", sh=12 if j % 2 else 0); j += 1
        place(out, pad([m2f(x) for x in chord], F(b) - F(a), 0.05, r, att=0.3, rel=0.3, warm=1500), F(a), lv)

    # going home: warm folk with dholak
    folk(0, 206, 0.32)
    # every year the same: sepia minor
    place(out, pad([m2f(45), m2f(52), m2f(57)], F(465) - F(206), 0.018, r, att=0.5, rel=0.4, warm=700), F(206), 1.0)
    for jj in range(3): tune(F(212) + jj * beat * 5, MYST, 0.08, F(462), b=beat * 1.1)
    place(out, pan(timpani(m2f(33), 0.4, r, 1.2), 0.0), F(440), 0.08)
    # the plan in January: light, curious
    folk(465, 600, 0.45, CURI, (43, 47, 45, 43), (43, 50, 59), drums=False)
    folk(600, 700, 0.22, CURI, (43, 47, 45, 43), (43, 50, 59), drums=False)
    folk(700, 882, 0.45, CURI, (43, 47, 45, 43), (43, 50, 59), drums=False)
    # November, the contractor, the empty line
    place(out, pad([m2f(40), m2f(47), m2f(52)], F(1000) - F(882), 0.05, r, att=0.4, rel=0.3, warm=600), F(882), 1.0)
    t = F(886)
    while t < F(996): place(out, pan(timpani(m2f(36), 0.2, r, 0.35), 0.0), t, 0.08); t += 0.75
    place(out, pan(glock(m2f(84), 0.25, r, 1.2), 0.15), F(1000), 0.2)
    # the reveal: warm build to the cheer
    place(out, pad([m2f(48), m2f(55), m2f(60)], F(1286) - F(1036), 0.02, r, att=0.6, rel=0.4, warm=1200), F(1036), 1.0)
    pulse(F(1110), F(1286), 0.15, (m2f(48), m2f(45), m2f(41), m2f(43)))
    for jj in range(3): tune(F(1114) + jj * beat * 8, WARM, 0.08, F(1284), inst="glock" if jj == 1 else "box")
    folk(1286, 1500, 0.35)
    # the ghat: devotional, warm, a soft dholak
    place(out, pad([m2f(45), m2f(52), m2f(57), m2f(64)], END - F(1500), 0.018, r, att=1.0, rel=0.8, warm=1300), F(1500), 1.0)
    dhol(F(1560), END - 0.3, 0.18)
    pulse(F(1500), END - 0.2, 0.2, (m2f(45), m2f(43), m2f(41), m2f(43)))
    for jj in range(4): tune(F(1504) + jj * beat * 8, BHAJ, 0.07, END - 0.4, inst="fife" if jj % 2 == 0 else "box")
    ir = make_ir(1.4, 5, hf=1.4)
    out = out + 0.16 * convolve_st(out, ir)
    # arrangement levels: each shot section of the score is set so it sits the same distance under its spoken line
    if VOICE is not None:
        v = VOICE[:N]; bounds = [0] + list(CUTS) + [int(N / SR * FPS)]
        g = np.ones(N); mm = out.mean(0)
        rms = lambda x: np.sqrt(np.mean(x * x) + 1e-12)
        sec = [(int(F(a) * SR), int(F(b) * SR)) for a, b in zip(bounds, bounds[1:])]
        dif = [20 * np.log10(rms(v[i0:i1]) / rms(mm[i0:i1])) for i0, i1 in sec]
        tgt = float(np.median(dif))
        ADJ = {615: -2.5, 585: -1.0, 1560: -1.0}
        for (i0, i1), d, fa in zip(sec, dif, bounds): g[i0:i1] = 10 ** ((np.clip(d - tgt, -10, 4) + ADJ.get(fa, 0)) / 20)
        k = int(0.3 * SR); g = np.convolve(g, np.ones(k) / k, "same")
        out = out * g[None, :]
    return fades(out, 0.0, 0.5)


# ================================================================ sfx
def sfx(N):
    r = rng(57)
    out = np.zeros((2, N))
    P = lambda y, fr, a, pn=0.0: place(out, pan(y, pn), F(fr), a)
    for i, fc in enumerate(CUTS):
        place(out, pan(whoosh(0.34, r, 0.25, 600, 4200, 0.8, 0.05), 0.3 if i % 2 else -0.3), F(fc) - 0.24, 0.08)
    # station: low rumble, crowd, a two-tone chime, footsteps
    n = ns(F(206)); y = lp(colored(n, r, 1.2), 160, 2) * 1.0; place(out, widen(fades(y, 0.2, 0.4), r), 0, 0.008)
    n = ns(F(206)); lg = bp(colored(n, r, 0.6), 500, 2600, 1) * (0.5 + 0.5 * np.abs(np.sin(np.arange(n) / SR * 11))); place(out, widen(fades(lg, 0.2, 0.3), r), 0, 0.005)
    P(beep(660, 0.25), 8, 0.015); P(beep(880, 0.35), 16, 0.015)
    for k in range(18): P(step(r, 0.5), 4 + k * 11, 0.03, (-0.2, 0.2)[k % 2])
    P(puff(r, 1.0), 120, 0.07); P(puff(r, 1.0), 163, 0.07); P(beep(330, 0.16), 176, 0.04)
    # factory: distant machine hum + murmur in the queue
    n = ns(F(465) - F(206)); y = lp(colored(n, r, 1.0), 300, 2) * (0.8 + 0.2 * np.sin(np.arange(n) / SR * 6)); place(out, widen(fades(y, 0.3, 0.3), r), F(206), 0.006)
    # ledger: pen scratches per row, interest stamps
    for fr in (345, 356, 367, 384, 390, 396): P(rustle(r, 0.15, 0.6), fr, 0.06)
    for fr in (425, 439, 452): P(low_hit(r, 0.3), fr, 0.04); P(clink(r, f0=1800, dur=0.12, bright=0.4), fr, 0.04)
    P(rustle(r, 0.3, 0.7), 418, 0.05)
    # room: calendar, ID card, question marks, bubble, refusal
    P(puff(r, 1.0), 486, 0.06); for_ = [P(step(r, 0.5), 472 + k * 8, 0.05) for k in range(5)]
    P(clink(r, f0=2400, dur=0.2, bright=0.6), 541, 0.06); P(puff(r, 1.0), 590, 0.025); P(puff(r, 1.0), 596, 0.025); P(puff(r, 1.0), 618, 0.02)
    P(puff(r, 1.0), 680, 0.04); P(beep(330, 0.16), 692, 0.03)
    # post office: ring on the 5th, fans, stamps
    P(clink(r, f0=2800, dur=0.2, bright=0.6), 746, 0.05)
    for fr in range(780, 1205, 16):
        if fr < 822 or fr > 1110: P(low_hit(r, 0.2), fr, 0.03)
    P(puff(r, 1.0), 830, 0.05); P(puff(r, 1.0), 842, 0.05)
    # November: footsteps, bubble, empty line wind
    for k in range(5): P(step(r, 0.55), 900 + k * 8, 0.06)
    P(puff(r, 1.0), 944, 0.06)
    P(whoosh(1.6, r, 0.2, 300, 2000, 0.5, 0.5), 990, 0.04)
    # because: cash refused
    P(rustle(r, 0.3, 0.6), 1050, 0.05); P(puff(r, 1.0), 1088, 0.06); P(beep(330, 0.16), 1097, 0.04)
    # passbooks handed, RD card, ₹500 ticks, total, cheer
    for fr in (1130, 1146, 1162): P(rustle(r, 0.25, 0.7), fr, 0.06)
    P(clink(r, f0=2600, dur=0.25, bright=0.7), 1170, 0.06); P(puff(r, 1.0), 1218, 0.06)
    for kk in range(12): P(coin(r, 0.6), 1242 + kk * 3.6, 0.022)
    P(jingle(r, 1.0), 1320, 0.06); P(puff(r, 0.8), 1344, 0.06); P(jingle(r, 1.0), 1346, 0.05)
    for fr in (1398, 1428, 1460): P(puff(r, 1.0), fr, 0.06); P(clink(r, f0=2600, dur=0.2, bright=0.6), fr + 6, 0.05)
    # ghat: water lapping, birds, a temple bell, coins in the jar, prompts
    n = ns(F(1925) - F(1500)); y = bp(colored(n, r, 0.8), 200, 1200, 1) * (0.6 + 0.4 * np.abs(np.sin(np.arange(n) / SR * 1.3))); place(out, widen(fades(y, 0.4, 0.5), r), F(1500), 0.006)
    place(out, widen(bird_chirps(F(1925) - F(1500), r), r), F(1500), 0.01)
    P(clink(r, f0=1300, dur=1.2, bright=0.5), 1502, 0.05); P(puff(r, 1.0), 1576, 0.06); P(beep(330, 0.16), 1586, 0.04)
    for fr in (1690, 1704, 1718, 1730): P(coin(r, 0.8), fr + 2, 0.028)
    P(puff(r, 1.0), 1786, 0.07); P(puff(r, 1.0), 1834, 0.07)
    return fades(out, 0.01, 0.4)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    VOICE = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", voice, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    m = music(N)
    s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
