# Level and Content Design — 24 Handcrafted Puzzles

Owner of chapter structure, difficulty curve, `balance-level/1` content format, the 24 launch puzzle definitions, 8 full sample specifications, content pipeline and validation rules. Mechanics and numbers are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; art/audio IDs by `art-assets.md` and `animation-audio.md`.

## 1. Structure

- **Chapters:** 4 — `CHAP-01` The First Imbalance (Cogspire Yard), `CHAP-02` The Floating Memories (Bramblewick Isles), `CHAP-03` The Weight of Truth (Vault of Echoes), `CHAP-04` Perfect Balance (The First Balance).
- **Content units:** 24 puzzles, 6 per chapter: `LVL-01-01` through `LVL-04-06`. Plus one finale choice screen (`SCR-CHOICE-01`) and three epilogues (`EPI-001..EPI-003`) owned by `narrative.md`.
- **Content types and counts:** Tutorial **3** (`LVL-01-01..LVL-01-03`); Standard **13**; Relax **4** (`LVL-01-06`, `LVL-02-05`, `LVL-03-05`, `LVL-04-04`); Story/Boss **3** (`LVL-02-06`, `LVL-03-06`, `LVL-04-06`); Bonus/Spectacle **1** (`LVL-04-05`). Total 24.
- **Difficulty tiers:** Tutorial 3; Easy 6; Medium 6; Hard 7; Expert 2. The per-level table in §2 is authoritative. The per-level table in §2 is authoritative. Relief levels follow each hard ramp: `01-06` after `01-05`, `02-05` after the `02-04` ramp, `03-05` after `03-04`, `04-04` after `04-03`. `04-05` is a Bonus/Spectacle bridge before the finale.
- **New-idea cadence:** a new mechanic, object or combination appears every 1–3 levels in Chapters 1–2 and every 1–2 levels in Chapters 3–4, always followed by application or relief: Focus/placement (`01-01`) → Burden resonance (`01-02`) → living weight/Trust Bell (`01-03`) → pivot shift (`01-04`) → combined mass/distance practice (`01-05`) → Relax (`01-06`) → linked beams (`02-01`) → multi-shard vessel/optional marker (`02-02`) → Radiant living lift (`02-03`) → combination (`02-04`) → Relax (`02-05`) → 3-beam story (`02-06`) → Memory Cage (`03-01`) → pivot + memory (`03-02`) → cage + multi-shard (`03-03`) → living + memory two-beam (`03-04`) → Relax (`03-05`) → 3-beam Expert story (`03-06`) → Release shard (`04-01`) → Release + Burden two-beam (`04-02`) → two living weights (`04-03`) → Relax (`04-04`) → Release + Burden spectacle (`04-05`) → four-beam finale (`04-06`).
- **Relax rule:** Relax levels have `slipEnabled=false`, no required new mechanic, and no fail state. Story/Boss levels pair a story reveal after the puzzle; every level ends with a warm closure card and autosave.
- **Optional shards:** exactly **12 optional memory shards** exist across the 24 levels: `01-06` (1), `02-02` (1), `02-04` (1), `02-05` (1), `02-06` (1), `03-01` (1), `03-03` (1), `03-05` (1), `03-06` (1), `04-02` (1), `04-04` (1), `04-05` (1). They feed the Attuned mark and the 12/12 Perfect Balance ending gate (DEC-007, ASM-016).

## 2. Launch level map and difficulty curve

Legend: `B` = beam; `L` = link group; `fx` = fixed torque in st·sp; `s` = slot; `req` = required shard; `opt` = optional shard; `Rel` = Release shard. All masses in st, torques in st·sp. "Solution" is the canonical action sequence; `R` = resonate, `M` = move object to slot, `P` = pivot to notch, `I` = invite living weight to anchor. Boundary values for balance use the 0.5 tolerance owned by `simulation.md`.

