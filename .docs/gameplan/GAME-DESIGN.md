# GAME-DESIGN — Balance Beam: The Weight of Memories

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Balance Beam: The Weight of Memories** |
| Slug | `balance-beam` |
| Repository | `https://github.com/WaterWheelSite/balance-beam` (private, branch `main`) |
| Output root | `C:\Work\Game-dev\balance-beam\.docs\gameplan\` |
| Preset | **Standard** (ASM-001; DEC-001) |
| Package version | 1.0.0 (Gate 1 + Gate 2 + Gate 3 + Gate 5 complete; Gate 4 and Gate 6 honestly `HOLD`) |
| Date | 2026-12-23 |
| Mode | One-go — Checkpoints 1–3 completed without waiting for `"continue"` as explicitly authorized by the user |
| Source material | User brief "Balance Beam — The Weight of Memories" (FACT-USER, 2026-12-23) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section file owns its rules and numbers; this document is the complete master snapshot rebuilt at handoff. If this snapshot and an owning file disagree, the owning file wins and the snapshot must be rebuilt. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** No Unity project, build, automated test execution, moderated playtest or legal/trademark sign-off exists in this session. Gates 1, 2, 3 and 5 pass at design level; Gates 4 and 6 are recorded with honest `HOLD` evidence status. The package is delivered under `balance-beam/.docs/gameplan/` and published to the new private repository `WaterWheelSite/balance-beam`.

---

## 1. Executive summary

**Balance Beam: The Weight of Memories** is a **2.5D story-driven puzzle adventure** (puzzle primary, narrative adventure influence). In Aetheria, a civilization of floating islands is held aloft by ancient golden Balance Beams that weigh memories: painful memories are heavy, joyful memories can lift, and forgotten or released memories lose their weight. Balan, a small brass-and-porcelain caretaker automaton, follows a trail of violet threads and discovers that Wren, a memory gatherer, has been concentrating painful memories at the city's central beam. The truth is that the First Balance has kept Aetheria floating for generations by quietly drawing painful memories out of its citizens; Wren is returning them, and her method is tilting the city.

- **Core action:** Explore a side-view floating island; enter Focus Beam view; resonate memory shards to reveal short stories that change signed effective mass; move memory vessels, counterweights and living weights between 13 beam slots; shift pivots; hold every beam in a link group balanced for 0.5 s to activate bridges and lift platforms.
- **Core rule:** `netTorque = fixedTorque + Σ(effectiveMass × (slot − pivot))`; `effectiveMass` = base + revealed shard deltas, clamped `[-3, 12]` with floor 0 for non-buoyant objects; balanced iff `abs(netTorque) <= 0.5 st·sp` (full model in `simulation.md`).
- **The one thing that must be fun:** the memory-reveal "aha" — a revealed story changes an object's weight and a previously impossible beam clicks into balance.
- **Largest design risk:** memory reveals could become a mandatory reading tax (RSK-001); mitigated by one-line skippable story text, immediate mass/torque change and active reveal action.
- **Largest technical risk:** consistent 2.5D art/animation production and deterministic cross-device balance results (RSK-005, RSK-006); mitigated by pre-rendered sprite pipeline, modular kit, pure integer domain model and 100-run tests.
- **Smallest prototype:** 3-level greybox slice (`LVL-01-01`, `LVL-01-02`, `LVL-02-02`) with five memory objects, linked beams, living weight, pivot shift, slip recovery, hint tiers and a domain inspector; 5-player Gate 4 pass test (`test-notes.md` §5).
- **Business model / platform (ASM):** premium one-time purchase, Windows PC (Steam) launch, keyboard+mouse and gamepad, English only, offline single-player; no ads, IAP, subscriptions, live ops or retention notifications (DEC-006, DEC-010).
- **Scope:** 4 chapters × 6 handcrafted puzzles = **24 levels**, 8 fully specified samples, 12 optional memory shards, 3 endings, 28 story beats + 3 epilogues, 17 screens, 120 base art assets (193 visual outputs), 148 animation sheets, 86 SFX outputs, 22 music stems, 12 store assets and 2 open-licence fonts.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | You are Balan, the caretaker who can hear what a weight remembers — the only one who can ask an object what it carries and set a tilting world back into balance. |
| Player promise | "Every object has a story you can feel in the beam: uncover what it carries, place it with care, and watch a broken floating world lift back into place." |
| Core action | Explore, inspect/resonate, move objects and living weights, shift pivots, balance linked beams, restore islands. |
| Core rule | Deterministic signed-mass torque with memory shards changing effective mass (full rules in `mechanics.md` and `simulation.md`). |
| Core loop | Read mechanism → Resonate shard → Place/pivot/invite → Balance holds 0.5 s → Bridge/platform activates and world restores → Next decision or clean stop. |
| Win condition | All required goals hold simultaneously for 0.5 s (0.5 s = 10 domain ticks): required links active, required beams balanced, required shards revealed, required placements met. |
| Fail condition | Soft slip only: `abs(netTorque) > 18 st·sp` for 3.0 s outside Focus on non-Tutorial/non-Relax levels; lossless snapshot restore; Retry/Undo/Reset. No death, no resource loss. |
| Session target | 20–35 min = 2–4 puzzles + story beat; puzzle 4–8 min; total game 2.5–4 h (ASM-005). |
| Natural stopping point | After each level's 3–6 s afterglow and autosave ("Progress saved"), and after each chapter's closing beat. |
| Audience | Intended 10+ / E10+; core 16–35 puzzle/adventure players; non-violent emotional themes (ASM-004; OQ-005). |
| Needs served | Curiosity, competence, calm/relatedness (SDT Research; narrative/restoration heuristics Limited/Heuristic). Needs not targeted: competition, social comparison, FOMO, status spending. |
| Experience Hypothesis | "For players who enjoy story-rich tactile puzzle adventures (explorer + mastery seeker), Balance Beam delivers the fantasy of hearing what objects remember and balancing a floating world through that understanding, through inspect-to-reveal memory weights combined with deterministic beam-torque puzzles, and succeeds if at least 4 of 5 target playtesters can explain the emotional-weight rule after the tutorial, solve the sample memory-weight puzzle unaided within 8 minutes, and answer yes to wanting to play the next chapter." |

**Classification axes:** puzzle (primary) + narrative adventure influence; level-session model; 4 chapters / 24 handcrafted levels; 2.5D; side-view fixed camera with gentle parallax and focus zoom; 3D-rendered sprites on layered 2D sets; move + inspect + place interaction; character-led linear narrative with one final three-way choice; layered complexity; Windows PC keyboard/mouse + gamepad; premium one-time purchase; small team 5–7 people, 9–12 months.

---

## 3. Module Activation Report (owner: `module-activation.md`)

**Counts: 19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED.**

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding & profile | ACTIVE | Core; falsifiable hypothesis and Game Profile. |
| Mechanics & interaction | ACTIVE | Core rules, controls, state, objects, tutorial, hints, recovery. |
| UI & screens | ACTIVE | 17 screens, HUD, settings, choice, accessibility. |
| Player experience | ACTIVE | Always-loaded need/psych rationale lens. |
| Prototype & validation | ACTIVE | Gate 4/6 protocol and honest outcomes. |
| Reuse audit | ACTIVE | Portfolio/org inspection and component decisions. |
| Technical architecture | ACTIVE | Unity baseline, systems, save, determinism, CI. |
| Art & asset pipeline | ACTIVE | 2.5D look, asset contract, register, prompts. |
| QA & playtesting | ACTIVE | 76 test cases, solver, device matrix, playtests. |
| Accessibility & localization | ACTIVE | Contrast, patterns, sound-off, motion, text, English keys. |
| Ethics | ACTIVE | Full `EQ-01..EQ-21` audit, 62 rows. |
| Game feel & reward | ACTIVE | 6-step combo and 18 reward rows. |
| Level & content design | ACTIVE | 24 levels, 8 samples, schema, pipeline. |
| Narrative & world | ACTIVE | 4 cast, 28 beats, 3 endings, restoration. |
| Progression & economy | NOT APPLICABLE | No currency, upgrades, shops or economic decisions; linear chapter unlock and non-economic Attuned/Echo Log live in `levels.md`/`narrative.md`. |
| Simulation & systems | ACTIVE | Deterministic torque/memory/coupled beam model. |
| AI & procedural systems | NOT APPLICABLE | All 24 levels handcrafted; no runtime AI/generation; solver is authoring/QA tool. |
| Animation & audio | ACTIVE | 148 ANM, 67 SFX bases, 13 music cues, 3 haptics. |
| Monetization & live ops | NOT APPLICABLE | Premium one-off; no ads, IAP, events or live ops. |
| Retention | NOT APPLICABLE | Premium story adventure; no daily loop, streaks, events or notifications. |
| Analytics & privacy | ACTIVE | Opt-in 22-event schema, consent, KPIs, warning rules. |
| Release & legal | ACTIVE | Standard checklist, store, privacy, licences, production. |
| Asset prompts | ACTIVE | Mandatory 461-prompt pack + 2 source-only fonts; zero missing. |

No multiplayer/network was requested; no networking is designed.

---

## 4. Narrative and world (owner: `narrative.md`)

- **Setting:** Aetheria, four floating regions: `CHAP-01` Cogspire Yard (workshop terraces), `CHAP-02` Bramblewick Isles (floating village), `CHAP-03` Vault of Echoes (archive under the city), `CHAP-04` The First Balance (original engine above the clouds).
- **World rules:** memories live in objects/people as shards (Burden = heavy, Radiant = can lift, Release = weightless); people can volunteer as living weights via a Trust Bell; the First Balance keeps Aetheria aloft by drawing painful memories from citizens; floating has a cost, remembering has a weight, neither choice is free.
- **Cast (4):** `CH-01` **Balan** — caretaker automaton; wants steady beams, flaw: treats weight as a fault to correct, change: learns to listen first. `CH-02` **Wren** — memory gatherer, friendly antagonist; wants the city to remember its hidden pain, flaw: concentrates everyone's pain in one place even as the city tilts, change: learns remembering together is not carrying alone. `CH-03` **Pip** — Bramblewick child carrying Gran's Radiant lantern; wants village steady, flaw: hides own sadness, change: learns joy and grief can share a beam. `CH-04` **The First Keeper** — ancient automaton fused with the First Balance; wants rest, flaw: confuses silence with peace, change: trusts Balan and people to carry their memories.
- **Structure:** 28 numbered skippable beats `STB-001..STB-028` (max two short lines each, ≤72 English characters per line) plus three epilogues `EPI-001..EPI-003`.
- **Chapter arc:** Chapter 1 first imbalance and clues; Chapter 2 Wren revealed as gatherer; Chapter 3 ledger/founders' pivot/midpoint twist `STB-021` (the First Balance has been hiding the city's pain); Chapter 4 the original balance, release as mercy, shared load, final choice `STB-028`.
- **Mystery boxes:** every chapter's question is planted, recalled and answered (`narrative.md` §5).
- **Endings (`DEC-007`, ASM-016):** `ENDING-01` **Keep Every Weight** (all memories preserved; Aetheria settles lower and grounds itself); `ENDING-02` **Let the Pain Go** (painful memories released; Aetheria lifts light; Wren keeps a ledger in a quiet museum); `ENDING-03` **Perfect Balance** (requires all 12 optional shards; memories shared among willing keepers and balanced beams, no one carries alone). All three are dignified, unranked and have no moral score; `ENDING-03` shows exact missing count until 12/12.
- **Restoration milestones:** `RESTORE-01A/01B` and `RESTORE-02..08` visibly change each chapter's art/ambient state after mapped levels.
- **Tone guardrails:** warm, family-friendly, no guilt/shame/panic, Wren never villainised, grief handled gently.

---

## 5. Core mechanics and interaction (owner: `mechanics.md`)

### Player verbs and controls

`CTRL-01` move; `CTRL-02` interact/confirm; `CTRL-03` open/close Focus Beam view; `CTRL-04` resonate shard; `CTRL-05` select/place object; `CTRL-06` cycle pivot notch; `CTRL-07` invite living weight; `CTRL-08` read details; `CTRL-09` undo; `CTRL-10` hold-to-reset (0.5 s); `CTRL-11` hint; `CTRL-12` pause/back; `CTRL-13` story advance/skip; `CTRL-14` final choice. Keyboard/mouse and gamepad have parity; prompts switch to the active device; all feedback begins within 100 ms.

### State model

`Boot → MainMenu → ChapterMap → LevelIntro → Explore ↔ FocusBeam → Solved / Slip / Paused / StoryBeat → Choice → Epilogue`. Exact transition conditions, boundary cases and simultaneous win/slip order are in `mechanics.md` §3; **win always beats slip on the same tick**.

### Objects and mechanisms (`OBJ-001..OBJ-016`)

`OBJ-001` Balan avatar; `OBJ-002` Balance Beam (13 slots −6..+6 sp, 1 sp spacing, pivots −1/0/+1, fixed torque, stress limit 18); `OBJ-003` Pivot Pin/Rail; `OBJ-004` Counterweight Block; `OBJ-005` Memory Vessel; `OBJ-006` Burden Shard (+delta); `OBJ-007` Radiant Shard (−delta, negative allowed only for `canLift`); `OBJ-008` Release Shard (sets effective mass 0, overrides other shards); `OBJ-009` Living Weight (Trust Bell invitation); `OBJ-010` Trust Bell; `OBJ-011` Link Gear/Coupler; `OBJ-012` Bridge/Lift Platform; `OBJ-013` Memory Cage/Seal; `OBJ-014` Lens Post; `OBJ-015` Stress Dial; `OBJ-016` Optional Echo Marker.

### Mechanics list (`MECH-001..MECH-011`)

Focus Beam view; torque placement; pivot shift; memory resonance; counterweight placement; living weights + Radiant lift; linked beams/environmental balance; stress and soft slip; completion/Attuned/Echo Log; hints/undo/reset/assist; final balance decision. Each has rules, mastery arc, need + principle + evidence strength and UX risk mitigation in `mechanics.md` §9.

### Tutorial, hints, undo and recovery

- Tutorial: `LVL-01-01` Focus/placement, `LVL-01-02` memory resonance, `LVL-01-03` Trust Bell/living weight; no slip; skippable and replayable; prompts in `mechanics.md` §6; `LVL-01-04..LVL-02-04` extend with pivot, linked beams, multi-shard, Radiant lift and combination.
- Hints: free unlimited tiers 1→2→3 from solver; tier 1 mechanism, tier 2 next action, tier 3 exact target/slot/pivot; never auto-applies; no cost.
- Undo: unlimited spatial undo; resonating shards is not undone; Reset/Restart restores level start in <1 s, keeps Echo Log/story seen.
- Soft slip: `abs(netTorque) > 18` for 3.0 s outside Focus → lossless restore, modal "The beam slipped — nothing is lost.", `Try Again` primary; disabled in Tutorial and all 4 Relax levels. Assist offered once after 3 slips in a session (fixed starter block + 6.0 s stress window; assisted solve cannot earn Attuned).
- Attuned: Solved + all optional shards in level revealed + zero slips, only on levels with `optionalTotal > 0` (12 levels). No score, stars, currency or leaderboard.

---

## 6. Simulation and systems (owner: `simulation.md`)

- **Model:** deterministic custom model; no Unity Rigidbody affects outcomes. Fixed domain tick 50 ms (20 Hz); max 5 catch-up ticks per frame; pause freezes ticking.
- **Units:** integer centi-stones (`1 st = 100`), slot/pivot arm in whole spans, torque in centi-`st·sp` (`100 = 1.0 st·sp`), angle in centi-degrees.
- **Effective mass:** start base; any revealed Release → 0 (overrides all); otherwise add Burden/Radiant deltas; clamp `[-300, 1200]` if `canLift`, else `[0, 1200]`. Reveal order independent; no randomness.
- **Torque:** `torqueCenti = fixedTorqueCenti + Σ massCenti × (slot − pivot)`; balanced iff `abs <= 50`; overloaded iff `abs > 1800`; tilt `clamp(torqueCenti × 2 / 100, -15, +15)` degrees (`2° per 1.0 st·sp`).
- **Update order:** apply command → apply reveals → compute beam results sorted by beam ID → evaluate links → open cages → update goal hold (10 ticks = 0.5 s; Solved stops stress) → update stress (60 ticks = 3.0 s in Explore only) → update stable snapshot → emit events → increment tick.
- **Snapshots/undo:** snapshot latest stable spatial state; Slip restores spatial state but never rolls back revealed shards; Undo history stores spatial commands only; Reset clears attempt shards (Echo Log persists).
- **Tuning `PARAM-01..11`:** all `ASM` starting values; calibration plans in `simulation.md` §8. **Validation `VAL-SIM-01..06`:** boundary, mass/reveal order, stress/slip, link/hold, 100-run solver replay, undo/reset and canonical solve.
- **Save continuation:** mid-puzzle state is not saved by design; completed levels, Attuned, Echo Log, story, settings, consent and ending are saved; mid-puzzle relaunch restarts level with discoveries kept.

---

## 7. Levels and content (owner: `levels.md`)

- **Chapters and counts:** `CHAP-01` The First Imbalance (Cogspire Yard); `CHAP-02` The Floating Memories (Bramblewick Isles); `CHAP-03` The Weight of Truth (Vault of Echoes); `CHAP-04` Perfect Balance (The First Balance). 24 puzzles, 6 per chapter: 3 Tutorial, 13 Standard, 4 Relax (`LVL-01-06`, `02-05`, `03-05`, `04-04`), 3 Story/Boss (`02-06`, `03-06`, `04-06`), 1 Bonus/Spectacle (`04-05`).
- **Progression of ideas:** Focus/placement → Burden resonance → living weight → pivot → mass/distance → Relax → linked beams → multi-shard/optional marker → Radiant lift → combination → Relax → 3-beam story → Memory Cage → pivot+memory → cage+multi-shard → living + memory → Relax → Expert 3-beam story → Release → Release+Burden → two living weights → Relax → Bonus spectacle → four-beam finale and choice.
- **Optional shards:** exactly **12** across the launch map (chapter distribution 1 / 4 / 4 / 3), all reachable in one save; optional counters and `ENDING-03` gate depend on them.
- **8 full samples:** `LVL-01-01` A Gentle Tilt (Tutorial), `LVL-01-04` The Fulcrum's Favor (Easy), `LVL-01-06` The Long Arm (Relax), `LVL-02-02` The House That Listened (Medium), `LVL-03-03` The Caged Music (Hard), `LVL-03-06` The Weight of Truth (Expert Story/Boss), `LVL-04-05` The Cartographer's Gift (Hard Bonus), `LVL-04-06` The First Balance (Expert Finale/SBoss). Each sample has goal, layout, objects, limits, canonical solution, optional/Attuned, teaching purpose, time and rationale in `levels.md` §4.
- **Data format `balance-level/1`:** schema-validated JSON with beams, objects, living, bells, links, cages, goals, lens posts, story/music/restoration refs and canonical `hintSolution`; two machine-readable files (`LVL-01-02.json`, `LVL-04-06.json`) pass the package validator's simulator replay. All 24 launch levels pass schema/solver/hints in CI when the Unity build exists.
- **Difficulty curve:** sawtooth ramps with 4 Relax relief levels; first-try targets 95% tutorial → 45–55% Expert; action budgets are solver/authoring limits, never player fail conditions.
- **Pipeline:** editor authoring → schema validator → solver/hints/min-actions/reachability → automated 100-run replay → human playtest → rejection criteria → Git content versioning and rollback by IDs.

---

## 8. Reward map and game feel (owner: `reward-map.md`)

- **6-step colour combo:** step 1 ring tick (`#F2C96B`/`#FFE8A3`, 120 ms, C5, HAP-001) → step 2 double ring balanced (`#F6B95E`/`#FFD98A`, 180 ms, D5) → step 3 spiral petals reveal/optional/cage (`#F7A65A`/`#FFCC7A`, 240 ms, E5, HAP-002) → step 4 gear ring link/release (`#F48C5E`/`#FFB36B`, 320 ms, G5) → step 5 full ring burst Solved (`#E85D75`/`#FFE2B5`, 900 ms, A5 + chord, HAP-003) → step 6 gold motes/halo restoration/ending (`#FFD36A`/`#FFF4D6`, 1400 ms, C6 + chord, HAP-003).
- **18 reward rows `DM-001..DM-018`:** placement tick, beam enters balance, shard reveal, Burden, Radiant, Release, link/bridge, cage open, Level Solved payoff (200 ms quiet dip before chord), Attuned (quiet static badge, no burst), chapter restoration, ending epilogue, soft slip comfort, hint, story advance, optional echo, Perfect Balance availability (shown on next Echo Log/Map view, not stacked), session closure.
- **Rules:** rewards come only from play/discovery, never payment or chance; intensity 4–6 never stacked; every row has exact ms timing, feedback level 1–6, need/principle/evidence strength, reduced-motion variant and colour step; no full-screen white flash; ≤3 flashes/s.
- **Reduced motion:** removes shake, zoom, slow motion, parallax, particles, card rise, button translate/bounce and world sweeps; retains static/fade cues, icons, text and sound.

