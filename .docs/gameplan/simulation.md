# Simulation and Systems — Deterministic Balance, Memory Mass and Coupled Mechanisms

This file owns the system boundary, entities, units, update order, invariants, tuning parameters, validation scenarios and save-continuation rules for the puzzle model. Player-facing rules and controls are owned by `mechanics.md`; level data is owned by `levels.md`; implementation architecture is owned by `technical-plan.md`.

## 1. System boundary and intended fidelity

- **Player-facing question:** "Given what I have revealed and where I place things, which way does this beam pull, how far is it from balance, and what will activate?"
- **In scope:** lever torque with signed effective mass, pivot-arm geometry, memory shard mass updates, slot occupancy, living-weight anchors, link-group activation, goal hold, stress/slip accumulation, stable snapshots, undo history and solver replay.
- **Out of scope:** continuous rigid-body dynamics, projectile/ragdoll motion, wind/fluid simulation, character stamina, economy, combat and weather. Visual tilts and bounces are presentation tweens driven by the domain result and never change outcomes.
- **Fidelity target:** exact deterministic classification of balanced/unbalanced/overloaded states and reproducible actions. Visual interpolation is approximate by design.

## 2. Entities, state and units

| Entity | Fields | Units / domain | Invariants |
|---|---|---|---|
| `LevelState` | `levelId`, `tick`, `mode`, `beams[]`, `objects[]`, `living[]`, `links[]`, `cages[]`, `revealedShardIds[]`, `history[]`, `goalHoldTicks`, `slipCount`, `slipTicksByBeam{}`, `optionalRevealedCount`, `winEnabled` | IDs and enums; `tick` integer ≥0 | Immutable level definition; one mutable session state; no shard is un-revealed inside an attempt. |
| `BeamState` | `beamId`, `pivotSp`, `pivotAllowed[]`, `fixedTorqueCenti`, `stressLimitCenti` (1800), `toleranceCenti` (50), `slots[13]`, `result {torqueCenti, angleCentiDeg, balanced, overloaded}` | `pivotSp`, slot index and arm in whole spans; mass in centi-stones (1 st = 100); torque in `centi-st·sp` (100 = 1.0 st·sp); angle in centi-degrees | `pivotSp ∈ {-1,0,+1}` and in `pivotAllowed`; at most one entity per slot; arm = slotIndex − pivotSp; slot index ∈ [-6,+6]. |
| `MovableObject` | `entityId`, `kind`, `beamId`, `slot`, `baseMassCenti`, `canLift`, `shards[]`, `pinned`, `allowedSlots[]`, `state` | mass centi-stones; slot integer; state enum Dormant/PartlyRevealed/Revealed/Released | Unpinned movable object occupies exactly one allowed free slot or is in a level-defined rest position outside a beam; pinned objects hold a fixed slot and cannot move. |
| `LivingWeight` | `entityId`, `characterId`, `baseMassCenti`, `shards[]`, `canLift=true`, `anchorSlots[]`, `currentAnchor` (`null` or slot), `state` | mass centi-stones; anchor slot integer or null | May occupy only an anchor slot on its linked beam or be off-beam; never shares a slot; canLift always true. |
| `MemoryShard` | `shardId`, `ownerId`, `type` (`Burden`/`Radiant`/`Release`), `deltaCenti`, `optional` (bool), `required` (bool), `cageId` (nullable), `revealed` (bool) | delta +100..+400 (Burden), -100..-300 (Radiant), 0 (Release) | At most 3 shards per owner; each shard revealed at most once; Release overrides all mass maths on that owner; a caged shard cannot be revealed until its cage opens. |
| `LinkGroup` | `linkId`, `beamIds[1..3]`, `targetId`, `active` (bool) | beam IDs | Active iff every referenced beam `balanced == true`; evaluated after all beam results. |
| `Cage` | `cageId`, `linkId`, `shardIds[]`, `open` (bool) | IDs | Opens when `linkId.active` is true; once open, stays open until level reset; shards remain non-revealable before open. |
| `GoalState` | `requiredLinkIds[]`, `requiredShards[]`, `requiredPlacements[]`, `requiredBalanceBeams[]`, `met` (bool), `holdTicks` (int 0..10) | IDs; ticks | All required conditions must hold simultaneously; holdTicks increments only while all true and `winEnabled`; reaching 10 enters Solved once. |
| `Snapshot` | `objects[] slot`, `living[] anchor`, `beams[] pivotSp`, `slipCount`, `tick` | compact serializable state | Captured whenever all beams satisfy `abs(torqueCenti) <= 1800` outside Focus and not Slip; latest snapshot is restore target. Memory shards revealed are not rolled back by Slip. |

