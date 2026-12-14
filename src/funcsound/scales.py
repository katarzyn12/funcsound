"""Named pitch collections and the Scale type."""

from .checks import _require_int, _require_text

SCALES = {
    'major': [0, 2, 4, 5, 7, 9, 11],
    'minor': [0, 2, 3, 5, 7, 8, 10],
    'pentatonic': [0, 2, 4, 7, 9],
    'chromatic': list(range(12)),
}


class Scale:
    """A MIDI scale built from a root, a name, and a number of octaves.

    Parameters
    ----------
    name : str
        One of ``major``, ``minor``, ``pentatonic``, or ``chromatic``.
    root : int, optional
        MIDI number of the scale root.
    octaves : int, optional
        How many octaves to include. Must be at least 1.

    Raises
    ------
    TypeError
        If ``name``, ``root``, or ``octaves`` has the wrong type.
    ValueError
        If the name is unknown or a generated pitch falls outside 0..127.

    Examples
    --------
    >>> Scale('major', 60, 1).pitches()[:3]
    [60, 62, 64]
    """

    def __init__(self, name='major', root=60, octaves=2):
        """Store a validated scale description.

        Examples
        --------
        >>> Scale('minor').name
        'minor'
        """
        self.name = _require_text(name, 'scale')
        if self.name not in SCALES:
            known = ', '.join(sorted(SCALES))
            raise ValueError(f'unknown scale: {self.name}. Expected one of: {known}')
        self.root = _require_int(root, 'root', minimum=0, maximum=127)
        self.octaves = _require_int(octaves, 'octaves', minimum=1)

    def pitches(self):
        """Return every MIDI pitch in this scale.

        Returns
        -------
        list of int
            Pitches from the root upward, staying inside 0..127.

        Raises
        ------
        ValueError
            If the requested range leaves the MIDI pitch limits.

        Examples
        --------
        >>> Scale('pentatonic', 60, 1).pitches()
        [60, 62, 64, 67, 69]
        """
        steps = SCALES[self.name]
        pitches = [
            self.root + 12 * octave + step
            for octave in range(self.octaves)
            for step in steps
        ]
        if pitches[0] < 0 or pitches[-1] > 127:
            raise ValueError('scale pitches must stay inside MIDI 0..127')
        return pitches

    def __iter__(self):
        """Yield MIDI pitches from the root upward.

        Yields
        ------
        int
            One MIDI note number.

        Examples
        --------
        >>> list(Scale('major', 60, 1))[:3]
        [60, 62, 64]
        """
        yield from self.pitches()


def scale_pitches(root=60, scale='major', octaves=2):
    """List MIDI pitches for a named scale.

    Parameters
    ----------
    root : int, optional
        MIDI number of the scale root.
    scale : str, optional
        Scale name. See :data:`SCALES`.
    octaves : int, optional
        Number of octaves.

    Returns
    -------
    list of int
        Allowed MIDI pitches.

    Raises
    ------
    TypeError
        If an argument has the wrong type.
    ValueError
        If the scale name is unknown or the pitches leave 0..127.

    Examples
    --------
    >>> scale_pitches(60, 'major', 1)[:3]
    [60, 62, 64]
    """
    if not isinstance(scale, str):
        raise TypeError('scale must be a str')
    return Scale(name=scale, root=root, octaves=octaves).pitches()
