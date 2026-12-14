import importlib.util

import pytest

from funcsound.playback import play


def test_play_without_device_dependency():
    if importlib.util.find_spec('sounddevice') is None:
        with pytest.raises(ImportError):
            play([0.0, 0.1])
    else:
        assert callable(play)


def test_play_rejects_bad_blocking_flag():
    with pytest.raises(TypeError):
        play([0.0, 0.1], blocking='yes')
