#!/usr/bin/env python3
"""Anticipation windows: 15 fps sheets around an opponent's contact so first-move latency can be coded.

usage:
  04_anticipation.py VIDEO OUT_DIR --windows "id:start[,id:start...]" [--fps 15] [--dur 1.2] [--crop 1080:900:0:1000]

Start each window ~0.5-0.8 s BEFORE the expected opponent contact so contact lands around frame 8-14.
Each sheet shows frame index and absolute time; one frame = 1000/fps ms (67 ms at 15 fps).

Coding protocol (see references/anticipation_method.md):
  1. contact frame  = first frame where opponent's racket meets the shuttle
  2. onset frame    = first frame with a visible step or dip from the player being scored
  3. latency_ms     = (onset - contact) * 1000/fps      (negative = moved before contact)
  4. direction      = right / wrong / n-a (toward where the shuttle lands)
  5. pre-set?       = was the player already low with racket up at contact
Record in a CSV: player,video,time,shot,contact_frame,onset_frame,latency_ms,direction,preset,notes
"""
import argparse, os, subprocess, glob
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('video'); ap.add_argument('out')
ap.add_argument('--windows', required=True)
ap.add_argument('--fps', type=int, default=15); ap.add_argument('--dur', type=float, default=1.2)
ap.add_argument('--crop', default='1080:900:0:1000'); ap.add_argument('--cols', type=int, default=6)
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
for win in a.windows.split(','):
    wid, start = win.split(':'); start = float(start)
    tmp = os.path.join(a.out, f'.tmp_{wid}'); os.makedirs(tmp, exist_ok=True)
    for f in glob.glob(tmp + '/*'): os.remove(f)
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(start), '-i', a.video, '-t', str(a.dur),
                    '-vf', f'crop={a.crop},fps={a.fps},scale=360:-2', '-q:v', '3', '-y', os.path.join(tmp, 'x_%02d.jpg')], check=True)
    fs = sorted(glob.glob(tmp + '/x_*.jpg')); w, h = Image.open(fs[0]).size
    rows = -(-len(fs) // a.cols)
    im = Image.new('RGB', (w * a.cols, h * rows)); d = ImageDraw.Draw(im)
    for i, f in enumerate(fs):
        x, y = (i % a.cols) * w, (i // a.cols) * h; im.paste(Image.open(f), (x, y))
        t = start + i / a.fps
        d.rectangle([x, y, x + 96, y + 16], fill=0); d.text((x + 3, y + 3), f'#{i:02d} {int(t // 60)}:{t % 60:05.2f}', fill=(255, 255, 0))
        os.remove(f)
    os.rmdir(tmp); im.save(os.path.join(a.out, f'{wid}.jpg'), quality=80); print(wid, len(fs), 'frames')
