"""Write mono signals to 16-bit WAV files."""

from pathlib import Path

import numpy as np
from scipy.io import wavfile

from .checks import _as_1d_float, _output_path, _require_int, _require_parent, _require_path


def write_wav(path, signal, sr=44100):
    """Peak-normalize a signal and write it as 16-bit PCM.

    Parameters
    ----------
    path : str or pathlib.Path
        Destination path. A relative path is saved in ``examples/output``.
        An absolute path is used as given. The parent directory of an
        absolute path must already exist.
    signal : array-like
        Finite one-dimensional samples.
    sr : int, optional
        Sample rate in hertz.

    Returns
    -------
    str
        The path that was written.

    Raises
    ------
    TypeError
        If ``path`` or ``signal`` has the wrong type.
    ValueError
        If the signal is empty, not finite, or the path does not end in ``.wav``.
    FileNotFoundError
        If the parent directory does not exist.

    Examples
    --------
    >>> import os, tempfile
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = os.path.join(folder, 'tone.wav')
    ...     saved = write_wav(target, [0.0, 0.5, 0.0, -0.5], sr=8000)
    ...     size = os.path.getsize(saved)
    >>> size > 44
    True
    """
    path = str(_output_path(_require_path(path, 'path')))
    _require_parent(path)
    if not str(path).lower().endswith('.wav'):
        raise ValueError('path must end with .wav')
    signal = _as_1d_float(signal, 'signal')
    sr = _require_int(sr, 'sr', minimum=1)
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal / peak
    wavfile.write(path, sr, (signal * 32767).astype(np.int16))
    return str(Path(path))
