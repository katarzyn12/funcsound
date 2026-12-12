import numpy as np
from .types import Curve, Note
from .scales import scale_pitches


def curve_to_notes(curve: Curve, n_notes=16, root=60, scale="major",
                   octaves=2, note_len=0.25):
    pitches = scale_pitches(root, scale, octaves)
    idx = np.linspace(0, len(curve.y) - 1, n_notes).astype(int)
    y = curve.y[idx]
    span = y.max() - y.min()
    y = (y - y.min()) / (span if span > 0 else 1.0)
    degrees = np.round(y * (len(pitches) - 1)).astype(int)
    return [Note(pitches[d], i * note_len, note_len)
            for i, d in enumerate(degrees)]