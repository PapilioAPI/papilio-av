# Papilio AV

## Media

~~~python
from papilio_av import audio, video
from papilio_av import conversion as media


def highlights(source, clip, soundtrack):
    video.trim(source, clip, start=2, stop=8)
    media.convert(clip, soundtrack, sample_rate=48000, layout="stereo")
    return audio.peak(soundtrack)
~~~

Audio and video both support frames, trim, split and merge. Split accepts absolute
cut times in seconds and requires an existing output directory. Each segment is
encoded independently. Use matching tracks, rates and layouts when merging.
Video editing follows the first video and audio tracks and uses frame boundaries.
Use video.thumbnail or video.resize for geometry. Set fps on media.convert for
frame rate conversion. An audio suffix selects audio extraction. Check
`media.formats()` for available muxer and encoder pairs.
A timeout cannot preempt a single native codec call.

Audio editing supports mono and stereo. Volume uses decibels. Normalize scans
twice for peak normalization. Silence yields time intervals where all channels
are below the threshold. This measures sample peaks, not perceptual loudness.
