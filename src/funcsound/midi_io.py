import mido


def write_midi(path, notes, tempo=120):
    mid = mido.MidiFile()
    track = mido.MidiTrack()
    mid.tracks.append(track)
    tempo_us = mido.bpm2tempo(tempo)
    track.append(mido.MetaMessage("set_tempo", tempo=tempo_us, time=0))

    events = []
    for n in notes:
        events.append((n.start, "note_on", n))
        events.append((n.start + n.duration, "note_off", n))
    events.sort(key=lambda e: (e[0], e[1] == "note_on"))

    last = 0.0
    for t, kind, n in events:
        delta = mido.second2tick(t - last, mid.ticks_per_beat, tempo_us)
        vel = n.velocity if kind == "note_on" else 0
        track.append(mido.Message(kind, note=n.pitch, velocity=vel,
                                  time=int(round(delta))))
        last = t
    mid.save(path)