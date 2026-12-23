# UI, Screens and Design System — Balance Beam: The Weight of Memories

Owner of screen map, navigation, screen specifications, UI tokens, typography, layout, components and UI asset inventory. 2.5D look rules and the depth-token definitions live in `art-assets.md` §3; this file applies those tokens to UI. Motion IDs live in `animation-audio.md`; measurable accessibility rules live in `accessibility-localization.md`; feedback colour steps live in `reward-map.md` (values from `references/game-feel-and-reward.md`).

## 1. Screen map and flow

`SCR-GAME-01` contains two visual states: **Explore** and **Focus Beam view**. `SCR-HINT-01`, `SCR-STORY-01`, `SCR-PAUSE-01`, `SCR-SLIP-01`, `SCR-SOLVED-01`, `SCR-LEVEL-INTRO-01` and `SCR-SYSTEM-01` are overlays/popups layered above the current screen. There are no shop, ad, purchase, daily-reward, notification, parent-gate, rate-prompt or language-selector screens because the product is a premium offline PC game with one launch language (DEC-006, DEC-010).

| Screen ID | Purpose | Parent / entry | Back / close behaviour | REQ IDs |
|---|---|---|---|---|
| `SCR-SPLASH-01` | Studio/game splash, boot, save/settings load, accessibility prefs restore; transitions to menu. | App launch | Non-dismissible for ≤2.5 s; any key skips after 0.8 s; Back is ignored during boot. | REQ-015, REQ-024 |
| `SCR-MENU-01` | Title + Continue / New Game / Chapter Select / Echo Theatre / Settings / Consent / Credits / Quit. | Splash or return from game | Back opens Quit confirm; Escape closes top popup first. | REQ-015, REQ-031 |
| `SCR-CONSENT-01` | Explain optional analytics, allow Accept or Decline with equal prominence; reopen from Settings. | First launch after splash (optional) or Settings | Decline/Back returns to caller with analytics off; rejecting never blocks play. | REQ-019, REQ-018 |
| `SCR-MAP-01` | Chapter map with four chapter cards and 24 level nodes; shows next level, Attuned marks, optional echoes and restoration state. | Continue/New Game/Chapter Select, Solved, Pause leave | Back → Main Menu; locked nodes show unlock condition; no purchase entry. | REQ-009, REQ-015, REQ-031 |
| `SCR-LEVEL-INTRO-01` | Pre-level goal card: title, type, number of beams, required shards, optional shards, no-fail notice for Relax/Tutorial. | Map node selected | `Start` / Continue enters `SCR-GAME-01`; Back returns to Map with no state loss. | REQ-006, REQ-015 |
| `SCR-GAME-01` | Explore + Focus Beam view: Balan, world, Lens Posts, torque HUD, signed-mass chips, Memory Cards, hint button, pause. | Level start or resume in-session | Back/Pause → `SCR-PAUSE-01`; Focus close returns to Explore; never instantly quits. | REQ-001..REQ-008, REQ-015, REQ-029 |
| `SCR-STORY-01` | Skimmable two-line story beat overlay with speakers and optional art/portrait change. | Level script, map, Echo Theatre replay | Advance completes beat; Skip marks seen and closes; Back closes only in replay mode. | REQ-011, REQ-031 |
| `SCR-PAUSE-01` | Pause menu: Resume, Restart Level, Settings, Story Log, Hint, Leave to Map, Quit to Desktop. | Pause input in gameplay | Resume → prior gameplay state; Leave/Quit confirm if dirty; Back resumes. | REQ-015, REQ-031 |
| `SCR-HINT-01` | Free three-tier hint panel generated from solver; shows tier tabs, hint text, highlighted target, Close. | HUD hint button, Pause | Back/Hint/Close returns to gameplay; no state change. | REQ-007, REQ-015 |
| `SCR-SLIP-01` | Lossless soft-slip overlay: "The beam slipped — nothing is lost." Try Again, Undo, Reset. | Automatic on slip tick 60 | Back acts as Try Again (primary); no ad or purchase prompt exists. | REQ-005, REQ-015 |
| `SCR-SOLVED-01` | Level complete afterglow: Solved badge, optional Attuned badge, slips, optional echoes, story/memory text snippet, Continue. | Goal hold completes | Back/Continue proceeds to story beat, next level or Chapter Map; one accept per 300 ms. | REQ-004, REQ-008, REQ-029 |
| `SCR-SETTINGS-01` | Audio, haptics, text scale, reduced motion, colourblind patterns, high contrast, input preset, tutorial replay, consent, restore defaults. | Menu or Pause | Back saves/applies and returns to caller; no purchase/account screens. | REQ-016, REQ-019, REQ-030 |
| `SCR-ECHO-LOG-01` | Echo Log (discovered shards, optional count n/12) + Story Log (28 beats, replay) + Echo Theatre for seen epilogues. | Menu, Pause Story Log, Solved optional-echo link | Back returns to caller; replay opens `SCR-STORY-01` and returns to the log. | REQ-011, REQ-029, REQ-031 |
| `SCR-CHOICE-01` | Final choice with three dignified ending cards; Perfect Balance locked with exact missing count until 12/12 optional shards. | After `LVL-04-06` Solved + `STB-028` | Cancel/Back returns to `SCR-MAP-01` if the player wants missing echoes; Confirm requires explicit second press and saves. | REQ-012, REQ-015 |
| `SCR-EPILOGUE-01` | Chosen ending's two-line epilogue card + final illustration; Continue to Credits or Menu. | Confirming `SCR-CHOICE-01` | Advance closes card; Back after reveal returns to credits/menu; epilogue saved as seen. | REQ-012, REQ-031 |
| `SCR-CREDITS-01` | Scrollable credits and licence attributions, return to Main Menu. | Epilogue or Main Menu | Back scrolls to end or closes to caller; no external links required (attribution text only). | REQ-015, REQ-028 |
| `SCR-SYSTEM-01` | Generic modal for Confirm Leave/Quit, offline notice (non-blocking), save-recovery notice and friendly error; never exposes raw error codes. | Any destructive/unsaved action or system notice | Confirm/Cancel via explicit buttons; Back = Cancel; save-recovery notice has `Continue` only. | REQ-014, REQ-015 |

### Flow diagram

```mermaid
flowchart TD
  SPL[SCR-SPLASH-01] --> MENU[SCR-MENU-01]
  SPL --> CONS[SCR-CONSENT-01]
  CONS --> MENU
  MENU --> MAP[SCR-MAP-01]
  MENU --> ECH[SCR-ECHO-LOG-01]
  MENU --> SET[SCR-SETTINGS-01]
  MENU --> CRED[SCR-CREDITS-01]
  MENU --> CONS
  MAP --> INTRO[SCR-LEVEL-INTRO-01] --> GAME[SCR-GAME-01]
  GAME --> STORY[SCR-STORY-01]
  GAME --> PAUSE[SCR-PAUSE-01] --> SET
  PAUSE --> ECH
  PAUSE -->|Leave| MAP
  GAME --> HINT[SCR-HINT-01]
  GAME --> SLIP[SCR-SLIP-01] --> GAME
  GAME --> SOLVED[SCR-SOLVED-01] --> STORY
  STORY --> MAP
  SOLVED -->|finale| CHOICE[SCR-CHOICE-01]
  CHOICE --> EPI[SCR-EPILOGUE-01] --> CRED
  CHOICE -->|cancel to find echoes| MAP
  ECH --> STORY
  GAME & PAUSE & MENU --> SYS[SCR-SYSTEM-01]
```

- **Focus loss (Windows):** any gameplay state enters `SCR-PAUSE-01` automatically when the window loses focus; audio ducks and domain ticking stops; focus gain returns to Pause, not straight into live play.
- **Resize/fullscreen:** layout recalculates within 16:9 to 21:9; all popups remain inside the 64 px safe area.
- **Quit:** `Quit to Desktop` from Menu or Pause opens `SCR-SYSTEM-01`; if a puzzle is dirty, copy: "Leave this puzzle? Its objects reset; memories you discovered stay in your Echo Log." Buttons `Stay` (default focus) and `Leave`.
- **No deep links, notifications, ads, IAP or parent-gate paths exist.**

## 2. Screen specifications

### `SCR-SPLASH-01` — Splash and boot

