import numpy as np
from .types import Curve


def curve_to_pitch_sweep(curve: Curve, f_min=200.0, f_max=2000.0,
                         duration=4.0, sr=44100):
    n = int(duration * sr)
    y = np.interp(np.linspace(0, 1, n),
                  np.linspace(0, 1, len(curve.y)), curve.y)
    span = y.max() - y.min()
    y = (y - y.min()) / (span if span > 0 else 1.0)
    freq = f_min + y * (f_max - f_min)
    phase = 2 * np.pi * np.cumsum(freq) / sr
    return np.sin(phase)
