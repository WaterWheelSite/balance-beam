# Narrative and World — Balance Beam: The Weight of Memories

Owner of premise, world rules, cast, story arc, 28 skippable beats, mystery boxes, restoration milestones, ending epilogues, narrative state and validation. Level mechanics and data are owned by `mechanics.md`, `simulation.md` and `levels.md`; visual/audio IDs are owned by `art-assets.md` and `animation-audio.md`.

## 1. Premise, player role, tone and world rules

- **Premise:** Aetheria is a civilization of floating islands held aloft by enormous golden Balance Beams built by the ancient First Keepers. The beams do not weigh ordinary cargo alone: every object and person carries memories, and those memories have physical weight. Painful memories are heavy, joyful memories can lift, and forgotten or released memories lose their weight. When a memory is hidden, released or concentrated, the world tilts.
- **Player role:** Balan, a small brass-and-porcelain caretaker automaton who maintains the balance beams. Balan can hear what an object remembers by resonating its memory shards, then use that understanding to balance the mechanism.
- **Inciting incident:** The floating city's central beam is leaning because one side has become unbearably heavy. Balan follows a trail of violet memory threads and discovers that Wren, a memory gatherer, has been collecting painful memories from villages and concentrating them at the city's heart.
- **Midpoint reveal:** The First Balance — the original engine beneath the city — has kept Aetheria aloft for generations by quietly drawing painful memories out of its citizens. The founders chose collective forgetting to survive. Wren is returning those memories, not stealing them; her method is endangering the city, but her question is just.
- **Final question:** Should every memory be preserved, should painful memories be released, or can a community share the weight so no one carries it alone?
- **Tone:** warm, wonder-filled, gently melancholic, hopeful; family-friendly; no villains, gore, horror, humiliation or cynicism. Wren is kind and tired rather than cruel. Every ending treats the choice with dignity.
- **World rules (narrative):**
  1. Memories live in objects and people as **shards**; revealing a shard changes what the object weighs (`Burden`, `Radiant`, `Release`; exact mechanics in `mechanics.md`).
  2. **The First Balance** is a real machine and a covenant: long ago, the founders gave their heaviest memories to it so Aetheria could rise. The machine has been holding them ever since.
  3. **Floating is not free.** Aetheria stays aloft by forgetting; remembering adds weight. Neither choice is costless.
  4. **Living weights choose.** People such as Pip and Tobin can lend their presence to a beam when invited; they are never cargo (Trust Bell interaction).
  5. **Care is listening first.** Balan's arc is learning to ask what a weight carries before correcting it.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Balan** | Player character; caretaker automaton; audience surrogate and final chooser | **Want:** keep every beam steady and Aetheria safe. **Flaw:** treats every weight as a fault to correct, never asks what it carries. **Change:** learns to listen first, and that care is not control. | Gentle, precise, curious, dry little humour, quietly brave; uses "we" when nervous. | 0.9 m tall; rounded brass pot-belly, porcelain face mask with two level-bubble eyes, hinged key-wind back, short magnetic fingertip arms, teal patched scarf, one mismatched copper foot. | Tilts head exactly like a spirit level when listening; taps chest twice before a hard choice; polishes a lens with scarf. | `SFX-CHAR-001-*` (wordless chirps, spring ticks, soft bell hum); signature motif `MOTIF-BALAN` in `MUS-*`. |
