import numpy as np
from .types import Curve


def curve_to_waveform(curve: Curve, freq=440.0, duration=2.0, sr=44100):
    y = curve.y - curve.y.mean()
    peak = np.max(np.abs(y))
    y = y / (peak if peak > 0 else 1.0)
    t = np.arange(int(duration * sr)) / sr
    phase = (t * freq) % 1.0
    return np.interp(phase, np.linspace(0, 1, len(y)), y)