| Field | Content |
|---|---|
| Screen ID | `SCR-SPLASH-01` |
| Purpose | Boot, load settings/save metadata, display studio/game mark, enable skippable fade into menu. |
| Requirement IDs | REQ-015, REQ-024 |
| Preconditions | App launch. |
| Layout | Full-screen 2.5D sky background with centered `AST-LOGO-001` (520×180 px) above a 4 px progress bar; bottom-centre caption "Loading Aetheria…". |
| Elements | `AST-LOGO-001`, `AST-UI-009` progress bar (thin variant), loading spinner `ANM-UI-012-loading-spinner`. |
| States | Loading, ready, error (falls through to `SCR-SYSTEM-01` with Retry/Continue offline). |
| Actions | Any key/click after 0.8 s skips fade; otherwise auto-transition at ready or 2.5 s max. |
| Animations in/out | `ANM-UI-012-title-logo-in` (400 ms), `ANM-UI-012-screen-fade-in`, `ANM-UI-012-screen-fade-out` (220 ms). |
| Sounds | `MUS-013` short logo sting (1.2 s), `SFX-UI-013`. |
| Back behaviour | Ignored; boot cannot be cancelled to a broken state. |
| Edge cases | Missing save → new profile; corrupted save → backup recovery and later notice; no network required. |
| Accessibility | Logo has text alternative via screen reader "Balance Beam: The Weight of Memories"; loading caption announced; reduced motion uses static fade, no logo scale. |
| Analytics | `ANL-001 app_open` (queued only after analytics consent; otherwise local only). |

### `SCR-MENU-01` — Main menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Entry hub; Continue is primary; no store or purchase entry. |
| Requirement IDs | REQ-015, REQ-018, REQ-031 |
| Preconditions | Splash complete. |
| Layout | 1920×1080: left 42% has `AST-LOGO-001` + small chapter progress line "Chapter 1 · 0/6 restored"; right 58% holds a vertical stack of buttons (max width 420 px, 24 px gaps) in lower-right/top-right safe area; footer shows version and "Premium Edition · Offline". Background is live `AST-BG-C1-FAR`/`MID` with slow parallax. |
| Elements | Buttons: Continue (primary; hidden if no save → New Game primary), New Game, Chapter Select, Echo Theatre, Settings, Consent, Credits, Quit. Each uses `AST-UI-001/002` and `AST-UI-020..026` icons. |
| States | First run (New Game primary); returning (Continue primary, shows chapter/level); save-recovery notice; all buttons default/hover/focus/pressed/disabled. |
| Actions | Continue → `SCR-MAP-01` at last level; New Game → confirm if existing save then story `STB-001` and `SCR-MAP-01`; Chapter Select → `SCR-MAP-01`; Echo Theatre → `SCR-ECHO-LOG-01` tab Story/Epilogues; Settings → `SCR-SETTINGS-01`; Consent → `SCR-CONSENT-01`; Credits → `SCR-CREDITS-01`; Quit → `SCR-SYSTEM-01`. Sounds `SFX-UI-001/002`, `ANL-018`. |
| Animations in/out | `ANM-UI-012-screen-fade-in` (300 ms), `ANM-UI-001-*` and `ANM-UI-002-*` button state sets, `ANM-BG-C1-FAR-LOOP`; out `ANM-UI-012-screen-fade-out` 220 ms. |
| Sounds | `MUS-001` menu theme loop; `SFX-UI-001` confirm, `SFX-UI-002` back, `SFX-UI-010` toggle. |
| Back behaviour | Esc opens Quit confirmation; if popup open, closes popup first. |
| Edge cases | Rapid Enter presses debounced 300 ms; no save + Continue disabled with tooltip; if save corrupt, Continue uses backup and shows non-blocking toast. |
| Accessibility | Focus starts on Continue/New Game; 2 px `#8EC5FF` focus ring; full keyboard/gamepad; screen reader labels; 150% text buttons grow vertically. |
| Analytics | `ANL-002 session_start`, `ANL-018 setting_changed` only on changes. |

### `SCR-CONSENT-01` — Optional analytics consent

| Field | Content |
|---|---|
| Screen ID | `SCR-CONSENT-01` |
| Purpose | Explain optional anonymous analytics; Accept and Decline are equally prominent; play continues either way. |
| Requirement IDs | REQ-018, REQ-019 |
| Preconditions | First launch after splash, or opened from Menu/Settings. |
| Layout | Centered modal 920×620 px, `AST-UI-005` modal frame (depth L3), title "Help us tune the beams?", body 3 short paragraphs (what: level timing, slips, hints, settings changes; why: improve fairness; what never: no personal data, no ads, no tracking across apps), two equal buttons side by side at bottom. |
| Elements | `AST-UI-001` Accept (equal weight), `AST-UI-002` Decline (equal weight), text keys `consent.title/body1/body2/body3`, `AST-UI-043` privacy icon. |
| States | Default (neither preselected), granted, declined, reopened from Settings showing current state. |
| Actions | Accept sets analyticsConsent=true, saves, queues `ANL-004 consent_changed {granted:true}` and closes; Decline sets false, saves, closes with no remote event; Back/Close = Decline. `SFX-UI-016`, `ANL-004` (only on accept; local record on decline). |
| Animations in/out | `ANM-UI-009-popup-in` 220 ms / `-popup-out` 160 ms; reduced motion cross-fade. |
| Sounds | `SFX-UI-016` soft two-note confirm; `MUS-001` ducked −6 dB. |
| Back behaviour | Esc/Decline returns to caller with analytics off. |
| Edge cases | Consent can be withdrawn in Settings; withdrawing clears queue and stops future events; works offline and saves locally. |
| Accessibility | Equal button size and focus order Accept → Decline → text; body at 26 px; no colour-only granted/declined state (icon + text). |
| Analytics | `ANL-004 consent_changed` local only on decline; sent after accept when analytics enabled. |

### `SCR-MAP-01` — Chapter map

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Choose an unlocked level, see chapter restoration and optional echo progress. |
| Requirement IDs | REQ-009, REQ-013, REQ-029, REQ-031 |
| Preconditions | Profile exists; reached from Menu/Continue/Solved. |
| Layout | Full-screen illustrated map with four chapter islands arranged along a golden balance rail; 24 level nodes as brass medallions along the rail; top bar: back, chapter title, optional echoes `n/12`, Echo Log button; right-side detail card for focused node; bottom help strip with controller/keyboard glyphs. |
| Elements | `AST-UI-015` node states (locked, available, completed, attuned, current), `AST-UI-004` detail card, `AST-UI-037` attuned badge, `AST-UI-005` optional-echo icon. Chapter background `AST-MAP-001..004`. |
| States | Chapter locked/current/completed; node locked/available/completed/attuned; path segments undrawn/drawn; restoration overlay on chapter island; empty/detail. |
| Actions | Move focus with arrows/stick, confirm loads `SCR-LEVEL-INTRO-01`; X/Details opens Story Log; Back returns `SCR-MENU-01`; locked node shows "Complete LVL-xx-xx first" and no purchase path. Sounds `SFX-UI-001`, `SFX-UI-012`, `ANL-019` when Echo Log opened, `ANL-007` when level starts. |
| Animations in/out | `ANM-UI-011-*` node states; `ANM-UI-011-path-draw` 600 ms; `ANM-UI-011-avatar-move` 420 ms; `ANM-UI-012-screen-fade-in/out`; ambient `ANM-BG-C1-FAR-LOOP`; reduced-motion static nodes. |
| Sounds | `MUS-002` map theme with chapter-specific layer; `SFX-UI-012` tab/chapter switch. |
| Back behaviour | Esc returns to Main Menu; if Story Log open, closes it first. |
| Edge cases | All nodes completed (post-game): Continue focuses highest completed chapter; Perfect Balance unlocked shows small `AST-UI-037` glow on Echo Log only, no pressure banner. |
| Accessibility | Node focus ring 4 px with shape change (raised medallion + label); lock icon and text; node labels "Level 1-1, completed, Attuned"; no colour-only path. |
| Analytics | `ANL-019 echo_log_opened` if opened; `ANL-007 level_start` on entering level. |

### `SCR-LEVEL-INTRO-01` — Pre-level goal card

