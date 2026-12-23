# Game Profile — Balance Beam: The Weight of Memories

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-23
Output root: `C:\Work\Game-dev\balance-beam\.docs\gameplan\`
Source brief: user message "Balance Beam — The Weight of Memories" (FACT-USER, 2026-12-23).

## Identity

- Working title: **Balance Beam — The Weight of Memories**
- One-line concept: A 2.5D side-view story puzzle in which Balan, a small mechanical caretaker, restores a floating world by uncovering what objects and people remember and balancing ancient beams whose loads are changed by those memories.
- Repository: `WaterWheelSite/balance-beam` (private, created 2026-12-23; DEC-011).
- Profile version: 1.0 (Gate 1 complete; design package delivered in the same one-go run).
- Status: design package complete (Gates 1–3 and 5); prototype and release verification `HOLD` pending real build evidence.

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)

- Primary player types: **explorer** (what does this object remember, what happened to Aetheria, why is the city tilting?) and **mastery seeker** (the "aha" of reading torque, distance and hidden mass together).
- Secondary player types: **relaxer** (untimed, calm, tactile puzzle flow with no combat) and **narrative-immersed player** (relatedness with Balan, Wren, Pip and the First Keeper).
- Top three needs served:
  1. **Curiosity** — every memory object is a small story that changes the physical puzzle in front of the player (`ASM`; Heuristic: narrative transportation and information-gap curiosity).
  2. **Competence** — deterministic, readable balance rules reward planning and produce a clean "I saw how the weight works" insight (`ASM`; Research: self-determination theory; Heuristic: flow and sawtooth difficulty).
  3. **Calm / relatedness** — no timer pressure during planning, gentle feedback, warm cast and visible world restoration (`ASM`; Limited: restorative game research; Heuristic: peak-end and narrative transportation).
- Needs intentionally not targeted: social comparison, leaderboards, competitive urgency, FOMO, streak pressure, gambling-style variable rewards, spending-driven status.
- Why this player chooses this game: the promise that *story is the puzzle tool* — uncovering a memory is not a reward after the puzzle, it is the move that makes the puzzle solvable. The tactile 2.5D golden machinery and calm floating world make that insight feel warm rather than clinical.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because each puzzle gave them a fair 'aha' about what something carried, the revealed stories felt earned, and they could stop at a clean point without being hurried or sold anything."* (checked again in `ethics-audit.md`).

### Core experience

- Player fantasy: You are Balan, the caretaker who can hear what a weight remembers — the only one who can ask an object what it carries, then set a tilting world back into balance.
- Player promise: *"Every object has a story you can feel in the beam: uncover what it carries, place it with care, and watch a broken floating world lift back into place."* (FACT-USER core theme, rephrased as a promise.)
- Core action: Explore a handcrafted side-view island; enter Focus Beam view; resonate memory shards to reveal their stories and alter signed effective mass; move memory vessels, counterweights and living weights between beam slots; shift pivots; hold a beam group in balance to activate a bridge, lift platform or linked mechanism.
- Core rule: For each beam, `netTorque = fixedTorque + Σ(effectiveMass × armLength)`. Effective mass is the object's base mass plus revealed memory deltas, clamped to `[-3, 12]` with a floor of `0` for non-buoyant objects. A beam is balanced when `abs(netTorque) <= 0.5 st·sp`; a linked mechanism unlocks only while every beam in its group is balanced. The full rule table, edge cases and boundary examples are owned by `mechanics.md`.
- Core loop: **Read** the tilted mechanism and visible weights → **Resonate** a memory shard (read the short memory, watch the weight change) → **Place / shift** objects, living weights and pivots → **Balance holds** for 0.5 s → **Consequence**: bridge aligns, platform rises, island section restores, story beat plays → **Next decision**: continue, inspect another shard, or stop at the level's clean afterglow.
- Win condition: A level is complete when every required goal condition holds for 0.5 s: required beam groups balanced, required shards resonated, and any required placement met. Chapter completion adds the chapter story beat; game completion is the final balance decision plus its epilogue.
- Fail condition: Soft slip only. Outside Focus Beam view, if a beam stays above `abs(netTorque) > 18 st·sp` for 3.0 s, the beam slips, all movable objects on it return to the last stable snapshot (or the level start if none exists), and a non-punitive overlay offers Retry, Undo and Reset. Tutorial and Relax levels disable slip. There is no death, no resource loss and no hard fail screen. (ASM-011; prototype validates.)
- Session length (target): 20–35 minutes = 2–4 puzzles plus one story beat; single puzzle 4–8 minutes; full game 2.5–4 hours (ASM-005; validate in prototype and vertical slice).
- Intended emotional / cognitive experience: calm curiosity, tactile satisfaction, a recurring "oh — it is heavier because of *that*" insight, warmth and closure at level end, and a thoughtful final decision rather than a triumphant power fantasy.
- Natural stopping point: after each level's 3–6 s afterglow and autosave, and after each chapter's closing beat. The game states "Progress saved" on the level-complete screen; it never pressures the player to continue.

## Classification (axes kept separate)

| Axis | Value | Evidence |
|---|---|---|
| Primary experience / genre | puzzle | FACT-USER ("Story-Driven Puzzle Adventure"); DEC-004 |
| Secondary genre influences | narrative adventure | FACT-USER; DEC-004 |
| Session model | level session | ASM-005; DEC-005 |
| Content structure | chapters + handcrafted levels (4 chapters, 24 puzzles) | ASM-006; DEC-005 |
| Dimension | 2.5D | FACT-USER; DEC-003 |
| Camera | side-view, fixed per puzzle with gentle parallax pan and focus zoom | FACT-USER; DEC-003 |
| Art style and representation | luminous painterly-mechanical 2.5D look; 3D-rendered sprites on layered 2D sets | FACT-USER visual direction; DEC-003; DEC-009 |
| Interaction | move, inspect/resonate, select, drag/place, pivot cycle, dialogue/choice | FACT-USER; DEC-004 |
| Narrative | character-led linear story with one final three-way choice | FACT-USER; DEC-007 |
| Complexity | layered | FACT-USER; DEC-004 |
| Platform and input | Windows PC (Steam) launch; keyboard + mouse and gamepad | ASM-002; DEC-006 |
| Business model | premium one-time purchase, no ads, no IAP, no live ops | ASM-003; DEC-006 |
| Production scale | small team, 9–12 months | ASM-007; DEC-001 |
| Audience | age 10+ intended; non-violent emotional themes of memory and grief | ASM-004; OQ-005 |
| Preset | Standard | ASM-001; DEC-001 |

## Audience and constraints

- Intended audience / age band: players 10+ who enjoy tactile puzzle adventures, cozy atmospheric worlds and gentle emotional stories; core target 16–35 puzzle/adventure players (ASM-004).
- Age / safety considerations: non-violent; no gore, horror, flashing danger or frightening antagonist. Themes include memory loss, grief and civic forgetting. Wren is a friendly antagonist with a comprehensible motive. Content rating questionnaire prepared for ESRB E10+ and PEGI 7/12 pending official rating (OQ-005).
- Accessibility needs: full keyboard and gamepad play; remappable controls; colourblind-safe palette with shape/pattern backups; sound-off play through all 24 puzzles; reduced-motion mode; 150% text scale; screen-reader labels for menus and puzzle state; photosensitivity-safe effects. Measurable rules are owned by `accessibility-localization.md`.
- Team / skills: small cross-functional team of 5–7: 1 designer/product owner, 2 Unity developers (gameplay + UI/tools), 1 technical artist/animator, 1 narrative/level designer, 1 QA/audio contractor, shared producer/legal review (ASM-007).
- Time / budget constraints: 9–12 months to v1.0; budget assumptions recorded in `release-legal.md` and labelled `ASM` (OQ-002).
- Technical constraints: Unity 6 LTS + URP 2D, Windows 64-bit standalone, 60 FPS target with 30 FPS floor, deterministic custom balance simulation rather than device-dependent Rigidbody outcomes, local saves with atomic backup, no network dependency for core play.
- Reuse opportunities: portfolio Unity publishing pipeline `WaterWheelSite/unity-publishing-pipeline` for build/release automation (verified repository exists; Windows/Steam lane to configure, `FACT-PROJECT`); Unity Input System, URP 2D, TextMeshPro, Unity Localization and Unity Test Framework configured as engine packages; no runtime game code or art assets exist in the local portfolio folders, so game-specific systems are `NEW` (`reuse-register.csv`).

## Experience Hypothesis

> "For players who enjoy story-rich tactile puzzle adventures (explorer + mastery seeker), Balance Beam delivers the fantasy of hearing what objects remember and balancing a floating world through that understanding, through inspect-to-reveal memory weights combined with deterministic beam-torque puzzles, and succeeds if at least 4 of 5 target playtesters can explain the emotional-weight rule after the tutorial, solve the sample memory-weight puzzle unaided within 8 minutes, and answer yes to wanting to play the next chapter."

Observable outcome: after the prototype session, ≥4/5 explain that revealed memories change effective mass and how torque depends on mass and distance; ≥4/5 solve the memory-weight sample unaided within 8 minutes; ≥4/5 answer yes to "Do you want to play more?"; median enjoyment ≥4/5 and fairness ≥4/5; zero P0 blockers (Gate 4 thresholds owned by `references/quality-gates-and-validation.md`). (ASM-024; validate in prototype.)

## Risks and unknowns

- The one thing that must be fun: the **memory-reveal click** — a revealed story changes an object's weight and a previously impossible beam visibly settles into balance. If this is not satisfying within the first three puzzles, the core concept fails.
- Largest design risk: memory reveals could become a mandatory reading tax before every puzzle, slowing pacing and turning story into friction. Mitigation: keep every shard text to one short line plus one visual memory vignette, make skip/advance instant, make the weight change immediately visible on the beam, and teach the reveal as an action rather than a cutscene.
- Largest technical risk: producing four visually distinct chapters and 24 polished memory mechanisms with a small team while keeping the 2.5D look consistent. Mitigation: deterministic domain model independent of visuals; modular beam/mechanism kit; pre-rendered 3D-to-sprite pipeline with reusable layers; template-driven level data validated by an automated solver.
- Assumptions (`ASM`): ASM-001..ASM-020 in `registers/assumptions.md`; key ones are Standard preset, Windows PC launch, premium model, 24 levels, and the model constants in `simulation.md`.
- Open questions (`OQ`): OQ-001..OQ-010 in `registers/open-questions.md`; prototype evidence (OQ-004) and official age rating (OQ-005) remain open.

## Smallest prototype (Gate 4)

- Smallest prototype that tests the fun and both risks: a playable Unity greybox vertical slice of `LVL-01-01`, `LVL-01-02` and `LVL-02-02` using `TEMP-ASSET` shapes, containing five memory objects, two linked beams, one living weight, one pivot shift, one soft-slip recoverable failure, one hint tier, undo/reset, a skippable two-line story beat, and a run-time inspector showing torque and effective mass.
- Success criteria: the Gate 4 pass test in `references/quality-gates-and-validation.md` — 5 target players; ≥4 of 5 understand the goal unaided; ≥4 of 5 want to play more; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes or P0 blockers. Additional prototype-specific check: ≥4 of 5 can predict the effect of a revealed shard before placing the object on the beam.
- Test method: 30-minute moderated session per participant using the protocol in `test-notes.md`; observations logged without personal data; a second round of 3–5 testers after any design fix. Prototype outcome is recorded honestly as `HOLD — awaiting prototype test results` until evidence exists.