---

## 9. Screens and UI (owner: `screens-and-ui.md`)

- **17 screens/overlays:** `SCR-SPLASH-01`, `SCR-MENU-01`, `SCR-CONSENT-01`, `SCR-MAP-01`, `SCR-LEVEL-INTRO-01`, `SCR-GAME-01` (Explore + Focus Beam view), `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-SLIP-01`, `SCR-SOLVED-01`, `SCR-SETTINGS-01`, `SCR-ECHO-LOG-01` (Echo Log / Story Log / Echo Theatre), `SCR-CHOICE-01`, `SCR-EPILOGUE-01`, `SCR-CREDITS-01`, `SCR-SYSTEM-01`.
- **N/A screens:** shop, purchase/restore, ad offer, daily reward/puzzle, rate prompt, parent gate, notification settings, language selector (single launch language) — none exist in a premium offline game.
- **Design system:** reference 1920×1080 landscape, 16:9–21:9, 64 px safe area, 8 px spacing scale, 48×48 px interactive targets; 2.5D look elevations `ELEV-0..3` (bevel 0/6/8/12 px, border 3/4/5 px, shadow 4/6/12/20 blur at 25/35/45%); calm base palette teal/cream/brass; verified contrast ratios (cream on surface 10.52:1, cream on deep 13.38:1, deep on brass 5.87:1, cream on teal 5.11:1, danger icon 4.51:1, etc; full table in `accessibility-localization.md` §2).
- **Typography:** Fraunces (display serif, SIL OFL 1.1 pending proof) + Atkinson Hyperlegible (body, SIL OFL 1.1 pending proof) with Georgia/Segoe UI fallbacks; body 24/32 px, 150% mode 36/48 px; no baked text except logo wordmark and input glyphs.
- **Core HUD:** numeric signed mass chips with icon/pattern, torque arc with numeric net torque and "Balanced", stress dial (safe/warning/overload), goal checklist, optional echo tracker, Memory Card with skippable one-line memory and delta, Focus view object list/pivot notches.
- **Flow/back:** gameplay Back opens Pause, never instant quit; popup stack closes top first; focus loss auto-pauses/mutes; 300 ms debounce on navigation, 150 ms on placement; focus restored on close and nested popup.
- **Components:** primary/secondary/icon buttons with idle/hover/focus/pressed/released/disabled/success states; toggles, sliders, tabs, cards, modals, toasts, meters, mass chips, level nodes, story frames, choice cards, tutorial hand/ring, slot markers, reticle; exact sizes, 9-slice borders, ANM IDs and SFX IDs in `screens-and-ui.md` §7.

