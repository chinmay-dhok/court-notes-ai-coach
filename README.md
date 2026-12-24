<div align="center">

<img src="assets/hero-banner.svg" alt="Badminton Session Analysis v5.0 Hero Banner" width="100%"/>

<br/>

[![Version](https://img.shields.io/badge/version-v5.0-D7E54A?style=for-the-badge&labelColor=16202B)](SKILL.md)
[![Works With](https://img.shields.io/badge/AI_Agents-Antigravity_%7C_Claude_%7C_ChatGPT_%7C_Gemini_%7C_Cursor-D9483F?style=for-the-badge&labelColor=16202B)](#use-with-any-ai-assistant)
[![Output](https://img.shields.io/badge/Deliverables-Interactive_HTML_+_GIFs_+_A4_PDF-1F8A5B?style=for-the-badge&labelColor=16202B)](#pipeline-quickstart)

**Turn a single phone video filmed behind your baseline into a coach-grade, frame-verified badminton report — complete with looping rally GIFs, symmetric `Shot N−2` playmaker/setup attribution, 15 fps footwork biomechanics, and a print-ready A4 PDF.**

</div>

---

## ✨ Why v5.0 Exists (No Cherry-Picked Frames, No False Blame)

Most AI video reviews fail in two ways:
1. **Sampling bias:** Picking 10 "cool" jump-smash frames ignores the shuttles a player never reached and misreads between-rally walks as live play.
2. **Last-touch blame in doubles:** If Partner A floats a chest-high short-serve return over the T (`Shot N−2`) and the opponent kills it at Partner B's feet (`Shot N`), naive tracking blames Partner B.

**`badminton-session-analysis` v5.0 fixes both:**

<img src="assets/pipeline-architecture.svg" alt="v5.0 4-Stage Analysis Pipeline" width="100%"/>

- **Stage 1 — 2 fps Full-Game Rally Log (`10_rally_sheets.py`):** Every single second of the match is tiled onto timestamped contact sheets and logged in chronological order. 100% of serve transitions are cross-checked against rally winners.
- **Stage 2 — 6 fps Multi-Shot Verification (`03_dense_frames.py`):** Every won and lost rally is audited across its final `3.5–5.5 s` (`167 ms/frame`) to weight **`Shot N−2` symmetrically**:
  - **Won Rallies:** Solo finishes earn `1.0`; assisted finishes split **`0.5 Creator (Shot N−2 Assist) + 0.5 Finisher (Shot N)`**.
  - **Lost Rallies:** Separates **Direct Errors (`1.0`)** from **Partner-Setup Feeds (`1.0` on the feeder who popped up the "hospital lift" or T-float, `0` on the target)** and **Shared Faults (`0.5` each)**.
- **Stage 3 — 8-Parameter Tactical + 15 fps Biomechanical Engine (`04_anticipation.py`):**
  - Measures **Serve-Hold % vs. Side-Out %**, **Work-to-Rest Pacing & Post-Marathon (`>= 15 s`) Decay**, **6-Zone Court Vulnerability**, **Multi-Smash Decay (`1st` vs `2nd/3rd` corner overhead)**, **Off-the-Ball Front-T Discipline**, and **15 fps (`67 ms/frame`) Split-Step & Dominant-Foot Clearance** (inspired by *Get Good At Badminton*, *Badminton Insight*, *Tobias Wadenka*, and *BWF Level 2* frameworks).
- **Stage 4 — Interactive "Court Notes" HTML + A4 PDF (`06` → `08_pdf.js`):**
  - Ships one standalone offline `.html` (with live looping rally GIFs, SVG scoreworm, pulsing 6-zone court heatmap, animated doubles rotation simulator, rally filter pills, dark/light mode, and self-test progress rings) **plus** a multi-page A4 `.pdf` via Playwright or zero-dependency Chrome DevTools Protocol.

---

## 🎥 Recommended Camera & Tripod Setup (Animated Guide)

<img src="assets/camera-setup-animated.svg" alt="Animated Badminton Camera Angle & Tripod Guide" width="100%"/>

| Parameter | Recommended Setting | Why It Matters for AI Frame Coding |
| :--- | :--- | :--- |
| **Height** | **`1.4 m – 1.7 m`** (chest/eye tripod or back-wall clamp) | Looking slightly downward over the net tape separates **mid-court floats** from **deep baseline lifts**. |
| **Horizontal Offset** | **`1.0 m – 1.5 m` left or right** of the centre T-line | Stops the rear-court player from eclipsing the front-T player during serves and front-back smash rotations. |
| **Orientation & Lens** | **Landscape** · `1x` Main (`>= 2.5 m` space) or `0.7x / 0.5x` Ultrawide (`< 2.0 m` space) | Eliminates the 55% ceiling/floor waste of portrait mode and prevents wide sideline lunges from clipping off-screen. |
| **Resolution & FPS** | **`4K @ 60 fps`** *(or `1080p @ 60 fps`)* · **SDR (10-bit HDR OFF)** | `60 fps` cuts frame spacing to **`16.7 ms`**, doubling shuttle-contact and split-step timing precision. |
| **Pixel Pro Gotcha** | Turn **Video Boost OFF** & lock **AE/AF** on net tape (`2 s` press) | Pixel Video Boost (`.VB-01.COVER.mp4`) enforces a hard **10:00 cut-off** mid-game and locks local previews to `30 fps`. |

---

## 🤖 Use With Any AI Assistant

This repository follows the open **`SKILL.md` + scripts + references** standard, so you can drop it into **any** modern coding or multimodal AI agent:

### 1. Google Antigravity
```bash
git clone https://github.com/chinmay-dhok/court-notes-ai-coach.git \
  ~/.gemini/config/skills/badminton-session-analysis
```
Then tell Antigravity:
> *"Analyse my badminton video in `~/Badminton/videos/game1.mp4` using the v5.0 badminton-session-analysis skill."*

### 2. Claude Code & Claude Desktop
- **Claude Code (CLI):**
  ```bash
  git clone https://github.com/chinmay-dhok/court-notes-ai-coach.git \
    ~/.claude/skills/badminton-session-analysis
  ```
- **Claude Desktop / Web (Custom Skill Upload):** Zip the repo (`zip -r badminton-skill.zip SKILL.md scripts templates references`) and upload under **Settings → Capabilities → Skills**.

### 3. Gemini CLI & Google AI Studio
- **Gemini CLI:** Clone into `~/.gemini/skills/badminton-session-analysis` (or reference `@SKILL.md` in your workspace).
- **Google AI Studio:** Upload `SKILL.md`, `references/rally_log_method.md`, and `references/footwork_mechanics.md` as System Instructions, run `scripts/10_rally_sheets.py` locally to generate the 2 fps sheets, and drop the sheets into the prompt.

### 4. ChatGPT / OpenAI Codex CLI
- **Codex CLI:**
  ```bash
  git clone https://github.com/chinmay-dhok/court-notes-ai-coach.git \
    ~/.codex/skills/badminton-session-analysis
  ```
- **ChatGPT Desktop / Plus (Projects):** Add `SKILL.md` + `references/*.md` to **Project Files**, run the local helper scripts (`10_rally_sheets.py` and `03_dense_frames.py`) on your video, and upload the contact sheets for ChatGPT to log and populate `session_data.py`.

### 5. Cursor, Windsurf, Cline & Roo Code
Clone into `.agents/skills/badminton-session-analysis` inside your Badminton workspace or symlink `SKILL.md` into `.cursor/rules/badminton-session-analysis.mdc` — all four agents have terminal + vision support to run `ffmpeg`, read the generated sheets, and build the HTML/PDF report end-to-end.

---

## ⚡ Pipeline Quickstart (Manual CLI)

**Prerequisites:** `ffmpeg` / `ffprobe`, Python `3.10+` (`pip install -r requirements.txt` for `Pillow`), Node.js `20+` + Google Chrome *(or `playwright`)*.

```bash
# 1. Probe video stream & rotation metadata
scripts/01_probe.sh ~/Badminton/videos

# 2. Render 2 fps full-game timestamped contact sheets (70 frames/sheet)
python3 scripts/10_rally_sheets.py VIDEO.mp4 work/sheets --fps 2 --crop 1080:880:0:740

# 3. Extract 6 fps multi-shot strips (3.5–5.5 s) for Shot N−2 creator & setup verification
python3 scripts/03_dense_frames.py VIDEO.mp4 work/multi6 multi --windows "r12:209.5:3.5,r19:339.5:5.0" --fps 6 --crop 1080:880:0:740

# 4. Extract 15 fps biomechanical root-cause strips (67 ms/frame)
python3 scripts/04_anticipation.py VIDEO.mp4 work/rc15 --windows "c_r15:267.0,c_r20:363.5"

# 5. Build standalone interactive HTML (with embedded WebPs & GIFs) + A4 PDF
cp templates/rally_log_data.py my_game_data.py   # populate verified v5.0 data
python3 scripts/06_build_report.py my_game_data.py
python3 scripts/07_standalone_html.py site_out Court_Notes.html
node scripts/08_pdf.js Court_Notes.html Court_Notes.pdf
```

---

## 📂 Repository Structure

```text
badminton-session-analysis/
├── SKILL.md                        # Master v5.0 agent workflow & fairness rules
├── assets/                         # Animated SVG guides (hero, camera angle, pipeline)
├── scripts/
│   ├── 01_probe.sh                 # Safe ffprobe wrapper (4K HDR & rotation aware)
│   ├── 03_dense_frames.py          # 6 fps multi-shot strips for Shot N−2 audit
│   ├── 04_anticipation.py          # 15 fps (67 ms) split-step & footwork strips
│   ├── 06_build_report.py          # Court Notes HTML compiler + SVG court simulator
│   ├── 07_standalone_html.py       # Offline base64 bundler (.webp + animated .gif)
│   ├── 08_pdf.js                   # Multi-page A4 PDF renderer (Playwright + Chrome CDP)
│   ├── 10_rally_sheets.py          # Resumable 2 fps full-game sheet generator
│   └── report.js                   # Interactive tabs, filters, court animation & drills
├── templates/
│   ├── head.html                   # Court Notes design system, dark mode & animations
│   └── rally_log_data.py           # Reference data module template
└── references/
    ├── rally_log_method.md         # Symmetric Shot N−2 scoring & 8-parameter spec
    ├── footwork_mechanics.md       # Green/Yellow/Red bands, Popov split & self-tests
    ├── camera_and_limits.md        # Camera bounds & Pixel 11 Pro 4K60 checklist
    ├── doubles_tactics.md          # Front-back, side-by-side & middle-rule checklist
    ├── anticipation_method.md      # Perceptual-cognitive latency coding (Roberts et al.)
    └── sources.md                  # BWF, academic & pro-coaching citations
```
