import pytest
from funcsound.playback import play


def test_play_import_error_or_ok():
    try:
        import sounddevice  # noqa: F401
    except ImportError:
        with pytest.raises(ImportError):
            play([0.0, 0.1])
    else:
        assert callable(play)