---

## 10. Art direction and assets (owner: `art-assets.md`, `data/asset-register.csv`)

- **Five adjectives:** luminous, hand-worn, ornate, airy, wistful. Six worded reference images in `art-assets.md` §1 (brass orrery at dawn, Bramblewick market, vault of glowing jars, caretaker on a beam, memory vignette, First Balance at dawn).
- **Dimension/representation:** 2.5D side-view; 3D-rendered sprites (sourced from 3D blockouts/rigs) on layered 2D sets; orthographic-like side camera with parallax; gameplay on a single 2D plane; no runtime 3D meshes required.
- **2.5D look rules:** fixed top-left 45° key light; lit top-left highlight and shaded bottom-right; 4 px `#1A1C22` outline (6 px large foreground props); 2–4 layers (shadow, body, highlight, inner detail); 2–3 stop gradients; soft drop shadow +6 px right/+8 px down, 12 px blur, 35% `#0E1620`; 8% top-face tilt; bevels 6/8/12 px; press travel equals bevel height; UI elevation tokens `ELEV-0..3`. No flat unshaded final rectangles.
- **Environment stacks:** 4 layers per chapter — `FAR` (×0.15), `MID` (×0.35), `NEAR` (×0.70), `FG` (×1.15, transparent, ≤10% edge coverage), each with an ambient `ANM-BG-*-LOOP`.
- **Art asset count:** **120 base `AST-*` assets** expanded to **193 visual outputs** (`AST-LOGO-001`, `AST-ICON-001`, `AST-SPLASH-001`, 16 background layers, 4 maps, 9 restoration overlays, 3 epilogues, 4 characters + 4 portraits, 16 gameplay objects, 7 VFX, 42 UI component/icon bases, 12 Echo Log vignettes) + **12 store assets** + **2 source-only fonts**. Every asset has contract fields in `data/asset-register.csv`, summary in `art-assets.md` §5, and standalone prompt rows in `asset-engine.md`.
- **Placeholder policy:** prototype uses `TEMP-ASSET-*` (11 placeholders listed in `test-notes.md` §5); zero `TEMP-ASSET-*` remains in final asset pack or release candidate.
- **Naming/atlas/import:** `ast_<area>_<nnn>_<name>_<state>.png`; `ATL_UI_01` max 4096² padding 8 px; character atlases 2048²; gameplay atlas 4096²; backgrounds standalone 2560×1440 source imported max 2048; BC7/ASTC; sRGB; budgets in `art-assets.md` §7.

