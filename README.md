<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio AV">
  </picture>
  <h1>Papilio AV</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-av/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-av?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-av/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-av/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-av/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Read audio and video metadata, edit tracks and transcode frames in process with PyAV.

Choose a codec and quality preset for the destination. Encoding uses PyAV and needs a codec supported by the installed build.

## Installation

```sh
python -m pip install papilio-av
```

## Quickstart

Encode a short clip with H.264. Lower CRF values preserve more detail at the cost of larger files. The preset controls encoding speed.

```python
from papilio_av.video import H264

settings = H264(crf=21, preset="medium")
assert settings.crf == 21
```

## Optional features

`sound`, `all`

```sh
python -m pip install "papilio-av[sound]"
```

## Guides

- [Papilio AV](https://github.com/PapilioAPI/papilio-av/blob/main/docs/processing.md)
- [Media quality](https://github.com/PapilioAPI/papilio-av/blob/main/docs/quality.md)

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-av/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-av/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-av/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-av/blob/main/SECURITY.md)
