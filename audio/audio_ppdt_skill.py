#!/usr/bin/env python3
"""PPDT ghar ka ticket: music + detailed SFX in the scrap-style-short skill style (audio24 pattern). usage: audio_ppdt_skill.py <voice.wav> <outdir>"""
import sys
import numpy as np
from dsp import SR, ns, tt, rng, lp, hp, bp, fades, pan, place, widen, make_ir, convolve_st, resbank, write_wav
from instruments import m2f, pluck, pad, glock, musicbox, timpani, brush, vibes
from sfx_gen import clink, whoosh, bird_chirps, babble, stroll_step
from audio import low_hit, puff, tick, murmur
from audio9 import voice_len, sparkle, scratch_stop, HOPE, SAD, CUR
from sfx10 import paper_slap, flutter, pen_scratch
from audio11 import ding, stamp
from audio12 import horn, thunk
from audio13 import tock, heart
from audio17 import chalk
from audio18 import train_roll
from audio21 import slam

FPS = 30.0
F = lambda f: f / FPS
B = 60 / 96.0
END = 1650

def music(N):
    r = rng(5101); out = np.zeros((2, N))
    def pads(a, b, chords, lv, warm=900):
        t = F(a)
        while t < F(b) - 0.1:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pad([m2f(x) for x in ch], min(B * 4, F(b) - t) + 0.3, 0.05, r, att=0.25, rel=0.4, warm=warm), t, lv); t += B * 4
    def pulse(a, b, note, lv, step_=0.5):
        t = F(a)
        while t < F(b) - 0.1: place(out, pan(pluck(m2f(note), 0.7, r, dur=0.4, bright=0.2, pos=0.3), 0), t, lv); t += B * step_
    def mel(a, b, notes, lv, inst="box", sh=0, every=4):
        j = 0
        while F(a) + j * B * every < F(b) - 0.4:
            for (x, d, m) in notes:
                ts = F(a) + j * B * every + x * B
                if ts >= F(b) - 0.1: continue
                fn = {"box": lambda f: musicbox(f, 0.5, r, 1.4), "glock": lambda f: glock(f, 0.5, r, 1.0), "vibes": lambda f: vibes(f, 0.5, r, 1.4)}[inst]
                place(out, pan(fn(m2f(m + sh)), 0.15), ts, lv)
            j += 1
    def jig(a, b, chords, lv, bright=0.7):
        t, i = F(a), 0
        while t < F(b) - 0.05:
            ch = chords[int((t - F(a)) / (B * 4)) % len(chords)]
            place(out, pan(pluck(m2f(ch[[0, 1, 2, 3, 2, 1][i % 6]] + 12), 0.5, r, dur=0.35, bright=bright, pos=0.15), -0.3 + 0.6 * (i % 2)), t, 0.28 * lv)
            if i % 6 == 0: place(out, pan(pluck(m2f(ch[0] - 12), 0.7, r, dur=0.6, bright=0.3, pos=0.25), 0), t, 0.45 * lv)
            t += B / 3 * 2; i += 1
    def brushes(a, b, lv):
        t, i = F(a), 0
        while t < F(b) - 0.05: place(out, pan(brush(0.5, r, 0.25), 0.2 * (i % 2 * 2 - 1)), t, lv * (1.0 if i % 2 else 0.6)); t += B / 2; i += 1
    hit = lambda fr, n=36, lv=0.3: place(out, pan(timpani(m2f(n), 0.6, r, 1.2), 0), F(fr), lv)
    gl = lambda fr, n=84, lv=0.2: place(out, pan(glock(m2f(n), 0.6, r, 1.0), 0.2), F(fr), lv)
    Am = [45, 52, 57, 60]; Fm = [41, 48, 53, 57]; Dm = [50, 53, 57, 62]; E7 = [40, 47, 52, 56]
    C_ = [48, 55, 60, 64]; G_ = [43, 50, 55, 59]; F_ = [41, 48, 53, 57]; Am2 = [45, 52, 57, 60]
    # hook: hollow minor, sad box (station, ticket)
    pads(0, 290, [Am, Fm, Dm, E7], 0.36, warm=700); mel(10, 285, SAD, 0.05, "box", -12, every=6); hit(176, 33, 0.35)
    # screening: curious vibes over a pulse
    pads(290, 467, [Am, Dm, Fm, E7], 0.32, warm=900); pulse(290, 467, 45, 0.16); mel(300, 460, CUR, 0.04, "vibes")
    # chaos: faster pulse + brushes, rising
    pads(467, 786, [Dm, E7, Am, E7], 0.36, warm=1200); pulse(467, 786, 45, 0.22, 0.25); brushes(467, 786, 0.05); hit(634, 36, 0.3)
    # 786-826 dead stop, "Screened out"
    hit(826, 31, 0.45)
    # sad beat on the result
    pads(840, 890, [Am], 0.3, warm=600)
    # chest 4: warm hope
    pads(890, 1342, [C_, G_, Am2, F_], 0.36, warm=1200); mel(900, 1335, HOPE, 0.045, "glock", every=6); gl(966, 88, 0.2); gl(1132, 91, 0.22)
    # practice + CTA: confident groove, button on the last word
    pads(1342, END, [C_, F_, G_, C_], 0.4, warm=1400); jig(1342, END - 20, [C_, F_, G_, C_], 0.8); brushes(1342, END - 20, 0.06)
    place(out, pad([m2f(x) for x in [48, 55, 64, 67]], 1.4, 0.06, r, att=0.03, rel=1.0, warm=1300), F(1590), 0.6); hit(1590, 36, 0.3); gl(1590, 84, 0.25); gl(1594, 91, 0.2)
    ir = make_ir(1.2, 7, hf=1.3); out = out + 0.14 * convolve_st(out, ir)
    g = np.ones(N); g[ns(F(786)):ns(F(826))] = 0.0; k = ns(0.04); g = np.convolve(g, np.ones(k) / k, "same")
    return fades(out * g[None, :], 0.0, 0.4)

