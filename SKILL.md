---
name: badminton-session-analysis
description: Coach-style v5.0 analysis of recorded badminton games (singles or doubles) from a baseline camera. Logs every rally at 2 fps, verifies all won and lost rallies at 6 fps (creator Shot N-2, finisher Shot N, direct errors vs partner-setup feeds), measures 6-zone court vulnerability, serve-hold vs side-out splits, work-to-rest pacing & post-marathon decay, multi-smash conversion, off-the-ball readiness, and 15 fps footwork mechanics, and ships an exact standalone multi-section Court Notes report (HTML + A4 PDF) with zero false benchmarks.
---

# Badminton session analysis (v5.0)

Produce an exact, self-contained, frame-verifiable coaching report for recorded badminton games (singles or doubles). Every metric in the report is measured directly from **6 fps multi-shot strips and 15 fps biomechanical strips of the current session** — never publish discarded 2 fps draft counts ("raw vs adjusted") and never compare against older sessions that were not audited under v5.0.

## Why v5.0 works this way
1. **Full-game rally log first (2 fps), then 6 fps multi-shot verification on EVERY rally (won & lost):**
   - Sampling "pretty" frames misses errors; logging only at 2 fps misreads front-T ducks as overlaps and blames the target of a point-blank smash for their partner's loose return (`Shot N−2`).
   - v5.0 logs 100% of frames at 2 fps (`10_rally_sheets.py`), verifies every serve transition, and then inspects the decisive `3.5–5.5 s` of **all won and lost rallies at 6 fps** (`03_dense_frames.py`) so creators (`Shot N−2`), finishers (`Shot N`), direct errors, and partner-setup feeds are exact.
2. **Exact standalone truth (zero false benchmarks):**
   - Report only the verified v5.0 numbers. Never display unverified rough counts alongside verified counts, and only run session-over-session comparisons when both sessions have v5.0 logs.
3. **Complete 8-parameter performance model:**
   - **(1) Result & Momentum Swings** · **(2) 3-Phase Rally Split** (`Opening <= 5 s`, `Mid 5.5–9.5 s`, `Long >= 10 s`) · **(3) Serve-Hold % vs. Side-Out %** (by server & receiver) · **(4) Work-to-Rest Pacing & Post-Marathon (`>= 15 s`) Next-Point Record** · **(5) 6-Zone Court Vulnerability Map** · **(6) 4-Scenario Shot Selection & Multi-Smash Conversion** · **(7) Off-the-Ball Partner Discipline** · **(8) 15 fps Footwork Root-Cause & Measurable Self-Tests**.

## Workflow

1. **Probe and confirm.** Run `ffprobe` (`-analyzeduration 0 -probesize 5M` on 4K HDR), pull 3 orientation frames, identify persistent kit, note fixed background objects (e.g. wall signs), and **confirm player names and game format with the user** before logging.
2. **2 fps full-game rally sheets.** Run `scripts/10_rally_sheets.py VIDEO OUT --crop W:H:X:Y --fps 2`. Read **every sheet in order** with zero gaps. Check that 100% of serve transitions match the previous rally's winner.
3. **6 fps multi-shot verification (all won & lost rallies).** Run `scripts/03_dense_frames.py` at 6 fps over the final `3.5–5.5 s` of every rally to code exact:
   - `Server -> Receiver` and `Serve Type` (`Low` vs `Flick/High`).
   - **Won rallies:** `Finisher` (`Clean Winner` vs `Forced Error` / `Line Leave`) and `Creator / Assist` (`Shot N−2` serve, block, or smash that set up the finish).
   - **Lost rallies:** `Direct Error` (had a playable shot and missed/arrived late), `Partner Setup (Feeder -> Target)` (`Feeder` hit a chest-high return over the T, middle "hospital lift", or soft mid-court float that got `Target` killed — `1.0` fault on `Feeder`, `0` on `Target`), `Shared` (`0.5` each: loose feed + flat-footed/unready partner or un-rotated off-court run), or `Positional` (uncalled middle clash).
   - `Court Zone` (`Front-L`, `Front-R`, `Mid-L`, `Mid-R`, `Rear-L`, `Rear-R / Centre`).