| ID | Title | Tier / Type | New element | Beams, links, objects and shards | Goal and canonical solution | Action budget | Target first-try | Avg min | Psych target |
|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | A Gentle Tilt | Tutorial / Tutorial | Focus view; counterweight placement | B1 fx −12.0; `brass_block` 2.0 start s−2 → s+6 | B1 balanced. `M brass_block +6`. | 6 | 95% | 3 | Curiosity + first competence; safe no-fail. |
| `LVL-01-02` | The Music Box | Tutorial / Tutorial | Burden resonance changes mass | B1 fx +8.0; `music_box` base 1.0 start s−1, `req s1` Burden +3.0 | B1 balanced + s1 revealed. `R music_box_s1; M music_box −2`. | 6 | 90% | 4 | The core "aha": revealed weight changes the beam. |
| `LVL-01-03` | Two Friends, One Beam | Tutorial / Tutorial | Living weight + Trust Bell | B1 fx −8.0; Pip living 2.0 anchors [−4,+4]; `bell_pip` | B1 balanced. `I pip +4`. | 4 | 90% | 3 | Relatedness; inviting help feels voluntary. |
| `LVL-01-04` | The Fulcrum's Favor | Easy / Standard | Pivot shift; distance | B1 fx 0, pivots [0,+1] start 0; `stone` 3.0 pinned s−1; `block` 2.0 pinned s+4 | B1 balanced. `P B1 +1`. (At pivot 0 T=+5; at +1 T=0.) | 5 | 85% | 4 | Competence; torque-by-distance insight. |
| `LVL-01-05` | Counterweight Garden | Medium / Standard | 3-beam linked environmental balance | B1 fx −8 `crate_b1` 2.0 s0→+4; B2 fx −9 `crate_b2` 3.0 s−1→+3; B3 fx −8 `crate_b3` 2.0 s−2→+4; L1 [B1,B2,B3] | L1 active. `M crate_b1 +4; M crate_b2 +3; M crate_b3 +4`. | 8 | 70% | 6 | Systems thinking; first stress exposure (all starts ≤12). |
| `LVL-01-06` | The Long Arm | Easy / Relax | Relief; optional Radiant lantern | B1 fx −6 `crate_b1` 3.0 s+1→+2; B2 fx +8 `crate_b2` 2.0 s−2→−4; B3 fx +4 `lantern` 2.0 pinned s−2, `opt` Radiant −2.0; goal any 2 balanced | Any 2 of B1/B2/B3 balanced. `M crate_b1 +2; M crate_b2 −4`. Optional: `R lantern_s1` (unbalances B3; B3 optional). | 8 | 90% | 5 | Calm; no fail; previews Radiant as optional. |
| `LVL-02-01` | First Crossing | Medium / Standard | Linked beams and cage-free coupling | B1 fx +6 `crate_b1` 3.0 s−1→−2; B2 fx −8 `crate_b2` 2.0 s+2→+4; L1 [B1,B2] | L1 active. `M crate_b1 −2; M crate_b2 +4`. | 7 | 75% | 5 | Part-whole reasoning; both beams must agree. |
| `LVL-02-02` | The House That Listened | Medium / Standard | 2-shard pinned vessel; optional Echo Marker | B1 fx 0; `house` 2.0 pinned s−2, `req s1` Burden +2.0, `opt s2` Burden +2.0; `crate` 4.0 s+1 | B1 balanced + s1. `R house_s1; M crate +2`. Attuned adds `R house_s2; M crate +3`. | 8 | 70% | 6 | Two-step insight; story as mechanical weight. |
| `LVL-02-03` | Pip's Lantern | Medium / Standard | Radiant living weight can go negative | B1 fx +3.0; Pip living 2.0, `req s1` Radiant −3.0, anchors [−3,+1,+3]; `bell_pip` | B1 balanced + pip_s1. `I pip +3; R pip_s1`. (Effective −1.0 at +3 → −3.0 torque.) | 5 | 70% | 6 | Relatedness + counterintuitive lift insight. |
| `LVL-02-04` | Wind on the Wires | Hard / Standard | Combine links, Radiant living, multi-shard vessel | B1 as `02-03`; B2 fx 0 `house` 2.0 pinned s−2, `req s1` Burden +2.0, `opt s2` Burden +2.0; `crate_2` 4.0 s+1; L1 [B1,B2] | L1 + pip_s1 + house_s1. `I pip +3; R pip_s1; R house_s1; M crate_2 +2`. Attuned adds `R house_s2; M crate_2 +3`. | 10 | 60% | 7 | Interleaving two learned systems; optional mastery. |
| `LVL-02-05` | The Drifting Orchard | Easy / Relax | Relief; 3 independent beams, any 2 | B1 fx −6 `crate_b1` 3.0 s+1→+2; B2 fx +8 `crate_b2` 2.0 s−2→−4; B3 fx +4 `house` 2.0 pinned s−2, `opt s1` Burden +2.0; goal any 2 | Any 2 balanced. `M crate_b1 +2; M crate_b2 −4`. Optional `R house_s1` unbalances B3 only. | 8 | 90% | 5 | Recovery + calm; optional shard previews weight. |
| `LVL-02-06` | The Village That Leaned | Hard / Story-Boss | 3-beam story puzzle; Wren revealed | B1 fx +8 `crate_b1` 4.0 s0→−2; B2 fx −8 `crate_b2` 2.0 s+1→+4; B3 fx +4 `house` 2.0 pinned s−2, `req s1` Burden +2.0, `opt s2` Burden +2.0, `crate_b3` 4.0 s0; L1 [B1,B2,B3] | L1 + house_s1. `M crate_b1 −2; M crate_b2 +4; R house_s1; M crate_b3 +1`. Attuned adds `R house_s2; M crate_b3 +2`. | 10 | 55% | 8 | Climax of Chapter 2; 3 coupled beams + memory. |
| `LVL-03-01` | The Locked Archive | Medium / Standard | Memory Cage; shard locked behind link group | B0 fx −6 `crate_open` 3.0 s+1→+2; L0 [B0] opens cage C1; B1 fx +8 `ledger` 2.0 pinned s−2, `req s1` Burden +2.0, `opt s2` Burden +1.0; `crate_b` 2.0 s0 | B0+B1 balanced + ledger_s1. `M crate_open +2; R ledger_s1` (cage opens on a tick before reveal). Attuned: `R ledger_s2; M crate_b +1`. | 8 | 70% | 6 | Two-step causality; "truth behind a lock". |
| `LVL-03-02` | Two Truths, One Pivot | Medium / Standard | Pivot + memory resonance combined | B1 fx 0, pivots [0,+1] start 0; `ledger` 2.0 pinned s−1, `req s1` Burden +2.0; `block` 2.0 pinned s+5 | B1 balanced + ledger_s1. `R ledger_s1; P B1 +1`. (After reveal T0=+6, total mass 6, pivot +1 → 0.) | 6 | 70% | 5 | Transfer of torque + memory; predicts pivot effect. |
| `LVL-03-03` | The Caged Music | Hard / Standard | Cage + multi-shard vessel + 2 beams | B0 fx +8 `crate_a` 4.0 s0→−2; L0 [B0] opens C1; B1 fx +2 `heavy_box` 1.0 pinned s−2, `req s1` Burden +3.0, `opt s2` Burden +1.0; `crate_b` 2.0 s0 | B0+B1 balanced + heavy_box_s1. `M crate_a −2; R heavy_box_s1; M crate_b +3`. Attuned adds `R heavy_box_s2; M crate_b +4`. | 10 | 60% | 7 | Delayed reveal; optional shard changes required correction. |
| `LVL-03-04` | The Weight of Names | Hard / Standard | Two beams with memory on both sides; living + vessel | B1 fx +6 `ledger` 3.0 pinned s−2, `req s1` Burden +2.0, `crate_1` 2.0 s0→+2; B2 fx +3; Pip 2.0, `req s1` Radiant −3.0, anchors [+3]; L1 [B1,B2] | L1 + ledger_s1 + pip_s1. `R ledger_s1; M crate_1 +2; I pip +3; R pip_s1`. | 8 | 60% | 6 | Multi-system integration with two helpers. |
| `LVL-03-05` | The Quiet Vault | Easy / Relax | Relief; optional Release preview | B1 fx −6 `crate_b1` 3.0 s+1→+2; B2 fx +8 `crate_b2` 2.0 s−2→−4; B3 fx +10 `stone` 5.0 pinned s−2, `opt s1` Release; goal any 2 | Any 2 balanced. `M crate_b1 +2; M crate_b2 −4`. Optional `R stone_s1` unbalances B3 only. | 8 | 90% | 5 | Relief before the truth; previews Release. |
| `LVL-03-06` | The Weight of Truth | Expert / Story-Boss | Cage + 3-beam link + Radiant living + multi-shard | B0 fx +8 `crate_a` 4.0 s0→−2; L0 [B0] opens C1; B1 fx +4 `truth_house` 2.0 pinned s−2, `req s1` Burden +3.0, `opt s2` Burden +1.0; `crate_b` 2.0 s0; B2 fx +3; Pip 2.0, `req s1` Radiant −3.0, anchors [+3]; L1 [B0,B1,B2]; goal L1 + truth_house_s1 + pip_s1 | L1 + truth_house_s1 + pip_s1. `M crate_a −2; R truth_house_s1; M crate_b +3; I pip +3; R pip_s1`. Attuned adds `R truth_house_s2; M crate_b +4`. | 11 | 50% | 9 | Midpoint twist puzzle; all Chapter 3 systems in one. |
| `LVL-04-01` | The Open Hand | Easy / Standard | Release shard introduced | B1 fx +6; `stone` 5.0 pinned s−2, `req s1` Release; `crate` 2.0 s0→−3 | B1 balanced + stone_s1. `R stone_s1; M crate −3`. | 6 | 75% | 4 | New insight: letting go changes weight to zero. |
| `LVL-04-02` | The Shared Load | Hard / Standard | Release + Burden on linked beams | B1 fx +6 `stone` 5.0 pinned s−3, `req s1` Release, `crate_1` 3.0 s−1→−2; B2 fx +1 `house` 2.0 pinned s−1, `req s1` Burden +3.0, `opt s2` Burden +2.0, `crate_2` 2.0 s0→+2; L1 [B1,B2] | L1 + stone_s1 + house_s1. `R stone_s1; M crate_1 −2; R house_s1; M crate_2 +2`. Attuned adds `R house_s2; M crate_2 +3`. | 9 | 60% | 6 | Hold two opposing memories in balance at once. |
| `LVL-04-03` | The Lifting Choir | Hard / Standard | Two living weights; lift + fixed load | B1 fx +3; Pip 2.0, `req s1` Radiant −3.0, anchors [+3]; B2 fx −9 `tobin` living 3.0 anchors [+3], `bell_tobin`; B3 fx +8 `crate_b3` 4.0 s0→−2; L1 [B1,B2,B3] | L1 + pip_s1. `I pip +3; R pip_s1; I tobin +3; M crate_b3 −2`. | 8 | 55% | 6 | Community carrying weight together; two helpers. |
| `LVL-04-04` | The Still Orchard | Easy / Relax | Relief; optional Release | B1 fx −6 `crate_b1` 3.0 s+1→+2; B2 fx +8 `crate_b2` 2.0 s−2→−4; B3 fx +10 `stone` 5.0 pinned s−2, `opt s1` Release; goal any 2 | Any 2 balanced. `M crate_b1 +2; M crate_b2 −4`. Optional `R stone_s1`. | 8 | 90% | 5 | Calm before the final ascent. |
| `LVL-04-05` | The Cartographer's Gift | Hard / Bonus-Spectacle | All shard types + optional Burden echo | B1 fx +4 `house` 2.0 pinned s−2, `req s1` Burden +2.0, `opt s2` Burden +2.0, `crate_1` 4.0 s0→+1; B2 fx +6 `stone` 5.0 pinned s−3, `req s1` Release, `crate_2` 3.0 s−1→−2; L1 [B1,B2] | L1 + house_s1 + stone_s1. `R house_s1; M crate_1 +1; R stone_s1; M crate_2 −2`. Attuned adds `R house_s2; M crate_1 +2`. | 9 | 55% | 6 | Spectacle and mastery; optional full-attunement preview. |
| `LVL-04-06` | The First Balance | Expert / Story-Boss | 4 beams, cage, all three shard types, final choice | B0 fx −6 `counterweight_a` 3.0 s+1→+2; L0 [B0] opens C1; B1 fx +8 `heart_house` 2.0 pinned s−2, `req s1` Burden +2.0; B2 fx +2 `heart_stone` 5.0 pinned s−2, `req s2` Release, `crate_b` 2.0 s0→−1; B3 fx +3; Pip 2.0, `req s1` Radiant −3.0, anchors [+3]; L1 [B0,B1,B2]; goal L1 + B3 + heart_house_s1 + heart_stone_s2 + pip_s1 | `M counterweight_a +2; R heart_house_s1; R heart_stone_s2; M crate_b −1; I pip +3; R pip_s1` → all four balanced for 0.5 s → `SCR-CHOICE-01`. | 12 | 50% | 10 | Mastery and autonomy; the final choice. |

