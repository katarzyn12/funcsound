import pytest

from funcsound import Curve, Note, Scale, iter_samples, parse_function, sample_function
from funcsound.scales import scale_pitches


def test_rejects_non_finite_expression():
    with pytest.raises(ValueError):
        sample_function('1/x', -1, 1, 11)


def test_rejects_short_curve():
    with pytest.raises(ValueError):
        Curve([0.0], [1.0])


def test_rejects_note_outside_midi():
    with pytest.raises(ValueError):
        Note(200, 0.0, 0.5)


def test_unknown_scale():
    with pytest.raises(ValueError):
        scale_pitches(60, 'dorian', 1)


def test_scale_iteration_matches_list():
    assert list(Scale('minor', 60, 1)) == scale_pitches(60, 'minor', 1)


def test_iter_samples_count():
    pairs = list(iter_samples('x + 1', 0, 1, 4))
    assert len(pairs) == 4
    assert pairs[-1][1] == pytest.approx(2.0)


def test_parser_rejects_non_text():
    with pytest.raises(TypeError):
        parse_function(12)


def test_waveform_rejects_nyquist():
    curve = sample_function('sin(x)', 0, 1, 8)
    from funcsound import curve_to_waveform
    with pytest.raises(ValueError):
        curve_to_waveform(curve, freq=5000, sr=8000, duration=0.01)
