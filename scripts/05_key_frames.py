#!/usr/bin/env python3
"""Cut clean key frames (and optional annotated 3-up panels) from a video at exact timestamps.

usage:
  05_key_frames.py VIDEO OUT_DIR --frames "name:time[:xcenter]..." [--crop-w 440 --crop-h 330 --y 1100 --scale 900x675]
  05_key_frames.py VIDEO OUT_DIR --panel "title|name1:time1:caption1|name2:time2:caption2|..."  (uses already-cut frames)

Near-side players: use the full-width crop (e.g. --crop-w 1080 --crop-h 820 --y 880, no xcenter).
Far-side players:  give an xcenter per frame to crop a 440x330 box around them and upscale 2x (frames will be soft; say so in the report).
Names like k-236-2 (player initial, m:ss, tenth) keep frames sortable and unique.
"""
import argparse, os, subprocess
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('video'); ap.add_argument('out')
ap.add_argument('--frames', default=None); ap.add_argument('--panel', default=None)
ap.add_argument('--crop-w', type=int, default=440); ap.add_argument('--crop-h', type=int, default=330)
ap.add_argument('--y', type=int, default=1100); ap.add_argument('--scale', default='900x675')
ap.add_argument('--src-w', type=int, default=1080)
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
sw, sh = map(int, a.scale.split('x'))

if a.frames:
    for spec in a.frames.split(','):
        parts = spec.split(':'); name, t = parts[0], float(parts[1])
        x0 = 0 if len(parts) < 3 else max(0, min(a.src_w - a.crop_w, int(float(parts[2]) - a.crop_w / 2)))
        vf = f'crop={a.crop_w}:{a.crop_h}:{x0}:{a.y},scale={sw}:{sh}:flags=lanczos'
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', a.video, '-frames:v', '1', '-vf', vf, '-q:v', '3', '-y',
                        os.path.join(a.out, name + '.jpg')], check=True)
        print(name)

if a.panel:
    title, *items = a.panel.split('|')
    try:
        fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 24)
    except Exception:
        fb = fs = ImageFont.load_default()
    ims = []
    for it in items:
        name, t, cap = it.split(':', 2); ims.append((Image.open(os.path.join(a.out, name + '.jpg')).resize((720, 547)), f'{t} {cap}'))
    im = Image.new('RGB', (720 * len(ims), 547 + 110), (20, 20, 20)); d = ImageDraw.Draw(im)
    d.text((14, 10), title, font=fb, fill=(255, 220, 0))
    for i, (x, c) in enumerate(ims):
        im.paste(x, (i * 720, 56)); d.text((i * 720 + 10, 56 + 547 + 12), c, font=fs, fill=(255, 255, 255))
    out = os.path.join(a.out, 'panel_' + title.lower().replace(' ', '_')[:40] + '.jpg'); im.save(out, quality=85); print(out)
