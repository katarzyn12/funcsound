import numpy as np


def compute_spectrum(signal, sr=44100):
    signal = np.asarray(signal, dtype=float)
    window = np.hanning(len(signal))
    mag = np.abs(np.fft.rfft(signal * window)) / len(signal) * 2
    freqs = np.fft.rfftfreq(len(signal), 1.0 / sr)
    return freqs, mag


def plot_spectrum(signal, sr=44100, fmax=5000, path=None):
    import matplotlib.pyplot as plt
    freqs, mag = compute_spectrum(signal, sr)
    mask = freqs <= fmax
    plt.figure(figsize=(9, 4))
    plt.plot(freqs[mask], mag[mask])
    plt.xlabel("Частота, Гц")
    plt.ylabel("Амплітуда")
    plt.title("FFT-спектр")
    plt.grid(True)
    plt.tight_layout()
    if path:
        plt.savefig(path)
        plt.close()
    else:
        plt.show()
