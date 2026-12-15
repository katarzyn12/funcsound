"""Object facade over the functional sonification pipeline."""

from .analysis import load_series, rolling_mean, series_to_curve, summarize_series
from .checks import _require_curve, _require_int, _require_real, _require_text
from .envelope import apply_adsr
from .harmonics import harmonic_waveform
from .midi_io import write_midi
from .notes import curve_to_notes
from .pitch import curve_to_pitch_sweep
from .sampling import sample_function
from .spectrum import compute_spectrum
from .types import Curve, Note
from .wav_io import write_wav
from .waveform import curve_to_waveform


class Sonifier:
    """Render curves and tables at one fixed sample rate.

    The numeric work stays in functions. This class only checks its own
    arguments and forwards them, so a notebook can keep one sample rate
    for every file it writes.

    Parameters
    ----------
    sample_rate : int, optional
        Sample rate in hertz for waveforms, sweeps, and WAV files.

    Raises
    ------
    TypeError
        If ``sample_rate`` is not an int.
    ValueError
        If ``sample_rate`` is below 2.

    Examples
    --------
    >>> engine = Sonifier(sample_rate=8000)
    >>> curve = engine.sample('x', 0, 1, 5)
    >>> len(engine.waveform(curve, freq=100.0, duration=0.01))
    80
    """

    def __init__(self, sample_rate=44100):
        """Store a validated sample rate.

        Examples
        --------
        >>> Sonifier(8000).sample_rate
        8000
        """
        self.sample_rate = _require_int(sample_rate, 'sample_rate', minimum=2)

    def sample(self, expr, x_min, x_max, n=1000):
        """Sample a formula.

        Parameters
        ----------
        expr : str
            Expression in ``x``.
        x_min : float
            Left endpoint.
        x_max : float
            Right endpoint.
        n : int, optional
            Number of samples.

        Returns
        -------
        Curve

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the formula or the interval is invalid.

        Examples
        --------
        >>> float(Sonifier().sample('x', 0, 1, 2).y[-1])
        1.0
        """
        if not isinstance(expr, str) or not expr.strip():
            raise ValueError('expr must be a non-empty string')
        _require_real(x_min, 'x_min')
        _require_real(x_max, 'x_max')
        if float(x_min) >= float(x_max):
            raise ValueError('x_min must be less than x_max')
        _require_int(n, 'n', minimum=2)
        return sample_function(expr, x_min, x_max, n)

    def from_frame(self, frame, value_column, x_column=None):
        """Convert a DataFrame column into a Curve.

        Parameters
        ----------
        frame : pandas.DataFrame
            Source table.
        value_column : str
            Numeric column.
        x_column : str or None, optional
            Numeric or datetime column.

        Returns
        -------
        Curve

        Raises
        ------
        TypeError
            If ``frame`` is not a DataFrame or a column name is not text.
        ValueError
            If the table cannot be sampled.

        Examples
        --------
        >>> import pandas as pd
        >>> frame = pd.DataFrame({'v': [1.0, 2.0, 3.0]})
        >>> int(Sonifier().from_frame(frame, 'v').y[-1])
        3
        """
        if x_column is not None:
            _require_text(x_column, 'x_column')
        _require_text(value_column, 'value_column')
        return series_to_curve(frame, value_column, x_column)

    def from_csv(self, path, value_column, x_column=None):
        """Load a CSV column as a Curve.

        Parameters
        ----------
        path : str or pathlib.Path
            CSV file.
        value_column : str
            Numeric column.
        x_column : str or None, optional
            Numeric or datetime column.

        Returns
        -------
        Curve

        Raises
        ------
        TypeError
            If a name or the path has the wrong type.
        FileNotFoundError
            If the file does not exist.
        ValueError
            If the table cannot be sampled.

        Examples
        --------
        >>> import os, tempfile
        >>> import pandas as pd
        >>> with tempfile.TemporaryDirectory() as folder:
        ...     target = os.path.join(folder, 'series.csv')
        ...     pd.DataFrame({'v': [1.0, 2.0, 4.0]}).to_csv(target, index=False)
        ...     curve = Sonifier().from_csv(target, 'v')
        >>> len(curve.y)
        3
        """
        _require_text(value_column, 'value_column')
        if x_column is not None:
            _require_text(x_column, 'x_column')
        return load_series(path, value_column, x_column)

    def summarize(self, values):
        """Return descriptive statistics for a series.

        Parameters
        ----------
        values : array-like
            At least four finite numbers.

        Returns
        -------
        pandas.DataFrame

        Raises
        ------
        TypeError
            If ``values`` is not numeric.
        ValueError
            If fewer than four samples are given.

        Examples
        --------
        >>> float(Sonifier().summarize([1.0, 2.0, 3.0, 4.0]).loc[0, 'mean'])
        2.5
        """
        if values is None:
            raise ValueError('values must not be empty')
        return summarize_series(values)

    def smooth(self, values, window):
        """Return a trailing moving average.

        Parameters
        ----------
        values : array-like
            Finite samples.
        window : int
            Window length.

        Returns
        -------
        numpy.ndarray

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the window does not fit the series.

        Examples
        --------
        >>> Sonifier().smooth([1.0, 3.0], 2).tolist()
        [1.0, 2.0]
        """
        _require_int(window, 'window', minimum=1)
        return rolling_mean(values, window)

    def waveform(self, curve, freq=440.0, duration=2.0):
        """Render a curve as a wavetable tone.

        Parameters
        ----------
        curve : Curve
            Wavetable.
        freq : float, optional
            Frequency in hertz.
        duration : float, optional
            Length in seconds.

        Returns
        -------
        numpy.ndarray

        Raises
        ------
        TypeError
            If ``curve`` is not a Curve or a number has the wrong type.
        ValueError
            If the tone cannot be rendered at this sample rate.

        Examples
        --------
        >>> curve = Curve([0.0, 1.0], [0.0, 1.0])
        >>> len(Sonifier(1000).waveform(curve, freq=100.0, duration=0.01))
        10
        """
        if not isinstance(curve, Curve):
            raise TypeError('curve must be a Curve')
        _require_curve(curve)
        _require_real(freq, 'freq', minimum=0.0, exclusive_min=True)
        _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
        return curve_to_waveform(curve, freq, duration, self.sample_rate)

    def sweep(self, curve, f_min=200.0, f_max=2000.0, duration=4.0):
        """Render a curve as a pitch glide.

        Parameters
        ----------
        curve : Curve
            Pitch shape.
        f_min : float, optional
            Lowest frequency in hertz.
        f_max : float, optional
            Highest frequency in hertz.
        duration : float, optional
            Length in seconds.

        Returns
        -------
        numpy.ndarray

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the frequency bounds are invalid for this sample rate.

        Examples
        --------
        >>> curve = Curve([0.0, 1.0], [0.0, 1.0])
        >>> len(Sonifier(8000).sweep(curve, duration=0.01))
        80
        """
        if not isinstance(curve, Curve):
            raise TypeError('curve must be a Curve')
        _require_curve(curve)
        _require_real(f_min, 'f_min', minimum=0.0, exclusive_min=True)
        _require_real(f_max, 'f_max', minimum=0.0, exclusive_min=True)
        if float(f_min) >= float(f_max):
            raise ValueError('f_min must be less than f_max')
        _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
        return curve_to_pitch_sweep(curve, f_min, f_max, duration, self.sample_rate)

    def harmonics(self, curve, freq=440.0, amps=(1.0, 0.5, 0.25), duration=2.0):
        """Render a curve as a sum of wavetable harmonics.

        Parameters
        ----------
        curve : Curve
            Wavetable.
        freq : float, optional
            Fundamental frequency in hertz.
        amps : tuple of float, optional
            Harmonic amplitudes.
        duration : float, optional
            Length in seconds.

        Returns
        -------
        numpy.ndarray

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the tone cannot be rendered.

        Examples
        --------
        >>> curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, -1.0])
        >>> signal = Sonifier(2000).harmonics(curve, freq=100.0, amps=(1.0,), duration=0.01)
        >>> len(signal)
        20
        """
        if not isinstance(curve, Curve):
            raise TypeError('curve must be a Curve')
        _require_curve(curve)
        _require_real(freq, 'freq', minimum=0.0, exclusive_min=True)
        _require_real(duration, 'duration', minimum=0.0, exclusive_min=True)
        if isinstance(amps, (str, bytes)) or not isinstance(amps, (list, tuple)):
            raise TypeError('amps must be a non-empty list or tuple')
        if len(amps) == 0:
            raise ValueError('amps must not be empty')
        return harmonic_waveform(curve, freq, amps, duration, self.sample_rate)

    def apply_envelope(self, signal, **kwargs):
        """Shape a signal with an ADSR envelope.

        Parameters
        ----------
        signal : array-like
            Finite samples.
        **kwargs
            ``attack``, ``decay``, ``sustain``, and ``release`` in seconds.

        Returns
        -------
        numpy.ndarray

        Raises
        ------
        TypeError
            If ``signal`` is not numeric.
        ValueError
            If the signal or an envelope time is invalid.

        Examples
        --------
        >>> len(Sonifier(10).apply_envelope([0.0, 1.0, 1.0, 0.0], attack=0.1, release=0.1))
        4
        """
        if signal is None:
            raise ValueError('signal must not be empty')
        return apply_adsr(signal, self.sample_rate, **kwargs)

    def notes(self, curve, n_notes=16, root=60, scale='major', octaves=2, note_len=0.25):
        """Quantize a curve onto a scale.

        Parameters
        ----------
        curve : Curve
            Source series.
        n_notes : int, optional
            Number of notes.
        root : int, optional
            MIDI root.
        scale : str, optional
            Scale name.
        octaves : int, optional
            Number of octaves.
        note_len : float, optional
            Note length in seconds.

        Returns
        -------
        list of Note

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the scale or the note timing is invalid.

        Examples
        --------
        >>> curve = Curve([0.0, 1.0], [0.0, 1.0])
        >>> len(Sonifier().notes(curve, n_notes=4, octaves=1))
        4
        """
        if not isinstance(curve, Curve):
            raise TypeError('curve must be a Curve')
        _require_curve(curve)
        _require_int(n_notes, 'n_notes', minimum=1)
        _require_real(note_len, 'note_len', minimum=0.0, exclusive_min=True)
        if not isinstance(scale, str) or not scale.strip():
            raise ValueError('scale must be a non-empty string')
        return curve_to_notes(curve, n_notes, root, scale, octaves, note_len)

    def spectrum(self, signal):
        """Return the magnitude spectrum of a signal.

        Parameters
        ----------
        signal : array-like
            At least two finite samples.

        Returns
        -------
        tuple of numpy.ndarray
            Frequencies and magnitudes.

        Raises
        ------
        TypeError
            If ``signal`` is not numeric.
        ValueError
            If the signal is too short.

        Examples
        --------
        >>> freqs, _mag = Sonifier(200).spectrum([0.0, 1.0, 0.0, -1.0])
        >>> float(freqs[-1])
        100.0
        """
        if signal is None:
            raise ValueError('signal must not be empty')
        return compute_spectrum(signal, self.sample_rate)

    def save_wav(self, path, signal):
        """Write a signal at this object's sample rate.

        Parameters
        ----------
        path : str or pathlib.Path
            Destination ``.wav`` path. A relative path is saved in
            ``examples/output``.
        signal : array-like
            Finite samples.

        Returns
        -------
        str
            Written path.

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the signal or the path is invalid.
        FileNotFoundError
            If the destination directory does not exist.

        Examples
        --------
        >>> import os, tempfile
        >>> with tempfile.TemporaryDirectory() as folder:
        ...     target = os.path.join(folder, 'tone.wav')
        ...     saved = Sonifier(8000).save_wav(target, [0.0, 0.5, 0.0, -0.5])
        ...     exists = os.path.exists(saved)
        >>> exists
        True
        """
        if signal is None:
            raise ValueError('signal must not be empty')
        return write_wav(path, signal, self.sample_rate)

    def save_midi(self, path, notes, tempo=120):
        """Write notes to a MIDI file.

        Parameters
        ----------
        path : str or pathlib.Path
            Destination ``.mid`` path. A relative path is saved in
            ``examples/output``.
        notes : sequence of Note
            Notes to save.
        tempo : float, optional
            Tempo in beats per minute.

        Returns
        -------
        str
            Written path.

        Raises
        ------
        TypeError
            If an argument has the wrong type.
        ValueError
            If the notes or the tempo are invalid.
        FileNotFoundError
            If the destination directory does not exist.

        Examples
        --------
        >>> import os, tempfile
        >>> engine = Sonifier()
        >>> curve = engine.sample('sin(x)', 0, 6.28, 100)
        >>> phrase = engine.notes(curve, n_notes=8)
        >>> with tempfile.TemporaryDirectory() as folder:
        ...     target = os.path.join(folder, 'song.mid')
        ...     saved = engine.save_midi(target, phrase)
        ...     exists = os.path.exists(saved)
        >>> exists
        True
        """
        _require_real(tempo, 'tempo', minimum=0.0, exclusive_min=True)
        if isinstance(notes, (str, bytes)) or not isinstance(notes, (list, tuple)):
            raise TypeError('notes must be a non-empty list or tuple of Note')
        if len(notes) == 0:
            raise ValueError('notes must not be empty')
        for note in notes:
            if not isinstance(note, Note):
                raise TypeError('notes must contain Note instances')
        return write_midi(path, notes, tempo)
