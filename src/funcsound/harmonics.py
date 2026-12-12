import numpy as np
from .types import Curve
from .waveform import curve_to_waveform


def harmonic_waveform(curve: Curve, freq=440.0, amps=(1.0, 0.5, 0.25),
                      duration=2.0, sr=44100):
    out = np.zeros(int(duration * sr))
    for k, a in enumerate(amps, start=1):
        if freq * k >= sr / 2:
            break
        out += a * curve_to_waveform(curve, freq * k, duration, sr)
    peak = np.max(np.abs(out))
    return out / peak if peak > 0 else out
