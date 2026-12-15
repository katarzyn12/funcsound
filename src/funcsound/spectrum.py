"""Magnitude spectra of rendered signals."""

import numpy as np

from .checks import (
    _as_1d_float,
    _output_path,
    _require_int,
    _require_parent,
    _require_path,
    _require_real,
)


def compute_spectrum(signal, sr=44100):
    """Estimate a single-sided magnitude spectrum with a Hann window.

    Parameters
    ----------
    signal : array-like
        Finite one-dimensional samples. At least two samples are required.
    sr : int, optional
        Sample rate in hertz.

    Returns
    -------
    tuple of numpy.ndarray
        Frequencies in hertz and the matching magnitudes.

    Raises
    ------
    TypeError
        If ``signal`` is not numeric or ``sr`` is not an int.
    ValueError
        If the signal is empty, not finite, or shorter than two samples.

    Examples
    --------
    >>> import numpy as np
    >>> t = np.arange(200) / 200
    >>> freqs, mag = compute_spectrum(np.sin(2 * np.pi * 10 * t), sr=200)
    >>> int(round(freqs[int(np.argmax(mag))]))
    10
    """
    signal = _as_1d_float(signal, 'signal')
    if signal.size < 2:
        raise ValueError('signal must contain at least 2 samples')
    sr = _require_int(sr, 'sr', minimum=2)
    window = np.hanning(len(signal))
    magnitude = np.abs(np.fft.rfft(signal * window)) / len(signal) * 2.0
    freqs = np.fft.rfftfreq(len(signal), 1.0 / sr)
    return freqs, magnitude


def plot_spectrum(signal, sr=44100, fmax=5000, path=None):
    """Plot a magnitude spectrum up to ``fmax`` hertz.

    Parameters
    ----------
    signal : array-like
        Finite one-dimensional samples.
    sr : int, optional
        Sample rate in hertz.
    fmax : float, optional
        Highest frequency drawn on the horizontal axis.
    path : str or pathlib.Path or None, optional
        File to save. A relative path is saved in ``examples/output``.
        When omitted, the figure is shown instead.

    Returns
    -------
    tuple of numpy.ndarray
        The frequencies and magnitudes that were plotted.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the signal or ``fmax`` is invalid, or the path does not end in
        ``.png``.
    FileNotFoundError
        If a save path is given and its directory does not exist.

    Examples
    --------
    >>> import os, tempfile
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = os.path.join(folder, 'spectrum.png')
    ...     freqs, magnitude = plot_spectrum(
    ...         [0.0, 1.0, 0.0, -1.0], sr=8000, fmax=2000, path=target)
    ...     exists = os.path.exists(target)
    >>> exists
    True
    """
    import matplotlib.pyplot as plt

    sr = _require_int(sr, 'sr', minimum=2)
    fmax = _require_real(fmax, 'fmax', minimum=0.0, exclusive_min=True)
    if path is not None:
        path = str(_output_path(_require_path(path, 'path')))
        if not path.lower().endswith('.png'):
            raise ValueError('path must end with .png')
        _require_parent(path)
    freqs, magnitude = compute_spectrum(signal, sr)
    mask = freqs <= fmax
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(freqs[mask], magnitude[mask])
    ax.set_xlabel('Frequency, Hz')
    ax.set_ylabel('Amplitude')
    ax.set_title('FFT spectrum')
    ax.grid(True)
    fig.tight_layout()
    if path:
        fig.savefig(path)
        plt.close(fig)
    else:
        plt.show()
    return freqs, magnitude