| Field | Content |
|---|---|
| Screen ID | `SCR-LEVEL-INTRO-01` |
| Purpose | Set expectations: goal, beams, required/optional shards, Relax/Tutorial no-fail note, story trigger. |
| Requirement IDs | REQ-006, REQ-009, REQ-015 |
| Preconditions | Level node selected on Map. |
| Layout | Centered modal 1080×720 px (`AST-UI-005`, depth L3) over dimmed level backdrop; left side world thumbnail 420×320 px; right side title, tier/type badges, one-line goal, three stat rows (Beams, Required memories, Optional echoes), and Start button; bottom-left "No slip in this level" only for Tutorial/Relax. |
| Elements | Title/body keys, `AST-UI-001` Start, `AST-UI-002` Back, `AST-UI-030..032` shard icons, `AST-UI-035` optional echo icon. |
| States | Standard; Relax badge (leaf ring); Tutorial badge; Story-Boss badge (story icon); loading state if data invalid → `SCR-SYSTEM-01`. |
| Actions | Start → `SCR-GAME-01` (after `STB-*` before-beat if any); Back → Map. `SFX-UI-001`, `ANL-007`. |
| Animations in/out | `ANM-UI-009-popup-in` 240 ms / out 160 ms; `ANM-UI-004-card-in`; reduced motion fade. |
| Sounds | `MUS-*` chapter bed at −6 dB; `SFX-UI-001`. |
| Back behaviour | Esc returns to Map. |
| Edge cases | First play shows extra "How to play" link to replay tutorial; changing difficulty not offered (none exists). |
| Accessibility | Focus on Start; stat rows readable without icons; no timer; 150% text pushes card height, scrollable if needed. |
| Analytics | `ANL-007 level_start {level_id, tier, type}`. |

### `SCR-GAME-01` — Gameplay (Explore and Focus Beam view)

| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | Core play: explore, read, resonate, place objects, shift pivots, invite living weights, balance beams. |
| Requirement IDs | REQ-001..REQ-010, REQ-013, REQ-015, REQ-016, REQ-020, REQ-021, REQ-029 |
| Preconditions | Level intro complete; data valid. |
| Layout | 1920×1080 gameplay camera. Top-left: level ID/title, tier/type, goal checklist; top-centre: three-slot shard/optional tracker; top-right: Hint (H), Echo Log quick view, Pause. Bottom-centre: contextual prompt ribbon. In Focus view: beam workspace takes centre 70% with the focused beam enlarged; left panel lists beam objects; right panel shows Torque Arc, Stress Dial, pivot notches and goal chips; object detail card sits bottom-right; Memory Card appears on resonate at lower-centre left. |
| Elements | World: Balan, beams, objects, living weights, Lens Posts, Trust Bells, cages, bridges; HUD: `AST-UI-009` torque meter, `AST-UI-010` stress dial, `AST-UI-011` mass chips, `AST-UI-012` Memory Card, `AST-UI-020..040` icons, `AST-UI-045` slot markers, `AST-UI-041/042` tutorial hand/ring. |
| States | Explore; Focus Beam view; object selected/grabbed/hover; valid/invalid slot; shard dormant/revealed; cage closed/open; living off/invited; stress safe/warning/overload; goal hold progress; tutorial prompt; story/hint/pause/slip/solved overlay states. |
| Actions | All `CTRL-01..CTRL-13`; selecting a shard or object; closing Focus; hint; pause. Events `ANL-008..ANL-015` as defined in `analytics-privacy.md`. |
| Animations in/out | `ANM-CAM-001-focus-in` (260 ms) / `ANM-CAM-002-focus-out` (220 ms); `ANM-GP-001..013`; `ANM-VFX-001..007`; `ANM-UI-004-card-in`, `ANM-UI-008-stress-warning/overload`, `ANM-UI-005-hint-in`; reduced-motion alternatives in `animation-audio.md`. |
| Sounds | `MUS-003/004/005/007` chapter music with adaptive layers; `SFX-MOVE-001`, `SFX-GP-001..014`, `SFX-MEM-001..006`, `SFX-LIVE-001..003`, `SFX-CHAR-*`; haptics `HAP-001..003`. |
| Back behaviour | Esc/Start opens `SCR-PAUSE-01`; B/East closes Focus view first, otherwise acts as Pause/back; never instant quit. |
| Edge cases | Rapid input debounce per `mechanics.md` §3; invalid placement shows lock/cross icon + text reason; focus loss auto-pauses; gamepad disconnect switches prompts; 150% text hides no controls (HUD collapses secondary labels into detail card). |
| Accessibility | Every state has icon + shape + text, never colour-only; torque arc includes numeric text; screen-reader live region announces beam balance changes at most once per 0.5 s; sound-off substitutes listed in `animation-audio.md`; reduced-motion removes parallax/shake/tilt tween (snap to state) while keeping colour/outline/sound cues; photosensitivity-safe reward VFX. |
| Analytics | `ANL-007..ANL-017` per event schema. |

### `SCR-STORY-01` — Story beat overlay

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Deliver a 1–2 line skippable beat tied to a level/screen with a portrait/memory vignette. |
| Requirement IDs | REQ-011, REQ-031 |
| Preconditions | Story trigger from level script, map, or Echo Theatre replay. |
| Layout | Letterbox bars top/bottom (80 px each, 70% opacity `#17263A`); speaker portrait on left 300×360 px with idle animation; text panel bottom-centre 1200×180 px (`AST-UI-006` story frame) with speaker names in gold, two lines max, right-aligned Advance/Skip controls; top-right "Skip" always visible. |
| Elements | `AST-CHAR-001..004` portrait sprites, `AST-UI-006`, text keys `story.STB-xxx.*`, `AST-UI-022` advance icon, `AST-UI-027` skip icon. |
| States | Line 1 typing/fade-in; line 2 visible; skipped; replay mode (no Skip needed, Close visible); reduced motion cuts fade. |
| Actions | Advance (Space/Enter/A), Skip (S/East/B), mouse click on Advance; auto-advance never occurs (read at own pace). `SFX-UI-006`, `SFX-MEM-007`, `ANL-017`. |
| Animations in/out | `ANM-UI-006-story-in` (280 ms), `ANM-UI-006-story-out` (180 ms); portraits `ANM-CH-*-idle`, optional `ANM-CH-*-listen`; reduced motion fade only. |
| Sounds | `SFX-UI-006`, character vocalisation from `SFX-CHAR-*`, chapter `MUS-*` ducked −6 dB during beat. |
| Back behaviour | In normal play, Back is disabled (use Advance/Skip); in Echo Theatre replay, Back closes to `SCR-ECHO-LOG-01`. |
| Edge cases | Long localized lines wrap inside 3 visual rows; beat can be skipped during fade; double Advance debounced 150 ms; no beat auto-skips. |
| Accessibility | Speaker names + text are screen-reader readable; no reliance on portrait colour; skippable via single key; 150% text expands panel upward and keeps Skip visible; captions are the text itself; no voiced-only content. |
| Analytics | `ANL-017 story_beat {beat_id, skipped, replay}`. |

### `SCR-PAUSE-01` — Pause

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Safe pause and exit hub for gameplay. |
| Requirement IDs | REQ-008, REQ-015, REQ-030, REQ-031 |
| Preconditions | Pause input from Explore/Focus or automatic focus loss. |
| Layout | Dimmed world behind; left-side vertical panel 520 px wide (`AST-UI-005`, L3) with title "Paused", current level, buttons Resume (primary), Restart Level, Hint, Story Log, Settings, Leave to Map, Quit to Desktop; right side shows the current goal checklist and optional echo tracker. |
| Elements | `AST-UI-001/002`, `AST-UI-026` story log icon, `AST-UI-024` settings, `AST-UI-021` hint, `AST-UI-023` resume. |
| States | Default; dirty (moves since start → Leave/Quit show confirm); focus-loss automatic (Resume refocuses); story log open. |
| Actions | Resume → prior state; Restart Level → confirm? no confirmation needed because lossless; Hint → `SCR-HINT-01`; Story Log → `SCR-ECHO-LOG-01`; Settings → `SCR-SETTINGS-01`; Leave → confirm if dirty then Map; Quit → confirm then desktop. Sounds `SFX-UI-019`, `SFX-UI-001/002`. |
| Animations in/out | `ANM-UI-020-pause-in` 200 ms / out 160 ms; reduced motion fade. |
| Sounds | `MUS-*` ducked −8 dB, paused; `SFX-UI-019`. |
| Back behaviour | Esc/B resumes; closes nested popup first. |
| Edge cases | Auto-pause on focus loss shows "Paused when window lost focus"; timer accumulators are frozen; rapid Esc toggles debounced 300 ms. |
| Accessibility | Focus on Resume; every control keyboard/gamepad reachable; 48 px targets; no timer pressure. |
| Analytics | `ANL-018 setting_changed` if settings changed; `ANL-009 level_quit` only when Leave is confirmed. |

