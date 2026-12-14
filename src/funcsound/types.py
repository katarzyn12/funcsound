"""Value types shared by sampling, audio, and music modules."""

from dataclasses import dataclass

import numpy as np

from .checks import _as_1d_float, _require_int, _require_real


@dataclass
class Curve:
    """A sampled univariate series.

    Parameters
    ----------
    x : array-like
        Sample positions. Must be finite and the same length as ``y``.
    y : array-like
        Sample values. Must be finite and contain at least two points.

    Raises
    ------
    TypeError
        If ``x`` or ``y`` is not numeric.
    ValueError
        If the arrays differ in length, are not one-dimensional, or contain
        fewer than two finite numbers.

    Examples
    --------
    >>> curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, 0.0])
    >>> int(curve.x[-1])
    2
    """

    x: np.ndarray
    y: np.ndarray

    def __post_init__(self):
        """Coerce both axes to float arrays and reject invalid samples.

        Examples
        --------
        >>> curve = Curve((0, 1), (2, 3))
        >>> float(curve.y[0])
        2.0
        """
        self.x = _as_1d_float(self.x, 'x')
        self.y = _as_1d_float(self.y, 'y')
        if len(self.x) != len(self.y):
            raise ValueError('x and y must have the same length')
        if len(self.x) < 2:
            raise ValueError('a curve needs at least 2 samples')


@dataclass
class Note:
    """One MIDI note on a timeline.

    Parameters
    ----------
    pitch : int
        MIDI note number from 0 to 127. Middle C is 60.
    start : float
        Onset in seconds, measured from the start of the phrase.
    duration : float
        Length in seconds. Must be greater than zero.
    velocity : int, optional
        Loudness from 0 to 127.

    Raises
    ------
    TypeError
        If ``pitch`` or ``velocity`` is not an int, or if time is not real.
    ValueError
        If pitch, velocity, start, or duration is outside its range.

    Examples
    --------
    >>> note = Note(60, 0.0, 0.25)
    >>> note.pitch
    60
    """

    pitch: int
    start: float
    duration: float
    velocity: int = 90

    def __post_init__(self):
        """Check MIDI pitch, timing, and velocity.

        Examples
        --------
        >>> note = Note(67, 0.5, 0.25, velocity=100)
        >>> note.velocity
        100
        """
        self.pitch = _require_int(self.pitch, 'pitch', minimum=0, maximum=127)
        self.start = _require_real(self.start, 'start', minimum=0.0)
        self.duration = _require_real(
            self.duration, 'duration', minimum=0.0, exclusive_min=True,
        )
        self.velocity = _require_int(
            self.velocity, 'velocity', minimum=0, maximum=127,
        )
