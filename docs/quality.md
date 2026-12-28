# Media quality

## Video and audio

~~~python
from papilio_av import audio, video
from papilio_av import conversion as media

video.trim("source.mp4", "clip.mp4", start=2, stop=8, options=video.H264(crf=23, preset="medium"))
media.convert(
    "source.mp4",
    "stream.webm",
    fps=24,
    size=(1280, 720),
    video_options=video.VP9(crf=32, speed=4),
    audio_options=audio.Opus(bitrate=96000),
)
audio.normalize("source.wav", "music.mp3", options=audio.MP3(bitrate=192000))
audio.trim("source.wav", "clip.wav", stop=5, options=audio.WAV(bit_depth=24))
~~~

Choose CRF or bitrate in bits per second. A lower CRF generally improves quality
for a given encoder. H264 and H265 support preset and cbr with a target bitrate.
VP9 and AV1 have a speed option. Native encoder settings depend on the linked
libraries. Use video.Encoder(codec="h264_nvenc", bitrate=4000000) only on a
compatible machine. video.codecs() and audio.codecs() identify registered
encoders. A device, driver and compatible container may still be required.
formats() lists destinations supported by each module's default codecs.

Use MP3(vbr_quality=2) for variable quality or a fixed bitrate. Opus takes vbr,
AAC takes bitrate, FLAC takes compression_level, and WAV supports 16, 24 and 32
bit PCM. media.convert accepts sample_rate, layout, video_index and audio_index.
Indices are relative to the track type. remux takes absolute stream indices.
For compatible containers, add_audio, add_subtitle, remove_audio, extract_audio
and extract_subtitle copy compressed packets. add_audio accepts replace=True.
Packaging produces a single HLS or DASH rendition with cuts at available keyframes.

Use video.crop, rotate, label and watermark to edit frames. video.storyboard
samples ordered timestamps. video.animation encodes a bounded time range as GIF
or WebP, holding selected pictures in memory. Keep previews short. video.speed
rescales picture timestamps and stretches the first audio track through a
temporary audio file. Other audio tracks are dropped.

audio.waveform yields peaks by sample window. fade, remove_silence, mix,
join_channels and split_channels use bounded blocks. Fade-out and channel
splitting reread the source. Silence removal uses a separate decoder for
lookahead. Use stable local inputs. Speed, pitch and integrated loudness
require the complete decoded signal in memory. The sound
extra adds speed and pitch with Pedalboard, loudness and normalize_loudness
with pyloudnorm, and tag_mp3 and cover with Mutagen. Loudness is integrated
LUFS. Short or silent input may not have a meaningful measurement. Leave peak
headroom since output samples are clipped to the PCM range. Choose input limits
before offline processing.