### `SCR-HINT-01` — Hint panel

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Show truthful free hint tiers and highlight the target in the world. |
| Requirement IDs | REQ-007, REQ-015 |
| Preconditions | Gameplay (Explore/Focus) or Pause; level loaded. |
| Layout | Right-side panel 560×600 px (`AST-UI-005`, L2) over gameplay, not covering the centered beam in Focus view; header "Hint · Free · Tier 1 of 3"; body 2–3 short lines; target preview line; buttons "Next Tier" (primary), "Highlight Again", "Close". |
| Elements | `AST-UI-013` hint frame, `AST-UI-021` hint icon, `AST-UI-020`? (no), `AST-UI-042` highlight ring. |
| States | Tier 1 mechanism highlight; Tier 2 next action; Tier 3 exact target and preview; no-hint-needed state ("This beam is already balanced — check another goal."); solver-error fallback "Hint unavailable; try Undo or Reset." |
| Actions | Next Tier cycles 1→2→3→1; Highlight Again re-pulses target; Close returns to state before hint (Pause or gameplay); `SFX-UI-005`, `ANL-011`. |
| Animations in/out | `ANM-UI-005-hint-in` 180 ms / `ANM-UI-005-hint-out` 140 ms; target ring `ANM-VFX-001-select`; reduced motion static outline + text. |
| Sounds | `SFX-UI-005`; music continues ducked −3 dB. |
| Back behaviour | Esc/Close closes panel and restores previous focus. |
| Edge cases | Repeated Next Tier at tier 3 wraps with small toast "Back to Tier 1"; hint never applies an action automatically; hint stays valid when player state changes? On state change, recomputes next tier from new state. |
| Accessibility | Panel readable at 150% text; target described in words ("Move the music box to slot −2 on the left side") in addition to highlight ring; no colour-only highlight. |
| Analytics | `ANL-011 hint_used {level_id, tier, context}`. |

### `SCR-SLIP-01` — Soft-slip recovery

| Field | Content |
|---|---|
| Screen ID | `SCR-SLIP-01` |
| Purpose | Explain the lossless slip, restore the snapshot and offer fair recovery. |
| Requirement IDs | REQ-005, REQ-015 |
| Preconditions | Stress accumulator reaches 60 ticks in Explore on a slip-enabled level. |
| Layout | Centered modal 960×600 px (`AST-UI-005`, L3 + warm rust accent border), icon of a tilted beam settling, title "The beam slipped — nothing is lost.", one line naming the beam and overload margin, one line "Your memories and story are safe."; buttons Try Again (primary), Undo Last Move (if history exists), Reset Level. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-036` warning icon. |
| States | Default; no-history (Undo hidden); assist offer after 3 slips on the same level appears as separate quiet card after retry, not inside the slip modal. |
| Actions | Try Again → restores snapshot, returns to Explore; Undo → pops last spatial move and returns; Reset → level start; `SFX-GP-014`, `ANL-014`. |
| Animations in/out | `ANM-UI-016-slip-in` 260 ms / `-slip-out` 180 ms; reduced motion fade only, no camera shake. |
| Sounds | `SFX-GP-013` overload creak (before modal), `SFX-GP-014` soft recovery thud; music ducks −6 dB and resumes on action. |
| Back behaviour | Esc/B = Try Again (primary recovery), never a trap. |
| Edge cases | Slip cannot fire inside Focus; rapid confirm debounced 300 ms; no ad or purchase prompt exists. |
| Accessibility | Title and reason text; icon + text; no reliance on colour; primary focus on Try Again; 150% text expands modal height. |
| Analytics | `ANL-014 slip_occurred {level_id, beam_id, overload_amount}`; `ANL-015 assist_offered` when applicable. |

### `SCR-SOLVED-01` — Level complete / afterglow

| Field | Content |
|---|---|
| Screen ID | `SCR-SOLVED-01` |
| Purpose | Clean closure: celebrate balance, show truthful results, save progress, offer Continue. |
| Requirement IDs | REQ-004, REQ-008, REQ-013, REQ-029 |
| Preconditions | Goal hold reaches 10 ticks. |
| Layout | Full-screen dimmed level with rays of dawn behind a centered 1080×700 px card (`AST-UI-005`, L3): top medallion with `AST-UI-029` check or `AST-UI-037` Attuned; title "Beam restored"; row of three stat tiles: Slips (0/1/2+), Optional echoes (n/m), Story saved (beat title / "New memory logged"); optional memory snippet; primary Continue; secondary "View Echo Log"; small "Progress saved" with disk icon. |
| Elements | `AST-UI-015`/`AST-UI-037`, `AST-UI-005`, `AST-UI-001/002`, `AST-UI-025` echo icon, `AST-UI-009` thin progress (optional echoes). |
| States | Standard Solved; Attuned earned (badge + label "Attuned — every echo heard, no slips"); Relax Solved (no slip row); chapter-end (Continue goes to chapter beat/Map); finale (Continue goes to `STB-028` then `SCR-CHOICE-01`). |
| Actions | Continue → next beat/level/Map; View Echo Log → `SCR-ECHO-LOG-01`; Back/Continue both accept after 300 ms debounce once, never double-save. `SFX-UI-001`, `SFX-UI-015`, `ANL-008`. |
| Animations in/out | `ANM-UI-015-solved-in` 420 ms; `ANM-VFX-014..015` colour steps 5–6; reduced motion static card + badge; out via story/level transition. |
| Sounds | `DM-009` payoff chord with 200 ms quiet dip before it; `MUS-*` sting; `SFX-UI-015`; haptic `HAP-003` (if enabled). |
| Back behaviour | Continue is default; Esc/Back does nothing until 300 ms, then acts as Continue. |
| Edge cases | Double Continue only advances once; if save fails, card stays and shows "Save failed — Retry" in `SCR-SYSTEM-01`; no purchase or ad exists. |
| Accessibility | Stats read as text not colour; Attuned uses icon+label; no flashing >3/s; reduced motion uses only fades/static; focus on Continue; 150% text scrolls card. |
| Analytics | `ANL-008 level_solved {level_id, slips, optional_found, optional_total, attuned, duration_ms, hints_used}`. |

### `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | One place for audio, haptics, accessibility, input preset, tutorial replay and consent. |
| Requirement IDs | REQ-016, REQ-018, REQ-019, REQ-030 |
| Preconditions | Menu or Pause. |
| Layout | Full-screen panel with left vertical tabs: Audio, Accessibility, Controls, Privacy, General; right content area 1200 px wide; bottom Reset to Defaults (secondary) and Back. |
| Elements | `AST-UI-007` toggles, `AST-UI-008` sliders, `AST-UI-006` tabs, `AST-UI-002` buttons, `AST-UI-001` Apply/Back, `AST-UI-020..026` icons. |
| States | Each control default/hover/focus/pressed/changed; slider dragging; toggles on/off; consent current state; reset confirmation. |
| Actions | Music/SFX volume 0–100%; Music/SFX/Haptics toggles; Text Scale 100/125/150%; Reduced Motion; Colourblind-safe Patterns; High Contrast Outlines; Input Preset (Keyboard/Mouse or Gamepad prompts); Replay Tutorial; Consent; Reset Defaults. Apply immediately, save; `SFX-UI-010/011`, `ANL-018`, `ANL-004` if consent changed. |
| Animations in/out | `ANM-UI-009-panel-in` 200 ms; `ANM-UI-010-toggle-on/off`, `-slider-track`, `-tab-switch`; `ANM-UI-001/002-*`; reduced motion no slide. |
| Sounds | `SFX-UI-010`, `SFX-UI-011`, `SFX-UI-012`; music volume responds live (preview note). |
| Back behaviour | Esc/Back saves and returns to caller; Reset Defaults opens `SCR-SYSTEM-01` confirm. |
| Edge cases | Text scale changes immediately; haptics toggle hides no visual feedback; language row shows "English (launch)" disabled; no ads/purchase settings exist. |
| Accessibility | All controls focusable in visual order; sliders adjustable by arrows/stick in 5% steps; toggle state has text "On/Off"; contrast of all labels ≥4.5:1. |
| Analytics | `ANL-018 setting_changed {setting_key, value_bucket}` (no personal data). |

