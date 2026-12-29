<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio AV">
  </picture>
  <h1>Papilio AV</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Read audio and video metadata, edit tracks and transcode frames in process with PyAV.

Choose a codec and quality preset for the destination. Encoding uses PyAV and needs a codec supported by the installed build.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from papilio_av.video import H264

settings = H264(crf=21, preset="medium")
assert settings.crf == 21
```

## Optional features

`sound`, `all`

Example installation

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[sound]"
```

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-image`](https://github.com/PapilioAPI/papilio-image) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-av/issues)
