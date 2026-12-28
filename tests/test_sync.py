import wave

import pytest

from papilio_av import metadata


def test_media_without_path(tmp_path, monkeypatch):
    pytest.importorskip("av")
    from papilio_av import conversion as media

    monkeypatch.setenv("PATH", "")
    with wave.open(str(tmp_path / "sample.wav"), "wb") as file:
        file.setparams((1, 2, 16000, 16000, "NONE", ""))
        file.writeframes(bytes(32000))
    media.convert(tmp_path / "sample.wav", tmp_path / "sample.mp3")
    result = metadata.media(tmp_path / "sample.mp3")
    assert result["streams"][0].get("channels") == 1
