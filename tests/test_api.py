import funcsound


def test_public_api():
    for name in ["sample_function", "curve_to_waveform", "curve_to_pitch_sweep",
                 "write_wav", "curve_to_notes", "write_midi", "apply_adsr",
                 "harmonic_waveform", "compute_spectrum"]:
        assert hasattr(funcsound, name)
