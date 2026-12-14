"""Sonify function graphs and real series as audio and MIDI.

The functional modules do the numeric work. :class:`Sonifier` is the
object-oriented entry point that keeps one sample rate for a whole example.
"""

from .analysis import load_series, rolling_mean, series_to_curve, summarize_series
from .checks import check_bounds
from .envelope import adsr, apply_adsr
from .harmonics import harmonic_waveform
from .midi_io import write_midi
from .notes import curve_to_notes, iter_notes
from .parser import parse_function
from .pitch import curve_to_pitch_sweep
from .playback import play
from .plot import plot_curve_with_notes
from .sampling import iter_samples, sample_function
from .scales import SCALES, Scale, scale_pitches
from .sonifier import Sonifier
from .spectrum import compute_spectrum, plot_spectrum
from .types import Curve, Note
from .wav_io import write_wav
from .waveform import curve_to_waveform

__version__ = '0.2.0'

__all__ = [
    'Curve',
    'Note',
    'SCALES',
    'Scale',
    'Sonifier',
    'adsr',
    'apply_adsr',
    'check_bounds',
    'compute_spectrum',
    'curve_to_notes',
    'curve_to_pitch_sweep',
    'curve_to_waveform',
    'harmonic_waveform',
    'iter_notes',
    'iter_samples',
    'load_series',
    'parse_function',
    'play',
    'plot_curve_with_notes',
    'plot_spectrum',
    'rolling_mean',
    'sample_function',
    'scale_pitches',
    'series_to_curve',
    'summarize_series',
    'write_midi',
    'write_wav',
]