### Effective mass rule

For each entity `e` with revealed shard set `R(e)`:

1. Start `mass = baseMassCenti`.
2. If any shard in `R(e)` has type `Release`: `mass = 0`; skip steps 3–4; mark owner `Released`.
3. Otherwise add every revealed `Burden` delta (`+deltaCenti`) and every revealed `Radiant` delta (`−deltaCenti`).
4. Apply clamp: if `canLift == true`, `mass = clamp(mass, -300, 1200)`; otherwise `mass = clamp(mass, 0, 1200)`.
5. Rounding: all deltas are authored in integer centi-stones, so no rounding occurs at runtime.

### Torque rule

For each beam `b`:

```
torqueCenti = fixedTorqueCenti
            + Σ over objects/living on b: massCenti(entity) × (slotIndex(entity) − pivotSp(b))
```

`balanced = abs(torqueCenti) <= 50`; `overloaded = abs(torqueCenti) > 1800`;
`angleCentiDeg = clamp(torqueCenti × 2, -1500, +1500)` (i.e. 2.0° per 1.0 st·sp, clamped ±15.00°).

Boundary example: a 3.0 st block at slot −3 (arm −3) contributes −9.00 st·sp (`−900` centi); a 2.0 st Radiant living weight at slot +4 (arm +4) contributes +8.00 st·sp (`+800`); with fixedTorque 0, net = −1.00 st·sp = `−100` centi → unbalanced (`100 > 50`). Moving the block to slot −2 gives −6.00 + 8.00 = +2.00; moving the living weight to slot +2 gives +4.00; now 3.0 × −1 + 2.0 × +2 = +1.00; another object gives exact 0.00. A state at exactly +0.50 st·sp (`+50`) is balanced; +0.51 (`+51`) is not (see `VAL-SIM-01`).

## 3. Inputs, outputs, constraints and invariants

| Type | Item | Rule |
|---|---|---|
| Input | `MoveObject(entityId, targetSlot)` | Valid only in Focus, entity unpinned/movable on focused beam, target slot in entity's `allowedSlots`, target slot empty and not blocked. Moves atomically; pushes undo entry. |
| Input | `ShiftPivot(beamId, deltaNotches)` | Valid only in Focus, beam has Pivot Rail, new pivot in `pivotAllowed`. Pushes undo entry. |
| Input | `InviteLiving(entityId, targetAnchor | null)` | Valid only in Focus or at linked Trust Bell, anchor in `anchorSlots`, slot empty or target null. Pushes undo entry. |
| Input | `Resonate(shardId)` | Valid in Explore or Focus when owner in interaction range/selected, shard not revealed, shard cage open (or uncaged). Reveals shard, applies mass change, records Echo Log; **not undoable**; does not push spatial undo. |
| Input | `Undo()` / `Reset()` / `Restart()` | Undo pops spatial history; Reset restores level start and clears revealed shards for the attempt (Echo Log/saved story beats remain); Restart = Reset + LevelIntro. |
| Output | `BeamResult` per beam | `torqueCenti`, `angleCentiDeg`, `balanced`, `overloaded`, `marginCenti` (signed distance to nearest threshold), `contributions[]` for HUD detail. |
| Output | `LinkResult`, `GoalResult`, `SlipResult`, `StateChanged` | Stable sorted order by IDs; HUD, audio, animation and analytics consume events, never compute rules themselves. |
| Constraint | Slot occupancy | At most one object/living per `(beamId, slot)`. |
| Constraint | Level bounds | Slot ∈ [−6,+6]; pivot ∈ allowed list; link group size ≤3; max 4 beams and 24 movable entities. |
| Invariant | Determinism | Same initial state + same command sequence → identical state hash after every tick, independent of frame rate, device or input device. |
| Invariant | Monotonic shard reveal | A revealed shard stays revealed during an attempt; only Reset/Restart clears for the attempt. |
| Invariant | No negative balances/resources | Not applicable — no currency or economy exists. |
| Invariant | Snapshot safety | Snapshot exists before every user command; if no stable snapshot exists (e.g. level starts overloaded in a test fixture), fallback is level-start state, which content validation must ensure is stable or explicitly `allowUnstableStart=true` with injected stable snapshot. |

