SCALES = {
    "major": [0, 2, 4, 5, 7, 9, 11],
    "minor": [0, 2, 3, 5, 7, 8, 10],
    "pentatonic": [0, 2, 4, 7, 9],
    "chromatic": list(range(12)),
}


def scale_pitches(root=60, scale="major", octaves=2):
    if scale not in SCALES:
        raise ValueError(f"Невідома гама: {scale}")
    steps = SCALES[scale]
    return [root + 12 * o + s for o in range(octaves) for s in steps]