| `CH-02` | **Wren** | Memory gatherer / archivist; friendly antagonist; truth-teller | **Want:** make Aetheria remember the pain it hid. **Flaw:** believes concentrating everyone's pain in one place will force them to see, even as the city tilts. **Change:** learns that remembering together is not the same as carrying alone. | Warm, wry, tired, relentless, protective; never cruel; listens to children. | Tall human in an indigo field coat with brass buttons, satchel of small glass memory lanterns, short silver-streaked hair, ink-stained gloves, amber eyes. | Polishes a small locket before speaking; taps each lantern once to count them. | `SFX-CHAR-004-*` (soft voice-like hum, lantern glass chime); `MOTIF-WREN` shifts from low minor to major in Chapter 4. |
| `CH-03` | **Pip** | Young living weight from Bramblewick; companion; carries Radiant lantern | **Want:** keep their village and friends steady. **Flaw:** hides their own sadness so others will not worry. **Change:** learns joy and grief can share one beam, and asking for help is allowed. | Bright, chatty, observant, brave, easily delighted, secretly worried. | Small child in an oversized mustard raincoat, patched float-boots, copper goggles pushed up, holding Gran's brass lantern with a sun-teardrop glow. | Kicks heels when sitting on a beam; hums a three-note tune when thinking. | `SFX-CHAR-006-*` (light wordless giggle, boot taps, lantern chime); `MOTIF-PIP` on flute-like synth. |
| `CH-04` | **The First Keeper** | Ancient caretaker automaton fused with the First Balance; keeper of the buried covenant | **Want:** rest and an end to the city's slow tilt. **Flaw:** confuses silence and forgetting with peace. **Change:** relinquishes the choice to Balan and trusts people to carry their own memories. | Formal, patient, sorrowful, kind, speaks in short measured lines; never commanding. | 2.6 m weathered brass frame wrapped in ivory memory threads, circular clock-hand eyes, chest cavity holding a slowly turning golden gear, moss and wind-chimes at shoulders. | Pauses one second before answering; gears sigh when it turns. | `SFX-CHAR-008-*` (deep bell, slow clockwork sigh); `MOTIF-KEEPER` on low strings and celesta. |

