"""Generators must reject bad input when called, not on first iteration."""

import pytest

from funcsound import Curve, iter_notes, iter_samples


def test_iter_samples_validates_eagerly():
    with pytest.raises(ValueError):
        iter_samples('x', 1, 0)
    with pytest.raises(TypeError):
        iter_samples('x', 'a', 1)


def test_iter_samples_is_lazy_after_validation():
    pairs = iter_samples('x', 0, 1, 3)
    assert next(pairs) == (0.0, 0.0)
    assert len(list(pairs)) == 2


def test_iter_notes_validates_eagerly():
    curve = Curve([0.0, 1.0], [0.0, 1.0])
    with pytest.raises(ValueError):
        iter_notes(curve, n_notes=0)
    with pytest.raises(TypeError):
        iter_notes('not a curve')
    with pytest.raises(ValueError):
        iter_notes(curve, scale='nope')


def test_iter_notes_yields_in_time_order():
    curve = Curve([0.0, 1.0, 2.0], [0.0, 1.0, 0.5])
    starts = [note.start for note in iter_notes(curve, n_notes=3)]
    assert starts == sorted(starts)
