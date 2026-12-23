# Mechanics and Interaction — Balance Beam: The Weight of Memories

Owner of player actions, controls, rule tables, state transitions, objects, tutorial, hints, failure/recovery and mastery arcs. The numeric system model and update order live in `simulation.md`; level data and progression live in `levels.md`; timings and reward colour steps live in `references/game-feel-and-reward.md` and `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`.

## 1. Core loop and play layers

### Core loop statement

**Intention** ("This beam tilts left; the music box must be on the right, but it is too heavy") → **Action** (walk to the lens post, enter Focus Beam view, resonate the music box shard, drag the counterweight closer to the pivot) → **System response** (shard delta changes effective mass from 1.0 to 6.0 st; torque recomputes; beam tilt eases toward zero) → **Feedback** (signed mass chips move, Memory Card shows the one-line memory, torque arc settles into the green centre, brass ratchet clicks) → **Consequence** (link gear turns, the bridge aligns and the island section restores) → **Next decision** (continue through the bridge, read an optional shard, or stop at the level's clean afterglow).

```text
Explore island → approach Lens Post → Focus Beam view
      ↑                                      │
      │                                      ▼
Bridge restores / story beat ← Balance holds 0.5 s ← Place, pivot, invite, resonate
      │                                      │
      └──── next mechanism / chapter ────────┴── hint, undo, reset, slip recovery
```

### Play layers

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Feel each placement and reveal | Select/move an object, shift pivot, resonate a shard | 100 ms selection/tick, signed mass chip update, torque arc tween 250 ms, pitch step | Competence, calm | Immediate causal feedback supports agency and learning (Research: self-determination; Heuristic: feedback latency and game feel). |
| Level / puzzle | 4–8 min | Solve all required goals for a level | Read mechanism, reveal needed shards, arrange masses/pivots, hold balance 0.5 s | Memory reveal, beam click, bridge alignment, 4–6 s afterglow, story line, autosave | Competence, curiosity | "Aha" insight from a fair deterministic system; Reward Prediction Error (Research) and flow/sawtooth pacing (Heuristic). |
| Session | 20–35 min | Complete 2–4 puzzles and one story beat, then stop cleanly | Chain puzzles on the chapter map, read short beats, choose when to finish | Chapter resto progress, Echo Log entry, explicit "Progress saved" closure | Calm, relatedness | Peak-end rule and autonomy-supportive stopping (Heuristic; SDT autonomy Research). |
| Daily | 1 day | `N/A — premium single-player story adventure; no daily loop, streak, event or notification is designed.` | — | — | — | Deliberately not targeted; see `module-activation.md` Retention N/A. |
| Long-term | 2.5–4 h | Complete four chapters, optional shards, Attuned marks and one of three endings | Master all beam/memory combinations, revisit for optional shards, make the final choice | Chapter restoration cinematics, Echo Log completion, epilogue cards | Curiosity, autonomy, relatedness | Narrative transportation (Heuristic), ownership (Heuristic), autonomy of a consequential non-scored choice (Research: SDT). |

### Timed sequences

- **Second-by-second loop:** see the tilt and stress dial (0–2 s) → open Focus view (0.1 s) → hover/select object to read apparent or true mass and arm (0.5–2 s) → choose resonate or placement (0.5–1 s) → watch the beam settle (0.35 s) → evaluate the new torque (1–3 s) → repeat or leave Focus view.
- **Minute-by-minute loop:** read the puzzle goal card (5 s) → identify which beams are linked (10–20 s) → reveal one to three shards (30–90 s) → test a configuration (30–60 s) → adapt pivot or living weight (30–90 s) → hold balance for 0.5 s → afterglow and story beat (6–10 s).
- **Session loop:** Main Menu → Continue → chapter map → 2–4 levels → chapter beat → "Progress saved" → return to map or quit. A session has no forced timer and no login/streak pressure.
- **Natural stopping point:** after each level's afterglow and autosave, and after each chapter's closing beat. The pause menu always shows "Leave to map — puzzle progress in this level resets; discovered memories and story are kept."

## 2. Controls

Input is mapped to **intents**, not device events; gamepad and keyboard/mouse are first-class. The touch column is `N/A — touch is not a launch input (ASM-002)`; the layout leaves room for a future port. On-screen prompts show the active device glyph.

| Control ID | Action | Keyboard / mouse | Gamepad | Tolerance / hit box | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move Balan left/right | A / D or Left / Right arrow | Left stick horizontal | Walk speed 3.2 sp/s; 120 ms acceleration; no precise platforming required | `ANM-CH-001-walk`, `SFX-MOVE-001` soft tick every 0.28 s; no haptic | Holding both directions stops; input ignored while paused, story card or popup is open. |
| `CTRL-02` | Interact / confirm | E, Space or Enter; left click on interactable | South button (A / Cross) | Interact radius 1.5 sp; UI confirmation target at least 48×48 px at 1080p | `ANM-UI-001-pressed`, `SFX-UI-001`; `HAP-001` light | Rapid double press debounced 300 ms; invalid target plays `SFX-GP-012` soft denial and changes nothing. |
| `CTRL-03` | Open / close Focus Beam view | Tab near a Lens Post; Tab or Esc to close | North button (Y / Triangle) near Lens Post; B / Circle to close | Lens Post radius 1.5 sp | `ANM-CAM-001-focus-in` 260 ms, `SFX-UI-003`; haptic none | Opening is blocked while Slip/Story/Pause overlays are open; closing with no changes keeps state; Focus view can be reopened at the same post. |
| `CTRL-04` | Resonate a memory shard | R near a shard object in Explore, or select shard in Focus and press Space/R | West button (X / Square) | Shard hit radius 0.9 sp; focus selection snaps within 0.35 sp | `ANM-VFX-003-resonance` 480 ms, `SFX-MEM-001-v1..v3`, `HAP-002` medium | Already-revealed shard re-opens its Memory Card without changing mass; cages show locked message and hint tier 1 instead of failing. |
| `CTRL-05` | Select and place beam object | Mouse: click-drag object token to an empty slot, release; keyboard: Q/E cycle object, Left/Right cycle target slot, Space confirm | Left stick moves reticle; South selects; left stick moves ghost; South drops; East cancels | Slot snap radius 0.45 sp; dragging ghost snaps to nearest valid slot; invalid slot shows red outline + lock icon (not colour-only) | `ANM-GP-001-lift`, `ANM-GP-002-place`, `SFX-GP-001-v1..v3`, `HAP-001` | Release outside a valid slot cancels and returns object; occupied, blocked or out-of-range slot rejects without state change; rapid clicks debounce 150 ms. |
| `CTRL-06` | Cycle pivot notch | F or right click the pivot pin while in Focus view | Right bumper (RB/R1) | Cycles only the level's `pivotAllowed` list; one notch per press | `ANM-GP-003-pivot`, `SFX-GP-004-v1..v2`, `HAP-001` | Missing pivot rail shows lock icon and denial; pivot change is a single undoable move; changing pivot while an object is grabbed is disabled until the object is placed. |
| `CTRL-07` | Invite / move a living weight | T near Trust Bell or select living token in Focus and press T | Left bumper (LB/L1) | Cycles allowed anchor slots for that living weight: off-beam → each allowed slot → off-beam | `ANM-GP-004-invite` 420 ms, `SFX-LIVE-001-v1..v2`, `HAP-002` | Each living weight has its own list; if a slot is occupied the invitation skips to the next free allowed slot or stays off; rapid presses debounce 300 ms. |
| `CTRL-08` | Read object / slot details | Hover with mouse or hold I; Q/E to change selection in Focus; controller D-pad Left | D-pad Left toggles detail label | Detail panel appears within 100 ms; readable in 150% text | `ANM-UI-004-card-in` 160 ms, `SFX-UI-004` | Detail panel never blocks placement; it lists apparent mass, true mass (if revealed), arm, torque contribution and shard state. |
| `CTRL-09` | Undo last move | Z or Ctrl+Z | View/Back button (Select/Share) | One action per press; repeat allowed while held after 400 ms | `ANM-GP-005-undo` 180 ms, `SFX-GP-005` | No-op at empty history with soft tick; Undo closes no popups; Undo after win is disabled because Solved is a terminal state for the level. |
| `CTRL-10` | Reset level | Hold X for 0.5 s (radial progress ring) | Hold Y/Triangle for 0.5 s (radial progress ring) | Confirmation hold 0.5 s on all inputs; keyboard and gamepad use the same radial ring | `ANM-GP-006-reset` 220 ms, `SFX-GP-006` | Reset restores level-start state, keeps discovered story beats/Echo Log and Attuned eligibility reset; unavailable during story card. |
| `CTRL-11` | Hint | H or click Hint icon | D-pad Up | Click target 48×48 px; hint panel opens in 150 ms | `ANM-UI-005-hint-in` 200 ms, `SFX-UI-005` | Free and unlimited; cycles tier 1 → tier 2 → tier 3 → tier 1; hint content generated from solver; never blocks play. |
| `CTRL-12` | Pause / Back | Esc or P | Menu/Start; B/East/Circle in menus | Debounce 300 ms; Back closes top popup first | `ANM-UI-009-panel-in`, `SFX-UI-002` | In gameplay opens Pause and never instantly quits; in a popup closes the popup; on map returns to Main Menu with confirm only if choice pending. |
| `CTRL-13` | Advance / skip story | Space/Enter/left click advances; S skips beat | South advances; East/B skips beat | Advance available after 150 ms fade-in; skip always available once beat is visible | `ANM-UI-006-story-in/out`, `SFX-UI-006` | Skipping marks the beat as seen, never skips the mechanical shard reveal; a skipped beat can be replayed from Story Log (REQ-031). |
| `CTRL-14` | Choice selection (finale) | Mouse click or Left/Right + Space | D-pad/stick + South | Choice cards 48 px target spacing; disabled option shows exact missing count | `ANM-UI-007-choice-in`, `SFX-UI-007`, `HAP-003` | Choice requires explicit confirm; cancellation returns to choice; chosen state saves atomically; Perfect Balance option is disabled with "Need X more optional memories" until 12/12. |

Keyboard and mouse are the default on Windows PC; gamepad prompts switch automatically when a gamepad input is detected. No action requires a simultaneous two-button chord except controller Reset's hold; every chord has a single-key keyboard equivalent.

## 3. Rules

### Objective

In each level, read the beam mechanism, reveal memory shards that alter effective mass, and arrange memory vessels, counterweights, living weights and available pivots until every required beam group is balanced and any required placement or resonance goal holds. A balanced group aligns its linked bridge, lift platform or gear and triggers the level's restoration beat.

### Win condition (exact)

A level enters `Solved` on the first fixed tick where **all** required conditions hold simultaneously and continuously for **10 domain ticks (0.5 s)**:

1. Every beam listed in a `requiredBalanceGroup` satisfies `abs(netTorque) <= 0.5 st·sp`.
2. Every shard listed in `requiredShards` has state `Revealed`.
3. Every placement listed in `requiredPlacements` has the named object or living weight in an allowed slot.
4. The level's `winEnabled` flag is true (set when all prerequisite story cards/cages have been dismissed or opened; no mid-card win).

When the 10th consecutive satisfying tick occurs, `Solved` fires exactly once. There are no stars, score or timer rating (DEC-008). Optional mastery is the **Attuned** mark: level is Solved, all optional shards in that level are Revealed, and zero slips occurred in the attempt. Attuned never affects unlocking or the ending requirement directly; the ending checks the global optional-shard count (12/12) owned by `narrative.md`.

### Fail condition (soft slip, exact)

Only in levels with `slipEnabled = true` (all non-tutorial, non-Relax levels):

- The **stress accumulator** for a beam increments by one domain tick while the session is in `Explore` (outside Focus view), the beam's `linkGroup` is active and not complete, and `abs(netTorque) > 18 st·sp`.
- If the beam returns to `<= 18 st·sp` or the player enters Focus view or Pause before the accumulator reaches **60 ticks (3.0 s)**, the accumulator resets to 0.
- At 60 ticks, the level enters `Slip`: all movable beam objects, living anchors and pivot positions return to the **last stable snapshot** (the most recent state where all beams had `abs(netTorque) <= 18 st·sp`, taken before any action; if none, the level-start state). Memory shards already resonated in this level remain revealed and their mass changes remain, because story discovery is never lost.
- Slip overlay title: **"The beam slipped — nothing is lost."** Primary: `Try Again` (closes overlay, returns to Explore at the restored snapshot, restarts in <1 s). Secondary: `Undo Last Move` (if history exists). Tertiary: `Reset Level`. No ad, purchase prompt or interstitial exists in this product.
- Tutorial levels `LVL-01-01..LVL-01-03` and all Relax levels (`LVL-01-06`, `LVL-02-05`, `LVL-03-05`, `LVL-04-04`) have `slipEnabled = false`; they can never fail.
- Load/slip never deletes story beats, Echo Log entries, completed levels or Attuned marks already saved.

### Limits, scoring and stars

- Move limit: **none** for the player. A level's `actionBudget` is a solver/authoring limit only and is never shown as a fail condition.
- Time limit: **none**. The 3.0 s slip window only applies while a beam is already over the overload threshold outside Focus view; planning in Focus view and Pause is untimed.
- Score: **N/A — no score**. Stars: **N/A — no star rating** (DEC-008). Result overlay shows `Solved`, optional `Attuned`, slips in attempt, optional shards `n / total`, and story/Echo Log changes. Boundary examples: a level solved with 0 slips and 2/2 optional shards shows `Solved` + `Attuned`; solved with 1 slip and 2/2 shows `Solved` only; all required goals with 1/2 optional shows `Solved` only.
- Near-miss copy: only truthful numeric statements generated from the domain result: when `0 < abs(netTorque) <= 1.0`, show "X.X st·sp from balance" where X is exact to one decimal; when a living weight or object is one valid slot from balancing, the hint tier 2 may say "Move [object] one slot toward [side]." Never show a fake percentage or chance-based near-miss (ethics rule 9).

### Simultaneous win/lose resolution order

Each domain tick evaluates in this fixed order: (1) goal hold accumulator; (2) stress accumulators; (3) if both a goal completes and a slip would trigger on the same tick, **win wins**: `Solved` is entered and stress is cleared. A solved level cannot slip. If neither triggers, emit state updates.

### State model and transition table

| State | Entry condition | Allowed inputs | Exit condition / event | Notes |
|---|---|---|---|---|
| `Boot` | App launch | None (system) | Load settings/save → `MainMenu` | Shows splash; no network required. |
| `MainMenu` | Save loaded or new profile | Menu navigation, settings, consent, quit | Continue/New Game/Chapter Select → `ChapterMap`; Story Log → `StoryBeat` (replay mode); Quit | Confirmation on quit only if unsaved choice is pending. |
| `ChapterMap` | From MainMenu or level end | Select unlocked level, open Story Log, settings, pause/back | Select level → `LevelIntro`; Back → `MainMenu` | Locked levels show exact unlock condition ("Complete LVL-01-03"). |
| `LevelIntro` | Level selected | Continue, settings | Continue or auto after 1.2 s → `Explore` (or `StoryBeat` first) | Shows goal card, beam count, optional-shard count, no fail timer. |
| `Explore` | Level started or Focus closed | Move, Interact, Focus, Resonate, Pause, Hint, story advance | Lens Post + Focus → `FocusBeam`; slip condition → `Slip`; goal hold 10 ticks → `Solved`; Pause → `Paused` | Stress accumulators run only here. |
| `FocusBeam` | Lens Post interaction | Select/place, pivot cycle, invite living, resonate, undo, reset, hint, close Focus | Close Focus → `Explore`; goal hold can complete here → `Solved`; slip suspended | Domain ticks continue (0.5 s hold still runs); no stress. |
| `Paused` | Pause input from Explore/Focus | Resume, settings, Story Log, Hint, Restart Level, Leave to Map, Quit | Resume → previous gameplay state; Restart → `Explore` reset; Leave → `ChapterMap` after confirm if dirty | Audio ducked; timers/accumulators paused; focus loss enters Pause automatically. |
| `StoryBeat` | Before/after a level, or replay from log | Advance, Skip (not in replay close only), close | Last line → prior state (`LevelIntro`/`Solved`/`ChapterMap`); Skip → same; replay close returns to caller | Never blocks mechanical reveal; max 2 short lines; skippable. |
| `Slip` | Stress accumulator hits 60 ticks | Try Again, Undo, Reset | Try Again → `Explore` restored snapshot; Undo → `Explore` after undo; Reset → `Explore` level start | No ad/purchase prompt; no progress loss; Attuned already invalidated for attempt if slip occurred. |
| `Choice` | Reached after LVL-04-06 story setup | Select ending, confirm, cancel | Commit → `Epilogue` with chosen ending; Cancel → back to choice | Perfect Balance disabled until all 12 optional shards are revealed. |
| `Solved` | Goal hold completes | Continue, Story Log, Settings, Replay optional shard read | Continue → `ChapterMap` or next level; chapter end → `StoryBeat` then `ChapterMap`; game end → `Choice` | Autosave before overlay accepts input; terminal for undo/reset; no slip. |
| `Epilogue` | Choice committed | Advance/close | Close → `MainMenu` (post-game chapter select available) | Ending and epilogue state saved; no new-game-plus required. |

### Edge cases and recovery

| Case | Rule |
|---|---|
| Beam is already balanced at level start | Goal hold can complete immediately only after `LevelIntro` dismisses and `winEnabled` is true; story timing still plays once. |
| Zero-mass objects on both sides | `netTorque = fixedTorque`; if `abs <= 0.5` beam is balanced; no division by mass or distance occurs in the model. |
| Move to occupied / blocked slot | Reject, keep object in origin slot, play soft denial, show lock icon and text "Slot occupied" or "Slot locked"; no history entry. |
| Dragging object when Focus closes | Grab is cancelled, ghost returns to origin; no partial move. |
| Pivot shift puts masses further out | Allowed; torque recomputes immediately; history records one pivot action. Pivot cannot move while a living weight is mid-invite animation; domain state changes atomically and animation catches up. |
| Rapid inputs | UI commands debounced 300 ms; placement debounced 150 ms; held undo repeats after 400 ms; domain rejects commands while an animatic is mid-transition only for 120 ms max. |
| Pause / app background / focus loss | Session enters Paused; audio ducks/mutes; stress/goal accumulators freeze; on resume the same state returns with no catch-up ticks. |
| Gamepad disconnect | Controller prompts switch to keyboard/mouse; held actions cancel; game remains playable. |
| Window resize / aspect change | Layout reflows between 16:9, 16:10, 21:9; Focus view re-centres the selected beam; no gameplay state changes. |
| All remaining actions impossible | Solver guarantees every launch level has at least one valid action from every reachable state; Reset/Restart are always available; no dead state can be saved because saves store only completed progress, settings, shards and choice, not mid-puzzle state. |
| Invalid data at load | Content validator blocks developer builds; release build shows friendly error and skips to ChapterMap with last valid level; QA logs a P0 defect. |
| Double continue/story advance | Story advance debounced 150 ms; level transition accepts one continue per Solved screen (300 ms debounce). |

### Restart and quit rules

- `Reset Level` (CTRL-10) resets movable objects, pivots, living weights and slip counter to level start; revealed story beats/Echo Log entries remain; Attuned eligibility resets for the attempt. No confirmation on keyboard single press is required because the action is undoable by leaving/replaying? Reset is destructive to puzzle state but not story; to protect progress, hold-to-reset radial ring on all inputs for 0.5 s (also keyboard; simplifies rule).
- `Restart Level` from Pause does the same as Reset plus returns to `LevelIntro`; target <1 s.
- `Leave to Map` or `Quit` while a puzzle has unsaved moves opens a confirmation: "Leave this puzzle? Its objects reset; memories you discovered stay in your Echo Log." Buttons `Leave` (primary only if explicit) and `Stay`. Fully solved level exits without confirmation.

## 4. Objects, obstacles and mechanisms

All objects are data-defined by stable IDs. Physics fields are the domain values used by `simulation.md`; presentation IDs link to `animation-audio.md`. "Apparent mass" is what the HUD shows before all relevant shards are revealed: the object's `baseMass` (unless a revealed Release shard sets 0). "True mass" is effective mass after all revealed shards.

| Object ID | Name | Category | First level | Behaviour and states | Domain values | Counter-play / limits | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Balan (player avatar) | Avatar | LVL-01-01 | Idle, walk, interact, listen, invite, point, celebrate; cannot stand on a beam slot or change mass. | Walk 3.2 sp/s; interact radius 1.5 sp; kinematic; no puzzle collision. | Move between Lens Posts; blocked only by level bounds and locked gates. | Competence/agency through a tactile body (Limited: embodiment heuristic). | `ANM-CH-001-*`, `ANM-CH-002-*`, `SFX-CHAR-001-*` |
| `OBJ-002` | Balance Beam | Mechanism | LVL-01-01 | 13 slots at -6..+6 sp; pivot pin at allowed notch; tilts with torque; locked/tilting/balanced states; link output. | Length 12 sp; slots 13; fixedTorque -6..+6; stressLimit 18; tolerance 0.5; tilt 2°/st·sp clamped ±15°. | Objects occupy one slot; cannot overlap; beam capacity handled by stress rule. | Clear physical metaphor for internal balance (Heuristic: conceptual metaphor). | `ANM-GP-007-beam-tilt`, `ANM-GP-008-beam-lock`, `SFX-GP-007-*`, `SFX-GP-008` |
| `OBJ-003` | Pivot Pin / Rail | Mechanism | LVL-01-04 | Fixed at 0 sp or rail allows -1, 0, +1 sp; one notch per press in Focus; states locked/moving/settled. | `pivotAllowed` subset of [-1,0,+1]; arm = slot - pivot; moving changes torque instantly. | Only one pivot per beam; cannot shift while object selected in keyboard grab. | Torque control and distance insight (Heuristic: worked-example learning). | `ANM-GP-003-pivot`, `SFX-GP-004-v1..v2` |
| `OBJ-004` | Counterweight Block | Movable weight | LVL-01-01 | Plain brass/stone block with fixed mass and no memory shards; selected, lifted, placed, dropped, rested. | Base mass 1.0–4.0 st (data per level); canLift false; no shards; slot bounds from level. | Slot occupancy and allowed-slot lists; no hidden change. | Lowers cognitive load before memory twist (Heuristic: scaffolding). | `ANM-GP-001-lift`, `ANM-GP-002-place`, `SFX-GP-001-v1..v3` |
| `OBJ-005` | Memory Vessel | Movable weight + story | LVL-01-02 | Holds 1–3 memory shards; base mass shown as apparent; resonating shards changes effective mass; states dormant/partly-revealed/revealed/released. | Base mass 0.5–6.0 st; effective mass clamp [-3,12] or floor 0 if not canLift; shards per vessel ≤3; movable unless `pinned=true`. | Some vessels are pinned (house) and act as fixed torque; shards required or optional. | Curiosity + emotional re-read of physical weight (Heuristic: narrative transportation; Limited: affect and weight metaphors). | `ANM-VFX-003-resonance`, `ANM-GP-009-vessel-resonate`, `SFX-MEM-001-v1..v3`, `SFX-MEM-002` |
| `OBJ-006` | Burden Shard | Memory shard type | LVL-01-02 | Painful memory; on reveal adds `delta` to object mass; shown with violet knot icon and upward double-chevron. | Type `Burden`; delta +1.0 to +4.0 st; once per shard; no toggle. | Increases weight; can be offset by counterweight, pivot or Radiant/Release on same object. | Signals that carrying pain has real cost without judging it (Heuristic: metaphor clarity). | `ANM-VFX-004-burden`, `SFX-MEM-003-v1..v2`, `HUD-ICON-BURDEN` |
| `OBJ-007` | Radiant Shard | Memory shard type | LVL-02-03 | Happy memory; on reveal subtracts `delta`; if owner `canLift=true`, mass may go to -3.0 st (lift); shown with gold sun-teardrop icon and down-chevron. | Type `Radiant`; delta -1.0 to -3.0 st; owner canLift false clamps at 0; canLift true clamps at -3. | Generates negative load (uplift) at a distance; negative mass on the wrong side tilts the beam the other way. | Relatedness/joy as a physical lifting force (Limited: affect-as-information heuristic). | `ANM-VFX-005-radiant`, `SFX-MEM-004-v1..v2`, `HUD-ICON-RADIANT` |
| `OBJ-008` | Release Shard | Memory shard type | LVL-01-02 | Forgotten/let-go memory; on reveal sets effective mass to 0.0 st and locks further mass deltas for that object; icon is a mint open ring with horizontal bar. | Type `Release`; final mass 0.0; object state `Released`; order with other shards: Release always wins regardless of reveal order. | Makes a heavy object weightless; must be discovered; cannot be combined with a later Burden to add weight. | Forgiveness and release as a legitimate option (Heuristic: narrative catharsis). | `ANM-VFX-006-release`, `SFX-MEM-005`, `HUD-ICON-RELEASE` |
| `OBJ-009` | Living Weight | Movable character token | LVL-01-03 | Villager (Pip and others) can be invited onto a beam anchor slot or off; carries own mass and optional Radiant shard; states off/on-way/seated/leaving. | Base mass 1.0–3.0 st; canLift true; up to 1 shard; anchor slots per level ≤3; cannot be pushed by drag. | Only moves via Trust Bell; occupies one anchor slot; cannot be placed on ordinary slots. | Relatedness and voluntary help (Research: autonomy/relatedness; Heuristic: living-world metaphor). | `ANM-CH-003-*`, `ANM-GP-004-invite`, `SFX-LIVE-001-v1..v2` |
| `OBJ-010` | Trust Bell | Mechanism | LVL-01-03 | Ring to invite linked living weight; cycles off/anchors; states idle/ringing/answered. | Interaction radius 1.5 sp; linked to one living weight and its anchor list; 420 ms response. | Cannot be rung during Slip/Story; slot conflicts skip to next free anchor. | Gives the player a consentful invitation action rather than treating people as cargo (Heuristic: autonomy-supportive framing). | `ANM-GP-004-invite`, `SFX-LIVE-002-v1..v2` |
| `OBJ-011` | Link Gear / Coupler | Mechanism | LVL-02-01 | Ties 1–3 beams in a link group; target output only active while all group beams are balanced; states idle/partial/aligned. | Link group size 1–3; activation requires all beams abs(netTorque) <= 0.5; evaluated after beam results. | Partial balance gives visible partial gear quarter-turn but no target activation. | Environmental balance / multi-part system thinking (Heuristic: part-whole schema). | `ANM-GP-010-link-gear`, `SFX-GP-009-v1..v2` |
| `OBJ-012` | Bridge / Lift Platform | Target mechanism | LVL-01-01 | Driven by a beam or link group; locked/tilting/aligned/raised; aligned state is walkable/opens path; states also mark level goal. | Alignment tolerance inherited from link group; visual move 600–1000 ms; domain walkability follows aligned flag. | Cannot be forced by collision or jumped; only balance activates. | Visible consequence and world restoration (Heuristic: reward calibration). | `ANM-GP-011-platform-align`, `SFX-GP-010`, `ANM-WORLD-001A/001B` |
| `OBJ-013` | Memory Cage / Seal | Obstacle | LVL-03-01 | Locks one or more shards until its link group is balanced; states closed/unlocking/open; opening persists for the level after unlock. | Cage references a link group and target shard IDs; opens when group balanced; reset closes it again. | Requires solving an accessible beam first; hint tier 1 points to the cage's controlling beam. | Two-step puzzle structure and narrative "truth behind a lock" (Heuristic: curiosity gap). | `ANM-GP-012-cage-open`, `SFX-GP-011-v1..v2` |
| `OBJ-014` | Lens Post | Interaction point | LVL-01-01 | Balan interacts to enter Focus Beam view for a linked beam; states idle/active/used. | Interaction radius 1.5 sp; one beam per post; can link multiple posts to same beam. | Only Focus entry; no inventory or consumable. | Keeps controls discoverable and reduces pointer precision demands (Limited: input accessibility heuristic). | `ANM-GP-013-lens-idle`, `SFX-UI-008` |
| `OBJ-015` | Stress Dial | HUD / world gauge | LVL-02-01 | Shows beam margin toward overload: safe / warning (>12) / overload (>18) with icon, number and arc. | Warning 12 st·sp; overload 18; margin displayed to 0.1; no colour-only state. | Read-only; accessibility patterns and numeric label always available. | Transparent failure anticipation; truthful near-miss (ethics rule 9). | `ANM-UI-008-stress-warning`, `SFX-UI-009` |
| `OBJ-016` | Optional Echo Marker | Story marker | LVL-02-02 | Marks an optional shard on a vessel/character; states hidden/available/revealed; used for Attuned and 12/12 ending gate. | One marker per optional shard; no pickup inventory; tracked in Echo Log. | Optional only; never required for base completion except Perfect Balance ending gate. | Rewards curiosity without coercion (Heuristic: autonomy-supportive collection). | `ANM-VFX-007-marker`, `SFX-MEM-006` |

## 5. Physics and determinism plan

This is a **physics-based puzzle**, implemented with a deterministic custom model rather than live rigid-body physics. The complete entity/state model, fields, units, update order and validation scenarios live in `simulation.md`.

- **Fixed domain step:** 50 ms (20 Hz), maximum 5 catch-up steps per rendered frame. No Unity Rigidbody2D/3D body affects torque, slot occupancy, balance, stress or win/lose.
- **Arithmetic:** masses stored as integer centi-stones (`1 st = 100`), distances as integer spans, torque as integer `st·centi-sp` (`torqueCenti = fixedTorqueCenti + Σ(massCenti × armSpans)`). No floating-point value is used to classify balance or overload.
- **Balance tolerance:** `abs(torqueCenti) <= 50` (0.5 st·sp). **Overload:** `abs(torqueCenti) > 1800` (18.0 st·sp). **Tilt:** `angleDeg = clamp(torqueCenti × 2.0 / 100, -15, 15)`; presentation interpolates to the domain angle over 250 ms, but logical state uses domain values only.
- **Goal hold:** 10 consecutive domain ticks (0.5 s); **stress window:** 60 ticks (3.0 s). Counters reset on break, Focus entry, Pause or Slip.
- **Determinism across devices:** no random numbers, no physics engine, stable iteration sorted by beam ID then slot index, integer arithmetic. Visual animation never feeds back into domain state. 100-run repeatability tests compare quantized results and a state hash across at least two launches and two Windows hardware classes.
- **Settled / stuck / out-of-bounds:** a beam result is settled when the domain result is constant and its presentation tween has ended; there is no continuous body to escape bounds because slots and pivots are validated enums. "Stuck" is impossible by construction: Undo/Reset are always available and every level is solver-validated; a level with no valid move is rejected by content validation.
- **Low FPS / resume:** catch-up is capped at 5 domain ticks; if the process loses focus, domain ticking pauses with the session; on resume no offline time is simulated. Stress and goal timers never advance while paused.
- **Body cap / pooling:** maximum 24 movable entities and 4 beams per level; presentation pools 64 beam/vessel/VFX actors; no per-frame allocations in the domain tick.

## 6. Tutorial and onboarding

The tutorial is integrated into the first three puzzles; every prompt is skippable, replayable from Settings/Chapter Select, and available in sound-off, reduced-motion, large-text and keyboard/gamepad variants. Wrong input receives a soft nudge, never a penalty. The tutorial has no slip.

| Level | One idea taught | Exact short prompts (sequence) | Safe practice moment | Exit condition |
|---|---|---|---|---|
| `LVL-01-01` A Gentle Tilt | Move, Focus view, place a counterweight on a beam | "Move with A/D or left stick." → "At the lens post, press Tab / Y to open the beam." → "Pick up the brass block and place it on the empty right slot." → "Watch the torque arc settle in the centre." | Two free counterweights on a wide beam with a 2-slot imbalance and no fail; prompt highlights the block and target slot. | Bridge aligns after 0.5 s and the player steps through/continues to the result card. |
| `LVL-01-02` The Music Box | Resonating a memory shard changes mass | "This music box is light in your hands — but it sounds heavy." → "Press R / X to resonate the memory." → "Read the line, or skip it; the weight has already changed." → "Place it where the new weight balances the beam." | Music box starts at 1.0 st, Burden +3.0 → 4.0 st; the correct slot needs the revealed weight. One beam and one required shard; no optional shards, so Attuned is not awarded on this level (DM-010 rule). | B1 balanced and `music_box_s1` revealed; bridge aligns; story beat STB-003 plays. |
| `LVL-01-03` Two Friends, One Beam | Inviting a living weight with a Trust Bell | "Ring the Trust Bell to invite your friend." → "They choose a seat on the beam; the beam feels their weight." → "Move one counterweight so both sides agree." | Pip (2.0 st) can be invited to either of two anchor slots; player can also solve with blocks, but prompt demonstrates inviting Pip. No fail. | Beam group balanced with bridge aligned; story beat STB-005 plays. |
| `LVL-01-04` The Fulcrum's Favor | Sliding the pivot changes arm length and torque | "Select the pivot pin and press F / RB." → "Moving the pivot shifts the arm of every object on the beam." → "Try the offset pivot: the same weights now pull differently." | Fixed masses 3.0 and 2.0 at known slots; moving pivot from 0 to +1 changes net torque by the sum of masses; solver shows one clean solution. | Linked lift aligns after a pivot shift; story beat STB-006. |
| `LVL-01-05` Counterweight Garden | Combine mass placement with pivot/distance (practice, no new object) | "Check the arm: farther from the pivot means more torque." → "Two small blocks can equal one large one if placed farther out." | Three beams in a single link group, all accessible; stress enabled with generous margin; free hint available. | All three beams balanced simultaneously; bridge to eastern terrace aligns. |
| `LVL-01-06` The Long Arm (Relax) | Distance and balance without pressure | "No slip here. Take your time." → "The long arm rewards patience: small weights, wide distances." | Wide beam, slip disabled, no required resonance; optional Lantern shard teaches Radiant preview. | Any two of three bridges aligned; Relax completion; story beat STB-008. |
| `LVL-02-01` First Crossing | Linked beams and coupled bridges | "Two beams, one bridge: both must be balanced together." → "The link gear turns only when every beam in its group agrees." | Two short beams, one link group, simple masses; one beam starts balanced and one tilted. | Both beams balanced for 0.5 s; coupling animation; story beat STB-009. |
| `LVL-02-02` The House That Listened | Multi-shard vessels and optional Echo Markers | "This house holds two memories. Resonate them one at a time." → "Each revealed burden adds its weight — check the house's mass chip." | Two-shard house (pinned vessel, fixed torque +2.0 then +4.0); second shard optional; moving counterweights compensate. | Linked bridge aligns with at least burden 1 revealed; optional shard 2/2 grants Attuned. |
| `LVL-02-03` Pip's Lantern | Radiant living weight creates lift | "Pip carries a happy memory. Invite them on the lifting side." → "A Radiant weight can pull below zero: negative load lifts its side." | Pip base 2.0 + Radiant -3.0 = -1.0 st; beam starts tilted down on the opposite side; player invites Pip to a far anchor slot. | Beam aligned; story beat STB-011; optional second anchor shows effect without changing solution. |
| `LVL-02-04` Wind on the Wires | Combine linked beams, Radiant living weight and multi-shard vessel (practice) | "Use what you know: read, reveal, invite, balance." → "Both beams must agree before the crossing rises." | Two-beam link group with one cushion block; hints available; slip enabled; no new object. | Both beams balanced; bridge crossing; transition to Relax level. |

Every prompt is at most one short sentence per card, appears at the bottom-centre safe area, never covers the torque meter or Focus controls, and has a "Skip hint" close control. The tutorial-complete flag is stored in save v1; returning players can skip the first three levels' prompt overlays while still playing the puzzles.

## 7. Hints, undo and assist

- **Hint button:** always visible on HUD (H / D-pad Up) and in Pause; no cost, no ads, no daily limit.
- **Hint tiers:** Tier 1 highlights the next relevant mechanism (beam, cage, Trust Bell or un-revealed shard) and says why it matters. Tier 2 names the next single action from the current state (for example "Resonate the locket's shard" or "Move the brass block to slot +2"). Tier 3 shows the exact target slot, pivot notch or living anchor and previews the resulting torque. Pressing Hint again cycles tiers; closing Focus resets the tier emphasis for the new state.
- **Truthfulness:** hints are computed from the same level data and domain rules as the solver (`CMP-005`). A hint is valid only if applying the named action from the current state, then following the solver's remaining solution with no other changes, still solves the level. Hint text never claims a move is "wrong" — it describes the next step from the canonical solution; multiple valid solutions are allowed, and the solver returns the lowest-action canonical path. A QA test replays every hint for all 24 levels.
- **Auto-assist:** after **3 slips** on the same level in one session, a quiet card offers a lower-load assist variant: one fixed starter counterweight is added on the lighter side and the stress timer is doubled to 6.0 s for that attempt. The player chooses `Use Assist` or `Keep Going`; declining never re-offers in the same session. Assist never blocks `Solved`; it only changes progress-marker eligibility: assisted solves do not award the Attuned mark? **Rule:** Attuned requires no slip, and using the assist counts as a slip-equivalent for the Attuned mark only (not stated in game until result card); `Solved`, story and ending eligibility are unaffected. The card is recorded in analytics `assist_offered` / `assist_used`.
- **Undo:** unlimited history stack of reversible commands (place, pivot, invite, resonate? Resonance is a story discovery and **not** undone by Undo; Undo only reverses spatial/mechanism moves: place, pivot, living anchor, cage? cage not undone). Undo does not remove discovered shards and does not change effective mass. History resets on level load/Reset/Restart.
- **Reset/Restart:** see §3. No cost, no loss of Echo Log.

## 8. Failure and recovery

- **Restart target:** under 1 s from confirming `Try Again` on Slip or `Restart Level` in Pause to state `Explore` with input accepted.
- **Honest near-miss:** numeric margin "X.X st·sp from balance" only when true; no "almost!" on chance or paid outcomes; no near-miss prompt after an unfairly tuned failure.
- **Slip overlay:** title, one-line explanation, `Try Again` primary, `Undo` and `Reset` secondary; no store, ad or purchase entry. It names what happened ("Beam on the right stayed over 18.0 st·sp") and what was restored.
- **Interruption:** if the app closes on Slip or Paused, the last autosave is the previous completed level; mid-level puzzle state is not saved by design (see `technical-plan.md`). No story or Echo Log is lost because those save at discovery.
- **No permanent fail state** exists. This is intentional: the world can tilt, slip and recover; the player is never punished for experimenting.

## 9. Mechanic list, mastery arc and rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc: first learn → practice → expert | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Focus Beam view | Walk to Lens Post, open a readable beam workspace; select objects, slots, pivot and living tokens. | LVL-01-01 | Learn open/close and select → place quickly with keyboard/mouse or controller → plan multi-beam layouts without trial-and-error. | Competence: reduces motor noise so the puzzle is about ideas (Research: autonomy; Heuristic: low-friction control). | New players may not find Lens Post; bright idle beacon and tutorial prompt; hint tier 1 highlights post. |
| `MECH-002` | Torque placement | Move objects to slots; torque = mass × arm; balance at ≤0.5 st·sp. | LVL-01-01 | One object on a short beam → two objects/distance tradeoffs → multi-beam constrained placement. | Competence: predictable lever rule and clear causal feedback (Heuristic: worked examples, flow). | Numeric overload; hide full formula behind "arm/mass" label and teach by contrast in LVL-01-04. |
| `MECH-003` | Pivot shift | Cycle pivot among allowed notches, changing every arm on that beam by the same offset; one undoable action. | LVL-01-04 | Move pivot once → combine with object moves → use pivot to reduce action count in Expert levels. | Competence/autonomy: one extra lever gives multiple solution paths (Limited: cognitive flexibility heuristic). | Players forget pivot exists; pivot icon pulses only when solver uses it; hint tier names it. |
| `MECH-004` | Memory resonance | Reveal shards on vessels/living weights; Burden adds, Radiant subtracts, Release zeroes; mass update is immediate. | LVL-01-02 | Reveal one Burden → choose whether to reveal optional shards → plan reveal order on multi-shard objects/cages. | Curiosity + relatedness: story and mechanics are one action (Heuristic: narrative transportation; Limited: affect-as-weight metaphor). | Reading tax: one-line shard, skippable text, immediate mass/torque change tested as core fun. |
| `MECH-005` | Counterweight placement | Fixed-mass blocks offset memory weights; simple visible mass chips. | LVL-01-01 | Match one block → use two small vs one large → use fixed pinned houses as offsets rather than cargo. | Competence: scaffolding for the memory twist (Heuristic: mastery gradient). | Redundant with MECH-002; treated as content variant, not separate system. |
| `MECH-006` | Living weights and Radiant lift | Trust Bell invites living weight to allowed anchor; Radiant shard can make effective mass negative for lift. | LVL-01-03 / LVL-02-03 | Invite Pip to one of two seats → choose anchor distance for fine torque → use negative lift to raise a bridge with no block. | Relatedness + autonomy: characters volunteer rather than being objects (Research: SDT relatedness; Heuristic: living-system metaphor). | Livings could look like cargo; Bell interaction and "invite" copy, plus living weight can leave; no fail for declining; narrative reinforces consent. |
| `MECH-007` | Linked beams and environmental balance | One or more beams in a link group must all be balanced to drive a mechanism; goal holds 0.5 s. | LVL-02-01 | Balance two beams sequentially → hold both while reading torque → solve 3-beam systems and caged shards. | Competence: systems thinking and part-whole transfer (Heuristic: interleaving; Limited: cognitive load management). | Working-memory overload; Focus view shows one beam at a time with persistent side chips for linked beams; relief levels after each ramp. |
| `MECH-008` | Stress and soft slip | >18 st·sp outside Focus for 3 s triggers lossless restore; disabled in tutorial/relax. | LVL-01-05 (first observed) | See stress dial warn → step into Focus to pause stress → avoid slips for Attuned in Expert levels. | Autonomy/calm: real consequence without punishment; teaches safety (Heuristic: lossless failure, self-determination). | Timer anxiety; stress only counts outside Focus, planning is untimed; reduced-motion and extended 6 s assist. |
| `MECH-009` | Completion, Attuned mark and Echo Log | Win by goals + 0.5 s hold; optional Attuned for all optional shards + no slip; Echo Log records shards. | LVL-01-01 | Complete → collect optional shards → replay for Attuned → unlock Perfect Balance ending by 12/12 global optional shards. | Autonomy/curiosity: optional mastery without score pressure (Heuristic: ownership; Research: SDT autonomy). | Completionism pressure; Attuned is optional, ending gate says exact count, no currency or leaderboard. |
| `MECH-010` | Hints, undo, reset, assist | Free unlimited 3-tier solver hints; unlimited spatial undo; hold-to-reset; assist after 3 slips. | LVL-01-01 | Use hint when stuck → learn to read torque/target from tier 3 → self-solve without hints; assist only after repeated slips. | Competence: scaffolds without punishment or paywall (Heuristic: scaffolding, ethical hint policy). | Hints solve puzzle too directly; tiers 1→2→3 require repeated presses and only tier 3 shows exact target; no auto-apply. |
| `MECH-011` | Final balance decision | At LVL-04-06 end, choose ending among three; Perfect Balance requires 12/12 optional shards; choice saved. | LVL-04-06 | Read consequences through Echo Log → decide whether to seek missing optional shards → confirm ending and view epilogue. | Autonomy + relatedness: meaningful choice grounded in story and exploration (Research: SDT autonomy; Heuristic: narrative transportation). | Players may feel one ending is "correct"; copy treats all three with dignity, no moral score, epilogue cards affirm each choice (RSK-011). |

## 10. Prototype acceptance criteria

- [ ] Core loop is playable in a greybox slice: Explore → Focus → Resonate → Place/Pivot/Invite → Balance holds → Solved.
- [ ] Player goal, rules, feedback and consequence are readable without external explanation for `LVL-01-01..LVL-01-02`.
- [ ] Win, soft-slip, retry, undo, reset, pause and exit paths work; Tutorial and Relax never slip.
- [ ] The one thing that must be fun (memory reveal changes the beam and solves the moment) is tested first in `LVL-01-02` and `LVL-02-02`.
- [ ] Every mechanic has explicit rules, edge cases and a Psych Rationale with evidence strength.
- [ ] No unsupported feature is included: no combat, crafting, currency, star rating, timer score, backend, ads or purchases.
- [ ] Prototype Gate 4 outcome is recorded from real evidence; until then it remains `HOLD — awaiting prototype test results` (OQ-004).
