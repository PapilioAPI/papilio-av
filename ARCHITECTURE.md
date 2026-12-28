# Papilio AV architecture

Read audio and video metadata, edit tracks and transcode frames in process with PyAV.

## Usage boundary

Choose a codec and quality preset for the destination. Encoding uses PyAV and needs a codec supported by the installed build.

## Package boundary

The repository builds `papilio_av` from the directory of the same name at the repository root. Start at [the public API](papilio_av/__init__.py).

The package groups its public code under `audio`, `conversion.py`, `metadata.py`, `validation.py`, `video`.

## Family dependencies

```mermaid
graph LR
    papilio-av --> papilio-files

```

## Import migration

This project owns the `audio` functionality extracted from `papilio-files`. Import it through `papilio_av`. [See usage](docs/README.md).