No other named speaking characters are required. Grainne "Gran" appears only through Pip's lantern memory and a written label; she has no on-screen model or `CH` ID.

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001` | Hook: Aetheria tilts | New game opening / `CHAP-01` | Chapter 1 map loads with the central skyline leaning and warm workshop lights dimmed; title card. | Wonder + gentle unease; establish Balan's job and the city's fragility. |
| `STB-002` | First steady beam | After `LVL-01-01` | `RESTORE-01A` small lamp blink on first bridge; no major swap yet. | First competence and calm. |
| `STB-003` | The music box remembers | After `LVL-01-02` | `RESTORE-01` workshop window opens and amber lights return along Cogspire row. | The core "aha": story changes weight. |
| `STB-004` | Pip arrives | After `LVL-01-03` | Pip sprite joins the Cogspire walkway idle loop (`ANM-CH-003-idle`). | Relatedness; introduce living weights as people. |
| `STB-005` | Fulcrum insight | After `LVL-01-04` | East workshop gear line turns in rhythm with the beam. | Delight in a clean mechanical insight. |
| `STB-006` | Violet threads | After `LVL-01-05` | `RESTORE-02` Cogspire east bridge locks straight; gear fountains spin; sunrise streak enters sky. | First visible restoration and first clue of a gatherer. |
| `STB-007` | Chapter 1 close: the message | After `LVL-01-06` | Chapter 1 map shows the trail of violet threads leading toward Bramblewick; chapter card unlocks `CHAP-02`. | Closure + anticipation; warm, no cliffhanger. |
| `STB-008` | Bramblewick is leaning | Before `LVL-02-01` / `CHAP-02` | Chapter 2 map loads: tilted houses, wind-chimes, floating gardens and a leaning village pole. | Arrival wonder; stakes are domestic, not apocalyptic. |
| `STB-009` | First crossing | After `LVL-02-01` | Bridge rope straightens; Pip's village flag rises halfway. | Relief and forward motion. |
| `STB-010` | The listening house | After `LVL-02-02` | `RESTORE-03` first house lifts level, windows glow, flower boxes bloom. | Empathy for ordinary loss; story = weight made visible. |
| `STB-011` | Gran's lantern | After `LVL-02-03` | Pip's lantern emits a steady radial light; floating garden petals drift upward. | Warmth and the idea that joy can lift. |
| `STB-012` | A child's question | After `LVL-02-04` | `RESTORE-04` market lanterns light, laundry lines straighten, village flag reaches full height. | Tenderness; complexity of memory without fear. |
| `STB-013` | Wren's note | After `LVL-02-05` | Orchard trees gently sway; quiet amber path opens toward the village square. | Calm before the reveal; humanize Wren. |
| `STB-014` | Wren appears | After `LVL-02-06` | Wren sprite appears at the leaning pole; violet threads gather toward the city silhouette; chapter card unlocks `CHAP-03`. | Friendly confrontation; reframe "someone is doing this" into "someone is carrying this". |
| `STB-015` | Under the city | Before `LVL-03-01` / `CHAP-03` | Chapter 3 map loads: Vault of Echoes in indigo stone, amber braziers dim, shelves of glowing jars. | Mystery and descent; still safe, not horror. |
| `STB-016` | The ledger | After `LVL-03-01` | `RESTORE-05` vault braziers turn from indigo to amber; shelves align. | First clue that the city itself is implicated. |
| `STB-017` | The founders' pivot | After `LVL-03-02` | Vault floor pivot map lights up, showing an old shifted fulcrum line. | Reframe history: the city chose forgetting. |
| `STB-018` | A safe worst day | After `LVL-03-03` | Caged music box opens into a small lit alcove; soft music phrase enters Vault ambience. | Compassion for preserved pain. |
| `STB-019` | Pip's fear | After `LVL-03-04` | `RESTORE-06` central aisle gears turn in sync; ledger pages settle into columns. | Deepen relatedness; pose the human cost of forgetting. |
| `STB-020` | Wren's reason | After `LVL-03-05` | Quiet vault garden appears; Wren's lantern trail glows on the path to the First Keeper. | Breather; make Wren's motive fully human. |
| `STB-021` | Midpoint: the First Balance | After `LVL-03-06` | Large central mechanism revealed in the Vault ceiling; violet threads pull toward it; chapter card unlocks `CHAP-04`. | Midpoint twist: the city floats by forgetting; raises the real question. |
| `STB-022` | The original balance | Before `LVL-04-01` / `CHAP-04` | Chapter 4 map loads: First Balance chamber above clouds at dawn; gold rings turn slowly. | Awe and quiet; final ascent. |
| `STB-023` | The open hand | After `LVL-04-01` | `RESTORE-07` outer ring blooms gold; observatory map table appears in the chamber. | Show release as mercy; complicate the binary. |
| `STB-024` | Not one person's burden | After `LVL-04-02` | Two linked rings of the First Balance turn in step; clouds brighten. | Share responsibility; remove blame from Wren. |
| `STB-025` | Sharing the beam | After `LVL-04-03` | Pip and Tobin idle together on the chamber balcony; lantern light joins the central glow. | Hope and relatedness; model the third way through action. |
| `STB-026` | Remembering together | After `LVL-04-04` | Orchard terrace above clouds blooms in warm light; Wren and Balan stand by the rail. | Reconciliation and calm before the choice. |
| `STB-027` | The twelve echoes | After `LVL-04-05` | Cartographer's map table illuminates twelve optional memory markers; `SCR-ECHO-LOG-01` shows completion count. | Reward curiosity; make Perfect Balance feel earned, not secret. |
| `STB-028` | The beam is yours | After `LVL-04-06` solved, before `SCR-CHOICE-01` | All four chapter islands gather around the First Balance; sky enters dawn; choice cards appear. | Transfer agency to the player; all three options treated with respect. |
| `EPI-001` | Epilogue — Keep Every Weight | After choosing `ENDING-01` | Shared epilogue set with variant final card: Aetheria settles lower, anchors touch soil, people gather in squares to remember together. | Dignity of preservation; accepting weight. |
| `EPI-002` | Epilogue — Let the Pain Go | After choosing `ENDING-02` | Shared epilogue set with variant final card: violet sparks drift as gentle rain, Aetheria lifts bright, Wren keeps a ledger in a small museum. | Dignity of release; peace with forgetting. |
| `EPI-003` | Epilogue — Perfect Balance | After choosing `ENDING-03` (requires 12/12 optional shards) | Shared epilogue set with variant final card: memories are distributed among willing keepers and balanced beams; Aetheria floats and no burden is carried alone. | Earned synthesis; community and autonomy. |

There are 28 numbered story beats (`STB-001..STB-028`) plus three epilogue cards (`EPI-001..EPI-003`); `EPI-*` are endings, not counted in the 28 skippable beats, and are replayable from Echo Theatre after first viewing.

## 4. Story delivery table (28 beats, exact text, max two short lines)

Every beat is **skippable** (CTRL-13) and replayable from the Story Log / Echo Theatre (REQ-031); skipping marks the beat seen and never skips the mechanical resonance of a shard. Two lines maximum per beat, each line kept to 72 English characters or fewer for 150% text safety. Text is stored under localization keys `story.STB-xxx.line1` and `.line2`; the table shows the English source values.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-MENU-01` → New Game intro / `SCR-MAP-01` | Balan / Balan | "Aetheria floats because every beam remembers its place." / "Today, one side of the city has forgotten how." | Yes | Hook; wonder + unease | Before Tutorial; no difficulty. |
| `STB-002` | After `LVL-01-01` | Balan / Balan | "There. One small weight, one steady beam." / "Careful listening always finds the centre." | Yes | First competence | After easiest tutorial; warm praise. |
| `STB-003` | After `LVL-01-02` | Balan / Balan | "The music box was light until I heard its memory." / "Someone has been gathering heavy things." | Yes | Core reveal + mystery seed | After memory-reveal tutorial. |
| `STB-004` | After `LVL-01-03` | Pip / Balan | "My name is Pip! The village leans when my friends are sad." / "Then let us ask what your friends are carrying." | Yes | Relatedness; introduce Pip | After living-weight tutorial; friendly. |
| `STB-005` | After `LVL-01-04` | Balan / Balan | "Distance is a kind of voice too." / "Move the fulcrum, and the same weight says something new." | Yes | Mechanical delight | After pivot level; reinforces insight. |
| `STB-006` | After `LVL-01-05` | Pip / Balan | "The bridge is straight again! But the sky still looks tired." / "Violet threads... someone is gathering painful memories." | Yes | First restoration + clue | After 3-beam ramp; relief. |
| `STB-007` | After `LVL-01-06` (chapter close) | Wren / Balan | "Bring what is heavy to the city." / "I will follow the threads. Carefully." | Yes | Chapter closure + anticipation | After Relax level; low pressure. |
| `STB-008` | Before `LVL-02-01` (`SCR-MAP-01` Chapter 2 state) | Pip / Balan | "Bramblewick is leaning worse than ever." / "Then we start with the first crossing." | Yes | Arrival; domestic stakes | Before new linked-beam mechanic; gentle. |
| `STB-009` | After `LVL-02-01` | Pip / Pip | "The bridge is up! The old listening house is next." / "It gets heavier whenever someone remembers." | Yes | Curiosity + foreshadow | After two-beam link. |
| `STB-010` | After `LVL-02-02` | Balan / Balan | "The house was not heavy because it was old." / "It was heavy because a family left in a hurry." | Yes | Empathy for ordinary loss | After multi-shard house; quiet beat. |
| `STB-011` | After `LVL-02-03` | Pip / Balan | "Gran's lantern makes me feel light enough to lift the sky." / "A joyful memory can lift, not only soften." | Yes | Warmth; joy as lift | After Radiant living-weight puzzle. |
| `STB-012` | After `LVL-02-04` | Pip / Balan | "Can sad memories be put down, Balan?" / "Some can be released. Some need a friend nearby." | Yes | Tenderness; complexity | After hard combination; soft beat. |
| `STB-013` | After `LVL-02-05` | Balan / Balan | "The orchard remembers being quiet." / "A note: 'Heavy is not the same as bad.' — W." | Yes | Humanize Wren | After Relax; calm. |
| `STB-014` | After `LVL-02-06` (chapter close) | Wren / Balan | "I am Wren. I am gathering pain because the city taught us to forget it." / "And the city is tilting under what you carry. Show me at the vault." | Yes | Reframe antagonist; invitation | After 3-beam boss; respectful, not scary. |
| `STB-015` | Before `LVL-03-01` (`SCR-MAP-01` Chapter 3 state) | Balan / Balan | "The Vault of Echoes. Every heavy memory has a ledger." / "Let us see who signed it." | Yes | Mystery; descent | Before cage mechanic; no tension spike. |
| `STB-016` | After `LVL-03-01` | Balan / Balan | "The ledger says painful memories were 'lent' to the First Balance." / "Lent, not lost. Someone has been paying them back." | Yes | First institutional clue | After first cage puzzle. |
| `STB-017` | After `LVL-03-02` | Wren / Wren | "The founders shifted the pivot, Balan." / "They made a whole city forget so it could float." | Yes | Historical reframe | After pivot+memory puzzle. |
| `STB-018` | After `LVL-03-03` | Pip / Balan | "The music box kept someone's worst day safe in the dark." / "Safe, but alone. Perhaps that is why it grew so heavy." | Yes | Compassion for preserved pain | After hard caged puzzle; quiet. |
| `STB-019` | After `LVL-03-04` | Pip / Balan | "If I forget my sad days, will I still be me?" / "You would still be you. I would miss the whole of you." | Yes | Relatedness; human cost | After two-beam memory puzzle; gentle. |
| `STB-020` | After `LVL-03-05` | Wren / Balan | "I do not want the city to hurt. I want it to stop pretending." / "Then let us carry the truth without breaking the beam." | Yes | Breather; alliance seed | After Relax; warm. |
| `STB-021` | After `LVL-03-06` (midpoint chapter close) | The First Keeper / Wren | "Long ago, the founders gave their pain to me so Aetheria could rise." / "I am returning it. They should remember what their peace cost." | Yes | Midpoint twist; both sides heard | After Expert 3-beam cage puzzle; awe not fear. |
| `STB-022` | Before `LVL-04-01` (`SCR-MAP-01` Chapter 4 state) | The First Keeper / Balan | "You have reached the original balance, caretaker." / "Then teach me what it holds." | Yes | Awe; final ascent | Before Release tutorial; calm. |
| `STB-023` | After `LVL-04-01` | Balan / Balan | "The stone became weightless when its forgotten story was heard." / "Letting go can be mercy, not only theft." | Yes | Nuance; release as care | After Release introduction. |
| `STB-024` | After `LVL-04-02` | The First Keeper / Balan | "The founders chose forgetting to survive. It was not Wren's burden." / "Then it should not rest on one beam, or one person." | Yes | Share responsibility | After two-beam Release+Burden puzzle. |
| `STB-025` | After `LVL-04-03` | Pip / Balan | "Tobin and I can sit on the same beam. We do not have to carry it alone." / "Shared weight is still weight. It is simply easier to lift." | Yes | Hope; model third way | After two living weights; uplifting. |
| `STB-026` | After `LVL-04-04` | Wren / Balan | "I thought making everyone remember would fix it." / "Remembering together might. We can ask them." | Yes | Reconciliation | After Relax; calm. |
| `STB-027` | After `LVL-04-05` | The First Keeper / Balan | "The cartographer marked twelve memories that never reached the vault." / "Twelve quiet echoes. We can find them all before the choice." | Yes | Reward curiosity; third-way clue | After Bonus/Spectacle; inviting. |
| `STB-028` | After `LVL-04-06` solved, before `SCR-CHOICE-01` | The First Keeper / Wren | "The beam is yours, Balan. What should Aetheria carry?" / "Whatever you choose, let it be chosen with open eyes." | Yes | Agency; respect all options | After finale puzzle; solemn but warm. |

