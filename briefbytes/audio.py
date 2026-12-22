#!/usr/bin/env python3
"""Music + effects + voice for a Brief Bytes reel. Usage: python briefbytes/audio.py work/<name>"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
SR = 48000; W = sys.argv[1]; M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio", "masters")
P = json.load(open(f"{W}/plan.json")); N = int(P["total"] / 30 * SR); rng = np.random.default_rng(7)
def fit(a): a = a[:N]; return np.pad(a, (0, N - len(a)))
vo, sr = sf.read(f"{W}/vo.wav", always_2d=True); vo = fit(vo.mean(1)); assert sr == SR
sfx = np.zeros(N); mus = np.zeros(N)
def put(b, a, t, g=1.0):
    i = int(max(0, t) * SR); a = a[:max(0, N - i)]; b[i:i + len(a)] += a * g
def m(n):
    a, r = sf.read(os.path.join(M, n + ".wav"), always_2d=True); a = a.mean(1)
    return resample_poly(a, SR, r) if r != SR else a
T = lambda n: np.arange(int(n * SR)) / SR
kick = np.sin(2 * np.pi * (48 * T(.22) + 9 * (1 - np.exp(-T(.22) * 34)))) * np.exp(-T(.22) * 15)
hat = np.diff(rng.normal(size=int(.05 * SR) + 1)) * np.exp(-T(.05) * 90) * .25
def pluck(f, d=.26): t = T(d); return (np.sin(2*np.pi*f*t) + .4*np.sin(4*np.pi*f*t) * np.exp(-t*20)) * np.exp(-t * 11) * np.minimum(1, t * 400)
beat = 60 / 112; roots = [45, 45, 41, 43]; t = 0; k = 0
while t < N / SR:
    root = 440 * 2 ** ((roots[(k // 8) % 4] - 69) / 12)
    if k % 2 == 0: put(mus, kick, t, .8)
    put(mus, hat, t + beat / 2, .7)
    if k % 4 in (0, 3): put(mus, pluck(root, .3), t, .6)
    put(mus, pluck(root * 4 * [1, 1.5, 1.2, 1.5][k % 4]), t + (beat / 2 if k % 2 else 0), .16)
    t += beat; k += 1
L = P["lines"]
for i, l in enumerate(L):
    a, b = l["a"] / 30, l["b"] / 30
    if l.get("card"): put(sfx, m("whoosh_short_0%d" % (i % 4 + 1)), a - .22, .55)
    if l.get("verdict"):
        q = L[i - 1]["b"] / 30
        for j, x in enumerate(np.arange(q + .08, a - .1, .25)): put(sfx, m("clock_tick_0%d" % (j % 4 + 1)), x, .8)
        put(sfx, m("stamp_0%d" % (i % 3 + 1)), a + .06, .9)
        put(sfx, m({"delete": "paper_slap_01", "galat": "paper_slap_01", "trap": "record_scratch_01"}.get(l["verdict"], "ding_01")), a + (.42 if l["verdict"] in ("save", "sahi", "ans") else .02), .45)
        if L[i]["b"] / 30 - q > 0: mus[int(q * SR):int(a * SR)] *= .25  # music drops while you think
    if l.get("end"): put(sfx, m("sparkle_01"), a, .4)
env = np.convolve(np.abs(vo), np.ones(4800) / 4800, "same"); duck = 1 - .62 * np.clip(env / (env.max() * .25 + 1e-9), 0, 1)
r = lambda a: a / (np.sqrt(np.mean(a[np.abs(a) > 1e-4] ** 2)) + 1e-9)
mix = r(vo) * .16 + r(mus) * .055 * duck + sfx * .5
sf.write(f"{W}/mix.wav", np.tanh(mix * 1.2) / 1.2, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/mix.wav", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000", "-ac", "2", f"{W}/audio.wav"], check=True)