---

## 11. Animation, audio and haptics (owner: `animation-audio.md`)

- **Animations:** **148 ANM outputs** — 29 character (Balan 8, Wren 6, Pip 9, First Keeper 6), 4 camera overlays, 16 background/foreground ambient loops, 9 world restoration overlays, 15 gameplay object/mechanism, 13 VFX (including colour steps `ANM-VFX-010..015`), 62 UI/button/screen/overlay animations. Every row has target, trigger, duration, easing, loop, layers, interrupt rule, reduced-motion alternative, sound ID, haptic and priority; every sheet has exact grid/frame spec in `asset-engine.md`.
- **Audio:** **67 SFX bases / 86 outputs** across UI, movement, gameplay, memory, living, characters, world restoration and payoff; **13 music cues / 22 stems** (menu, map, four chapter themes, music-box cue, strain drone, truth cue, finale with choice pad, epilogue, credits, logo sting); **3 haptic patterns** (`HAP-001..003`, default off).
- **Audio direction:** warm acoustic-chamber clockwork palette: celesta/music box, harp, felt piano, soft strings, wooden flute-like reed, muted brass, small bells, wooden/brass gears; no lyrics/vocals; Balan/Wren/Pip/First Keeper motifs and character sounds; no harsh alarms or gambling sounds.
- **Mixing/loudness:** Master 0 dB, Music −6 dB, SFX −3 dB, UI −8 dB, Characters −7 dB, SFX-Live −4 dB; music ducks −6 dB under story/choice/slip, −8 dB in Pause; 200 ms quiet dip before payoff chord and 120 ms before Release chord when it triggers balance; max 24 one-shot voices; `-16 LUFS` integrated / true peaks `< -1 dBTP` (`ASM`, verify per platform).
- **Accessibility:** every animation row has a reduced-motion replacement; every SFX has a sound-off visual/text substitute; whole game completable with sound off; haptics never sole feedback.

