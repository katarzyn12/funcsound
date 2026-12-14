"""Render three formulas to WAV, MIDI, and a note plot."""

from pathlib import Path

from funcsound import (
    Sonifier,
    curve_to_pitch_sweep,
    plot_curve_with_notes,
    plot_spectrum,
    sample_function,
    write_wav,
)

out = Path(__file__).parent / 'output'
out.mkdir(exist_ok=True)

examples = {
    'sin': ('sin(x)', 0, 6.2832),
    'parabola': ('x**2', -2, 2),
    'damped': ('sin(5*x)*exp(-x/3)', 0, 6.2832),
}

engine = Sonifier()
for name, (expr, lo, hi) in examples.items():
    curve = sample_function(expr, lo, hi, 1000)
    tone = engine.apply_envelope(engine.harmonics(curve, freq=330.0, duration=2.0))
    engine.save_wav(out / f'{name}_wave.wav', tone)
    write_wav(out / f'{name}_sweep.wav', curve_to_pitch_sweep(curve, duration=3.0))
    notes = engine.notes(curve, n_notes=16, scale='pentatonic')
    engine.save_midi(out / f'{name}.mid', notes)
    plot_curve_with_notes(curve, notes, path=out / f'{name}_notes.png')
    print('Saved:', name)

curve = sample_function('sin(x) + 0.5*sin(3*x)', 0, 6.2832, 1000)
plot_spectrum(
    engine.apply_envelope(engine.harmonics(curve, freq=330.0)),
    path=out / 'spectrum.png',
)
print('All files are in', out)
