#!/usr/bin/env python3
"""Music + SFX stems for "Paw Park" (all original synthesis). usage: python3 audio10.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, place, widen, make_ir, convolve_st, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, cymbal, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, breeze, babble, applause, hurrah
from audio import step, rustle, creak, low_hit, puff, jingle, tick, buzz, coin, murmur
from audio9 import voice_len, kick, wood_clack, door_bell, register, phone_buzz, sparkle, bills, scratch_stop, C, G, Am, F_, Dm, Em, HOPE, SAD, CUR, WIN

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 104.0


def bark(r, f0=420, a=1.0, n=1):
    y = np.zeros(ns(0.25 * n + 0.2))
    for k in range(n):
        d = 0.16; t = tt(d)
        f = f0 * (1 + 0.35 * np.exp(-t / 0.03)) * r.uniform(0.92, 1.08)
        src = np.sign(np.sin(phase(f))) * 0.6 + 0.4 * r.standard_normal(len(t))
        v = (bp(src, f0 * 1.6, f0 * 5.5, 2) + 0.5 * bp(src, 900, 2600, 1)) * np.exp(-t / 0.05) * np.clip(t / 0.006, 0, 1)
        i = ns(k * r.uniform(0.18, 0.26)); y[i:i + len(v)] += v
    return fades(y * a, 0.002, 0.03)


def tag_jingle(r, a=1.0):
    y = np.zeros(ns(0.4))
    for k in range(4):
        c = clink(r, f0=r.uniform(4200, 6800), dur=0.08, bright=0.9); i = ns(k * 0.05); y[i:i + len(c)] += c[:len(y) - i]
    return y * a


def ball_drop(r, a=1.0):
    y = np.zeros(ns(0.9)); t0 = 0.0
    for k, g in enumerate([1.0, 0.5, 0.25]):
        c = modal(0.12, [(320, 1.0, 0.03), (840, 0.4, 0.015)], r) * g; i = ns(t0); y[i:i + len(c)] += c[:len(y) - i]; t0 += 0.18 * (0.6 ** k)
    return y * a


def music(N):
    r = rng(131)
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

    # hook: cocky bright plucks, then the drop on "destroyed"
    pads(0, 108, [C, G], 0.4); arp(0, 108, [C, G], 0.9, sub=2, bright=0.6); mel(2, 106, HOPE, 0.07, "glock")
    place(out, pan(timpani(m2f(33), 0.8, r, 2.0), 0), F(131), 0.45)
    pads(108, 357, [Am, F_, Em, Am], 0.55, warm=650); mel(160, 350, SAD, 0.06, "box", every=6)
    # sold for a dollar -> jackpot sting
    pads(357, 478, [C, F_, G, C], 0.4); arp(357, 478, [C, F_, G, C], 0.8); place(out, pan(cymbal(0.8, r, 2.0), 0), F(461), 0.14); place(out, pan(sparkle(r, 1.0, 84), 0), F(461), 0.1)
    # the bills: tense, thinning, a dead stop on the total
    pads(478, 790, [Am, Dm, Em, Am], 0.55, warm=600); arp(478, 600, [Am, Dm], 0.45, sub=1, bright=0.3)
    for fr in (533, 554, 573): place(out, pan(timpani(m2f(36), 0.6, r, 1.0), 0), F(fr), 0.25)
    place(out, pan(low_hit(r, 1.0), 0), F(606), 0.35)
    mel(650, 786, SAD, 0.06, "box", -12, every=5)
    # the strange morning: curious vibes, building with each neighbour, groove when dozens arrive
    pads(790, 1110, [G, C, Am, Dm], 0.35); arp(790, 1110, [G, C, Am, Dm], 0.75, sub=2, bright=0.6); mel(846, 1100, CUR, 0.06, "vibes")
    drums(965, 1110, 0.5, snare_on=False)
    # dogs, park, money, cafe: full happy groove
    pads(1110, 1612, [C, G, Am, F_], 0.45); arp(1110, 1612, [C, G, Am, F_], 1.0, sub=2, bright=0.65); drums(1110, 1612, 0.85); mel(1115, 1608, WIN, 0.07, "glock")
    for fr in (1276, 1586): place(out, pan(cymbal(0.7, r, 2.2), 0.1), F(fr), 0.12)
    # the call + the developer: low suspense, a hit on the check
    pads(1612, 1747, [Dm, Am], 0.45, warm=700)
    t = F(1644)
    while t < F(1745): place(out, pan(timpani(m2f(38), 0.3, r, 0.5), 0), t, 0.12); t += B
    place(out, pan(cymbal(0.9, r, 2.4), 0), F(1694), 0.16); place(out, pan(low_hit(r, 1.0), 0), F(1694), 0.25)
    # ending: warm groove back, button on the last word
    pads(1747, 1824, [F_, G, C], 0.4); arp(1747, 1824, [F_, G, C], 0.8); drums(1747, 1824, 0.6)
    place(out, pan(pluck(m2f(48), 0.9, r, dur=1.2, bright=0.4), 0), F(1825), 0.7); place(out, pan(glock(m2f(84), 0.7, r, 1.2), 0.1), F(1825), 0.25)
    ir = make_ir(1.2, 7, hf=1.3)
    out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); i0, i1 = ns(F(606)), ns(F(615)); g[i0:i1] = 0.12
    k = ns(0.02); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.2)


def sfx(N):
    r = rng(137)
    out = np.zeros((2, N))
    P = lambda y, fr, a, pn=0.0: place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    Wd = lambda y, fr, a: place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # course air + birds under the whole film (thin), crows-ish silence in the dead part
    Wd(breeze(F(790), r, 0.8, bright=900), 0, 0.03)
    P(rustle(r, 0.25), 0, 0.03); P(whoosh(0.5, r, 0.3, 400, 3000, 0.8, 0.1), 49, 0.06); P(whoosh(0.4, r, 0.3, 500, 3500, 0.8, 0.05), 81, 0.05); P(rustle(r, 0.3), 95, 0.05)
    # flag falls
    P(whoosh(0.3, r, 0.3, 300, 2000, 0.8, 0.05), 124, 0.05); P(clink(r, f0=900, dur=0.6, bright=0.5), 134, 0.06); P(low_hit(r, 0.6), 134, 0.04)
    # city: murmur; tumbleweed: wind + dry rattle; grass crunch
    Wd(breeze(2.0, r, 1.4, gust=0.4, bright=1400), 217, 0.06); P(rustle(r, 1.2), 225, 0.03)
    # shutter crash
    P(creak(r, 0.6), 322, 0.05); P(wood_clack(r), 343, 0.08); P(low_hit(r, 0.7), 343, 0.05); P(rustle(r, 0.4), 345, 0.04)
    # sale: handshake, paper, coin, jackpot cheer, the officials' footsteps running off
    P(rustle(r, 0.3), 392, 0.04); P(coin(r), 397, 0.04); P(jingle(r), 461, 0.05); P(hurrah(r, 200, 1.0), 455, 0.025)
    for kk in range(8): P(step(r, 0.6), 436 + kk * 4.5, 0.035, 0.4)
    # bills land, inserts slap, adding machine, the total hits
    for fr in (500, 507, 516, 524): P(rustle(r, 0.18), fr, 0.05); P(wood_clack(r, 0.3), fr + 2, 0.02)
    for fr in (533, 554, 573): P(whoosh(0.2, r, 0.2, 800, 5000, 0.8, 0.03), fr - 3, 0.05); P(rustle(r, 0.15), fr, 0.04)
    for kk in range(10): P(tick(r), 597 + kk * 1.0, 0.04)
    P(register(r, 0.7), 604, 0.05)
    # watcher: clock ticks across three months, days and nights
    for kk in range(24): P(tick(r), 650 + kk * 6, 0.025, -0.3)
    # the morning: birds, door, coffee slurp, fence rattles, barks, jingles, footsteps
    Wd(bird_chirps(F(1110) - F(790), r, 0.7), 790, 0.03)
    P(creak(r, 0.5), 792, 0.04); for_ = [P(step(r, 0.5), 794 + k * 7, 0.03) for k in range(4)]
    for fr, n in ((878, 3), (922, 4), (948, 2)): [P(rustle(r, 0.2), fr + k * 5, 0.04, -0.3) for k in range(n)]; P(clink(r, f0=1400, dur=0.4, bright=0.4), fr, 0.03)
    for fr, f0, n in ((905, 380, 2), (935, 620, 3), (958, 460, 1), (990, 300, 2), (1010, 700, 3), (1040, 420, 2), (1070, 520, 2), (1094, 380, 3)): P(bark(r, f0, 1.0, n), fr, 0.05, r.uniform(-0.5, 0.5))
    for fr in (914, 966, 1000, 1050): P(tag_jingle(r), fr, 0.04)
    Wd(murmur(F(1110) - F(990), r), 990, 0.025)
    # phone footage: close barks, people laughing, a whoosh on the zoom
    Wd(babble(F(1211) - F(1110), r, 190, 1.0), 1110, 0.02)
    for fr, f0 in ((1115, 520), (1140, 610), (1160, 300), (1185, 700), (1200, 450)): P(bark(r, f0, 1.0, 2), fr, 0.06, r.uniform(-0.4, 0.4))
    P(whoosh(0.3, r, 0.3, 600, 4000, 0.8, 0.05), 1168, 0.06); P(hurrah(r, 210, 1.0), 1176, 0.02)
    # flag swap, ball into the cup, the drop through, up into the park
    P(rustle(r, 0.3), 1232, 0.04); P(ball_drop(r), 1250, 0.07); P(whoosh(0.6, r, 0.5, 250, 2600, 0.8, 0.2), 1246, 0.1); P(low_hit(r, 0.5), 1258, 0.04)
    P(whoosh(0.9, r, 0.5, 300, 3000, 0.8, 0.2), 1262, 0.08)
    Wd(bird_chirps(F(1612) - F(1262), r, 0.8), 1262, 0.03); Wd(babble(F(1459) - F(1262), r, 200, 1.0), 1262, 0.015)
    for fr in range(1270, 1600, 23): P(bark(r, r.uniform(300, 720), 1.0, int(r.integers(1, 3))), fr, 0.035, r.uniform(-0.6, 0.6))
    # tag, signups, counter ticks, cash
    P(tag_jingle(r), 1296, 0.06)
    for kk in range(18): P(tick(r), 1336 + kk * 2, 0.03)
    P(bills(r, 1.2), 1390, 0.04); P(register(r), 1412, 0.06); P(bills(r, 0.4), 1446, 0.04)
    # cafe: espresso hiss, cups, party: cheer, applause, confetti pop
    t = tt(1.2); P(fades(bp(r.standard_normal(len(t)), 2000, 9000, 1) * (0.5 + 0.5 * np.sin(t * 9) ** 2), 0.1, 0.3), 1528, 0.03)
    P(clink(r, f0=2600, dur=0.3, bright=0.6), 1540, 0.04)
    Wd(applause(F(1612) - F(1576), r), 1576, 0.05); P(hurrah(r, 220, 1.0), 1586, 0.03); P(puff(r), 1588, 0.05); P(bark(r, 700, 1.0, 2), 1590, 0.06)
    # phone, the developer, the check
    P(phone_buzz(0.8), 1614, 0.05)
    t = tt(F(1747) - F(1644)); P(fades(lp(colored(len(t), r, 0.6), 1200), 0.2, 0.2), 1644, 0.006)
    P(whoosh(0.3, r, 0.3, 500, 4000, 0.8, 0.05), 1691, 0.06); P(rustle(r, 0.3), 1694, 0.05)
    # ending: the check gets snatched, bark, laugh
    P(bark(r, 460, 1.0, 1), 1800, 0.06); P(rustle(r, 0.3), 1814, 0.05); P(whoosh(0.3, r, 0.3, 400, 3000, 0.8, 0.05), 1814, 0.05); P(tag_jingle(r), 1816, 0.04)
    return fades(out, 0.01, 0.2)


if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