### `SCR-ECHO-LOG-01` — Echo Log / Story Log / Echo Theatre

| Field | Content |
|---|---|
| Screen ID | `SCR-ECHO-LOG-01` |
| Purpose | Reward curiosity: show discovered shards, optional echo progress n/12, replayable story beats and viewed epilogues. |
| Requirement IDs | REQ-011, REQ-029, REQ-031 |
| Preconditions | Menu, Pause, or Solved optional-echo link. |
| Layout | Full-screen panel with three tabs: Echo Log (default), Story Log, Echo Theatre; left list of entries with icon + title + level; right detail pane with memory snippet, source object/character, optional marker and "Replay beat" button where applicable; top-right count "Optional echoes n/12"; progress bar. |
| Elements | `AST-UI-007` tabs, `AST-UI-004` list cards, `AST-UI-030..035` icons, `AST-UI-009` progress, `AST-UI-001` Replay, `AST-UI-002` Back, `AST-ECHO-001..012` optional echo illustrations. |
| States | Discovered vs undiscovered (undiscovered shows "???" and source location only, no spoiler); completed vs in-progress; zero optional found; 12/12 complete (Perfect Balance note: "All twelve echoes found — Perfect Balance is open at the finale."); story beat unseen/seen; epilogue locked/seen. |
| Actions | Select entry updates detail; Replay opens `SCR-STORY-01` in replay mode; Back returns to caller; `SFX-UI-012`, `SFX-UI-015`, `ANL-019`. |
| Animations in/out | `ANM-UI-009-panel-in` 220 ms; `ANM-UI-014-echo-list-row`; `ANM-UI-010-tab-switch`; reduced motion cross-fade. |
| Sounds | `SFX-UI-012`, `SFX-UI-015`, `MUS-002` low volume. |
| Back behaviour | Closes tab/panel to caller; Esc closes topmost. |
| Edge cases | Empty Echo Log on new profile shows friendly text "Resonate a memory shard to fill this page."; no entries reveal undiscovered spoilers; changes during play update when reopened. |
| Accessibility | Lists keyboard/gamepad navigable; icons plus labels; optional progress has numeric text; no colour-only distinction. |
| Analytics | `ANL-019 echo_log_opened {tab, optional_found}`. |

### `SCR-CHOICE-01` — Final choice

| Field | Content |
|---|---|
| Screen ID | `SCR-CHOICE-01` |
| Purpose | Present three ending choices with dignity, context and exact Perfect Balance requirement. |
| Requirement IDs | REQ-012, REQ-015 |
| Preconditions | `LVL-04-06` Solved and `STB-028` dismissed. |
| Layout | Full-screen dawn chamber backdrop; title "What should Aetheria carry?"; three vertical cards 520×640 px side by side (`AST-UI-014`), each with icon, ending title, two-line description, cost/benefit honest line, and Select button; bottom-left "Optional echoes found: n/12"; Confirm button enabled only after selection; Back/Cancel copy "Step back and look for more echoes" when choice not confirmed. |
| Elements | `AST-UI-014` choice cards (selected/disabled states), `AST-UI-001` Confirm, `AST-UI-002` Cancel, icons `AST-UI-044` (balance), `AST-UI-030` (keep), `AST-UI-032` (release), `AST-UI-035` (echo). |
| States | No selection; selected; `ENDING-03` locked if optionalFound<12 with label "Need X more optional memories — see Echo Log"; confirm pending; post-game revisit. |
| Actions | Select card updates detail; Confirm opens `SCR-SYSTEM-01` "This choice will be remembered. Confirm?" then commits; Cancel returns to Map with no state change (only if unconfirmed). `SFX-UI-007`, `SFX-UI-017`, `ANL-020`. |
| Animations in/out | `ANM-UI-007-choice-in` 320 ms, `ANM-UI-007-choice-select`, `ANM-UI-007-choice-confirm`; `ANM-UI-019-epilogue-card-in`; reduced motion fade/no card tilt. |
| Sounds | `MUS-010` finale theme under; `SFX-UI-007`, `SFX-017`; haptic `HAP-003` on confirm only if enabled. |
| Back behaviour | Esc/Cancel returns to `SCR-MAP-01` if unconfirmed; while confirmation popup open, closes popup first. |
| Edge cases | Selecting a locked card shows exact missing count and does not select; double Confirm debounced and idempotent; no moral score or "best ending" label. |
| Accessibility | Cards fully keyboard/gamepad navigable with focus ring; locked state has lock icon + text; no colour-only selection; 150% text cards expand/scroll and keep Confirm visible. |
| Analytics | `ANL-020 ending_chosen {ending_id, optional_found, attempts_finale}` only after confirm. |

### `SCR-EPILOGUE-01` — Epilogue

| Field | Content |
|---|---|
| Screen ID | `SCR-EPILOGUE-01` |
| Purpose | Deliver the chosen ending's two-line resolution and final art, then return to credits or menu. |
| Requirement IDs | REQ-012, REQ-031 |
| Preconditions | Confirmed choice on `SCR-CHOICE-01`. |
| Layout | Full-screen variant illustration `AST-EPI-001..003` with dawn sky; bottom-third letterbox text panel with ending title, two lines, and buttons Continue to Credits (primary) / Return to Menu (secondary). |
| Elements | `AST-EPI-001..003`, `AST-UI-006` story frame, `AST-UI-001/002`. |
| States | Fade in; text visible; saved; replay mode (from Echo Theatre; no overwrite of endingChosen unless confirmed from the finale). |
| Actions | Advance reveals text; Continue → `SCR-CREDITS-01`; Return → `SCR-MENU-01`. `SFX-UI-017`, `ANL-020` already fired, `ANL-017` for epilogue beat. |
| Animations in/out | `ANM-UI-019-epilogue-card-in` 700 ms; ambient dawn `ANM-BG-C4-FAR-LOOP`; reduced motion static fade. |
| Sounds | `MUS-011` epilogue bed, soft chord; no jarring sound. |
| Back behaviour | Back/Return to Menu after text visible; does not undo choice. |
| Edge cases | Epilogue viewed in replay never changes `endingChosen`; save writes seen flag. |
| Accessibility | Ending text has speaker-less large body text; contrast ≥4.5:1; no colour-only ending distinction (title + icon); reduced motion static. |
| Analytics | `ANL-017` epilogue beat. |

### `SCR-CREDITS-01` — Credits and licences

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Attribution and closure; scrollable credits, licence names and Thanks line. |
| Requirement IDs | REQ-015, REQ-028 |
| Preconditions | Epilogue or Menu. |
| Layout | Centered scroll column 1100 px; title "Balance Beam — The Weight of Memories"; sections: Team, Cast voices (wordless), Music, Art, Fonts (with licences), Tools, Thank You; bottom Back button always visible. |
| Elements | Text keys, `AST-UI-002` Back, `AST-UI-005` panel. |
| States | Scrolling; end reached; loading licences error (non-blocking, text fallback). |
| Actions | Scroll with mouse wheel/arrows/stick; Back returns to caller; no external URLs launched automatically. `SFX-UI-002`. |
| Animations in/out | `ANM-UI-019-credits-roll` 18 s loop; reduced motion static scroll with manual control only. |
| Sounds | `MUS-012` credits theme loop; `SFX-UI-002`. |
| Back behaviour | Esc closes to caller at any scroll position. |
| Edge cases | Missing licence entry is a content defect caught by validator; no external links or trackers. |
| Accessibility | Scrollable by keyboard/gamepad; text selectable/readable; no auto-scroll when reduced motion is on; 150% text wraps. |
| Analytics | `ANL-018` not applicable; no new event. |

### `SCR-SYSTEM-01` — Confirmation, offline and error dialogs

