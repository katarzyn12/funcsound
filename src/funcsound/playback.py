import numpy as np


def play(signal, sr=44100, blocking=True):
    try:
        import sounddevice as sd
    except ImportError as e:
        raise ImportError(
            "Для програвання встановіть: pip install sounddevice") from e
    signal = np.asarray(signal, dtype=float)
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal / peak
    sd.play(signal.astype(np.float32), sr)
    if blocking:
        sd.wait()
