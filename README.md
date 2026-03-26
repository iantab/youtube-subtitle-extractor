# YouTube Subtitle Extractor

Extract subtitles from YouTube videos using yt-dlp, with optional AI-powered summarization via the [Claude CLI tool](https://docs.anthropic.com/en/docs/claude-code) (not the API).

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Using the wrapper script (activates venv automatically)
./subs.sh <youtube-url> [options]

# Or directly with Python (venv must be active)
python extract_subs.py <youtube-url> [options]
```

## Arguments

| Argument | Description |
|---|---|
| `url` | YouTube video URL (required) |

## Flags

| Flag | Description |
|---|---|
| `--lang LANG` | Subtitle language code (e.g. `en`, `ja`, `es`). Auto-detected from the video if not specified. |
| `--format {vtt,srt}` | Subtitle file format. Default: `vtt`. |
| `--manual` | Prefer manually uploaded subtitles instead of auto-generated captions. |
| `--summarize` | Summarize the video using the [Claude CLI](https://docs.anthropic.com/en/docs/claude-code) (`claude -p`) after extracting subtitles. Requires Claude Code to be installed. |

## Examples

```bash
# Download auto-detected language subtitles
./subs.sh "https://www.youtube.com/watch?v=VIDEO_ID"

# Download Japanese subtitles in SRT format
./subs.sh "https://www.youtube.com/watch?v=VIDEO_ID" --lang ja --format srt

# Download manual subtitles and summarize with Claude
./subs.sh "https://www.youtube.com/watch?v=VIDEO_ID" --manual --summarize
```

Subtitles are saved to the `subs/` directory with the format `{video title} [{video id}].{lang}.{ext}`.