| Field | Content |
|---|---|
| Screen ID | `SCR-SYSTEM-01` |
| Purpose | Standard modal for destructive confirmations, save-recovery notices and friendly errors. |
| Requirement IDs | REQ-014, REQ-015 |
| Preconditions | Unsaved leave/quit, reset defaults, final confirm, save recovery, invalid content or offline notice. |
| Layout | Centered modal 840×460 px (`AST-UI-005`, L3) with icon, title, 1–2 lines of plain language, primary/secondary buttons; error codes never shown. |
| Elements | `AST-UI-005`, `AST-UI-001/002`, `AST-UI-036` warning icon, `AST-UI-027` close. |
| States | Confirm Leave; Confirm Quit; Reset Defaults; Save Recovery (Continue with backup); Error Retry; Offline notice (Continue offline). |
| Actions | Confirm/Cancel per context; Retry; Continue offline. `SFX-UI-001/002/014`. |
| Animations in/out | `ANM-UI-009-popup-in/out` 180/140 ms; reduced motion fade. |
| Sounds | `SFX-UI-001`, `SFX-UI-002`. |
| Back behaviour | Esc = Cancel/default safe option; for Save Recovery, Continue is the only action. |
| Edge cases | Rapid confirm debounce 300 ms; focus trapped inside modal until dismissed; no raw exception text; error detail saved to sanitized local log. |
| Accessibility | Focus starts on safest action (Cancel/Stay); labels + icon; screen-reader dialog role; 150% text expands modal. |
| Analytics | `ANL-021 error_logged {error_key, screen_id}` with no PII/paths. |

## 3. Visual identity and 2.5D look application

The game's five reference adjectives, six reference images, shape/material language and depth-token values are owned by `art-assets.md` §1 and §3. UI applies those tokens consistently: **light from top-left at 45°**, **4 px dark outline** (`#1A1C22` at 85% opacity), **top-left lit bevel and bottom-right shaded bevel**, **soft drop shadow** offset `6 px right / 8 px down`, blur `12 px`, opacity 35%, colour `#0E1620`, and **2–4 visual layers** (shadow, body, highlight, inner detail). No final UI element is a flat unshaded rectangle.

| Elevation | Token | Use | Bevel / extrusion | Border | Shadow offset / blur / opacity | Layers |
|---|---|---|---|---|---|---|
| L0 | `ELEV-0` | World backdrop, parallax layers | 0 px | None | None | Per art contract (3 background layers + 1 foreground) |
| L1 | `ELEV-1` | Cards, list rows, HUD chips, level nodes | 6 px | 3 px `#1A1C22` | 4 px / 6 px, 8 px blur, 25% | 3: shadow, body gradient, top-left highlight |
| L2 | `ELEV-2` | HUD panels, hint panel, settings tabs, pause sidebar | 8 px | 4 px `#1A1C22` | 6 px / 8 px, 12 px blur, 35% | 4: + inner border highlight |
| L3 | `ELEV-3` | Modals, story card, choice cards, slip/solved/epilogue cards | 12 px | 5 px `#1A1C22` | 10 px / 14 px, 20 px blur, 45% | 4: + outer rim light and deeper bottom lip |

Interactive elements use raised-by-bevel depth: hover lifts 2 px and brightens highlight by 8%; press translates down by bevel height within 70 ms, dims highlight 10% and shrinks shadow by half; release springs back 120–220 ms with ≤2 px overshoot. Focus adds a 4 px `#8EC5FF` outer ring plus a 2 px inner `#F7EFE2` ring (double ring is non-colour-depth cue). Disabled desaturates 50% and shows a small lock/disabled icon in addition to reduced contrast.

## 4. Colour tokens

| Token | Hex | Use | Contrast check |
|---|---|---|---|
| `COL-BG-DEEP` | `#17263A` | Deep twilight background, story letterbox, text on light chips | Text `#F7EFE2` = 13.38:1; `#17263A` on brass = 5.87:1 |
| `COL-BG-MID` | `#22384A` | Mid background gradients, dimmed overlays | Decorative only; text not placed directly. |
| `COL-SURFACE` | `#26384B` | Panel/card body (default) | `#F7EFE2` = 10.52:1; `#C7D0D6` = 7.67:1; `#A8B5BF` = 5.73:1 |
| `COL-SURFACE-HI` | `#31485C` | Elevated/selected panel body | `#F7EFE2` = 8.32:1 |
| `COL-BRASS` | `#C9984A` | Primary buttons, icon fills, meter arc | `#17263A` text/icon = 5.87:1; hover `#E0B463`; pressed `#9E7432` |
| `COL-BRASS-HI` | `#F1CE7A` | Highlights, selected tabs, Attuned accent | `#17263A` = 10.07:1 |
| `COL-TEAL` | `#3F6C73` | Secondary buttons, calm accents | `#F7EFE2` = 5.11:1; `#FFFFFF` = 5.83:1 |
| `COL-CREAM` | `#F2E8D5` | Light story cards, epilogue card body | `#17263A` = 12.57:1 |
| `COL-TEXT` | `#F7EFE2` | Primary text on dark surfaces | See surfaces above ≥7.6:1 |
| `COL-TEXT-2` | `#C7D0D6` | Secondary text on dark surfaces | 7.67:1 on `#26384B` |
| `COL-TEXT-3` | `#A8B5BF` | Tertiary/meta text on dark surfaces | 5.73:1 on `#26384B` |
| `COL-SUCCESS` | `#6BCB8B` | Balanced/valid | `#17263A` = 7.67:1; paired with check icon |
| `COL-WARNING` | `#E8B45C` | Stress warning, valid-but-risky | `#17263A` = 8.08:1; paired with triangle icon |
| `COL-DANGER` | `#D96B5B` | Overload, invalid, destructive confirm | `#17263A` on danger = 4.51:1; white text not used; paired with cross/warning icon |
| `COL-DISABLED` | `#6B7885` | Disabled fill | `#17263A` on disabled = 3.38:1 (non-essential); always paired with disabled icon/text |
| `COL-FOCUS` | `#8EC5FF` | Focus ring, interactive highlight | `#17263A` = 8.42:1; 4 px ring + 2 px cream ring |
| `COL-SELECTED` | `#FFD36A` | Selected slot/reward step highlight | `#17263A` = 10.75:1; paired with raised outline and check |
| `COL-BURDEN` | `#6F55A3` | Burden shard fill/badge | `#FFFFFF` on burden = 5.99:1; paired with upward double-chevron icon and dotted pattern |
| `COL-RADIANT` | `#FFD36A` | Radiant shard fill/badge | `#17263A` = 10.75:1; paired with sun-teardrop icon and solid ring |
| `COL-RELEASE` | `#7ED6C2` | Release shard fill/badge | `#17263A` = 8.94:1; paired with open-ring icon and diagonal hatch |
| `COL-LIVING` | `#F2A6A0` | Living-weight anchor/tag | `#17263A` = 7.81:1; paired with person icon and scalloped edge |

Colourblind-safe pattern backup (owned by `accessibility-localization.md`): Burden = violet + upward double chevron + dotted band; Radiant = gold + sun-teardrop + solid ring; Release = mint + open ring + diagonal hatch; Living = coral + person icon + scalloped outline; Balanced = green + check + solid arc; Overload = rust + cross-triangle + dashed arc. No gameplay state relies on hue alone.

## 5. Typography

| Role | Family (licence) | Fallback | Size / line height at 1080p | Weight / notes |
|---|---|---|---|---|
| Display / titles | **Fraunces** (SIL Open Font License 1.1; source-only, verify licence file before download) | Georgia, serif | 56 / 64 px (screen titles), 72 / 80 px (logo wordmark uses `AST-LOGO-001` art) | 600; soft-serif warmth; no outline; 30% extra width allowance. |
| Heading | Fraunces | Georgia, serif | 36 / 44 px | 600 |
| Subheading | Atkinson Hyperlegible (SIL OFL 1.1; verify) | Segoe UI, Arial, sans-serif | 28 / 36 px | 700 |
| Body | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 24 / 32 px; 150% mode 36 / 48 px | 400; max line length 70 characters; no text baked into images. |
| Caption / meta | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 20 / 28 px; never below 20 px at 1080p | 400 |
| Button label | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 26 / 34 px | 700; uppercase only for single-word verbs, not sentences. |
| Number / torque readout | Atkinson Hyperlegible | Segoe UI, Arial, sans-serif | 32 / 40 px tabular figures | 700; always includes sign and unit (`+4.0 st`, `−2.5 st·sp`). |