## 4. Time model and update order

**Hybrid:** event-driven commands, fixed-tick domain evaluation at **20 Hz (50 ms)**, and presentation interpolation at render frame rate.

### Domain tick sequence (fixed order)

1. **Apply queued command** (at most one domain-mutating command per tick; input buffer holds the latest valid command; duplicates rejected).
2. **Apply pending reveals** from valid `Resonate` commands; recompute effective mass per entity from step 2 of §2.
3. **Compute beam results** for beams in ascending `beamId` string order: collect occupants in ascending slot index, sum contributions in integer arithmetic, classify `balanced`, `overloaded`, `angleCentiDeg`.
4. **Evaluate link groups** in ascending `linkId` order; set `active` if every member beam is balanced.
5. **Evaluate cages** in ascending `cageId`; open a cage when its link group is active; freshly opened cages allow shards to be revealed on subsequent ticks (no same-tick reveal).
6. **Evaluate goal conditions** and update `holdTicks`: if all required conditions true and `winEnabled` true, `holdTicks += 1`; else `holdTicks = 0`. At `holdTicks == 10`, set `mode = Solved` and stop further stress evaluation.
7. **Evaluate stress** only if `mode == Explore`, `slipEnabled == true`, and not Solved: for each beam in `beamId` order, if `overloaded`, `slipTicksByBeam[beam] += 1`, else `= 0`; if any reaches 60, set `mode = Slip` and record triggering beam.
8. **Update stable snapshot** if `mode == Explore` and all beams satisfy `abs(torqueCenti) <= 1800`: copy spatial state to latest snapshot.
9. **Emit events** (`BeamChanged`, `LinkChanged`, `CageOpened`, `GoalHoldChanged`, `Slip`, `Solved`) with state hash and tick count.
10. **Increment tick.**

On entering `Slip`, the session restores spatial positions/pivots/living anchors from the latest snapshot (shards stay revealed; shard-induced mass stays applied); stress counters clear; `mode` becomes `Slip` until the player chooses an action. On `Try Again`, `mode` becomes `Explore` at the same snapshot with counters zero. On `Undo` from Slip, the last spatial history entry is popped and mode returns to Explore. On `Reset`, all attempt state returns to level-start definition and revealed shards for the attempt are cleared.

### Session tick gating

- Domain ticks advance only in `Explore` and `FocusBeam`; they pause in `Paused`, `StoryBeat`, `Slip`, `Solved`, `Choice` and `Epilogue`.
- In `FocusBeam`, goal hold still advances (a player can win inside Focus), but stress never increments and existing stress accumulators freeze at their current counts (not reset) until returning to Explore? **Rule:** entering Focus resets stress accumulators to 0 (mechanics §3); `shiftPivot`, place and invite commands execute.
- Low FPS catch-up: at most 5 ticks per rendered frame; leftover real time is discarded (game slows rather than skipping stress ticks); this is deterministic for command sequences because commands are tick-stamped.

## 5. Resource flows, bottlenecks, feedback loops

- **Mass flow:** base mass → revealed shard deltas → clamp → effective mass → torque contribution at slot arm → beam result → link activation → goal/cage/visual outcome. No sources, sinks, production or inflation loops exist.
- **Reinforcing loop (positive):** a revealed Burden makes one side heavier, which can tilt a beam toward overload; the Stress Dial warns; the player corrects with counterweight, pivot, Radiant lift or Release.
- **Balancing loop:** linked beams couple constraints; solving the first beam can unlock a cage that reveals a shard which changes the second beam, creating an intended two-step dependency (LVL-03-xx). The solver validates that this dependency is acyclic and always solvable.
- **Degenerate strategies:** (a) put all mass at the pivot: arm 0 gives no torque; levels prevent trivial solves by requiring specific beams/linked groups and by placing pivot slots/object allowed slots so at least one nonzero arm is required; (b) use Release on everything: Release shards exist only on designated objects and are capped by level design; (c) exploit Radiant clamp: negative mass limited to −3.0 st and only for `canLift` objects; solver enumerates all states to ensure no unintended trivial solution under action budget; level validator rejects levels solved in fewer actions than `minSolutionActions`.
- **Soft locks:** impossible by state construction (all spatial moves reversible); solver checks every reachable state has a path to goal from initial state and that Reset is always available. Caged shards are optional until cage opens; if a required shard is caged, a valid non-caged link solution must exist.

