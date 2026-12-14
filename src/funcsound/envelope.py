"""ADSR amplitude envelopes."""

import numpy as np

from .checks import _as_1d_float, _require_int, _require_real


def adsr(n, sr=44100, attack=0.05, decay=0.1, sustain=0.7, release=0.2):
    """Build an attack-decay-sustain-release envelope.

    If the requested stages are longer than ``n`` frames, they are scaled
    down so the envelope still has length ``n``.

    Parameters
    ----------
    n : int
        Number of frames.
    sr : int, optional
        Sample rate used to convert seconds into frames.
    attack : float, optional
        Attack time in seconds.
    decay : float, optional
        Decay time in seconds.
    sustain : float, optional
        Sustain level from 0 to 1.
    release : float, optional
        Release time in seconds.

    Returns
    -------
    numpy.ndarray
        Envelope values of length ``n``.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If a time is negative, ``n`` is below 1, or sustain is outside [0, 1].

    Examples
    --------
    >>> envelope = adsr(100, sr=100, attack=0.1, decay=0.1, sustain=0.5, release=0.1)
    >>> len(envelope)
    100
    """
    n = _require_int(n, 'n', minimum=1)
    sr = _require_int(sr, 'sr', minimum=1)
    attack = _require_real(attack, 'attack', minimum=0.0)
    decay = _require_real(decay, 'decay', minimum=0.0)
    sustain = _require_real(sustain, 'sustain', minimum=0.0, maximum=1.0)
    release = _require_real(release, 'release', minimum=0.0)
    attack_frames = int(attack * sr)
    decay_frames = int(decay * sr)
    release_frames = int(release * sr)
    total = attack_frames + decay_frames + release_frames
    if total > n:
        scale = n / total
        attack_frames = int(attack_frames * scale)
        decay_frames = int(decay_frames * scale)
        release_frames = int(release_frames * scale)
    sustain_frames = n - attack_frames - decay_frames - release_frames
    return np.concatenate([
        np.linspace(0.0, 1.0, attack_frames, endpoint=False),
        np.linspace(1.0, sustain, decay_frames, endpoint=False),
        np.full(sustain_frames, sustain),
        np.linspace(sustain, 0.0, release_frames),
    ])


def apply_adsr(signal, sr=44100, **kwargs):
    """Multiply a signal by an ADSR envelope of the same length.

    Parameters
    ----------
    signal : array-like
        One-dimensional finite samples.
    sr : int, optional
        Sample rate forwarded to :func:`adsr`.
    **kwargs
        ``attack``, ``decay``, ``sustain``, and ``release`` in seconds.

    Returns
    -------
    numpy.ndarray
        Shaped signal.

    Raises
    ------
    TypeError
        If ``signal`` is not numeric or a keyword has the wrong type.
    ValueError
        If ``signal`` is empty or an envelope parameter is out of range.

    Examples
    --------
    >>> shaped = apply_adsr([0.0, 1.0, 1.0, 1.0], sr=10, attack=0.1, decay=0.0, sustain=1.0, release=0.1)
    >>> len(shaped)
    4
    """
    signal = _as_1d_float(signal, 'signal')
    sr = _require_int(sr, 'sr', minimum=1)
    return signal * adsr(len(signal), sr, **kwargs)
