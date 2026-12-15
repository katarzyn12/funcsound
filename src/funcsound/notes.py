"""Quantize a curve into notes on a scale."""

import numpy as np

from .checks import _require_curve, _require_int, _require_real
from .scales import scale_pitches
from .types import Curve, Note


def iter_notes(curve, n_notes=16, root=60, scale='major', octaves=2, note_len=0.25):
    """Yield notes whose pitches follow the shape of a curve.

    Parameters
    ----------
    curve : Curve
        Source series. Values are scaled across the chosen scale.
    n_notes : int, optional
        How many notes to emit.
    root : int, optional
        MIDI root forwarded to :func:`scale_pitches`.
    scale : str, optional
        Scale name.
    octaves : int, optional
        Number of octaves.
    note_len : float, optional
        Length of each note in seconds. Notes are placed back to back.

    Returns
    -------
    iterator of Note
        Lazily produced notes in time order. The arguments are validated
        when this function is called, not on first iteration.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the note count, scale, or duration is invalid.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0], [0.0, 1.0])
    >>> notes = list(iter_notes(curve, n_notes=2, scale='major', octaves=1, note_len=0.5))
    >>> [note.pitch for note in notes]
    [60, 71]

    Invalid arguments are rejected immediately:

    >>> iter_notes(curve, n_notes=0)
    Traceback (most recent call last):
        ...
    ValueError: n_notes must be >= 1
    """
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    n_notes = _require_int(n_notes, 'n_notes', minimum=1)
    note_len = _require_real(note_len, 'note_len', minimum=0.0, exclusive_min=True)
    pitches = scale_pitches(root, scale, octaves)
    positions = np.linspace(0, len(curve.y) - 1, n_notes).astype(int)
    y = curve.y[positions]
    span = float(y.max() - y.min())
    y = (y - y.min()) / (span if span > 0 else 1.0)
    last = len(pitches) - 1
    degrees = np.clip(np.round(y * last), 0, last).astype(int)
    return _emit_notes(degrees, pitches, note_len)


def _emit_notes(degrees, pitches, note_len):
    """Yield back-to-back notes for the given scale degrees."""
    for index, degree in enumerate(degrees):
        yield Note(pitches[int(degree)], index * note_len, note_len)


def curve_to_notes(curve, n_notes=16, root=60, scale='major', octaves=2, note_len=0.25):
    """Map a curve to a list of scale notes.

    Parameters
    ----------
    curve : Curve
        Source series.
    n_notes : int, optional
        Number of notes.
    root : int, optional
        MIDI root of the scale.
    scale : str, optional
        Scale name.
    octaves : int, optional
        Number of octaves.
    note_len : float, optional
        Duration of every note in seconds.

    Returns
    -------
    list of Note
        Notes in start-time order.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the note count, scale, or duration is invalid.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0, 2.0], [0.0, 0.5, 1.0])
    >>> notes = curve_to_notes(curve, n_notes=3, scale='chromatic', octaves=1, note_len=0.25)
    >>> len(notes)
    3
    """
    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    _require_int(n_notes, 'n_notes', minimum=1)
    _require_real(note_len, 'note_len', minimum=0.0, exclusive_min=True)
    return list(iter_notes(curve, n_notes, root, scale, octaves, note_len))
