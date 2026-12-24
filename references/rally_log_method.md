# Rally log, 6 fps multi-shot verification & v5.0 parameters

Build the 2 fps log across 100% of the video first, verify serve consistency, and then run **6 fps multi-shot strips (`3.5–5.5 s`) on every rally (won & lost)** so every number in the report is exact. Never publish unverified 2 fps rough counts or compare against sessions built with older methods.

## 1. 2 fps full-game pass (`scripts/10_rally_sheets.py`)
Record for every rally in chronological order:
`n, start_s, end_s, length_s, server, winner, phase`
- **winner** = confirmed by **both** shuttle pickup/pass over the net **and** who serves the next rally.
- **phase** = `Opening` (`<= 5.0 s` / first 3 shots), `Mid` (`5.5–9.5 s`), or `Long` (`>= 10.0 s`).
- **Mandatory self-check:** 100% of serve transitions must match the winner of the previous rally before proceeding.

## 2. 6 fps multi-shot verification (`scripts/03_dense_frames.py`, all won & lost rallies)
Extract the decisive `3.5–5.5 s` of every rally at 6 fps (`167 ms/frame`) and code:
- **Server -> Receiver & Serve Type:** `Low` vs `Flick/High`.
- **On Won Rallies:**
  - `Finisher`: camera-side player whose shot won outright (`Clean Winner`) or forced the final error / line leave (`Forced Error`).
  - `Creator / Assist` (`Shot N−2`): partner's tight low serve, mid-court block, or rear smash that set up the finish.
- **On Lost Rallies:**
  - `Direct Error (<Player>)`: player had a playable ball (or missed their own serve/return/overhead) and lost the point (`1.0` fault weight).
  - `Partner Setup (<Feeder> -> <Target>)`: `Feeder` hit a chest-high return over the T, short middle "hospital lift", or soft mid-court float (`Shot N−2`) that got `Target` killed point-blank or forced an impossible cross-court dive (`1.0` fault weight on `Feeder`, `0` on `Target`).
  - `Shared (<P1 + P2>)`: loose `Shot N−2` combined with partner standing upright/flat-footed/unready on a diggable ball, or un-rotated off-court momentum (`0.5` fault weight each).
  - `Positional`: uncalled centre clash where neither moved or rackets clashed (`0.5` each).
- **Court Zone (6-zone grid):** `Front-Left`, `Front-Right`, `Mid-Left`, `Mid-Right`, `Rear-Left`, `Rear-Right / Centre`.

## 3. Exact v5.0 Ledger & Parameters (mandatory in every report)

1. **Player Ledger & Symmetric v5.0 Game Score:**
   - **Symmetric `Shot N−2` rule:** Just as a loose `Shot N−2` setup on a lost rally carries fault, a forcing `Shot N−2` setup (`Assist`) on a won rally shares win credit:
     - `win_credit = 1.0 * solo_finishes + 0.5 * assisted_finishes + 0.5 * assists` (pair sum = exact `won_rallies`).
     - `fault_weight = 1.0 * direct_errors + 1.0 * partner_setup_caused + 0.5 * shared_faults` (pair sum = exact `lost_rallies`).
     - `Game Score = round(pair_share * 100 + (win_credit - fault_weight) * 100 / total_rallies)`.
   - Display columns: `Player | Finished | Assists | Win Credit | Direct Err | Setup Feeds (N−2) | Shared | Fault Wt | Net | Game Score`.
2. **Serve-Hold % vs. Side-Out % & Per-Receiver Split:**
   - **Serve-Hold %:** points won on own serve / own serves (plus points per service inning, per server).
   - **Side-Out %:** points won on opponent serve / opponent serves (split by opponent server and by camera-side receiver).
3. **Work-to-Rest Ratio & Post-Marathon (`>= 15 s`) Next-Point Record:**
   - Compute `total_live_play_s`, `mean_rally_s`, `total_rest_s`, `mean_rest_s`, and `Work : Rest` ratio.
   - Tabulate every rally `>= 15 s`, the rest seconds taken before the next serve (highlighting when the camera-side pair held serve and controlled the clock), and the win/loss result of the **next rally**.
4. **6-Zone Court Vulnerability Map:**
   - Count lost rallies by court zone (`Front-L`, `Front-R`, `Mid-L`, `Mid-R`, `Rear-L`, `Rear-R / Centre`) with timestamps and tactical cause.
5. **4-Scenario Shot Selection & Multi-Smash Conversion:**
   - (a) Own Serve & 3rd Shot, (b) Service Return (low vs. flick), (c) Rear-Court Overheads (`1st balanced Green-light smash` vs. `2nd/3rd deeper Yellow/Red corner overhead`), (d) Under-Pressure Defence & Red-Band (`< waist`) Reset Quality.
6. **Off-the-Ball Partner Discipline:**
   - Audit (a) Front-T crouch with racket up during partner's rear smash, (b) Non-receiver loaded knees & chest-high racket during partner's serve return, and (c) Cross-court cover when partner's momentum carries wide off-court.
