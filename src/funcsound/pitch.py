"""Glide a sine oscillator along the vertical shape of a curve."""

import numpy as np

from .checks import (
    _frame_count,
    _require_curve,
    _require_int,
    _require_real,
    check_bounds,
)
from .types import Curve


@check_bounds('f_min', 'f_max')
def curve_to_pitch_sweep(curve, f_min=200.0, f_max=2000.0, duration=4.0, sr=44100):
    """Render a curve as a changing pitch.

    The sample values are scaled to ``[f_min, f_max]`` and integrated into
    the phase of a sine wave.

    Parameters
    ----------
    curve : Curve
        Shape that controls pitch. The ``x`` axis is ignored.
    f_min : float, optional
        Lowest frequency in hertz.
    f_max : float, optional
        Highest frequency in hertz.
    duration : float, optional
        Length of the rendered signal in seconds.
    sr : int, optional
        Sample rate in hertz.

    Returns
    -------
    numpy.ndarray
        A one-dimensional sine sweep.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the frequency bounds are unordered, leave the Nyquist range, or
        do not produce at least one frame.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0], [0.0, 1.0])
    >>> signal = curve_to_pitch_sweep(curve, duration=0.01, sr=8000)
    >>> len(signal)
    80
    """
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    f_min = _require_real(f_min, 'f_min', minimum=0.0, exclusive_min=True)
    f_max = _require_real(f_max, 'f_max', minimum=0.0, exclusive_min=True)
    if f_min >= f_max:
        raise ValueError('f_min must be less than f_max')
    duration = _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
    sr = _require_int(sr, 'sr', minimum=2)
    if f_max >= sr / 2.0:
        raise ValueError('f_max must be below the Nyquist frequency')
    frames = _frame_count(duration, sr)
    y = np.interp(
        np.linspace(0.0, 1.0, frames),
        np.linspace(0.0, 1.0, len(curve.y)),
        curve.y,
    )
    span = float(y.max() - y.min())
    y = (y - y.min()) / (span if span > 0 else 1.0)
    freq = f_min + y * (f_max - f_min)
    phase = 2.0 * np.pi * np.cumsum(freq) / sr
    return np.sin(phase)
