import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter, resample_poly, fftconvolve
DUR = 28; SR = 44100; TAU = 2 * np.pi; N_SAMPLES = int(round(DUR * SR)); rng = np.random.default_rng(7)
span = lambda d: np.arange(int(round(d * SR))) / SR
def filt(x, fc, btype='low'): return lfilter(*butter(2, np.array(fc) / (.5 * SR), btype=btype), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def bus(): return np.zeros((2, N_SAMPLES))
def put(b, x, t0, g=1, pan=.5):
    i = max(0, int(round(t0 * SR))); n = max(0, min(len(x), N_SAMPLES - i))
    if n: b[0, i:i+n] += x[:n] * g * (1 - pan) * 2; b[1, i:i+n] += x[:n] * g * pan * 2
def boom(d=1): t = span(d); return np.sin(TAU * (45 * t + 9 * (1 - np.exp(-18 * t)))) * np.exp(-5 * t) + filt(rng.normal(size=len(t)), 900) * np.exp(-22 * t) * .8
def whoosh(d): t = span(d); return filt(rng.normal(size=len(t)), (500, 3500), 'band') * np.sin(np.pi * t / d) ** 3
def pluck(m, d=.5): t = span(d); return (np.sin(TAU * hz(m) * t) + .35 * np.sin(TAU * 2 * hz(m) * t)) * np.exp(-8 * t)
def pad(ms, d): t = span(d); return filt(sum(np.sin(TAU * hz(m) * t + .6 * np.sin(TAU * hz(m) * 1.003 * t)) for m in ms), 1400) * np.clip(np.minimum(t / .3, (d - t) / .4), 0, 1)
kick = lambda: (lambda t: np.sin(TAU * (48 * t + 5 * (1 - np.exp(-30 * t)))) * np.exp(-9 * t))(span(.4))
hat = lambda: (lambda t: filt(rng.normal(size=len(t)), 7000, 'high') * np.exp(-60 * t))(span(.09))
VOICE = [.15, 2.25, 4.2, 7.9, 10.4, 13.2, 16, 20.7, 23]
HITS = [(.5, .8), (2.85, 1), (5.88, .7), (10.75, .8), (13.55, .8), (16.35, .8), (21.15, 1.1)]
SWISH = [(2.5, .4), (4, .5), (7.55, .6), (8.1, .9), (10.4, .4), (13.2, .4), (16, .4), (20.7, .4), (22.5, .6)]
CH = [[45, 57, 60, 64], [41, 53, 57, 60], [48, 55, 60, 64], [43, 55, 59, 62]]
mus, fx, vo = bus(), bus(), bus(); B = 60 / 112
put(mus, pad([33, 45, 52, 57], 8.2), 0, .06); put(mus, pad([48, 60, 64, 67, 72], 5.35), 22.65, .055)
for k in range(int(14.4 / B)):
    t0 = 8.1 + k * B; c = CH[k // 4 % 4]
    if t0 > 20.3: break
    put(mus, kick(), t0, .45); put(mus, hat(), t0 + B / 2, .16, .6); put(mus, pluck(c[0], .4), t0, .2)
    if k % 4 == 0: put(mus, pad(c[1:], 4 * B), t0, .045)
    for j in range(2): put(mus, pluck(c[1 + (k * 2 + j) % 3] + 12, .35), t0 + j * B / 2, .09, .3 + .4 * j)
for k in range(8): put(mus, pluck(57, .15), .5 + k * .45, .07)
for k, m in enumerate([60, 64, 67, 72, 76]): put(mus, pluck(m + 12, 1), 23 + k * .09, .13, .3 + .1 * k)
for t0, g in HITS: put(fx, boom(), t0, .5 * g)
for t0, d in SWISH: put(fx, whoosh(d), t0, .5)
for t0 in (12.05, 14.85, 17.65):
    for j, m in enumerate((76, 83)): put(fx, pluck(m, .5), t0 + j * .09, .2)
for i, t0 in enumerate(VOICE):
    sr, x = wavfile.read(f'build/v{i}.wav'); x = resample_poly(x / 32768, 147, 80); put(vo, filt(x, 80, 'high') / np.abs(x).max(), t0, .8)
env = fftconvolve(np.abs(vo[0]), np.hanning(int(.3 * SR)), 'same'); duck = 1 - .5 * np.clip(env / env.max() * 4, 0, 1)
mix = np.tanh((vo + (mus * 1.1 + fx * .8) * duck) * 1.35); mix *= np.clip((DUR - np.arange(N_SAMPLES) / SR) / .6, 0, 1)
peak = float(np.max(np.abs(mix)))
assert np.isfinite(peak) and peak > 1e-3 and mix.shape == (2, N_SAMPLES)
wavfile.write('build/audio.wav', SR, (mix.T / max(peak, 1) * .88 * 32767).astype(np.int16))