**Chapter totals:** Chapter 1 = 6 puzzles (~27 min puzzles), Chapter 2 = 6 (~37 min), Chapter 3 = 6 (~38 min), Chapter 4 = 6 (~35 min). With story, Echo Log reading and optional shards, expected total is 2.5–4 hours (ASM-005). The action budgets are solver/authoring limits, never shown as a player fail condition; the player has unlimited moves.

## 3. Content unit specification and data format (`balance-level/1`)

Every level is a JSON document under `data/levels/` with schema version `balance-level/1` and the following fields. Data files are validated by `CMP-004` and the solver `CMP-005` before build.

| Field | Rule |
|---|---|
| `schema` | Exactly `"balance-level/1"`. |
| `id` | Unique `LVL-<WW>-<NN>` matching an ID in the launch map. |
| `chapter` | One of `CHAP-01..CHAP-04`. |
| `index` | Integer 1–6 matching the ID suffix. |
| `title` | Localized title key suffix `level.<id>.title` with English fallback text. |
| `tier` | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`. |
| `type` | `Tutorial`, `Standard`, `Relax`, `Story-Boss`, `Bonus-Spectacle`. |
| `slipEnabled` | Boolean; must be `false` for Tutorial and Relax levels and `true` for all other levels. |
| `winEnabled` | Boolean; `true` when no pre-goal story/cage blocks winning; if `false`, session sets it `true` after the pre-goal beat closes. |
| `estimatedMinutes` | Positive number matching the launch map tolerance ±1 min. |
| `actionBudget` | Solver cap; ≥ canonical solution actions + 3; never a player limit. |
| `minSolutionActions` | Canonical solution action count; validator rejects levels solved in fewer actions by a non-canonical route. |
| `music` | Existing `MUS-*` ID from `animation-audio.md`. |
| `storyBefore`, `storyAfter` | Arrays of existing `STB-*` IDs (can be empty). |
| `restorationMilestone` | `RESTORE-01..RESTORE-08` or `null`. |
| `beams[]` | Each `{id, pivot, pivotAllowed[], fixedTorqueCenti, stressLimitCenti:1800, toleranceCenti:50}`; `id` unique; pivot in allowed; allowed subset of `[-1,0,1]`; fixed torque −1200..+1200; max 4 beams. |
| `objects[]` | Each `{id, kind: "Counterweight"|"MemoryVessel", beam, startSlot, allowedSlots[], baseMassCenti, canLift, pinned, shards[]}`. Slot −6..+6; start slot in allowed slots and unoccupied; `pinned=true` means fixed at start slot; base mass 50..600 centi-st; shards ≤3; each shard `{id, type:"Burden"|"Radiant"|"Release", deltaCenti, required, optional, cage}`; `deltaCenti` ranges: Burden +100..+400, Radiant −100..−300, Release 0. |
| `living[]` | Each `{id, characterId, beam, baseMassCenti 100..300, canLift:true, anchorSlots[1..3], shards[0..1], startAnchor:null}`; anchor slot within −6..+6. |
| `bells[]` | Each `{id, living, beam}`; one bell per living weight; living must exist. |
| `links[]` | Each `{id, beamIds[1..3], target}`; unique ID; member beams exist; max group size 3; each beam may belong to multiple links for cage/goal layering. |
| `cages[]` | Each `{id, linkId, shardIds[1..4]}`; link exists; shard IDs exist and are marked with matching `cage`; a shard belongs to at most one cage. |
| `goals` | `{requiredLinkIds[], requiredBalanceBeams[], requiredShards[], requiredPlacements[], anyOf:{beams[], count}}`; all non-empty conditions must hold; `anyOf` may be `null`; at least one condition is required. |
| `lensPosts[]` | Each `{id, beam, x}`; at least one per beam used in the level; x −6..+6. |
| `hintSolution[]` | Ordered actions exactly `{action:"resonate"|"moveObject"|"shiftPivot"|"inviteLiving", entity/shard/beam/be toSlot/pivotTo/anchorTo}`; must solve the level from start and match solver's canonical solution. |
| `optionalShardCount` | Integer equal to count of shards with `optional=true` in this level (0..2). |
| `minSolutionActions` | Equal to canonical solution length; used by validator. |

**Validation rules (automated):** unique IDs; schema version present; allowed enums; no duplicate slots; start slots in allowed lists; objects/living not overlapping; shard deltas in range; required/optional not both true; Release delta 0; cages reference existing links/shards; goals reference existing entities; required shards not unreachable (cage link has a valid solve path); canonical solution valid and solves within budget; solver finds a solution; solver cannot solve in fewer actions than `minSolutionActions`; hint solution matches solver canonical solution; all `STB`/`MUS`/`RESTORE` references exist; `slipEnabled` rule respected; `optionalShardCount` matches; total optional shards across 24 levels equals 12; max 4 beams/24 movable entities; `id` matches chapter/index.

**Small JSON example (`LVL-01-02` fields excerpt; full files linked below):**

```json
{
  "schema": "balance-level/1",
  "id": "LVL-01-02",
  "chapter": "CHAP-01",
  "index": 2,
  "titleKey": "level.LVL-01-02.title",
  "title": "The Music Box",
  "tier": "Tutorial",
  "type": "Tutorial",
  "slipEnabled": false,
  "winEnabled": true,
  "estimatedMinutes": 4,
  "actionBudget": 6,
  "minSolutionActions": 2,
  "music": "MUS-006",
  "storyBefore": [],
  "storyAfter": ["STB-003"],
  "restorationMilestone": null,
  "beams": [{"id":"B1","pivot":0,"pivotAllowed":[0],"fixedTorqueCenti":800,"stressLimitCenti":1800,"toleranceCenti":50}],
  "objects": [{
    "id":"music_box","kind":"MemoryVessel","beam":"B1","startSlot":-1,
    "allowedSlots":[-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6],
    "baseMassCenti":100,"canLift":false,"pinned":false,
    "shards":[{"id":"music_box_s1","type":"Burden","deltaCenti":300,"required":true,"optional":false,"cage":null}]
  }],
  "living": [], "bells": [],
  "links": [{"id":"L1","beamIds":["B1"],"target":"bridge_yard"}],
  "cages": [],
  "goals": {"requiredLinkIds":["L1"],"requiredBalanceBeams":[],"requiredShards":["music_box_s1"],"requiredPlacements":[],"anyOf":null},
  "lensPosts": [{"id":"LP1","beam":"B1","x":-3}],
  "optionalShardCount": 0,
  "hintSolution": [
    {"action":"resonate","shard":"music_box_s1"},
    {"action":"moveObject","entity":"music_box","toSlot":-2}
  ]
}
```

Machine-readable files: [`data/levels/LVL-01-02.json`](data/levels/LVL-01-02.json) and [`data/levels/LVL-04-06.json`](data/levels/LVL-04-06.json).

## 4. Full sample levels (8 samples, covering every type)

Each sample lists goal, layout, objects, limits, intended solution, optional/Attuned condition, teaching purpose, expected time and Psych Rationale. Layout is expressed as `beam:slot` positions on the 13-slot beam (`-6..+6`); `pinned` objects never move, `living` starts off-beam.

### Sample 1 — `LVL-01-01` A Gentle Tilt (Tutorial / Tutorial)

- **Goal:** balance B1 for 0.5 s; `L1` drives `bridge_yard`; win enabled from start. **Limits:** `slipEnabled=false`, `actionBudget=6`, no time/move limit.
- **Layout:** B1, pivot 0, `pivotAllowed=[0]`, `fixedTorqueCenti=-1200` (a hanging crate on the left side, visible as a wooden counterweight frame). `brass_block` (Counterweight, 2.0 st, `canLift=false`, unpinned, `allowedSlots=-6..+6`) starts at slot `-2` (torque −4.0; total −16.0, beam visibly tilted left).
- **Shards:** none. **Optional:** 0.
- **Intended solution:** `M brass_block +6`: contribution +12.0; total 0.0 → 10 ticks → Solved. A single action, within the 6-action budget.
- **Teaching purpose:** learn Focus view, slot snapping and the torque arc on the simplest safe beam. **Expected time:** 2–4 min. **Psych rationale:** early competence and clear cause-effect (Heuristic: scaffolded onboarding; Research: autonomy). No fail and no reading tax.

### Sample 2 — `LVL-01-04` The Fulcrum's Favor (Easy / Standard)

- **Goal:** B1 balanced + L1 active. **Limits:** `slipEnabled=true`, `actionBudget=5`. Stress threshold 18.0; starting torque +5.0 (safe).
- **Layout:** B1, `pivotAllowed=[0,+1]`, start pivot 0. `stone` (Counterweight, 3.0, pinned, start slot −1). `block` (Counterweight, 2.0, pinned, start slot +4). At pivot 0 contributions are −3.0 and +8.0 → net +5.0 (tilt right, unbalanced). Pinned objects cannot be moved: the pivot is the teaching tool.
- **Shards:** none. **Optional:** 0.
- **Intended solution:** `P B1 +1`. With pivot +1, arms are −2 and +3: 3.0×−2 = −6.0; 2.0×+3 = +6.0; net 0.0 → Solved. Any other reachable state without a pivot shift has nonzero net torque, so `minSolutionActions=1`.
- **Teaching purpose:** torque depends on distance from the pivot; moving the pivot changes every arm. **Expected time:** 3–5 min. **Psych rationale:** worked contrast between two states (Heuristic: worked examples); competence from a single clean insight. Hint tier 3 highlights the pivot pin.

### Sample 3 — `LVL-01-06` The Long Arm (Easy / Relax)

- **Goal:** at least 2 of B1, B2, B3 balanced (`anyOf.count=2`); no link required. **Limits:** `slipEnabled=false`, `actionBudget=8`; Relax has no fail state.
- **Layout:** B1 `fixedTorque=-6.0`, `crate_b1` 3.0 at +1 (contribution +3; total −3). B2 `fixedTorque=+8.0`, `crate_b2` 2.0 at −2 (contribution −4; total +4). B3 `fixedTorque=+4.0`, `lantern` MemoryVessel base 2.0 pinned at −2 (contribution −4; total 0), optional `lantern_s1` Radiant −2.0, `canLift=true`. B3 starts balanced.
- **Shards:** `lantern_s1` optional Radiant −2.0: if revealed, lantern mass becomes 0.0, B3 torque becomes +4.0 (unbalanced); B3 is not required because only two of three beams are needed.
- **Intended solution:** `M crate_b1 +2` (3.0×2=+6; total 0); `M crate_b2 −4` (2.0×−4=−8; total 0). Any two beams balanced → Solved. Optional shard can be revealed for the Echo Log and Attuned (0 slips, 1/1 optional) even though B3 then tilts.
- **Teaching purpose:** distance and patience without pressure; previews Radiant as an optional curiosity. **Expected time:** 4–6 min. **Psych rationale:** calm/autonomy; observable choice to engage with optional story without failure (Heuristic: autonomy-supportive optional content).

### Sample 4 — `LVL-02-02` The House That Listened (Medium / Standard)

- **Goal:** B1 balanced + `house_s1` revealed. **Limits:** `slipEnabled=true`, `actionBudget=8`; start torque 0.0; max intermediate |T| = 4.0 (safe).
- **Layout:** B1 `fixedTorque=0`. `house` MemoryVessel base 2.0, pinned at slot −2; shards `house_s1` Burden +2.0 (required), `house_s2` Burden +2.0 (optional, Echo Marker). `crate` Counterweight 4.0, unpinned, `allowedSlots=-6..+6`, starts at +1. Start: house 2.0×−2 = −4.0; crate 4.0×+1 = +4.0; net 0.0.
- **Intended solution:** `R house_s1` (house 4.0; net −8.0+4.0=−4.0), then `M crate +2` (+8.0; net 0.0) → Solved. If the player reveals `house_s2` too: house 6.0 (net −12.0+4.0=−8.0), then `M crate +3` (+12.0; net 0.0). Attuned = Solved + both shards revealed + 0 slips → 1/1 optional. One optional shard total.
- **Teaching purpose:** a pinned object can become heavier as its story is revealed; each new burden changes the required counterweight distance. **Expected time:** 5–7 min. **Psych rationale:** the core promise in its purest form — story revelation is the mechanical lever (Heuristic: narrative transportation; Limited: affect-as-weight metaphor). The optional shard is a low-pressure invitation to test understanding.

### Sample 5 — `LVL-03-03` The Caged Music (Hard / Standard)

- **Goal:** B0 balanced and B1 balanced + `heavy_box_s1` revealed. **Limits:** `slipEnabled=true`, `actionBudget=10`. Stress remains safe in all intermediate states (max |T| = 8.0).
- **Layout:** B0 `fixedTorque=+8.0`, `crate_a` 4.0 at slot 0 (allowed −6..+6); L0 `[B0]` → cage C1. B1 `fixedTorque=+2.0`, `heavy_box` MemoryVessel base 1.0 pinned at −2; shards `heavy_box_s1` Burden +3.0 (required), `heavy_box_s2` Burden +1.0 (optional); `crate_b` 2.0 at slot 0. C1 holds both heavy_box shards and opens when L0 is active (B0 balanced).
- **Intended solution:** `M crate_a −2` (4.0×−2=−8.0; B0 balances → L0 active → C1 opens on the next tick); `R heavy_box_s1` (mass 4.0; B1 contribution −8.0 + fixed 2.0 = −6.0); `M crate_b +3` (+6.0; net 0.0) → Solved. With optional `heavy_box_s2`: mass 5.0 → −10.0+2.0=−8.0; `M crate_b +4` (+8.0) → 0.0. Attuned = both shards + no slip; one optional shard total.
- **Teaching purpose:** caged story can only be reached after a first beam is balanced; optional shard requires re-solving the second beam rather than simply adding weight. **Expected time:** 6–8 min. **Psych rationale:** two-step causal chain and curiosity gap (Heuristic: information-gap curiosity); autonomy through optional reveal. Hints explain the cage's controlling beam first.

### Sample 6 — `LVL-03-06` The Weight of Truth (Expert / Story-Boss)

- **Goal:** L1 `[B0,B1,B2]` active + `truth_house_s1` + `pip_s1` revealed. **Limits:** `slipEnabled=true`, `actionBudget=11`; stress safe throughout (max |T| in intermediate states ≤ 9.0).
- **Layout:** B0 `fixedTorque=+8.0`, `crate_a` 4.0 at slot 0 → moves to −2 for −8.0; L0 `[B0]` opens cage C1. B1 `fixedTorque=+4.0`, `truth_house` base 2.0 pinned at −2, `req s1` Burden +3.0, `opt s2` Burden +1.0; `crate_b` 2.0 at slot 0. Start: house −4.0+4.0=0; after s1 house 5.0 → −10.0+4.0=−6.0; `crate_b +3` gives +6.0 → 0. With optional s2: house 6.0 → −12.0+4.0=−8.0; `crate_b +4` gives +8.0 → 0. B2 `fixedTorque=+3.0`; Pip living 2.0, `req s1` Radiant −3.0, anchor `[+3]`, `bell_pip`. Invite +3 (contribution +6.0 → total +9.0) then resonate → mass −1.0, contribution −3.0 → total 0.0. L1 `[B0,B1,B2]` drives `bridge_vault`.
- **Intended solution:** `M crate_a −2` → B0 0.0, L0 active, C1 opens; `R truth_house_s1`; `M crate_b +3`; `I pip +3`; `R pip_s1` → B0, B1, B2 all 0.0 → L1 active for 0.5 s → Solved. Attuned adds `R truth_house_s2; M crate_b +4`. One optional shard total.
- **Teaching purpose:** integrate every Chapter 3 system: cage, three-beam link, multi-shard vessel and Radiant living weight. **Expected time:** 8–11 min. **Psych rationale:** climax before midpoint reveal; competence through synthesis (Heuristic: interleaving and transfer); narrative beat `STB-021` re-frames the city's floating mechanism. Hints start at the cage beam if B0 is unset, then move to Pip's lift, so guidance follows dependency order.

### Sample 7 — `LVL-04-05` The Cartographer's Gift (Hard / Bonus-Spectacle)

- **Goal:** L1 `[B1,B2]` active + `house_s1` Burden +2.0 + `stone_s1` Release. **Limits:** `slipEnabled=true`, `actionBudget=9`; intermediate |T| ≤ 12.0.
- **Layout:** B1 `fixedTorque=+4.0`, `house` base 2.0 pinned at −2, `house_s1` Burden +2.0 (required), `house_s2` Burden +2.0 (optional), `crate_1` 4.0 at slot 0. Start: −4.0+4.0=0.0. After s1: house 4.0 → −8.0+4.0=−4.0; `crate_1 +1` (+4.0) → 0.0. With s2: house 6.0 → −12.0+4.0=−8.0; `crate_1 +2` (+8.0) → 0.0. B2 `fixedTorque=+6.0`, `stone` base 5.0 pinned at −3, `stone_s1` Release (required), `crate_2` 3.0 at −1. Start: stone −15.0 + crate −3.0 + 6.0 = −12.0; after Release stone 0, net crate −3.0+6.0=+3.0; `crate_2 −2` (−6.0+6.0=0.0).
- **Intended solution:** `R house_s1; M crate_1 +1; R stone_s1; M crate_2 −2` → L1 active → Solved. Attuned adds `R house_s2; M crate_1 +2`. One optional shard total.
- **Teaching purpose:** Bonus/Spectacle application of Burden and Release on two linked beams; no new rule, high-confidence synthesis. **Expected time:** 5–7 min. **Psych rationale:** earned mastery display and a visual restoration payoff (Heuristic: peak-end); optional echo rewards curiosity before the finale. `RESTORE-07` plays after Solved.

### Sample 8 — `LVL-04-06` The First Balance (Expert / Story-Boss / Finale)

- **Goal:** L1 `[B0,B1,B2]` active + B3 balanced + `heart_house_s1` + `heart_stone_s2` + `pip_s1` revealed. **Limits:** `slipEnabled=true`, `actionBudget=12`; all intermediate |T| values stay ≤ 9.0 (safe).
- **Layout:** B0 `fixedTorque=−6.0`, `counterweight_a` 3.0 at +1 → moves to +2 (+6.0 gives net 0.0); L0 `[B0]` opens C1. B1 `fixedTorque=+8.0`, `heart_house` base 2.0 pinned at −2, `heart_house_s1` Burden +2.0 (required); start +4.0; after reveal house 4.0 → −8.0+8.0=0.0. B2 `fixedTorque=+2.0`, `heart_stone` base 5.0 pinned at −2, `heart_stone_s2` Release (required), `crate_b` 2.0 at 0; start −10.0+2.0=−8.0; after Release +2.0; `crate_b −1` (−2.0) → 0.0. B3 `fixedTorque=+3.0`; Pip living 2.0, `pip_s1` Radiant −3.0 (required), anchor `[+3]`, `bell_pip`; invite +3 (+6.0 → +9.0) then resonate → mass −1.0, contribution −3.0 → 0.0. C1 holds `heart_house_s1` and `heart_stone_s2`; L1 `[B0,B1,B2]` drives `first_balance`.
- **Intended solution:** `M counterweight_a +2` (B0 0 → L0 active → C1 opens); `R heart_house_s1` (B1 0); `R heart_stone_s2` (B2 +2); `M crate_b −1` (B2 0); `I pip +3`; `R pip_s1` (B3 0) → all four beams balanced, L1 active, required shards revealed, hold 10 ticks → Solved → `SCR-CHOICE-01`. Optional shards in this level: 0.
- **Teaching purpose:** finale integrates all mechanics and then asks the player to decide how Aetheria should carry memory. **Expected time:** 9–12 min + choice. **Psych rationale:** mastery synthesis and meaningful autonomy (Research: SDT autonomy; Heuristic: narrative transportation). Three ending cards (`EPI-001..EPI-003`) are all dignified; Perfect Balance is disabled with exact "Need X more optional memories" until all 12 optional shards are revealed across the save (OQ-007, OQ-008).

## 5. Content pipeline

- **Authoring:** levels are authored in a Unity editor window (`Level Editor`, `CMP-005` companion) that edits a `balance-level/1` JSON document; a template starts with one beam, one lens post and one link. Authors place slots, fixed torque, objects, shards, cages, goals and story/music references from dropdowns; no raw IDs are typed.
- **Validation before acceptance:** (1) schema/field validator (`CMP-004`); (2) solver checks solvability, solution length, hint match, optional-shard reachability, relaxed/relax slip rules and required cage order; (3) automated 100-run domain replay on each level compares state hashes and final goals; (4) human playtest against time/success targets; (5) readability check at 1080p and 150% text.
- **Rejection criteria (any one rejects):** unsolvable; more than one solution shorter than `minSolutionActions` (trivial exploit); hint step not matching solver; solver cannot solve after every single-step deviation from the solution? **Rule:** the player may deviate freely, but from every reachable state there must be a path to goal (solver checks reachable-state graph size cap 50,000 and reachability); required shard unreachable; goal can be satisfied without using the level's teaching mechanic on Tutorial levels; soft-lock reachable; data exceeds entity caps; estimated time outside target after two playtests; duplicate teaching idea with no twist; any `TEMP-ASSET` in a build candidate.
- **Production rate estimate:** 1–2 fully validated levels per designer-week once the editor and solver are stable (ASM; validate in vertical slice). With 2 designers and 24 levels, content production is 12–16 working weeks including playtests.
- **Versioning and rollback:** level JSON is versioned in Git; release builds read immutable content from the `Content/Levels` Addressables/Resources group keyed by ID. If a level is found broken after release, a patch can restore the previous JSON while preserving save data (`completedLevelIds`, `attunedLevelIds`, `echoLog` are keyed by stable IDs and never deleted by a level rollback). A kill switch is not needed for offline content; a patched level update replaces the data file.
- **Quality bar for release:** all 24 levels pass validator and solver; 8 samples match full specs; each level has at least one human playtest log within ±1.5 min of target or a recorded adjustment; zero P0/P1 content defects; all story/music references resolve; all optional shards total 12 and are reachable in one save.

## 6. Post-launch content

`N/A — no live operations, events or post-launch content cadence in the premium v1.0 scope (DEC-006).` Post-launch maintenance covers bug fixes, localization patches and optional accessibility improvements; any new levels would be a separate paid or free content pack decision recorded in the Decision Log, not live ops.

## 7. Level acceptance criteria

- [x] Every level has an ID, tier, type, goal, canonical solution and action budget; 24 levels across four chapters.
- [x] 8 full sample levels are specified, covering Tutorial, Easy, Medium, Hard, Expert, Relax, Story/Boss and Bonus/Spectacle; all three shard types appear and 12 optional shards exist.
- [x] Difficulty curve uses sawtooth ramps with four Relax relief levels and follows the per-level table.
- [x] No level requires a paid hint or purchase; hints are free and solver-derived.
- [x] Relax levels have no fail state; Tutorial levels also disable slip.
- [x] `balance-level/1` data format, validation rules and machine-readable examples exist; execution of the validator/solver is `HOLD` until the Unity build exists (OQ-004).
- [x] Every level's target duration is an `ASM` to be validated in prototype/vertical-slice playtests.
- [x] All content units are checked for solvability, hint mismatch and broken references by the documented pipeline; no unfilled placeholder IDs exist.
