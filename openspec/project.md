# Project Context

## Purpose
Bili2Text is a desktop application that downloads videos from Bilibili, extracts audio, and generates text transcriptions using OpenAI's Whisper model. It aims to provide an easy-to-use tool for content creators and users to obtain subtitles or text content from videos.

## Tech Stack
- **Language**: Python 3.x
- **GUI Framework**: `ttkbootstrap` (Tkinter wrapper)
- **Core Libraries**:
  - `openai-whisper`: Speech-to-text transcription
  - `moviepy`: Video processing
  - `pydub`: Audio manipulation (splitting/converting)
  - `you-get`: Bilibili video downloader (via subprocess)
  - `torch`: Deep learning backend for Whisper

## Project Conventions

### Code Style
- Python PEP 8 style generally followed.
- Functions are distributed across modules by responsibility (`utils.py`, `exAudio.py`, `speech2text.py`).
- Type hinting is currently minimal.

### Architecture Patterns
- **Modular Scripting**: Logic is separated into functional modules (`utils`, `exAudio`, `speech2text`).
- **GUI-Driven**: `window.py` acts as the main controller, invoking backend functions.
- **Multithreading**: Long-running tasks (download/transcribe) run in background threads to keep UI responsive.
- **File-System as Database**: Intermediate files (video, audio slices) and outputs are stored in local directories.

### Testing Strategy
- Manual testing via the GUI (`window.py`).
- CLI testing via `main.py` (marked as test entry).

## Domain Context
- **Bilibili (BV)**: The primary video source, requiring specialized downloaders (`you-get`).
- **Whisper Output**: Generates raw text; quality depends on model size (tiny/small/medium/large).
- **Audio Slicing**: Audio is sliced into ~45s chunks to manage memory and processing stability.

## Important Constraints
- **Performance**: Whisper (especially larger models) is resource-intensive; CUDA is preferred but optional.
- **Dependencies**: Requires `ffmpeg` installed on the system (for `moviepy`/`pydub`).
- **Network**: Requires internet access for `you-get` downloads.

## External Dependencies
- **you-get**: CLI tool for downloading videos.
- **ffmpeg**: System-level dependency for media processing.
