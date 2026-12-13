# funcsound

![tests](https://github.com/katarzyn12/funcsound/actions/workflows/tests.yml/badge.svg)

Бібліотека для перетворення графіків математичних функцій у звукові хвилі та музичні послідовності.

## Встановлення

```bash
git clone https://github.com/katarzyn12/funcsound.git
cd funcsound
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Три режими

- **wave**: один період графіка стає формою звукової хвилі (тембр).
- **sweep**: значення функції визначає висоту тону, звук «ковзає» за графіком.
- **melody**: графік дискретизується в ноти заданої гами й зберігається у MIDI.

## Командний рядок

```bash
funcsound "sin(x)" --range 0 6.28 --mode melody --scale minor --out song.mid
funcsound "x**2" --range -2 2 --mode sweep --out sound.wav
funcsound "sin(x)+0.5*sin(3*x)" --mode wave --out wave.wav
```

Гами: `major`, `minor`, `pentatonic`, `chromatic`.

## Використання в Python

```python
from funcsound import sample_function, curve_to_notes, write_midi

curve = sample_function("sin(x)", 0, 6.28, 1000)
write_midi("song.mid", curve_to_notes(curve, scale="pentatonic"))
```

## Додаткові функції

- Валідація формули (захист від некоректного вводу).
- ADSR-обвідна (плавний початок і кінець звуку).
- Додавання гармонік (багатший тембр).
- FFT-спектр сигналу.
- Графік функції з нотами.

## Демо

```bash
python examples/demo.py
```

Результати зберігаються в `examples/output/`.

## Тести

```bash
python -m pytest -v
```

## Структура

- `src/funcsound/`: код бібліотеки
- `tests/`: тести
- `examples/`: демо та результати

## Автори

- Никитюк: аудіо-ядро (parser, sampling, waveform, pitch, wav_io, ADSR, harmonics, FFT)
- Кошлань: музика та інтерфейс (scales, notes, MIDI, plot, CLI)

Примітка: бібліотека призначена для довірених формул.
