"""Write Note lists to Standard MIDI files."""

from pathlib import Path

import mido

from .checks import _output_path, _require_int, _require_parent, _require_path, _require_real
from .types import Note


def write_midi(path, notes, tempo=120):
    """Save notes as a one-track MIDI file.

    Parameters
    ----------
    path : str or pathlib.Path
        Destination path. A relative path is saved in ``examples/output``.
        An absolute path is used as given. The parent directory of an
        absolute path must already exist.
    notes : sequence of Note
        Notes to write. Must contain at least one note.
    tempo : int or float, optional
        Tempo in beats per minute.

    Returns
    -------
    str
        The path that was written.

    Raises
    ------
    TypeError
        If ``path`` or a note has the wrong type.
    ValueError
        If ``notes`` is empty or ``tempo`` is not positive.
    FileNotFoundError
        If the parent directory does not exist.

    Examples
    --------
    >>> import os, tempfile
    >>> phrase = [Note(60, 0.0, 0.5), Note(64, 0.5, 0.5)]
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = os.path.join(folder, 'phrase.mid')
    ...     saved = write_midi(target, phrase)
    ...     size = os.path.getsize(saved)
    >>> size > 0
    True
    """
    path = str(_output_path(_require_path(path, 'path')))
    _require_parent(path)
    if not str(path).lower().endswith('.mid'):
        raise ValueError('path must end with .mid')
    tempo = _require_real(tempo, 'tempo', minimum=0.0, exclusive_min=True)
    if isinstance(notes, (str, bytes)) or not isinstance(notes, (list, tuple)):
        raise TypeError('notes must be a non-empty list or tuple of Note')
    if len(notes) == 0:
        raise ValueError('notes must not be empty')
    for note in notes:
        if not isinstance(note, Note):
            raise TypeError('notes must contain Note instances')
    mid = mido.MidiFile()
    track = mido.MidiTrack()
    mid.tracks.append(track)
    tempo_us = mido.bpm2tempo(tempo)
    track.append(mido.MetaMessage('set_tempo', tempo=tempo_us, time=0))
    events = []
    for note in notes:
        events.append((note.start, 'note_on', note))
        events.append((note.start + note.duration, 'note_off', note))
    events.sort(key=lambda event: (event[0], event[1] == 'note_on'))
    last = 0.0
    for time_s, kind, note in events:
        delta = mido.second2tick(time_s - last, mid.ticks_per_beat, tempo_us)
        velocity = note.velocity if kind == 'note_on' else 0
        track.append(mido.Message(
            kind,
            note=note.pitch,
            velocity=velocity,
            time=int(round(delta)),
        ))
        last = time_s
    destination = Path(path)
    mid.save(destination)
    return str(destination)