4. **Compute the v5.0 match & player ledger** per `references/rally_log_method.md`:
   - **Symmetric Win Credit & Fault Weight:**
     - `win_credit` = `1.0` for an unassisted finish + `0.5` for an assisted finish (`Shot N`) + `0.5` for creating an assisted win (`Shot N−2` Assist) — summing across the pair to exact `won_rallies`.
     - `fault_weight` = `1.0 * direct_errors + 1.0 * partner_setup_caused + 0.5 * shared_faults` — summing across the pair to exact `lost_rallies`.
     - **Game Score:** `round(pair_share * 100 + (win_credit - fault_weight) * 100 / total_rallies)`. Show `Finished`, `Assists`, `Win Credit`, `Direct Err`, `Setup Feeds`, `Shared`, `Fault Wt`, and `Net` beside it.
   - **Serve-Hold % vs. Side-Out %** (split by each server and each receiver).
   - **Work-to-Rest Ratio & Post-Long-Rally (`>= 15 s`) Next-Point Record** (flagging rushed `< 15 s` rests when holding serve).
   - **6-Zone Loss Map, Multi-Smash Decay (1st balanced smash vs. 2nd/3rd deep corner overhead), and Off-the-Ball Partner Discipline.**
5. **15 fps biomechanical root-cause diagnosis** (`scripts/04_anticipation.py`) on each camera-side player's direct/shared loss cluster per `references/footwork_mechanics.md`:
   - Code **Contact-height band** (`Green` above tape / balanced high, `Yellow` chest–waist, `Red` below waist / stretched).
   - Inspect `0.5–1.5 s` before contact: split-step width & merge with recovery, dominant-foot clearance ("stuck foot"), post-overhead landing stall, and non-receiver readiness.
   - Pair **one primary mechanical adjustment + one shot-selection rule** with **two measurable self-tests** (`Shuttle Knockdown`, `Low-Serve Return Quality`, `Red-Light High-Lift Reset`, or `Land-and-Cross Timer`).
6. **Build & visually verify HTML + A4 PDF.** Populate a session copy of `templates/rally_log_data.py`, run `06_build_report.py`, `07_standalone_html.py`, and `node scripts/08_pdf.js` (expands all tabs via Playwright or local Chrome CDP into a multi-page A4 PDF). Rasterize pages with `pdftoppm` and visually inspect to confirm zero clipped tables or missing sections.
7. **Save state.** Keep `videos/` untouched; save HTML, PDF, sheets, 6 fps / 15 fps strips, and `session-log.md` in `analysis/YYYY-MM-DD/`; update `players/<Name>/<Name>_Player_Notes.md`.

## Non-negotiable reading & fairness rules
- **Camera side depth:** bigger = back, smaller/occluded = front. A front player crouched at the T with racket up while the partner smashes behind them is **textbook front-back rotation**, never an overlap.
- **Setup-shot fairness:** never penalise the target of a point-blank kill caused by a partner's chest-high serve return or "hospital lift" (`Shot N−2`).
- **Far-side opponents:** pair-level tactics and server splits only — never publish individual error counts, footwork critiques, or player scores across the net.
- **Zero false benchmarks:** never print discarded rough counts or compare against non-v5.0 sessions.

## Files
- `scripts/` `01_probe.sh`, `02_contact_sheets.py`, `03_dense_frames.py` (6 fps multi-shot), `04_anticipation.py` (15 fps root-cause), `05_key_frames.py`, `06_build_report.py`, `07_standalone_html.py`, `08_pdf.js` (Playwright + Chrome CDP fallback), `09_rally_outcomes.py`, `10_rally_sheets.py` (2 fps full game), `report.js`.
- `templates/` `head.html`, `rally_log_data.py` (v5.0 Court Notes layout), legacy `doubles_data.py` & `singles_data.py`.
- `references/` `rally_log_method.md`, `footwork_mechanics.md`, `camera_and_limits.md` (includes Pixel 11 Pro guide), `doubles_tactics.md`, `anticipation_method.md`, `rubric.md`, `sources.md`.
