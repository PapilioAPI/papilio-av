from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.tools.exceptions import FilePropertyExc, ValidationExc

from . import metadata


def media(
    path: str | Path,
    *,
    max_duration: float | None = None,
    max_width: int | None = None,
    max_height: int | None = None,
    max_frames: int | None = None,
    codecs: tuple[str, ...] | None = None,
    verify: bool = False,
) -> metadata.MediaInfo:
    result = metadata.media(path)
    duration = result["format"]["duration"]
    if max_duration is not None and (duration is None or duration > max_duration):
        raise FilePropertyExc("duration", duration, max_duration)
    if not result["streams"]:
        raise ValidationExc(operation="empty_media")
    for track in result["streams"]:
        if codecs is not None and track["codec_name"] not in codecs:
            raise FilePropertyExc("codec", track["codec_name"], ",".join(codecs))
        if track["codec_type"] == "video":
            for key, value, limit in (
                ("width", track.get("width"), max_width),
                ("height", track.get("height"), max_height),
                ("frames", track["frames"], max_frames),
            ):
                if key == "frames" and value is None and verify:
                    continue
                if limit is not None and (value is None or value > limit):
                    raise FilePropertyExc(key, value, limit)
    if verify:
        verify_tracks(path, max_frames, max_width, max_height)
    return result


def verify_tracks(
    path: str | Path, max_frames: int | None, max_width: int | None, max_height: int | None
) -> None:
    from av import AudioFrame, VideoFrame
    from av.error import FFmpegError

    from ._internal._media import open_input

    with (
        translate(ValidationExc, "decode", FFmpegError, OSError, ValueError),
        open_input(path) as src,
    ):
        tracks = (*src.streams.video, *src.streams.audio)
        counts = dict.fromkeys((s.index for s in tracks), 0)
        for packet in src.demux(*tracks):
            if packet.is_corrupt:
                raise ValidationExc(operation="corrupt_packet")
            for frame in packet.decode():
                if not isinstance(frame, (AudioFrame, VideoFrame)) or frame.is_corrupt:
                    raise ValidationExc(operation="corrupt_frame")
                counts[packet.stream.index] += 1
                if isinstance(frame, VideoFrame):
                    for key, value, limit in (
                        ("frames", counts[packet.stream.index], max_frames),
                        ("width", frame.width, max_width),
                        ("height", frame.height, max_height),
                    ):
                        if limit is not None and value > limit:
                            raise FilePropertyExc(key, value, limit)
        if not all(counts.values()):
            raise ValidationExc(operation="empty_track")
