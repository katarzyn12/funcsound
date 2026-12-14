import pytest

from funcsound.cli import main


def test_cli_writes_wav(tmp_path):
    out = tmp_path / 'tone.wav'
    main(['sin(x)', '--range', '0', '1', '--mode', 'wave', '--out', str(out)])
    assert out.stat().st_size > 0


def test_cli_writes_midi(tmp_path):
    out = tmp_path / 'tune.mid'
    main(['x', '--range', '0', '1', '--mode', 'melody', '--scale', 'pentatonic', '--out', str(out)])
    assert out.stat().st_size > 0


def test_cli_rejects_wrong_extension(tmp_path):
    with pytest.raises(SystemExit):
        main(['sin(x)', '--mode', 'wave', '--out', str(tmp_path / 'song.mid')])