Line-length QA: each line above is at most 72 characters (verify with `tools/validate_package.py`). If translation expansion exceeds the card at 150% text, the text box wraps to a third visual row without adding a third narrative line; large-text mode is tested in `TC-A11Y-002`.

## 5. Mystery boxes per chapter

| Chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| `CHAP-01` | Why is Aetheria tilting, and who is gathering heavy things? | `STB-001` (city tilting), `STB-003` (someone gathering heavy things) | `STB-006` (violet threads) | `STB-014` (Wren gathering pain) and fully `STB-021` (First Balance keeps city aloft by taking pain). |
| `CHAP-02` | Who is Wren, and is she causing the collapse? | `STB-003` (message), `STB-007` (Wren's voice) | `STB-009`, `STB-013` ("Heavy is not the same as bad." — W.) | `STB-014` (Wren appears, explains motive) and `STB-021` (her method, not her goal, is dangerous). |
| `CHAP-03` | What has the First Balance been hiding? | `STB-015` (the vault/ledger), `STB-016` (memories were "lent") | `STB-017` (founders shifted the pivot), `STB-018` (music box kept a worst day safe) | `STB-021` (founders gave their pain to the First Balance so Aetheria could rise). |
| `CHAP-04` | Can Aetheria stay aloft without forgetting, and what should be carried? | `STB-022` (the original balance), `STB-023` (release can be mercy) | `STB-024` (not one person's burden), `STB-026` (remembering together), `STB-027` (twelve echoes) | `EPI-001`, `EPI-002`, `EPI-003` chosen by the player after `STB-028`. |

## 6. World visibly changes at milestones

Each milestone is a persistent visual/ambient state swap in the chapter scene, saved under `story.restorationMilestones[]`. Art/ambient IDs live in `art-assets.md` and `animation-audio.md`.

| Milestone ID | Trigger | Visible world change | Art / animation / audio hooks |
|---|---|---|---|
| `RESTORE-01A` | After `LVL-01-01` | One small lamp above the first bridge blinks from dim to warm. | `AST-BG-C1-NEAR` lamp overlay state `lit`; `ANM-WORLD-001A`; `SFX-WORLD-001`. |
| `RESTORE-01` | After `LVL-01-02` | Cogspire Yard workshop window opens and a row of amber lamps lights along the terrace; music-box melody joins ambience. | `AST-BG-C1-NEAR` overlay `workshop_lit`; `ANM-WORLD-001B`; `MUS-006` layer `melody` enters. |
| `RESTORE-02` | After `LVL-01-05` | Cogspire east bridge locks straight, gear fountains spin gently and a sunrise streak enters the far sky. | `AST-BG-C1-FAR` overlay `sunrise_streak`; `ANM-WORLD-002`; `SFX-WORLD-002`. |
| `RESTORE-03` | After `LVL-02-02` | Bramblewick first house lifts level; windows glow; flower boxes bloom. | `AST-BG-C2-NEAR` overlay `house_lifted`; `ANM-WORLD-003`; `SFX-WORLD-003`. |
| `RESTORE-04` | After `LVL-02-04` | Market lanterns light, laundry lines straighten, village flag reaches full height. | `AST-BG-C2-MID` overlay `market_lit`; `ANM-WORLD-004`; `SFX-WORLD-004`. |
| `RESTORE-05` | After `LVL-03-01` | Vault braziers shift indigo to amber; shelves align; dust motes slow. | `AST-BG-C3-NEAR` overlay `braziers_amber`; `ANM-WORLD-005`; `SFX-WORLD-005`. |
| `RESTORE-06` | After `LVL-03-04` | Vault central aisle gears turn in sync; ledger pages settle into columns; a thin gold light runs along the floor. | `AST-BG-C3-MID` overlay `gears_synced`; `ANM-WORLD-006`; `MUS-009` layer `strings_up` enters. |
| `RESTORE-07` | After `LVL-04-05` | The First Balance outer ring blooms gold; observatory map table appears; twelve faint echo markers glow on the map. | `AST-BG-C4-MID` overlay `ring_gold`; `ANM-WORLD-007`; `SFX-WORLD-007`. |
| `RESTORE-08` | After `LVL-04-06` solved | All four chapter islands gather around the First Balance; sky shifts to dawn; the ending card chooses its variant art. | `AST-BG-C4-FAR` `dawn_full`; `ANM-WORLD-008`; `MUS-011` epilogue bed. |

## 7. How the world visibly changes

- **Chapter 1 (Cogspire Yard):** starts overcast teal and dim amber; each restoration adds warm window light, moving gears and a sunrise streak.
- **Chapter 2 (Bramblewick Isles):** starts with tilted houses, drooping flags and grey wind; restoration lifts houses, straightens rope/laundry, lights market lanterns and floats petals upward.
- **Chapter 3 (Vault of Echoes):** starts indigo and still; restoration turns braziers amber, aligns shelves and synced gears, and introduces a warm gold floor line from the exit toward the First Balance.
- **Chapter 4 (The First Balance):** starts pre-dawn cloud sea with gold rings barely moving; restoration brightens rings, reveals the map table and ends in full dawn behind the gathered islands.
- The chapter map (`SCR-MAP-01..04`) also updates node torches and background sky tint from the same milestone state; no change requires reading a popup to notice.

## 8. Dialogue/localization format and narrative state

- **String keys:** `story.<STB-ID>.speaker1`, `story.<STB-ID>.line1`, `story.<STB-ID>.speaker2`, `story.<STB-ID>.line2`; endings `epilogue.<EPI-ID>.title`, `.line1`, `.line2`; choice labels `choice.ending1.title`, `.description`, and corresponding keys for `ENDING-02`/`ENDING-03`. English source text is in the string table; no dialogue is baked into an image.
- **Beat data fields:** `beatId`, `screenOrLevel`, `variantBefore/After`, `speaker1Key`, `line1Key`, `speaker2Key`, `line2Key`, `skippable=true`, `durationHintMs`, `worldChangeId`, `musicCue`, `portraitAnmIds`.
- **State variables (saved in `save_v1.json` under `story`):**
  - `seenBeats[]` (IDs), `skippedBeats[]` (IDs), `chapterReached` (`1..4`), `optionalShardsFound` (`0..12`, derived from Echo Log), `restorationMilestones[]`, `storyLogUnread[]`.
  - `choiceAvailable` (bool; true after `LVL-04-06` Solved and `STB-028` dismissed), `endingChosen` (`"none" | "ENDING-01" | "ENDING-02" | "ENDING-03"`), `epiloguesSeen[]`, `postGameUnlocked` (bool).
  - `echoLog` entries: `{shardId, levelId, titleKey, lineKey, optional, discovered}`; undiscovered entries show `???` and their level hint without spoiling the memory.
- **Choice consequences:** `ENDING-01` and `ENDING-02` are available whenever `choiceAvailable` is true. `ENDING-03` requires `optionalShardsFound == 12`; if fewer, its card is visible with a lock icon and exact copy "Need X more optional memories — Echo Log shows where." The player can cancel the choice before confirming and return to the chapter map to find remaining shards; after confirming, `endingChosen` and `postGameUnlocked` save, and Echo Theatre lets the player replay other endings from a post-game menu without overwriting `endingChosen` until they confirm a new choice. No ending is labelled "best" or scored.
- **Continuity validation:** `tools/validate_package.py` checks 28 `STB` IDs, three `EPI` IDs, beat references from level data and UI, exact line count ≤2, line length ≤72 English characters, every beat mapped to an existing level/screen, every beat skippable, all `STB` keys in the localization table, and that `RESTORE-*` IDs resolve to art/audio hooks.

## 9. Narrative acceptance criteria

- [x] Every character has a want, flaw and change (`CH-01..CH-04`).
- [x] Every beat maps to a level/screen, is skippable, has exact text of at most two short lines, and can be replayed.
- [x] Every chapter's mystery box is planted, recalled and answered.
- [x] Story text uses localization keys; no text is baked into art.
- [x] Characters appear in animation and sound tables (`ANM-CH-*`, `SFX-CHAR-*`).
- [x] Tone is warm and family-friendly; no guilt, shame, panic, gore or scary content; all three endings are dignified and Wren is not villainised.
- [x] Midpoint twist (`STB-021`) reframes earlier events; climax (`LVL-04-06` + `STB-028`) uses every mastered mechanic; epilogues (`EPI-001..EPI-003`) resolve the final question.
