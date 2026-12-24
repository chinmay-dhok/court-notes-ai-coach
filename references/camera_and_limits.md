# Camera setup and what it can and cannot show

Current setup: Pixel phone on the floor behind the user's own baseline, portrait 1080x1920 at 30 fps, HEVC. Files like `PXL_YYYYMMDD_HHMMSS.VB-01.COVER.mp4`; a ~4.5 min doubles game is ~680 MB, a 9 min singles game ~1.35 GB. Keep the originals; never stage them into a chat sandbox (too large). Run ffmpeg where the files are.

## Crops that work for this setup (source pixels)
- Near side, full body + a bit of far court: `crop=1080:820:0:880` (dense frames) or `1080:900:0:1000` (contact sheets).
- Far side band: `crop=1080:300:0:1140` for sheets; `crop=1080:380:0:1100` for dense; key frames `440x330` box around the player at y=1100-1115, upscaled x2.
- Portrait video from a phone can carry a rotation side-data tag; ffprobe reports 1920x1080 with rotation, ffmpeg auto-rotates. Check the first sheet.

## Can judge
Stance height, knee bend, racket height, first step timing and direction, lunge shape, body rotation on overheads (near side), landings, court position of all four players, serve stance, who takes the middle.

## Cannot judge (say it in the report every time)
- Grip and grip pressure (backs to camera near side; too small far side).
- Clear depth, net-shot tightness, smash steepness (shuttle flies at/away from the lens).
- Far-side detail: contact point, wrist, facial cues.
- Anything during obstructions (person walking in front, phone pickup) — list the time ranges skipped.
- Audio/calls between partners unless audio is analysed separately.

## Better next time (suggest, don't nag)
Raise the phone to ~1.5 m on a tripod at the baseline corner; 60 fps if available makes anticipation timing twice as precise; a second phone on the far baseline makes far-side players scorable at the same confidence.

## Landscape 4K clips (Nov 2026 onwards)
Pixel 4K HDR, 3840x2160, 30 or 60 fps, 3 to 5 GB per game. ffprobe hangs on stream analysis: use `-analyzeduration 0 -probesize 5M`. Decode is slow, so extract in 60 s chunks (`scripts/10_rally_sheets.py` does this and resumes).
Crops used: camera-side pair plus far court `2600:1150:800:1000` (11 Nov game 1); far pair only `1400:600:1600:1380`. Check the first sheet and adjust; the phone is not in the same spot each day.

## Reading traps found the hard way
- On the camera side the **bigger** player is at the **back**; the smaller or hidden one is in front.
- Fixed objects (a yellow wall sign at this venue) show in every frame and look like a shuttle. Note them first.
- The shuttle is rarely visible at sheet size. Read rally endings from the players, not from the shuttle.
- A clip filmed from far back or tilted (11 Nov game 2) leaves the far pair too small for anything but results.
- Ask for: phone behind the user's own baseline for every game, level, same spot; score called aloud before each serve.

## Pixel 11 Pro optimal setup (added Nov 2026)
- **Turn Video Boost OFF (`VB-01.COVER.mp4` trap):** Video Boost caps recordings at **10:00** (cutting off games mid-match) and locks the on-device `.COVER.mp4` file to 1080p @ 30 fps. Record standard on-device video instead.
- **Resolution & FPS:** **4K at 60 fps** (best shuttle & split-step clarity, 16.7 ms/frame) or **1080p at 60 fps** (smaller ~900 MB files), with **10-bit HDR OFF** (SDR decodes faster and avoids ffprobe hangs).
- **Orientation & Lens:** **Landscape** (eliminates the 55% ceiling/floor waste of portrait and stops sideline lunges from clipping off-screen). Use **`1x` Main (82° FoV)** if `>= 2.5 m` behind baseline; use **`0.7x` or `0.5x` Ultrawide (48 MP ƒ/1.7, 123° FoV)** if the back wall is `< 2.0 m` behind the baseline.
- **Height & Corner Offset:** Tripod at **`1.4–1.7 m` (chest/eye height)** placed **`1.0–1.5 m` left or right of the centre line** behind the baseline. Looking slightly downward over the net tape reveals shuttle depth (mid-court float vs. baseline lift), and the slight diagonal offset stops the rear player from hiding the front/T player.
- **Focus & Stabilization:** Tap-and-hold the net tape to **lock AE/AF** before starting; use **Standard** stabilization (avoid Active mode, which crops FoV and dims indoor shutter speed).
