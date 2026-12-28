# Papilio AV guide

Read audio and video metadata, edit tracks and transcode frames in process with PyAV.

```python
from papilio_av.video import H264

settings = H264(crf=21, preset="medium")
assert settings.crf == 21
```

## Guides

- [Papilio AV](processing.md)
- [Media quality](quality.md)

## Optional dependencies

- `sound` — `mutagen>=1.47,<2`, `pedalboard>=0.9.20,<1`, `pyloudnorm>=0.2,<1`
- `all` — `papilio-av[sound]`
