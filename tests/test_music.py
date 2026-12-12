import numpy as np
from funcsound.types import Curve
from funcsound.scales import scale_pitches, SCALES
from funcsound.notes import curve_to_notes
from funcsound.midi_io import write_midi


def _curve():
    x = np.linspace(0, 6.28, 200)
    return Curve(x, np.sin(x))


def test_notes_in_scale():
    notes = curve_to_notes(_curve(), scale="minor")
    allowed = set(scale_pitches(60, "minor", 2))
    assert all(n.pitch in allowed for n in notes)


def test_start_increases():
    notes = curve_to_notes(_curve(), n_notes=8)
    starts = [n.start for n in notes]
    assert starts == sorted(starts)
    assert len(notes) == 8


def test_midi_created(tmp_path):
    p = tmp_path / "a.mid"
    write_midi(str(p), curve_to_notes(_curve()))
    assert p.exists() and p.stat().st_size > 0