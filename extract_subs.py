#!/usr/bin/env python3
"""Extract subtitles from YouTube videos using yt-dlp."""

import argparse
import subprocess
import sys
from pathlib import Path

import yt_dlp


def detect_language(url):
    """Detect the original language of a YouTube video."""
    with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
        info = ydl.extract_info(url, download=False)
    lang = info.get("language")
    if lang:
        return lang.split("-")[0]
    auto_captions = info.get("automatic_captions") or {}
    if auto_captions:
        return next(iter(auto_captions))
    return "en"


def main():
    parser = argparse.ArgumentParser(description="Extract subtitles from YouTube videos")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument("--lang", default=None, help="Subtitle language (auto-detected if not specified)")
    parser.add_argument("--format", default="vtt", choices=["vtt", "srt"], help="Subtitle format (default: vtt)")
    parser.add_argument("--manual", action="store_true", help="Prefer manually uploaded subs instead of auto-generated")
    parser.add_argument("--summarize", action="store_true", help="Summarize the video using Claude CLI after extracting subtitles")
    args = parser.parse_args()

    lang = args.lang or detect_language(args.url)

    out_dir = Path("subs")
    out_dir.mkdir(exist_ok=True)

    ydl_opts = {
        "skip_download": True,
        "writeautomaticsub": not args.manual,
        "writesubtitles": args.manual,
        "subtitleslangs": [lang],
        "subtitlesformat": args.format,
        "outtmpl": str(out_dir / "%(title)s [%(id)s].%(ext)s"),
    }

    # Snapshot existing files so we can find the new one
    existing = set(out_dir.iterdir())

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([args.url])
        except yt_dlp.utils.DownloadError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)

    if args.summarize:
        new_files = [f for f in out_dir.iterdir() if f not in existing]
        if not new_files:
            print("No subtitle file found to summarize.", file=sys.stderr)
            sys.exit(1)
        sub_file = new_files[0]
        print(f"\nSummarizing: {sub_file.name}\n")
        prompt = f"Summarize this video from its subtitles:\n\n{sub_file.read_text()}"
        subprocess.run(["claude", "-p", "-"], input=prompt, text=True)


if __name__ == "__main__":
    main()
