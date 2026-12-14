"""Add integer harmonics of a wavetable tone."""

import numpy as np

from .checks import _frame_count, _require_curve, _require_int, _require_real
from .types import Curve
from .waveform import curve_to_waveform


def harmonic_waveform(curve, freq=440.0, amps=(1.0, 0.5, 0.25), duration=2.0, sr=44100):
    """Sum wavetable tones at integer multiples of ``freq``.

    Harmonics at or above the Nyquist frequency are omitted. The sum is
    peak-normalized.

    Parameters
    ----------
    curve : Curve
        Wavetable source.
    freq : float, optional
        Fundamental frequency in hertz.
    amps : tuple of float, optional
        Amplitude of harmonic 1, 2, 3, and so on.
    duration : float, optional
        Length in seconds.
    sr : int, optional
        Sample rate in hertz.

    Returns
    -------
    numpy.ndarray
        Peak-normalized harmonic sum.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If amplitudes are empty, the fundamental is not below Nyquist, or
        the render length is below one frame.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, -1.0])
    >>> signal = harmonic_waveform(curve, freq=100.0, amps=(1.0, 0.5), duration=0.01, sr=2000)
    >>> len(signal)
    20
    """
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    freq = _require_real(freq, 'freq', minimum=0.0, exclusive_min=True)
    duration = _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
    sr = _require_int(sr, 'sr', minimum=2)
    if isinstance(amps, (str, bytes)) or not isinstance(amps, (list, tuple)):
        raise TypeError('amps must be a non-empty list or tuple')
    if len(amps) == 0:
        raise ValueError('amps must not be empty')
    amplitudes = tuple(_require_real(item, 'amplitude') for item in amps)
    if freq >= sr / 2.0:
        raise ValueError('freq must be below the Nyquist frequency')
    frames = _frame_count(duration, sr)
    out = np.zeros(frames)
    for index, amplitude in enumerate(amplitudes, start=1):
        partial = freq * index
        if partial >= sr / 2.0:
            break
        out += amplitude * curve_to_waveform(curve, partial, duration, sr)
    peak = np.max(np.abs(out))
    return out / peak if peak > 0 else out
