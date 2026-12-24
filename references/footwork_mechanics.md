# Footwork mechanics, contact height, and root-cause diagnosis (v4)

Use this guide **only after** the full rally log is built and verified. Never scan a game looking for pretty frames; pick the **largest cluster of lost rallies** from the log (for example, 4 rallies lost low/wide on the forehand side, or 3 lost straight after an overhead), extract 15 fps windows with `scripts/04_anticipation.py` or `scripts/03_dense_frames.py`, and trace each loss backwards along this causal chain:

`Rally-Log Outcome Cluster -> Contact Height & Shot Risk -> Footwork Root Cause -> One High-Leverage Adjustment -> Measurable Self-Test`

## 1. Contact-height & shot-risk bands (what to code at impact)

From a baseline camera, you cannot see grip pressure or tight net spin, **but you can reliably see contact height relative to the player's body and net tape**, plus body balance. Code each logged lost rally's final camera-side touch into one of three bands (adapted from Get Good At Badminton & Badminton Insight's Traffic-Light model):

| Band | Visual cue in 15 fps frames | Tactical meaning |
|---|---|---|
| **Green (Attacking / Early)** | Contact above net tape (forecourt) or high in front of the body (rear court); chest upright, balanced base. | High-percentage attack zone. Losing from here is usually an **unforced error** (execution/aim) or a missed rotation. |
| **Yellow (Neutral)** | Contact between chest and waist; feet set or controlled lunge; shuttle taken mid-court. | Rally-construction zone. Focus on depth, flat drives, and keeping formation. |
| **Red (Late / Below Waist — "Blocking/Netting Far")** | Contact **below waist height** or well below net tape; player stretched, folding at the waist, or reaching far from the body. | Low-percentage zone. Blocking or netting far from below waist height is physically hard to control and pops lifts up for kills. Only a high, safe defensive reset works here; trying a tight or aggressive shot from Red is a **high-risk error**. |

**Why this matters:** When a player keeps losing rallies in the **Red** band, the real bug is rarely "bad net touch" or "weak wrist" — it is **arriving late**, which is almost always a **footwork / split-step / recovery** problem one second earlier.

## 2. Footwork root-cause checklist (inspect 0.5–1.5 s BEFORE the Red contact)

On dense frames (15 fps) of the clustered lost rallies, check these four mechanics in order:

1. **Split-step size & merge with recovery (GGAB — Lakshya Sen / Christo Popov model)**
   - *What good looks like:* A **bigger, wider, dynamic split step** (shoulder-width or wider, knees bent, landing right as the opponent hits) **merged directly into the recovery step** so elastic energy carries the player into the first step.
   - *Fault to flag:* Tiny/passive hop, landing flat-footed, splitting too early (stalling before contact) or too late (still walking/recovering when the opponent strikes).
2. **Stuck / anchored dominant foot (GGAB — Lakshya Sen dominant-foot clearance)**
   - *What good looks like:* During the recovery/split reset, the **dominant (racket) foot lifts/unweights cleanly** off the floor so the player can push explosively in any direction with zero inertia lag.
   - *Fault to flag:* Dominant foot stays heavy, flat, or dragged on the court surface during recovery, causing a micro-delay that makes the player arrive fractionally late to the net or wide forehand.
3. **Post-overhead recovery stall (doubles & singles)**
   - *What good looks like:* After a jump smash or rear-court overhead, the scissor-kick landing immediately flows into a push-off toward base/centre and a live split step before the opponent's block crosses the net.
   - *Fault to flag:* Holding the follow-through, wide locked straddle after landing, or ball-watching the smash until the reply is already past the front player.
4. **First-3-shots readiness (Tobias Wadenka / Badminton Insight)**
   - *What good looks like:* Receiver near short service line, racket up at chest, knees loaded; server immediately raises racket and covers the net/mid-court after releasing the serve; non-receiver covers own half.
   - *Fault to flag:* Upright stance with racket down at hip/knee on serve or receive, causing 2–4 second rally losses before any real exchange starts.

## 3. Forced vs. Unforced error tagging (only when frames clearly show it)

Do not guess error type when the shuttle is invisible. Tag only when posture + timing make it clear:
- **Unforced error:** Player was in **Green or Yellow** (balanced, on time) and still lost the point on their own shot (net/out).
- **Forced error:** Player was pushed into **Red** (late, stretched, below waist, or wrong-footed by a sharp opponent shot/sequence) and could not recover.
- **Tactical/positional breakdown:** Neither player moved, both went for the middle, or pair stayed side-by-side after their own smash / front-back after their own lift.

## 4. Pick ONE high-leverage adjustment per player

Avoid giving a player 5–6 unrelated faults. From the rally log + 15 fps root-cause check:
1. State **How they play** (what wins them rallies in the log — preserve their weapon).
2. Name the **#1 Loss Cluster** (e.g., "4 of 7 losses were low/wide forehand reaches in Red band").
3. Give **ONE primary mechanical adjustment** (or two tightly coupled cues, e.g., *"bigger split step merged with recovery + lift dominant foot on reset"*).
4. Pair it with **ONE measurable self-test** so the player can test on court whether the change actually makes them faster.

## 5. Measurable self-test drills ("Test It Yourself")

Every primary adjustment must include a timed or scored test the player can run themselves (and re-test after 1–2 weeks):

- **Shuttle Knockdown (GGAB speed & split-step test):**
  - *Setup:* Place shuttles (or cones) in the target corners (e.g. front-right, front-left, mid-right) and put a phone running a timer / random-corner timer at one corner.
  - *Protocol:* Run 10–12 shadow reps touching/knocking down each corner and returning to base with a live split step. Time the set with your **old footwork**, rest 2 minutes, then run the exact same set using the **new adjustment** (bigger split step + lifting dominant foot).
  - *Pass signal:* Faster total time OR visibly earlier arrival with upright chest (no waist-folding).
- **First-3-Shots Pressure Test (doubles & singles):**
  - *Setup:* Partner/feeder serves 20 mixed serves (short + flick).
  - *Protocol:* Play out only shots 1, 2, and 3 at match pace. Track how many of the 20 you finish in **Green/Yellow** (attacking or neutral) vs. **Red** (forced to lift late or lost outright).
  - *Target:* >= 14/20 neutral-or-better before raising pace.
- **Land-and-Cross Recovery Timer (post-overhead losses):**
  - *Setup:* Shadow or fed overhead in one rear corner, followed by a timed sprint-and-lunge to the opposite front corner.
  - *Protocol:* 4 sets of 8 each side. Count steps (aim for <= 3 clean steps after landing) and record whether you arrive with racket above waist height.
- **Red-Light Reset Drill (cutting unforced errors):**
  - *Setup:* Feeder hits wide/low shots that force a Red-band reach (below waist).
  - *Protocol:* 3 sets of 15. Rule: any shot taken below waist height **must** be a high, deep defensive lift or safe cross-court block (no tight net gambles). Score clean resets out of 15.

## 6. Doubles Setup-Shot (`Shot N−2`) & Scenario Shot-Selection Rules (v4.1)

Before blaming footwork on a lost rally, check the **6 fps strip of the last 3–4 seconds**:
1. **Separate Setup Quality from Defender Footwork:**
   - If `Shot N−2` was a **chest-high serve return over the T**, a **short mid-court "hospital lift"**, or a **floating half-court drop**, tag `Partner Setup` on the setup hitter — even an elite split step rarely saves a point-blank net kill from 2 metres away.
   - Only run 15 fps footwork fault diagnosis on **Direct** and **Shared** losses where the shuttle was genuinely reachable with an on-time split step.
2. **Rear-Court Overhead Traffic-Light Discipline:**
   - **Green (behind shuttle, balanced inside baseline):** steep smash or crisp drop, with partner crouched at the T.
   - **Yellow (moving laterally or deep at baseline):** 70–80% pace placement smash to middle/hip, or deep attacking clear — **do not** force sideline winners off-balance.
   - **Red (late, leaning backward in rear-left/backhand corner, or landing off-court on tramline):** high, deep defensive clear to centre-back so you have time to recover before the reply crosses the net.
3. **Non-Receiver Readiness Rule on Serve Return:**
   - When your partner receives serve, your racket must already be at chest height and knees loaded *before* the opponent strikes Shot 3 — never stand upright watching your partner's return.
