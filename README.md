# Спеціальні мови програмування

**Тема розрахункової роботи:** Розробка Python-пакета funcsound для соніфікації графіків функцій та реальних часових рядів

**Виконавці:** Никитюк Катерина, Кошлань Анна-Марія, група СА-21

---

# funcsound

`funcsound` turns a mathematical graph, or a numeric column from a table, into sound.
One period of the series can become a timbre, the series can drive a pitch glide, or it can be quantized into MIDI notes on a scale.
The same numbers can be summarized and plotted, so a notebook can show the shape and the sound together.

The design is written in [SPEC.md](SPEC.md). The original coursework brief is in `requirements.md`.
The prompts used to plan and review the package are listed in [docs/prompts.md](docs/prompts.md).

## Install

```bash
git clone https://github.com/katarzyn12/funcsound.git
cd funcsound
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Playback is optional:

```bash
python -m pip install -e ".[play]"
```

## Run

Sample a formula from the command line:

```bash
funcsound "sin(x)" --range 0 6.28 --mode melody --scale minor --out examples/output/song.mid
funcsound "x**2" --range -2 2 --mode sweep --out examples/output/sound.wav
funcsound "sin(x)+0.5*sin(3*x)" --mode wave --out examples/output/wave.wav
```

Scales: `major`, `minor`, `pentatonic`, `chromatic`.

`wave` and `sweep` write a `.wav` file. `melody` writes a `.mid` file.

From Python:

```python
from funcsound import Sonifier

engine = Sonifier()
curve = engine.sample('sin(x)', 0, 6.28, 1000)
engine.save_wav('examples/output/wave.wav', engine.waveform(curve))
engine.save_midi('examples/output/song.mid', engine.notes(curve, scale='pentatonic'))
```

The functional API is the same pipeline without the class:

```python
from funcsound import curve_to_notes, sample_function, write_midi

curve = sample_function('sin(x)', 0, 6.28, 1000)
write_midi('examples/output/song.mid', curve_to_notes(curve, scale='pentatonic'))
```

Run the formula demo:

```bash
python examples/demo.py
```

Files are written to `examples/output/`. A relative path such as `sound1.wav` is saved there too.

## CSV

The `funcsound` command reads a formula only. A table is loaded from Python. The value column must be numeric, or text that converts to a number. Pass a date or numeric column as `x` when the row order is not enough.

From the project directory, with the virtual environment active:

```bash
python -c "
from funcsound import Sonifier
engine = Sonifier()
curve = engine.from_csv('examples/data/data_for_sonification-v2.csv', 'value')
engine.save_wav('examples/output/sound1.wav', engine.sweep(curve))
"
```

That writes `examples/output/sound1.wav`. `sweep` follows the column as pitch. `waveform` uses it as a timbre, and `notes` writes MIDI:

```python
from funcsound import Sonifier

engine = Sonifier()
curve = engine.from_csv(
    'examples/data/daily-min-temperatures.csv',
    'Temp',
    'Date',
)
engine.save_wav('examples/output/temperature.wav', engine.waveform(curve))
engine.save_midi('examples/output/temperature.mid', engine.notes(curve))
```

## Real data

`examples/data/btcusdt_30m.csv.gz` is every 30-minute Binance spot candle for BTCUSDT from the first trade on 2017-08-17 04:00 UTC through 2026-12-14 18:00 UTC (163242 bars).
The notebook summarizes the closes and the 30-minute log returns, draws the price with a 30-day mean, and sonifies the log price:

```bash
python -m pip install jupyter
jupyter notebook examples/real_data.ipynb
```

## Test

```bash
python -m pytest -v
```

The same command runs the unit tests and the examples in the docstrings.

## Report

`report.docx` is the coursework report: problem statement, package architecture, generation notes, the notebook example, and the source listing.

## Build

```bash
python -m pip install build
python -m build
```

The wheel and sdist are written to `dist/`.

## Layout

```text
funcsound
├── LICENSE
├── README.md
├── SPEC.md
├── pyproject.toml
├── examples
│   ├── data
│   ├── demo.py
│   └── real_data.ipynb
├── src/funcsound
│   ├── __init__.py
│   └── ... modules listed in SPEC.md
└── tests
```

Imports inside the package are relative. Application code imports from `funcsound` directly.

## Authors

- Kateryna Nykytyuk: audio core (parser, sampling, waveform, pitch, WAV, ADSR, harmonics, FFT) and the shared checks.
- Koshlan Anna-Maria: music and interface (scales, notes, MIDI, plots, command line).

Expressions use a character allowlist and may only mention the variable `x`. Do not pass untrusted input.

## License

MIT. See [LICENSE](LICENSE).
