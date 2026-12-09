import numpy as np
from scipy.io import wavfile


def write_wav(path, signal, sr=44100):
    signal = np.asarray(signal, dtype=float)
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal / peak
    wavfile.write(path, sr, (signal * 32767).astype(np.int16))
