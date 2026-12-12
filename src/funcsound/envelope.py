import numpy as np


def adsr(n, sr=44100, attack=0.05, decay=0.1, sustain=0.7, release=0.2):
    a = int(attack * sr)
    d = int(decay * sr)
    r = int(release * sr)
    total = a + d + r
    if total > n:
        k = n / total
        a, d, r = int(a * k), int(d * k), int(r * k)
    s = n - a - d - r
    return np.concatenate([
        np.linspace(0.0, 1.0, a, endpoint=False),
        np.linspace(1.0, sustain, d, endpoint=False),
        np.full(s, sustain),
        np.linspace(sustain, 0.0, r),
    ])


def apply_adsr(signal, sr=44100, **kwargs):
    signal = np.asarray(signal, dtype=float)
    return signal * adsr(len(signal), sr, **kwargs)