---

## 12. Technical plan (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS (`6000.3.x`, exact patch pinned at bootstrap), URP 2D Renderer, IL2CPP Windows x64, Input System, uGUI + TextMeshPro, Unity Localization, Addressables, Test Framework; exact package versions recorded in `Packages/manifest.json`/`BUILD.md` at bootstrap (not fabricated).
- **Architecture layers/assemblies:** `BalanceBeam.Domain` (pure integer torque/mass/solver), `Application` (session FSM, hints, story orchestration), `Infrastructure` (save, settings, consent, analytics queue, platform adapters), `Presentation` (input intent, UI/HUD, camera/parallax, animation/audio), `Content` (level/story/localization data), `Editor` (level editor/solver/validators/debug), `Tests.EditMode`, `Tests.PlayMode`. Dependency direction: input → Application → Domain → events → presenters/services; core never depends on optional services.
- **Systems `SYS-001..SYS-018`:** boot/lifecycle, input intent, balance simulation, memory resonance, session/goal FSM, content loader/validator, solver/hint editor tool, save/migration, UI stack/HUD, camera/parallax, audio/haptics, story/choice, analytics consent wrapper, settings/accessibility, localization, diagnostics/performance, build/release pipeline, error handling/recovery.
- **Save `save_v1.json`:** progress IDs, Attuned IDs, tutorial flags, story state (seen/skipped beats, restoration milestones, Echo Log, optional count, choice/ending/epilogues), settings, consent, stats; atomic temp-write with checksum and backup, corruption fallback, migration chain (example v1→v2→v3 fixture), debounced saves after level/story/settings/choice/pause; mid-puzzle state not saved.
- **Performance budgets (`ASM`):** 60 FPS target / 30 floor at 1080p min-spec (i3-8100/8 GB/UHD 630-class), ≤180 gameplay draw calls, ≤4 GB RAM, ≤8 s cold start, ≤2 s level load, restart <1 s, ≤1.5 GB download / ≤2.5 GB installed, 0 B/frame domain GC, ≤1 GB texture memory, 30-minute soak stable within 5%. Recommended and 4K tiers in `technical-plan.md` §5.
- **Platform:** Windows 10 22H2/Windows 11 x64, keyboard+mouse and gamepad, 16:9–21:9 windowed/fullscreen, focus-loss pause/mute, fully offline, local save. Touch/mobile/console/macOS/Linux/WebGL/network/cloud are post-launch/out of v1.0 scope (ASM-002, ASM-020).
- **CI/build:** clean CI compile → EditMode → PlayMode smoke → content validation → asset validation → Windows IL2CPP build → size check → debug strip scan → launch smoke; org `unity-publishing-pipeline` reused for release gating with Windows desktop lane to configure (OQ-010); rollback artifact retained.
- **Debug menu:** unlock chapters, complete/Attuned level, set optional count, force ending, trigger beats, reveal shards, force slip, show solver solution, teleport, FPS overlay, reset save; dev/editor only and stripped by define constraints + release scan (`TC-REL-003`).

