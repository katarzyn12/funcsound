from dataclasses import dataclass
import numpy as np


@dataclass
class Curve:
    x: np.ndarray      # аргументи
    y: np.ndarray      # значення функції


@dataclass
class Note:
    pitch: int         # MIDI-номер ноти (60 = До першої октави)
    start: float       # початок, секунди
    duration: float    # тривалість, секунди
    velocity: int = 90 # гучність 0-127