## 6. Agent decision rules and failure behaviour

`N/A — no autonomous agents or AI exist in the runtime.` Living weights move only when the player rings a Trust Bell or selects an anchor in Focus view; their movement is a deterministic tween to a fixed anchor. The authoring solver (`CMP-005`) uses deterministic breadth-first search over canonical states with tie-breaking by action order (reveal, pivot, move, invite, undo not expanded) and is not shipped in the player build.

## 7. Player observability and controls

- **Visible state:** beam tilt; signed mass chips on every object (`+4.0 st`, `−1.0 st`, `0.0 st`); slot positions; pivot notch; arm and torque contribution in detail panel; net torque arc with numeric label; balanced/overloaded state with icon + label + colour; link gear state per beam; stress dial and exact margin; goal checklist; Memory Card story text; optional Echo markers.
- **Hidden state:** none that affects solvability. Apparent mass before resonance is base mass (or pinned value); the shard's delta is revealed by resonance, and the puzzle always provides enough information to decide whether to resonate (hint + mass chip shows "unrevealed memory" icon, and required shards are marked). There is no hidden random weight.
- **Controls:** all controls are in `mechanics.md` §2 (`CTRL-01..CTRL-14`). Every command is reversible except `Resonate`, which only moves mass within deterministic rules and is never harmful to progress.

## 8. Tuning parameters and calibration method

All numbers are starting `ASM` values; the solver/level editor reads them as constants (not per-level overrides except where listed).

| Parameter | ID | Starting value | Calibration method |
|---|---|---|---|
| Mass unit | `PARAM-01` | 1 centi-stone = 0.01 st | Fixed internal unit; no tuning needed. |
| Beam slots | `PARAM-02` | 13 slots at −6..+6 sp, 1 sp spacing | Solver checks solution richness; change only with DEC. |
| Pivot notches | `PARAM-03` | −1, 0, +1 sp where rail exists | Compare action counts on LVL-01-04/03-02; keep three for readability. |
| Balance tolerance | `PARAM-04` | 50 centi-st·sp (0.5 st·sp) | Playtest near-miss clarity; adjust to 25 or 100 only if boundary tests fail. |
| Overload threshold | `PARAM-05` | 1800 centi-st·sp (18.0 st·sp) | Adjust if slip rate on non-relax levels > 35% of first attempts in playtest. |
| Stress window | `PARAM-06` | 60 ticks (3.0 s) | Adjust to 40/80 ticks if slip feels jumpy or ignorable; assist doubles to 120 ticks. |
| Goal hold | `PARAM-07` | 10 ticks (0.5 s) | Adjust 6–14 ticks for settle readability; must remain same in solver and runtime. |
| Tilt mapping | `PARAM-08` | `2×torqueCenti / 100` deg clamped ±15° | Visual readability measure: at 9 st·sp reaches full tilt; adjust only visual if gameplay classification unaffected. |
| Effective mass clamp | `PARAM-09` | [−300, +1200] centi-st (non-lift floor 0) | Adjust if solver finds degenerate negative-mass solutions or Expert levels become unsolvable. |
| Domain tick | `PARAM-10` | 50 ms | Fixed for determinism; no design tuning. |
| Max active entities | `PARAM-11` | 4 beams, 24 movable entities, 3 link group members | Raise only after profiling; level validator rejects above cap. |

## 9. Save/load and simulation continuation

