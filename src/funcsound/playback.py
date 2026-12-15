"""Optional live playback through sounddevice."""

import numpy as np

from .checks import _as_1d_float, _require_int


def play(signal, sr=44100, blocking=True):
    """Play a mono signal on the default output device.

    Parameters
    ----------
    signal : array-like
        Finite one-dimensional samples.
    sr : int, optional
        Sample rate in hertz.
    blocking : bool, optional
        When True, return only after playback finishes.

    Returns
    -------
    None

    Raises
    ------
    TypeError
        If ``signal`` is not numeric or ``blocking`` is not a bool.
    ValueError
        If the signal is empty or not finite.
    ImportError
        If the optional ``sounddevice`` package is not installed.

    Examples
    --------
    Playback needs an audio device and the optional ``sounddevice``
    package, so this example is skipped by the test run:

    >>> play([0.0, 0.2, 0.0, -0.2], sr=8000)  # doctest: +SKIP
    """
    signal = _as_1d_float(signal, 'signal')
    sr = _require_int(sr, 'sr', minimum=1)
    if not isinstance(blocking, bool):
        raise TypeError('blocking must be a bool')
    try:
        import sounddevice as sd
    except ImportError as exc:
        raise ImportError(
            'Install playback support with: python -m pip install sounddevice',
        ) from exc
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal / peak
    sd.play(signal.astype(np.float32), sr)
    if blocking:
        sd.wait()