No text is baked into images except the approved `AST-LOGO-001` wordmark, which also has a text alternative. Number formatting uses ASCII minus `−` for negative mass in HUD and explicit unit labels; story and stats use localized number formatting. Text expansion allowance: 35% width for body/buttons; layouts tested with pseudo-localization.

## 6. Layout and resolution

- **Reference resolution:** 1920×1080 landscape, CanvasScaler `Scale With Screen Size`, match width/height 0.5, reference pixels per unit 100.
- **Safe area:** 64 px outer margin on all sides; popups max 1200 px wide; story card max 1200 px; HUD elements anchored to corners inside safe area; no critical element within 96 px bottom-centre where OS overlays/toasts can appear.
- **Supported aspect ratios:** 16:9 (1920×1080, 1280×720, 2560×1440, 3840×2160), 16:10 (1920×1200), 21:9 (2560×1080, 3440×1440). Layout is anchored, not stretched; extra width extends background layers, never HUD spacing beyond fixed panel widths.
- **Spacing scale:** 8 px base; tokens 8/16/24/32/48/64. Panel padding 32 px (L2), 48 px (L3); button padding 24 px horizontal, 18 px vertical; minimum gap between adjacent interactive elements 16 px.
- **Hit targets:** all interactive elements ≥48×48 px at 1080p (most 56–72 px tall); node medallions 96×96 px with 112 px spacing.
- **Safe layout matrix (tested in `TC-UI-003`):**

| Device/resolution | Aspect | Expected layout result |
|---|---|---|
| 1280×720 | 16:9 | All screens scale cleanly; body text ≥16 px effective; no overlap. |
| 1920×1080 | 16:9 | Reference; all HUD and popup layouts pixel-matched. |
| 2560×1440 | 16:9 | Crisp 2×-scaled UI; no oversized margins. |
| 1920×1200 | 16:10 | Extra vertical space extends sky/background; bottom HUD stays inside safe area. |
| 2560×1080 | 21:9 | Extra horizontal width extends world/background; popups remain centered max width; HUD anchored to 64 px safe margins. |
| 3440×1440 | 21:9 | Same as 21:9 rule; UI scale unchanged; no stretched sprites. |

## 7. Components

All components use elevation tokens from `art-assets.md` §3 and animations/sounds from `animation-audio.md`. Sizes are at 1920×1080 reference.

| Component | ID / asset | Dimensions | States | Animation IDs | Sound IDs | Notes |
|---|---|---|---|---|---|---|
| Primary button | `AST-UI-001` | Min 280×72 px (icon variant 72×72), radius 16 px, bevel 8 px, L2 | Default, hover, focus, pressed, disabled, success | `ANM-UI-001-idle/hover/focus/pressed/disabled/success/released` | `SFX-UI-001` | Label cream on brass `#C9984A` with deep text `#17263A`? **Rule:** primary uses brass fill with `#17263A` label (5.87:1) and cream inner highlight; press translates 8 px down. |
| Secondary button | `AST-UI-002` | Min 240×64 px, bevel 6 px, L1 | Default, hover, focus, pressed, disabled, success | `ANM-UI-002-idle/hover/focus/pressed/disabled/success` | `SFX-UI-002` | Teal `#3F6C73` fill with cream `#F7EFE2` text (4.79:1). |
| Icon button | `AST-UI-003` | 64×64 px (hit 72×72), bevel 6 px, L1 | Default, hover, focus, pressed, disabled | `ANM-UI-003-idle/hover/focus/pressed/disabled` | `SFX-UI-001/002` | 32 px icon inside; tooltip on hover/focus; label in accessibility tree. |
| Toggle | `AST-UI-007` | 88×44 px track, 36 px knob, bevel 4 px | Off, on, hover, focus, disabled | `ANM-UI-010-toggle-on/off` | `SFX-UI-010` | Knob has check/cross icon; state text "On/Off" beside it. |
| Slider | `AST-UI-008` | Track 360×16 px, thumb 40×40 px | Default, hover, focus, dragging, disabled | `ANM-UI-010-slider-track` | `SFX-UI-011` per 5% step | Steps 5%; value read aloud "Music volume 60 percent". |
| Tab | `AST-UI-006` | 220×64 px tab, bevel 6 px | Default, hover, focus, selected, disabled | `ANM-UI-010-tab-switch` | `SFX-UI-012` | Selected tab raised 4 px with `COL-SELECTED` underline + icon. |
| Card / list row | `AST-UI-004` | 480×96 px min, bevel 6 px, L1 | Default, hover, focus, selected, disabled, completed | `ANM-UI-004-card-in/card-out/card-select`, `ANM-UI-014-echo-list-row` | `SFX-UI-004` | Used for level detail, Echo Log rows, object list. |
| Modal / popup frame | `AST-UI-005` | 960 px default width, 9-slice border 64 px, bevel 12 px, L3 | Closed, open, confirm, error | `ANM-UI-009-popup-in/out` | `SFX-UI-002` | All modals use same frame; Elevation L3; close icon top-right 56×56. |
| Toast | `AST-UI-005` toast variant | 560×72 px, L3 | Info, success, warning | `ANM-UI-017-toast-in/out` | `SFX-UI-004` | Auto-dismiss 3 s (5 s if reduced motion? No: static 4 s), accessible announcement, never blocks input. |
| Progress bar | `AST-UI-009` | 360×20 px track, 20 px fill | Empty, partial, full | `ANM-UI-014-reward-count` | `SFX-UI-011` | Numeric label always present; gamepad-safe. |
| Torque meter | `AST-UI-009` center variant | 480×64 px arc + numeric strip | Balanced, tilt-left, tilt-right, warning, overload | `ANM-UI-008-stress-warning/overload`, `ANM-GP-007-beam-tilt` | `SFX-GP-007-*`, `SFX-UI-009` | Shows numeric net torque and balance margin; balanced state has check icon + text "Balanced". |
| Stress dial | `AST-UI-010` | 120×120 px dial | Safe, warning, overload | `ANM-UI-008-stress-warning/overload` | `SFX-UI-009` | Numeric margin and icon; only in Focus view on slip-enabled levels. |
| Signed-mass chip | `AST-UI-011` | 120×40 px chip | Positive, zero, negative, unrevealed, released, living | `ANM-UI-014-reward-count` | `SFX-GP-008` when value changes | Shows sign, value, unit and shard icon; pattern backup. |
| Memory Card | `AST-UI-012` | 720×220 px, bevel 8 px, L2 | Revealed, story-skip state, optional echo | `ANM-UI-004-card-in/out` | `SFX-MEM-002` | One-line memory, shard type icon + delta, "Skip" always available. |
| Hint panel | `AST-UI-013` | 560×600 px, L2 | Tier 1/2/3, no-hint, unavailable | `ANM-UI-005-hint-in/out` | `SFX-UI-005` | See `SCR-HINT-01`. |
| Choice card | `AST-UI-014` | 520×640 px, L3, bevel 10 px | Default, hover, focus, selected, locked, confirming | `ANM-UI-007-choice-in/select/confirm` | `SFX-UI-007` | No "best" label; locked shows requirement. |
| Level node | `AST-UI-015` | 96×96 px medallion + 180 px label | Locked, available, current, completed, attuned | `ANM-UI-011-node-idle/locked/unlock/avatar-move` | `SFX-UI-014` locked, `SFX-UI-001` select | Lock icon + text; Attuned ring + badge. |
| Story frame | `AST-UI-006` story variant | 1200×180 px, L2 | Fade-in, line1, line2, closing | `ANM-UI-006-story-in/out/advance` | `SFX-UI-006` | Speaker name + two lines; skip always visible. |
| Confirmation dialog | `SCR-SYSTEM-01` | 840×460 px, L3 | Default, destructive, recovery | `ANM-UI-009-popup-in/out` | `SFX-UI-001/002` | Default focus on safe option. |
| Consent toggle/panel | `AST-UI-007` + `SCR-CONSENT-01` | Equal 320×72 px buttons | Granted, declined, reopened | `ANM-UI-009-popup-in/out`, `ANM-UI-010-toggle-on/off` | `SFX-UI-016` | Accept and Decline equal size/visual weight. |
| Tutorial hand/ring | `AST-UI-041`, `AST-UI-042` | 96×96 px hand, 128 px ring | Idle pulse, tap, drag path, wrong-input nudge | `ANM-UI-018-focus-ring-loop`, `ANM-UI-018-tutorial-nudge` | `SFX-UI-005` | Never obscures target; reduced-motion static ring + text. |