---

## 13. Accessibility and localization (owner: `accessibility-localization.md`)

- **Contrast (measured on 2026-12-23):** `#F7EFE2` on `#26384B` 10.52:1; `#C7D0D6` 7.67:1; `#A8B5BF` 5.73:1; `#F7EFE2` on `#31485C` 8.32:1; on `#17263A` 13.38:1; `#17263A` on brass 5.87:1; `#17263A` on teal label? Secondary label `#F7EFE2` on `#3F6C73` 5.11:1; `#17263A` on success 7.67:1, warning 8.08:1, danger 4.51:1, focus 8.42:1, selected 10.75:1; white on Burden `#6F55A3` 5.99:1; deep on Release 8.94:1, Living 7.81:1; disabled 3.38:1 paired with lock glyph/text. Full table in owner file.
- **Colourblind backup:** Burden = violet + dotted band + up double-chevron; Radiant = gold + solid ring + sun-teardrop; Release = mint + diagonal hatch + open ring; Living = coral + scallop + person; balanced = green + check + solid arc; overload = rust + dashed arc + cross-triangle; locked = lock glyph; plus text labels. `Colourblind Patterns` toggle strengthens patterns/outlines.
- **Other rules:** sound-off full playthrough; reduced-motion toggle removes shake/zoom/parallax/particles/slow-mo/bounce and replaces with static/fade cues; Text Scale 100/125/150% without clipping; keyboard-only and gamepad-only full flow with visible focus and no trap; 48×48 px targets at 1080p; independent haptics toggle default off; high-contrast outlines; ≤3 flashes/s and no full-screen white flash; screen-reader labels/announcements through a Windows OS speech bridge interface with on-screen narrator readout (bridge validation OQ-011); accessible tutorial variants.
- **Localization:** English (`en`) only at launch (ASM-008, DEC-010); every string keyed (`ui.*`, `screen.*`, `level.<ID>.title`, `story.STB-xxx.line1/line2`, `epilogue.*`, `choice.*`, `hint.*`, `error.*`); no text baked into images except logo/glyphs; Fraunces + Atkinson Hyperlegible Latin Extended coverage (proof pending); fallbacks Georgia/Segoe UI; 35% text expansion pseudo-locale test; RTL N/A at launch; number/torque formatting invariant.
- **Tests:** `TC-A11Y-001..006`, `TC-LOC-001..002` (all specified; execution `HOLD`).

---

## 14. Analytics and privacy (owner: `analytics-privacy.md`)

- **Model:** opt-in analytics only; default off; zero events before explicit consent; decline as easy as accept; play unchanged; withdrawal in Settings clears queue and stops future events; no ads, IAP, accounts, cloud, trackers or personal data.
- **22 events `ANL-001..ANL-022`:** app_open, session_start, session_end, consent_changed, tutorial_step, tutorial_complete, level_start, level_solved, level_quit, memory_resonated, hint_used, undo_used, reset_used, slip_occurred, assist_offered, assist_used, story_beat, setting_changed, echo_log_opened, ending_chosen, error_logged, perf_sample. Each row has version, trigger, typed parameters, consent category, offline rule, dedupe key and purpose.
- **Privacy:** no PII, precise location, contacts, account, ad IDs, free text, file paths or tokens; random per-session ID not persisted; offline queue cap 100 dropping oldest; sanitized logs ≤1 MB rotating; collector retention 90 days (`ASM`); data inventory and privacy policy outline in `release-legal.md` §5.
- **KPIs and warning rules:** tutorial completion ≥85%, first-attempt solve targets per tier, abandon ≤15% (warn >25%), slip rate ≤30% (warn >40%), hint rate ≤40% (warn >60%), assist offers ≤15% of attempts, chapter continuation ≥70%, crash-free ≥99.5%, save failures ≤0.1%, perf p95 ≤22 ms on ≥90% samples; every warning has an owner-assigned **design fix** action — never add pressure, ads or grind.
- **Experiments:** only presentation/tutorial/hint/reward presentation, pre-registered metrics/guardrails/rollback; no manipulative tests; no live config in v1.0; local QA flags only, stripped from release.
- **Tests:** `TC-ANL-001..003` (execution `HOLD`).

---

## 15. Ethics audit summary (owner: `ethics-audit.md`)

- **Coverage:** `EQ-01..EQ-21` all checked across **62 rows `ETH-001..ETH-062`** — product model, mechanics, all 17 screens, story/cast/endings, analytics, accessibility, audio/animation/art, settings and consent.
- **Result:** **62 PASS (design), 0 open FIX**; runtime re-audit `HOLD` until Gate 6 (`TC-ETH-002`).
- **Key hard-rule evidence:** no paid randomness/gambling look-alikes; no fake urgency/countdowns; no pay-to-win and no paywall (premium, all 24 levels + 3 endings included); no guilt/shame copy; clean session stops; truthful numeric near-miss only; no purchase prompts in play/tutorial/failure; no ads/IAP/continue offers/paid hints/notifications/streaks; children protected (no accounts/ads/IAP/social, minimal data); accessibility complete; consent opt-in and withdrawal; no guaranteed retention/revenue claims.
- **Thank You Test:** player leaves with a fair personal "aha", warm cast, optional mastery and a clean stop without spending beyond purchase, ads, FOMO or guilt; final confirmation awaits real playtest (`TC-PT-001`, OQ-004).

---

## 16. QA, validation and gate outcomes (owner: `test-notes.md`)

