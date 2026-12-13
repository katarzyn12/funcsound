from pathlib import Path
from funcsound import (
    sample_function, curve_to_pitch_sweep, harmonic_waveform,
    apply_adsr, write_wav, plot_spectrum,
    curve_to_notes, write_midi, plot_curve_with_notes,
)

out = Path(__file__).parent / "output"
out.mkdir(exist_ok=True)

examples = {
    "sin": ("sin(x)", 0, 6.2832),
    "parabola": ("x**2", -2, 2),
    "damped": ("sin(5*x)*exp(-x/3)", 0, 6.2832),
}

for name, (expr, lo, hi) in examples.items():
    curve = sample_function(expr, lo, hi, 1000)
    write_wav(str(out / f"{name}_wave.wav"),
              apply_adsr(harmonic_waveform(curve, freq=330, duration=2.0)))
    write_wav(str(out / f"{name}_sweep.wav"),
              curve_to_pitch_sweep(curve, duration=3.0))
    notes = curve_to_notes(curve, n_notes=16, scale="pentatonic")
    write_midi(str(out / f"{name}.mid"), notes)
    plot_curve_with_notes(curve, notes, path=str(out / f"{name}_notes.png"))
    print("Готово:", name)

curve = sample_function("sin(x) + 0.5*sin(3*x)", 0, 6.2832, 1000)
plot_spectrum(apply_adsr(harmonic_waveform(curve, freq=330)),
              path=str(out / "spectrum.png"))
print("Усі файли в", out)
