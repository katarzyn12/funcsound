from .types import Curve, Note
from .parser import parse_function
from .sampling import sample_function
from .waveform import curve_to_waveform
from .pitch import curve_to_pitch_sweep
from .wav_io import write_wav
from .envelope import adsr, apply_adsr
from .harmonics import harmonic_waveform
from .spectrum import compute_spectrum, plot_spectrum
from .scales import SCALES, scale_pitches
from .notes import curve_to_notes
from .midi_io import write_midi
from .plot import plot_curve_with_notes

__version__ = "0.1.0"
from .playback import play