- Mid-puzzle state is **not** persisted; the game saves completed progress, Attuned marks, Echo Log/revealed shard history, story beats seen, settings, consent and ending choice. Leaving or relaunching mid-puzzle restarts that puzzle at its definition; discovered Echo Log entries remain.
- This is deliberate: it eliminates corrupt mid-tick simulation saves and keeps snapshots/undo local to a session. The LevelIntro screen says "Puzzles start fresh when you return; memories you discover stay in your Echo Log."
- If a save is loaded after a crash, the last completed level and all discovered shards/story beats remain; no accepted command is ever partially written because saves occur atomically outside the domain tick.
- Version field `saveVersion: 1`; migration chain owned by `technical-plan.md`.

## 10. Validation scenarios and simulator

The solver is run in EditMode/CI over every launch level and fixed fixtures. No economy/ad simulator is required because no economy or ads exist (`progression-and-economy.md` N/A, `monetization-and-live-ops.md` N/A).

| Scenario ID | Setup | Expected result | Failure signal | Test ID |
|---|---|---|---|---|
| `VAL-SIM-01` | Single beam fixedTorque 0; objects 3.00 st at −3 (contribution −9.00), 2.00 st at +4 (+8.00) and a third object at +1 with mass 1.49, 1.50 and 1.51 st in three runs; net torque lands at +49, +50 and +51 centi-st·sp. | +49 and +50 are `balanced=true`; +51 is `balanced=false`; tilt values match formula; no floating-point input. | Any boundary misclassification or angle mismatch > 0.01°. | TC-GP-002, TC-GP-003 |
| `VAL-SIM-02` | Memory vessel base 1.0 st, Burden +3.0, Radiant −2.0 on both `canLift=false` and `canLift=true`; then add Release. Separate crafted extreme: base 1.0 st + Radiant −3.0 on both lift and non-lift owners. | Sequence mass: 1.0 → 4.0 → 2.0 → 0.0 on Release for both owners; crafted extreme: canLift −2.0 st allowed, non-lift floors at 0.0; clamp at −3.0/12.0 enforced; reveal order independent. | Mass differs by reveal order (except Release overrides), clamp exceeded, Release not zeroing. | TC-GP-005, TC-GP-006 |
| `VAL-SIM-03` | 4-object crafted stress fixture: beam exceeds 18 st·sp in Explore, then enters Focus at 2.5 s, then leaves and re-enters Focus before 3.0 s; separate fixture stays over 3.0 s. | Stress resets on Focus entry and never triggers inside Focus; 3.0 s continuous overload outside Focus triggers exactly one Slip at tick 60, snapshot restore returns spatial state, revealed shards remain. | Slip inside Focus; multiple slips; shard lost; restore fails to clear stress. | TC-GP-010, TC-GP-011 |
| `VAL-SIM-04` | Level fixture with 2 linked beams, one balanced one unbalanced; then both balanced for 9 ticks, broken, then 10 continuously. | Link inactive until both balanced; holdTicks resets on break; Solved fires exactly once at 10th consecutive tick. | Link active on partial; Solved before 10 ticks or twice. | TC-GP-008, TC-GP-009 |
| `VAL-SIM-05` | Run each of 24 launch levels from level start through its solver solution for 100 runs on two process launches; compare state hash and final `BeamResult` arrays. | Identical final state hashes and classification across all 100 runs; all 24 solve; all hints replay. | Any mismatch, unsolved level or hint mismatch. | TC-GP-003, TC-LVL-003, TC-LVL-004 |
| `VAL-SIM-06` | Undo/reset/replay: apply 20 random valid spatial actions, undo 20, then apply canonical solution; trigger Reset after 5 actions. | Undo restores exact prior states; Reset restores level start including unrevealed shards; canonical solution still solves from both states. | Residual state, wrong torque, duplicate reveal, solver unable to solve after undo/reset. | TC-GP-017, TC-GP-018 |

## Acceptance criteria

- [x] System boundary, entities, state, units and invariants are defined.
- [x] Time model (20 Hz fixed tick), command gating and update order are explicit; determinism is required and testable.
- [x] Every input, output, constraint and invariant is recorded.
- [x] Failure behaviour (stress/slip/snapshot/solver rejection) is specified; no autonomous agents exist.
- [x] Tuning parameters have starting values and calibration plans labelled `ASM`.
- [x] Save/load and continuation semantics are explicit (completed progress and discoveries persist; mid-puzzle restarts fresh).
- [x] Six validation scenarios exist with expected results and linked tests; economy/ad simulators are N/A.