def sfx(N):
    r = rng(5103); out = np.zeros((2, N))
    def P(y, fr, a, pn=0.0): place(out, pan(y, pn) if np.ndim(y) == 1 else y, F(fr), a)
    def W(y, fr, a): place(out, widen(y, r) if np.ndim(y) == 1 else y, F(fr), a)
    # station: low crowd, birds, a passing train, footsteps, clock
    W(babble(F(290), r, 240, 1.0), 0, 0.01); W(bird_chirps(F(260), r, 0.4), 0, 0.006)
    P(horn(r, 0.9, 330), 6, 0.03, -0.4); P(train_roll(r, 6.0), 20, 0.02, -0.3)
    for fr in range(130, 205, 14): P(stroll_step(r, 0.4), fr, 0.02, 0.2)
    for i, fr in enumerate(range(64, 130, 15)): P(tock(r, i % 2 == 0), fr, 0.04)
    P(whoosh(0.6, r, 0.3, 300, 1800, 0.8, 0.2), 52, 0.03); P(whoosh(0.5, r, 0.3, 300, 1800, 0.8, 0.2), 118, 0.025)
    P(flutter(r, 0.4), 160, 0.03); P(stamp(r), 176, 0.07); P(paper_slap(r, 0.5), 178, 0.03)
    P(heart(r), 200, 0.03); P(heart(r), 222, 0.025)
    # to the gate and the hall
    P(whoosh(1.0, r, 0.3, 250, 1500, 0.8, 0.3), 272, 0.04); P(whoosh(0.8, r, 0.3, 300, 2000, 0.8, 0.25), 345, 0.035)
    P(whoosh(0.6, r, 0.3, 400, 2400, 0.8, 0.2), 380, 0.03)
    P(pen_scratch(r, 2.0), 395, 0.025); P(flutter(r, 0.3), 405, 0.02)
    for fr in range(412, 470, 8): P(tick(r), fr, 0.03)
    P(pen_scratch(r, 1.5), 440, 0.02)
    # chaos: everyone talks, 7 shouts, 12 shrinks
    P(whoosh(0.7, r, 0.4, 300, 2200, 0.8, 0.2), 468, 0.04)
    W(babble(F(786) - F(470), r, 210, 1.7, rate=5.5, active=0.95), 470, 0.03)
    W(babble(F(700) - F(520), r, 280, 1.3, rate=6.0, active=0.9), 520, 0.02)
    P(slam(r), 634, 0.03); P(thunk(r), 640, 0.03)
    P(whoosh(0.35, r, 0.5, 400, 3000, 0.8, 0.1), 712, 0.04)
    P(heart(r), 730, 0.03); P(heart(r), 752, 0.03)
    P(scratch_stop(r), 782, 0.05)
    # screened out: two stamps and a low hit in the silence
    P(stamp(r), 826, 0.08, -0.2); P(stamp(r), 834, 0.075, 0.2); P(low_hit(r), 826, 0.05)
    # chest 4: calm, room settles, everyone turns
    W(murmur(F(960) - F(870), r), 870, 0.008)
    P(sparkle(r, 0.6), 966, 0.03); P(whoosh(0.9, r, 0.25, 300, 1500, 0.8, 0.3), 880, 0.025)
    P(whoosh(0.4, r, 0.4, 500, 2500, 0.8, 0.1), 1115, 0.03)
    for i, fr in enumerate((1120, 1124, 1129, 1133)): P(puff(r, 0.3), fr, 0.012, -0.3 + 0.2 * i)
    P(ding(r, 0.6), 1132, 0.035); P(sparkle(r, 0.5), 1134, 0.025)
    P(pen_scratch(r, 1.0), 1165, 0.04)
    # blackboard
    P(whoosh(0.5, r, 0.4, 300, 2000, 0.8, 0.15), 1190, 0.03)
    for fr in (1198, 1206, 1214): P(chalk(r), fr, 0.04)
    for fr in (1270, 1278, 1286, 1294): P(chalk(r), fr, 0.04)
    P(ding(r, 0.5), 1300, 0.02)
    # crane over the circle, end card
    P(whoosh(1.4, r, 0.2, 250, 1400, 0.8, 0.4), 1345, 0.04); P(whoosh(1.2, r, 0.2, 300, 1600, 0.8, 0.3), 1480, 0.035)
    P(sparkle(r, 0.7), 1510, 0.035); P(thunk(r), 1590, 0.03); P(sparkle(r, 0.6), 1592, 0.03)
    return fades(out, 0.005, 0.3)

if __name__ == "__main__":
    voice, outdir = sys.argv[1], sys.argv[2]
    N = voice_len(voice)
    m = music(N); s = sfx(N)
    write_wav(f"{outdir}/music.wav", m / max(1e-9, np.abs(m).max()) * 0.5)
    write_wav(f"{outdir}/sfx.wav", s / max(1e-9, np.abs(s).max()) * 0.5)
    print("stems written", N / SR, "s")
