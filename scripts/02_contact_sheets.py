#!/usr/bin/env python3
"""Pass 1: low-rate frames + timestamped contact sheets to locate rallies and players.

usage:
  02_contact_sheets.py VIDEO OUT_DIR [--fps 1] [--crop W:H:X:Y] [--scale 480] [--cols 6] [--rows 5]

Typical calls (1080x1920 portrait phone video):
  near side (players with backs to camera):  --fps 1 --crop 1080:900:0:1000 --scale 480
  far side  (small players beyond the net):  --fps 1 --crop 1080:300:0:1140 --scale 540 --cols 4 --rows 12

Output: OUT_DIR/f_%04d.jpg plus OUT_DIR/sheets/sheet_NNNN.jpg with mm:ss labels.
Read the sheets, write down rally windows and who is who, then move to 03_dense_frames.py.
"""
import argparse, glob, os, subprocess
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('video'); ap.add_argument('out')
ap.add_argument('--fps', type=float, default=1.0)
ap.add_argument('--crop', default=None, help='W:H:X:Y in source pixels')
ap.add_argument('--scale', type=int, default=480, help='output width')
ap.add_argument('--cols', type=int, default=6); ap.add_argument('--rows', type=int, default=5)
a = ap.parse_args()

os.makedirs(a.out, exist_ok=True)
vf = (f'crop={a.crop},' if a.crop else '') + f'fps={a.fps},scale={a.scale}:-2'
subprocess.run(['ffmpeg', '-v', 'error', '-threads', '4', '-i', a.video, '-vf', vf, '-q:v', '4', '-y',
                os.path.join(a.out, 'f_%04d.jpg')], check=True)

fs = sorted(glob.glob(os.path.join(a.out, 'f_*.jpg')))
sd = os.path.join(a.out, 'sheets'); os.makedirs(sd, exist_ok=True)
w, h = Image.open(fs[0]).size
per = a.cols * a.rows
for s in range(0, len(fs), per):
    im = Image.new('RGB', (w * a.cols, h * a.rows)); d = ImageDraw.Draw(im)
    for i, f in enumerate(fs[s:s + per]):
        t = (int(os.path.basename(f)[2:6]) - 1) / a.fps
        x, y = (i % a.cols) * w, (i // a.cols) * h
        im.paste(Image.open(f), (x, y))
        d.rectangle([x, y, x + 70, y + 22], fill=(0, 0, 0))
        d.text((x + 4, y + 4), f'{int(t // 60)}:{int(t % 60):02d}', fill=(255, 255, 0))
    im.save(os.path.join(sd, f'sheet_{s:04d}.jpg'), quality=80)
print(f'{len(fs)} frames, sheets in {sd}')