- **76 test cases** across 15 areas: input (2), gameplay/rules/simulation (19), UI (7), levels/content (5), narrative (5), save (4), accessibility (6), localization (2), analytics (3), audio (3), animation (3), art (3), performance (3), platform (3), ethics/release (5+playtest/traceability: `TC-ETH-001..002`, `TC-AS-001`, `TC-REL-001..003`, `TC-PT-001`, `TC-QA-001`). All have steps, expected result, type, priority and platform.
- **Coverage vs preset:** Standard applies; economy/ads/retention/mobile/network areas explicitly N/A. Solver validation is 24 levels × 100 runs; economy/ad simulators N/A.
- **Playtests:** Round 1 prototype (5 target players, 30-min protocol, Gate 4 thresholds); Round 2 vertical slice/content (5–8 players incl. ≥2 accessibility/low-skill testers). Consent/guardian rules and no-PII notes included.
- **Gate 4 outcome:** `HOLD — awaiting prototype test results` (OQ-004); no prototype built or tested here.
- **Gate 6 outcome:** `HOLD — verification pending`; 11 required verification items listed in `test-notes.md` §7 (build/CI, content/determinism, Gate 4, P0/P1 tests, performance/soak, accessibility, ethics re-audit, analytics consent, legal/store/licences/rating, smoke 12/12/debug strip, asset-engine coverage/TEMP scan).
- **Package validation executed:** `tools/verify_level_solutions.py` — ALL 24 canonical solutions balance; `tools/validate_package.py` — PASS, zero errors (requirements, registers, 17 screens, 24 levels, 28 story beats, 12 optional shards, 461 prompt rows + 2 fonts, asset register, JSON simulator replay for `LVL-01-02` and `LVL-04-06`, no forbidden placeholders, reference resolution, traceability, registry coverage).

---

## 17. Release, legal and production (owner: `release-legal.md`, `registers/policy-register.md`)

- **Policy rows `POL-001..POL-012`:** Steam store assets, store page, age/content survey, controller support, cloud save (post-launch optional), GDPR-style data protection, CCPA/CPRA, COPPA, WCAG 2.2 AA, ESRB/PEGI ratings, Windows 10/11, Unity licence terms. Every row has URL, date recorded, conservative value, owner and review date; **verify current platform policy** at submission.
- **MVP scope:** 24 levels, all 17 screens, all mechanics/objects, 4 chapters, 28 beats + 3 epilogues, English, Windows PC, all 120 base assets/148 ANM/86 SFX/22 music stems/12 store assets, local save/backup/migration, keyboard+mouse+gamepad, opt-in analytics. **Cut list:** VO, extra launch languages, cloud/accounts/achievements, mobile/console/other PC OS, full controller remapping, extra epilogue scenes, live ops, multiplayer, mod support, speedrun/score mode.
- **Post-launch:** maintenance only; optional Update 1 stability/a11y (weeks 1–4), Update 2 localization pack (weeks 5–10, conditional), Update 3 optional content/quality pack (weeks 9–16, conditional); every update uses CI gates and rollback artifact; no live events or paid randomness.
- **Production:** RACI roles (product/producer, game designer, narrative/level designer, gameplay dev, UI/tools dev, technical artist/animator, audio contractor, QA/playtest lead, legal/privacy reviewer); milestones M0 design baseline (done) → M1 prototype T0+2 wk → M2 vertical slice T0+7 wk → M3 content T0+21 wk → M4 beta T0+25 wk → M5 soft launch demo T0+28 wk → M6 launch T0+29–32 wk → M7 post-launch 90 days (buffer to 36–48 wk, ASM-007). Budget envelope $280k–$450k `ASM` (208 person-weeks + contractors/hardware/legal/contingency) — verify with vendors. 14 risks `RSK-001..RSK-014` active.
- **Store/launch:** Steam checklist with 12 `STORE-*` assets, short description (172 chars), long description, 6 feature bullets, What's New template, 16 keywords/tags, differentiation, trademark/similarity pending OQ-001, 7-beat 30-second preview video storyboard, 5 real-gameplay screenshot plan, soft-launch 2–4 week gates (Proceed/Tune/Fix/Stop), 90-day plan, rollback.
- **Legal/privacy:** age-rating prep (E10+/PEGI 7–12 pending OQ-005), data inventory (local save/settings, opt-in analytics + queue, sanitized logs, playtest notes, storefront purchase data, support messages), privacy policy outline, consent flow, children rules, no-ads/no-IAP disclosures, licence register `LIC-001..LIC-015` (engine/packages/fonts/art/audio/tools; proofs pending), IP/trademark clearance pending, support/incident process, sign-off table with pending legal reviewer.
- **Standard legal depth:** checklist-level; legal/trademark/rating sign-off is explicitly pending, not claimed.

---

## 18. Reuse and asset engine (owners: `reuse-register.csv`, `asset-engine.md`)

- **Reuse audit (23 candidates):** `ORG-PIPE-01` `WaterWheelSite/unity-publishing-pipeline` REUSE as build/release tooling (README proves six targets incl. Linux desktop, not Windows — Windows lane to configure, OQ-010); `ORG-SKILLS-01` reference-only REUSE; Unity Input System, URP 2D, TextMeshPro, Unity Localization, Test Framework, uGUI CONFIGURE; `CMP-001..CMP-015` game systems/assets NEW (local portfolio folders contain design docs only; no runtime code/assets exist). No component is claimed without evidence.
- **Asset engine:** `asset-engine.md` is mandatory and final. **Summary:** total generated outputs **461** = 193 visual AST outputs + 148 animation sheets + 86 SFX variants + 22 music stems + 12 store assets; plus **2 source-only font entries**. Coverage table: every group has 0 missing; **"Coverage result: PASS — zero missing prompts"**; prompt check failures 0; no `TEMP-ASSET` in final pack. Batches: 1 visual, 2 animation, 3 SFX, 4 music, 5 store, 6 source-only fonts.

---

## 19. Registers snapshot

