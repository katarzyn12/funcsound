# funcsound specification

This file is the specification for the coursework package. Implementation follows
it: modules, validation, and the public API below are the design, and the
Python sources are the generated solution.

## Problem

A graph and a sound are both ordered samples. `funcsound` samples a formula
`y = f(x)`, or a real numeric column, and renders that shape in three ways:

- **wave**: one period of the graph becomes the shape of a tone;
- **sweep**: the graph controls pitch over time;
- **melody**: the graph is quantized onto a musical scale and written as MIDI.

The same series can be described statistically and drawn, so the package is a
small data-analysis tool as well as a sonification tool.

## Decisions

- One installable package, `funcsound`, with one module per responsibility.
  Subpackages are not used: every module is imported by the facade, and a flat
  layout keeps `from funcsound import sample_function` stable.
- Functions own the numeric work. `Curve`, `Note`, `Scale`, and `Sonifier`
  own validated state and a single sample rate.
- A decorator, `check_bounds`, guards ordered intervals. Generators
  `iter_samples` and `iter_notes` stream the same results as the list-returning
  functions.
- Expressions are restricted to an allowlist of characters and to the variable
  `x`. This is a filter for accidental input, not a sandbox for untrusted code.
- Real data enters through CSV and `pandas`. Summary statistics use
  `Series.describe` plus SciPy skewness and kurtosis. Rendering uses NumPy.
  WAV files use `scipy.io.wavfile`. Figures use Matplotlib.
- Inside the package, imports are relative (`from .sampling import sample_function`).
  Callers outside the package use absolute imports (`from funcsound import Sonifier`).
- `__init__.py` re-exports the public API and defines `__all__`.
  `__main__.py` forwards `python -m funcsound` to the command-line parser.

### Module map

| Module | Responsibility |
| --- | --- |
| `checks.py` | Shared validators and `check_bounds` |
| `types.py` | `Curve`, `Note` |
| `parser.py` | Formula parsing |
| `sampling.py` | `sample_function`, `iter_samples` |
| `waveform.py` | Wavetable tone |
| `pitch.py` | Pitch sweep |
| `envelope.py` | ADSR envelope |
| `harmonics.py` | Harmonic stack |
| `wav_io.py` | 16-bit WAV output |
| `spectrum.py` | FFT magnitude and its plot |
| `scales.py` | `Scale`, `scale_pitches` |
| `notes.py` | `iter_notes`, `curve_to_notes` |
| `midi_io.py` | MIDI output |
| `plot.py` | Curve plus piano-roll figure |
| `analysis.py` | CSV loading, summary, rolling mean |
| `sonifier.py` | `Sonifier` facade |
| `playback.py` | Optional `sounddevice` playback |
| `cli.py` | `funcsound` console script |

Audio modules (`parser`, `sampling`, `waveform`, `pitch`, `wav_io`, `envelope`,
`harmonics`, `spectrum`) and the music/interface modules (`scales`, `notes`,
`midi_io`, `plot`, `cli`) follow the original split of work. `checks`,
`analysis`, and `sonifier` were added so every public callable validates input,
real tables have a path through the package, and the object API has one entry point.

## Validation

Every public function and method rejects bad input before it does numeric work.

- Wrong type raises `TypeError`.
- A value of the right type outside its domain raises `ValueError`.
- A missing file or directory raises `FileNotFoundError`.
- `Curve` requires two finite 1-D axes of equal length.
- `Note` requires a MIDI pitch and velocity in `0..127`, a non-negative start,
  and a positive duration.
- Frequencies must be below the Nyquist frequency of the sample rate.
- A formula that is not finite on the requested grid raises `ValueError`.
- Scale pitches that would leave `0..127` raise `ValueError`.

## Public API

Sampling: `parse_function`, `sample_function`, `iter_samples`, `Curve`.

Audio: `curve_to_waveform`, `curve_to_pitch_sweep`, `harmonic_waveform`,
`adsr`, `apply_adsr`, `compute_spectrum`, `plot_spectrum`, `write_wav`, `play`.

Music: `Scale`, `SCALES`, `scale_pitches`, `iter_notes`, `curve_to_notes`,
`write_midi`, `plot_curve_with_notes`, `Note`.

Tables: `load_series`, `series_to_curve`, `summarize_series`, `rolling_mean`.

Facade: `Sonifier`.

Decorator: `check_bounds`.

Command line:

```text
funcsound "sin(x)" --range 0 6.28 --mode melody --scale minor --out song.mid
funcsound "x**2" --range -2 2 --mode sweep --out sound.wav
funcsound "sin(x)+0.5*sin(3*x)" --mode wave --out wave.wav
```

`wave` and `sweep` require a `.wav` path. `melody` requires a `.mid` path.
Scales: `major`, `minor`, `pentatonic`, `chromatic`.

## Python style

The implementation follows PEP 8.

- Indentation is 4 spaces. Lines wrap before they become hard to read.
- Functions and variables use `snake_case`. Classes use `PascalCase`.
  Module names are short and lowercase.
- Comparisons use `==` and `is` only for identity. Boolean checks do not
  compare to `True` or `False`.
- Imports are grouped: standard library, third party, then local. There is no
  `import *` outside `__init__.py`'s explicit `__all__`.
- Public classes, methods, and functions use NumPy docstrings with
  `Parameters`, `Returns`, `Raises`, and `Examples`. Internal helpers use a
  one-line docstring.
- Exceptions are specific. A broad `except` is not used. When an error is
  re-raised, it is chained with `raise ... from exc`.
- Numeric code uses NumPy arrays explicitly. Pandas is used for tables, not
  for audio buffers.

## Real-data example

`examples/data/btcusdt_30m.csv.gz` holds Binance spot BTCUSDT candles at a
30-minute interval, from the first trade on 2017-08-17 04:00 UTC through the
last closed bar on 2026-12-14 18:00 UTC. `examples/real_data.ipynb` loads the
close with pandas, reports the distribution of 30-minute log returns, draws
the price and a 30-day mean, and sonifies the log price. A shorter daily
temperature file remains in `examples/data/` as a compact fixture for tests.

## Generation record

The course brief is `requirements.md`. This specification turns that brief into
package decisions: the theme (sonification of graphs and series), the module
split, validation, the mix of functions and classes, the required libraries,
the docstring rule, English text outside the README header, the src layout,
the license, and the notebook.

The sources in `src/funcsound` were generated from this specification and then
checked with `pytest`. Fixes stay in the same modules rather than in a second
copy of the API.
The prompts and the corrections made along the way are recorded in
`docs/prompts.md`.

## Out of scope

The package does not record from a microphone, does not fit a statistical
model beyond descriptive statistics, and does not claim to be safe for
untrusted formulas beyond the character allowlist and the single-variable rule.
