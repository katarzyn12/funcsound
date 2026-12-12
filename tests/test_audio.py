import numpy as np
from scipy.io import wavfile
from funcsound.sampling import sample_function
from funcsound.waveform import curve_to_waveform
from funcsound.pitch import curve_to_pitch_sweep
from funcsound.wav_io import write_wav

SR = 44100


def test_sample_length():
    c = sample_function("sin(x)", 0, 6.28, 200)
    assert len(c.x) == len(c.y) == 200


def test_constant_function():
    c = sample_function("5", 0, 1, 50)
    assert len(c.y) == 50


def test_waveform_length_and_range():
    c = sample_function("sin(x)", 0, 6.28, 500)
    w = curve_to_waveform(c, duration=1.0, sr=SR)
    assert len(w) == SR
    assert np.max(np.abs(w)) <= 1.0 + 1e-9


def test_sweep_length_and_range():
    c = sample_function("x**2", -2, 2, 500)
    s = curve_to_pitch_sweep(c, duration=1.0, sr=SR)
    assert len(s) == SR
    assert np.max(np.abs(s)) <= 1.0 + 1e-9


def test_write_wav(tmp_path):
    c = sample_function("sin(x)", 0, 6.28, 500)
    p = tmp_path / "out.wav"
    write_wav(str(p), curve_to_waveform(c, duration=0.5, sr=SR), SR)
    rate, data = wavfile.read(str(p))
    assert rate == SR
    assert len(data) == int(0.5 * SR)