| Register | Count | Status / note |
|---|---|---|
| `registers/requirements.md` | 32 (`REQ-001..REQ-032`) | P0–P2; all atomic, measurable, linked to tests; status `Specified` (execution `HOLD`). |
| `registers/id-registry.md` | Generated from all package IDs | Types/counts listed inside; every entity ID has owning file, reference count, status `Specified` or `Planned`. |
| `registers/assumptions.md` | 24 (`ASM-001..ASM-024`) | All `Open` pending user confirmation/measurement; key values: Standard preset, Windows PC launch (ASM-002), premium model (ASM-003), 24 levels (ASM-006), balance 0.5 st·sp (ASM-010), slip 18 st·sp/3.0 s (ASM-011), tilt 2°/st·sp clamp ±15° (ASM-012), 13 slots/pivots −1/0/+1 (ASM-013), mass clamp [−3,12]/floor 0 (ASM-014), 8 samples (ASM-015), 12 optional shards/3 endings (ASM-016), perf budgets (ASM-017), 3D-rendered sprite pipeline (ASM-018), text+wordless vocals (ASM-019), local-only save (ASM-020), prototype/asset/content rates (ASM-021..024). |
| `registers/decision-log.md` | 15 (`DEC-001..DEC-015`) | Standard preset, separate repo/folder, 2.5D pre-rendered sprites, deterministic signed-mass model, 24 levels, premium PC model, 3 endings, no stars + Attuned, 4-layer 2.5D look, English launch, repo creation, Unity 6 LTS baseline, lossless soft slip, opt-in analytics, org pipeline reuse. |
| `registers/open-questions.md` | 11 (`OQ-001..OQ-011`) | Title/trademark, team/budget, storefront lane, prototype result, age rating, VO, epilogue asset scope, Attuned extra reward, controller remap, Windows pipeline validation, screen-reader bridge. |
| `registers/risk-register.md` | 14 active (`RSK-001..RSK-014`) | Reading tax, torque readability, hidden-weight fairness, difficulty spikes, art production, determinism drift, save corruption, performance, accessibility, scope creep, narrative tone, policy change, solver lateness, privacy/consent. |
| `registers/policy-register.md` | 12 (`POL-001..POL-012`) | Source URL, date recorded, conservative value, owner, review date; all require current-policy verification at submission. |
| `registers/traceability.csv` | 79 links across 32 REQs | Every REQ links design/system/component/asset-or-data/test; validator passes. |

**Gate outcome snapshot:** Gate 1 PASS (design); Gate 2 PASS; Gate 3 PASS (design); Gate 4 **HOLD**; Gate 5 PASS (design); Gate 6 **HOLD**. **Checkpoints:** 1 Profile, 2 Design, 3 Prototype result/handoff all completed internally in one-go mode; Gate 4/6 item remain honestly open.

---

## 20. Traceability summary (owner: `registers/traceability.csv`)

- **Depth:** Standard (core requirements): every one of the 32 `REQ-*` rows maps to at least one design ID, system ID (`SYS-*`), component ID (`CMP-*`), asset/data reference and test ID (`TC-*`). 79 requirement→test links cover all applicable areas; inactive areas (economy/ads/retention/touch/mobile/network) are N/A with reasons.
- **Validation:** `tools/validate_package.py` verifies all traceability test IDs exist in `test-notes.md`, every REQ appears, link fields are non-empty, all screens/levels/story beats/optional shards/asset-engine rows/asset register/ID references resolve. Result: **PASS, zero validation errors**.
- **Execution status:** all links are design-specified (`Specified - verification pending`); no test is marked passed without a build log/playtest evidence.

---

## 21. Deliverable manifest summary (owner: `deliverable-manifest.md`)

| Status | Deliverables |
|---|---|
| Written | `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `reuse-register.csv`, `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `test-notes.md`, `screens-and-ui.md`, `levels.md`, `narrative.md`, `simulation.md`, `art-assets.md`, `animation-audio.md`, `technical-plan.md`, `accessibility-localization.md`, `analytics-privacy.md`, `release-legal.md`, `asset-engine.md`, `deliverable-manifest.md`, all 8 registers, 2 level JSON files, `data/asset-register.csv`, tools scripts, repo README/.gitignore. |
| N/A — reason | `economy.md` (no currency/economy), `ai-procedural.md` (handcrafted levels, no runtime AI), `monetization.md` (premium, no ads/IAP/live ops), `retention.md` (no daily loop/streaks/notifications). |
| HOLD — verification pending | Gate 4 prototype test evidence (`OQ-004`); Gate 6 build/test/performance/accessibility/ethics re-audit/legal/trademark/age sign-off (`OQ-001`, `OQ-005`, `OQ-010`, `OQ-011`). |

Every manifest row is `Written` or `N/A — reason`; no empty placeholder files were created for inactive modules.

---

## 22. Final self-check

- [x] Output root resolved to `C:\Work\Game-dev\balance-beam\.docs\gameplan\` and recorded in `PROGRESS.md`; no save-location question asked; existing Laser Escape `.docs/gameplan/` untouched (DEC-002).
- [x] Gates processed in three checkpoints (Profile, Design, Prototype/handoff); one-go mode made no `"continue"` waits; Gate 4 and Gate 6 recorded honestly as `HOLD` with required verification items.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; all active modules have their files; inactive modules marked N/A with reason.
- [x] All registers current: 32 REQs, 24 ASMs, 15 DECs, 11 OQs, 14 RSKs, 12 POLs, 62 ETHs, 79 traceability links; Ethics audit has 0 open FIX at design stage.
- [x] `id-registry.md` generated and covers all package entity IDs; `tools/validate_package.py` reports PASS with zero errors; no forbidden placeholder wording.
- [x] `GAME-DESIGN.md` is the complete current master snapshot; `asset-engine.md` has 461 prompt rows + 2 source-only fonts, coverage PASS, missing 0, prompt check failures 0, zero `TEMP-ASSET` in final pack.
- [x] No fabricated build, test, playtest, rating, licence or trademark sign-off; required evidence is assigned to owners and milestones in `PROGRESS.md` and `release-legal.md`.
- [x] Repository `WaterWheelSite/balance-beam` (private) created and package pushed to `main`; no Claude branding/attribution in repo files or commit messages per user preference.

**Handoff:** Design and implementation plan complete. Next owner actions: review/confirm `ASM-001..ASM-024`, bootstrap Unity and pin versions, run the 3-level prototype Gate 4 playtest (`OQ-004`), then resolve remaining OQs by milestone. Prototype and release statuses remain `HOLD` until real evidence exists.