## 8. UI, icon and asset inventory summary

Full asset contracts (`AST-*`), sizes, pivots, import settings, atlases, source/licence and acceptance checks live in `art-assets.md` and `assets/asset-register.csv`; every output has a standalone prompt in `asset-engine.md`. UI-referenced base assets:

| Asset ID | Name | Type | Size / format | States / variants | Notes |
|---|---|---|---|---|---|
| `AST-UI-001` | Primary button | 9-slice UI sprite | 512×192 px PNG, 9-slice border 48 px, transparent | default, hover, focus, pressed, disabled, success | Brass, L2 bevel 8 px. |
| `AST-UI-002` | Secondary button | 9-slice UI sprite | 512×192 px PNG, border 48 px | default, hover, focus, pressed, disabled, success | Teal, L1 bevel 6 px. |
| `AST-UI-003` | Icon button | 9-slice UI sprite | 256×256 px PNG, border 40 px | default, hover, focus, pressed, disabled | 64 px base. |
| `AST-UI-004` | Card / list row | 9-slice UI sprite | 768×192 px PNG, border 40 px | default, hover, focus, selected, disabled, completed | L1 bevel 6 px. |
| `AST-UI-005` | Modal / panel frame | 9-slice UI sprite | 1024×1024 px PNG, border 64 px | panel, modal, toast, slip-accent, solved-accent | L2/L3 variants. |
| `AST-UI-006` | Tab / story frame | 9-slice UI sprite | 512×192 px PNG, border 40 px | tab default/hover/focus/selected/disabled; story frame | Shared metallic frame kit. |
| `AST-UI-007` | Toggle | 2-layer sprite | 176×88 px PNG | off, on, hover, focus, disabled | Knob included. |
| `AST-UI-008` | Slider | 2-layer sprite | 720×80 px PNG | track, thumb default/hover/focus/dragging/disabled | 5% steps. |
| `AST-UI-009` | Progress / torque meter | 2D sprite + arc | 480×64 px + 360×20 px PNG | progress empty/partial/full; torque balanced/left/right/warning/overload | Numeric label separate. |
| `AST-UI-010` | Stress dial | 2D sprite | 240×240 px PNG | safe, warning, overload | Icons + numeric label. |
| `AST-UI-011` | Signed-mass chip | 9-slice sprite | 240×80 px PNG | positive, zero, negative, unrevealed, released, living | Pattern + icon. |
| `AST-UI-012` | Memory Card | 9-slice frame | 720×220 px PNG | revealed, optional, skipped | L2. |
| `AST-UI-013` | Hint panel | 9-slice frame | 560×600 px PNG | tier1, tier2, tier3, unavailable | L2. |
| `AST-UI-014` | Choice card | 9-slice frame | 520×640 px PNG | default, hover, focus, selected, locked, confirming | L3. |
| `AST-UI-015` | Level node medallion | 2D sprite | 192×192 px PNG | locked, available, current, completed, attuned | 96 px display. |
| `AST-UI-020..026` | Icon set A | 2D icons | 64×64 px PNG each, white/brass alpha | hint, undo, reset, pause, settings, echo-log, story-log | Individual prompts in asset-engine. |
| `AST-UI-027..040` | Icon set B | 2D icons | 64×64 px PNG each | close, lock, check, burden, radiant, release, pivot, living, optional-echo, warning, attuned, focus, bell, input prompts sheet | Pattern/icon backup. |
| `AST-UI-041`, `AST-UI-042` | Tutorial hand, highlight ring | 2D sprite | 192×192 px PNG | idle, tap, drag; ring, cross | Reduced-motion static. |
| `AST-UI-045` | Slot marker | 2D sprite | 128×128 px PNG | empty, valid, invalid, locked | Shape differences. |

## 9. Unity scene and prefab plan

- **Scenes:** `Boot` (splash/loading + persistent services), `MainMenu` (menu, consent, settings, echo log, credits), `Map` (chapter map), `Gameplay` (level scene + HUD + overlays). Additive UI scene `UIRoot` loaded once at boot; gameplay levels load additively into `Gameplay` from Addressables/Resources; unload on return to Map.
- **Canvas structure:** `UIRoot` contains `Canvas_ScreenSpaceOverlay` for HUD/menus (sorting order 100), `Canvas_Modal` (200), `Canvas_System` (300), and a `SafeArea` RectTransform with 64 px anchors; world-space Canvas only for in-world mass chips/level labels (sorting order 20). `CanvasScaler`: ScaleWithScreenSize 1920×1080, match 0.5.
- **Sorting layers (back to front):** `BG_FAR` (order −300, parallax 0.15), `BG_MID` (−200, 0.35), `BG_NEAR` (−100, 0.7), `World_Back` (0), `World_Gameplay` (10), `World_FX` (30), `FG` (50, parallax 1.15), `HUD_World` (60), `UI_Screen` (100), `UI_Modal` (200), `UI_System` (300). Every background/foreground layer has an ambient `ANM-BG-*` loop owned by `animation-audio.md`.
- **Prefabs:** `PF_HUD`, `PF_TorqueMeter`, `PF_StressDial`, `PF_MemoryCard`, `PF_HintPanel`, `PF_PausePanel`, `PF_StoryOverlay`, `PF_SlipModal`, `PF_SolvedCard`, `PF_SettingsPanel`, `PF_EchoLogPanel`, `PF_ChoiceScreen`, `PF_SystemModal`, `PF_LevelNode`, `PF_Beam`, `PF_SlotMarker`, `PF_ObjectToken`, `PF_LivingToken`, `PF_LensPost`, `PF_TrustBell`, `PF_Cage`, `PF_Bridge`, `PF_TutorialHand`, `PF_Toast`. Owners: UI developer for `PF_UI*`/HUD; gameplay developer for world prefabs; technical artist for VFX prefabs.
- **Navigation stack:** UI manager maintains a stack of modal IDs; `Back` pops top modal before parent; gameplay HUD never holds focus while a modal is open; focus is restored to the invoking control; all selectable controls use explicit navigation.
- **Pooling/unload:** VFX and object tokens pooled per level (64 actors); chapter backgrounds unloaded on scene change; audio clips unload per chapter with 2-clip pre-roll for the next chapter.
- **Folder structure:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Tests}`, `Assets/Prefabs/{UI,Gameplay,VFX}`, `Assets/Scenes`, `Assets/Art/{UI,Characters,Objects,Backgrounds,Restoration,VFX,Store}`, `Assets/Audio/{Music,SFX,UI,Live,Characters}`, `Assets/Data/{Levels,Story,Localization,Config}`, `Assets/Resources/` only for boot-critical; `Assets/Addressables/` for chapter bundles; `Assets/ThirdParty/`; `Assets/Tests/{EditMode,PlayMode}`.

## 10. UI acceptance criteria

- [x] Every screen, popup and overlay has an ID, layout, elements, states, actions, back behaviour and edge cases (17 screens).
- [x] Every interactive element references an asset ID or typography token; components have full state sets and focus states.
- [x] 2.5D look tokens are applied through elevation levels; no final UI element is specified as a flat unshaded rectangle.
- [x] Every background/foreground/character/button state references real `ANM-*` IDs defined in `animation-audio.md`.
- [x] Reward colour-combo steps are wired through `reward-map.md` and `ANM-VFX-010..015` (see `animation-audio.md`).
- [x] Layout matrix covers 6 resolutions/aspects; keyboard/gamepad focus order and 150% text rules exist; testing is `HOLD` until build.
- [x] No colour-only information; photosensitivity limits referenced; all sound/animation/analytics IDs resolve in the package.
- [x] First-launch overlay is only optional consent; no ads, purchases, shop or IAP UI exists.
- [x] Back, 300 ms debounce, focus loss and pause rules are specified and mapped to tests `TC-UI-*`.
