# Bili2Text

Bili2Text is a powerful tool to download Bilibili videos, extract audio, and generate text transcripts using OpenAI's Whisper model. It supports processing single videos, entire search results, playlists, and user homepages (Space).

## Features

- **Video Download**: Automatically downloads videos using `you-get`.
- **Whisper Transcription**: Uses local Whisper models (tiny, small, medium, large) to transcribe audio to text.
- **Unified Interface**: Single input field supports BV IDs, Search Links, Playlists, and Space URLs.
- **Batch Processing**: Automatically detects multi-video sources and processes them sequentially.
- **Noise Removal**: Automatically cleans up transcripts by removing repetitive metadata noise (e.g., "BV...的视频").
- **CLI Support**: Full command-line interface for headless execution and automation.
- **Space Support**: Download all videos from a user's homepage (requires SESSDATA).

## Requirements

- Python 3.8+
- [FFmpeg](https://ffmpeg.org/) (Must be installed and added to system PATH)
- Dependencies:
  ```bash
  pip install -r requirements.txt
  ```
  *(Note: `requirements.txt` should include `openai-whisper`, `moviepy`, `pydub`, `you-get`, `ttkbootstrap`, `requests`, `beautifulsoup4`, `torch`)*

## Usage

### 1. GUI Application
Run the graphical interface:
```bash
python window.py
```
**Features:**
- **Smart Input**: Paste a BV link, Search URL, Playlist, or Space URL into the main box.
- **Global Settings**: Select your Whisper model (`small`, `medium`, etc.) from the top bar.
- **SESSDATA (Cookie)**: Required for processing **User Space (Homepage)** URLs to bypass Bilibili risk control. Get this from your browser cookies while logged into Bilibili.

### 2. Command Line Interface (CLI)
Run the application without a GUI (great for servers or scripts):

**Basic Single Video:**
```bash
python main.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

**Batch Processing (Search/Playlist):**
```bash
python main.py "https://search.bilibili.com/all?keyword=test" --model medium
```

**User Space (Homepage):**
*Requires --cookie*
```bash
python main.py "https://space.bilibili.com/8621400" --cookie "YOUR_SESSDATA_HERE"
```

**Options:**
- `-h, --help`: Show help message.
- `--model {tiny,small,medium,large}`: Select Whisper model size (default: small).
- `--cookie COOKIE`: Pass your `SESSDATA` cookie string for authentication.

## Project Structure
- `window.py`: Entry point for the GUI application.
- `main.py`: Entry point for the CLI application.
- `batch_manager.py`: Core logic for handling sequential batch processing.
- `speech2text.py`: Wrapper for Whisper transcription logic.
- `utils.py`: Utilities for downloading videos (`you-get`) and general helpers.
- `utils_parser.py`: Logic for parsing Bilibili URLs (BV, Search, Space).
- `wbi_helper.py`: Implementation of Bilibili's WBI signing algorithm for API requests.
- `exAudio.py`: Audio extraction and slicing logic (using `moviepy` and `pydub`).

## Notes
- **Performance**: The first run will download the Whisper model (approx. 1GB-3GB depending on size).
- **GPU Acceleration**: If you have an NVIDIA GPU and CUDA installed, Whisper will automatically use it for faster transcription.
- **Anti-Scraping**: If you encounter errors downloading from Space URLs, ensure your `SESSDATA` is fresh and valid.
