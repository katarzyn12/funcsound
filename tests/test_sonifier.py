import pandas as pd
import pytest

from funcsound import Curve, Sonifier


def test_sonifier_waveform_length():
    engine = Sonifier(sample_rate=1000)
    curve = engine.sample('sin(x)', 0, 3.14, 32)
    signal = engine.waveform(curve, freq=100.0, duration=0.05)
    assert len(signal) == 50


def test_sonifier_frame_and_notes():
    engine = Sonifier(sample_rate=8000)
    frame = pd.DataFrame({'day': [0, 1, 2, 3], 'temp': [10.0, 12.0, 11.0, 9.0]})
    curve = engine.from_frame(frame, 'temp', 'day')
    notes = engine.notes(curve, n_notes=4, octaves=1)
    assert len(notes) == 4
    summary = engine.summarize(curve.y)
    assert summary.loc[0, 'min'] == pytest.approx(9.0)


def test_sonifier_rejects_bad_rate():
    with pytest.raises(ValueError):
        Sonifier(sample_rate=1)


def test_sweep_uses_instance_rate():
    curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, 0.0])
    signal = Sonifier(8000).sweep(curve, f_min=100.0, f_max=400.0, duration=0.02)
    assert len(signal) == 160
