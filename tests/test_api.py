import inspect

import funcsound
from funcsound import Curve, Note, Scale, Sonifier


def test_public_api():
    for name in [
        'sample_function', 'curve_to_waveform', 'curve_to_pitch_sweep',
        'write_wav', 'curve_to_notes', 'write_midi', 'apply_adsr',
        'harmonic_waveform', 'compute_spectrum', 'Sonifier', 'Scale',
        'load_series', 'summarize_series', 'iter_samples', 'iter_notes',
        'check_bounds', 'rolling_mean',
    ]:
        assert hasattr(funcsound, name)


def test_public_callables_document_examples():
    for name in funcsound.__all__:
        obj = getattr(funcsound, name)
        if not inspect.isfunction(obj) and not inspect.isclass(obj):
            continue
        doc = inspect.getdoc(obj)
        assert doc, name
        assert 'Examples' in doc, name


def test_sonifier_methods_document_examples():
    for name, member in inspect.getmembers(Sonifier, inspect.isfunction):
        if name.startswith('_'):
            continue
        doc = inspect.getdoc(member)
        assert doc and 'Examples' in doc, name
    assert 'Examples' in inspect.getdoc(Sonifier.__init__)
    assert 'Examples' in inspect.getdoc(Curve.__post_init__)
    assert 'Examples' in inspect.getdoc(Note.__post_init__)
    assert 'Examples' in inspect.getdoc(Scale.__iter__)
