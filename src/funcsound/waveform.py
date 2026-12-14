"""Use one period of a curve as a wavetable oscillator."""

import numpy as np

from .checks import _frame_count, _require_curve, _require_int, _require_real
from .types import Curve


def curve_to_waveform(curve, freq=440.0, duration=2.0, sr=44100):
    """Repeat a curve as the shape of a periodic tone.

    The curve is centered and peak-normalized, then read once per cycle of
    ``freq``.

    Parameters
    ----------
    curve : Curve
        Wavetable source. The ``x`` axis is ignored.
    freq : float, optional
        Fundamental frequency in hertz.
    duration : float, optional
        Length of the rendered signal in seconds.
    sr : int, optional
        Sample rate in hertz.

    Returns
    -------
    numpy.ndarray
        A one-dimensional signal in the range [-1, 1].

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the frequency is not below the Nyquist rate, or if the requested
        length is shorter than one frame.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, 0.0])
    >>> signal = curve_to_waveform(curve, freq=100.0, duration=0.01, sr=1000)
    >>> len(signal)
    10
    """
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    freq = _require_real(freq, 'freq', minimum=0.0, exclusive_min=True)
    duration = _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
    sr = _require_int(sr, 'sr', minimum=2)
    if freq >= sr / 2.0:
        raise ValueError('freq must be below the Nyquist frequency')
    frames = _frame_count(duration, sr)
    y = np.asarray(curve.y, dtype=float)
    y = y - y.mean()
    peak = np.max(np.abs(y))
    y = y / (peak if peak > 0 else 1.0)
    phase = (np.arange(frames) / sr * freq) % 1.0
    return np.interp(phase, np.linspace(0.0, 1.0, len(y)), y)
