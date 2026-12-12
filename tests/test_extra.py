import numpy as np
import pytest
from funcsound.parser import parse_function
from funcsound.sampling import sample_function
from funcsound.envelope import adsr, apply_adsr
from funcsound.harmonics import harmonic_waveform
from funcsound.spectrum import compute_spectrum

SR = 44100


def test_parser_empty():
    with pytest.raises(ValueError):
        parse_function("")


def test_parser_dangerous():
    with pytest.raises(ValueError):
        parse_function("__import__('os')")


def test_parser_extra_symbol():
    with pytest.raises(ValueError):
        parse_function("y + 1")


def test_parser_bad_syntax():
    with pytest.raises(ValueError):
        parse_function("sin(")


def test_parser_caret():
    f = parse_function("x^2")
    assert f(3) == 9


def test_sampling_bad_range():
    with pytest.raises(ValueError):
        sample_function("x", 5, 1)


def test_adsr_shape():
    env = adsr(SR, SR)
    assert len(env) == SR
    assert env[0] == 0.0
    assert env[-1] == pytest.approx(0.0, abs=1e-3)
    assert np.max(env) <= 1.0


def test_adsr_short_signal():
    env = adsr(100, SR)
    assert len(env) == 100


def test_apply_adsr_length():
    sig = np.ones(SR)
    assert len(apply_adsr(sig, SR)) == SR


def test_harmonics_range():
    c = sample_function("sin(x)", 0, 6.28, 500)
    w = harmonic_waveform(c, duration=1.0, sr=SR)
    assert len(w) == SR
    assert np.max(np.abs(w)) <= 1.0 + 1e-9


def test_spectrum_peak():
    t = np.arange(SR) / SR
    sig = np.sin(2 * np.pi * 440 * t)
    freqs, mag = compute_spectrum(sig, SR)
    assert freqs[np.argmax(mag)] == pytest.approx(440, abs=2)
