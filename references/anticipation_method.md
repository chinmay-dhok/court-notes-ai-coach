# Anticipation coding method

Adapted from Roberts, Keen & Kawycz (Liverpool Hope), who coded badminton serve returns from match video in Kinovea at 25 Hz.

## Protocol
1. Extract a window at 15 fps (one frame = 67 ms) starting 0.5-0.8 s before the opponent's expected contact: `scripts/04_anticipation.py`.
2. **Contact frame**: first frame where the opponent's racket meets the shuttle (shuttle visibly leaving the strings). If the racket is hidden, use the frame where the shuttle first appears on its new path and note "estimated".
3. **Onset frame**: first frame where the scored player shows a step, a dip (knee flex / split-step landing) or a clear weight shift toward the shuttle. A racket lift alone does not count; the study used whole-body movement.
4. **Latency** = (onset - contact) x 67 ms. Negative = moved before contact. "Already moving" = was travelling at walking pace through contact (record separately; it is neither quick nor set).
5. **Direction**: right / wrong / n-a, judged against where the shuttle actually lands. A corrected wrong first step counts as wrong.
6. **Pre-set**: yes if, at the contact frame, the player is low with knees bent and racket up. A pre-set player often needs only a weight shift; report "pre-set" instead of a latency in that case.
7. Per player report: median latency over timed windows, count right/total, number of windows, and one example sheet in the report.

## Benchmarks (serve receive, university matches, 25 Hz)
- Skilled (>3 yrs, team players): median 184 ms, 9/10 correct.
- Less skilled (0.5-3 yrs): median 322 ms, 6/10 correct.
Treat as a yardstick, not a pass mark: mid-rally reads differ from serve receive, and our 15 fps adds +/-67 ms.

## 29 Oct 2026 results (for comparison next time)
- Player A singles: 7 timed -> median ~115 ms, 9/10 right; doubles ~130 ms. Starts from tall, racket-down position.
- Partner B: ~250 ms (3 timed), 4/4 right, usually pre-set low.
- Opponent A ~130 ms (2), Opponent B ~130 ms (3), partner ~130 ms (1).

## CSV layout
`player,video,time,opponent_shot,contact_frame,onset_frame,latency_ms,direction,preset,notes`
