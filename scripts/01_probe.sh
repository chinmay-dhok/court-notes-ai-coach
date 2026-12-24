#!/usr/bin/env bash
# List videos in a folder with duration, resolution, fps, codec.
# usage: 01_probe.sh /path/to/session_folder
set -euo pipefail
DIR="${1:-.}"
shopt -s nullglob nocaseglob
for f in "$DIR"/*.mp4 "$DIR"/*.mov "$DIR"/*.mkv; do
  echo "== $(basename "$f")"
  ffprobe -v error -select_streams v:0 \
    -show_entries stream=codec_name,width,height,r_frame_rate:format=duration \
    -of default=noprint_wrappers=1 "$f" | sed 's/^/   /'
done
