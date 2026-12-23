# Accessibility and Localization — Measurable Rules

Owner of the measurable accessibility and localization requirements for **Balance Beam: The Weight of Memories**. WCAG 2.2 AA is the UI/web benchmark; Windows desktop accessibility guidance and platform conventions are used where applicable. UI layout follows this file; audio/animation substitutes are specified in `animation-audio.md`; ethics rule 13 in `references/ethics.md` requires accessibility as part of the audit (`EQ-19`).

## 1. Accessibility requirements and measurements

| Area | Requirement | Measurement / acceptance |
|---|---|---|
| Colour and contrast | Normal text **≥4.5:1**; large text (≥28 px bold / ≥36 px regular) and essential UI/gameplay indicators **≥3:1**; colour is never the only signal. | Contrast audit on every token pair below passes; screenshot/in-engine sampler confirms rendered UI at 100% and 150% text. |
| Colourblind modes | A colourblind-safe pattern/icon backup exists for every colour-coded gameplay element; a `Colourblind Patterns` toggle strengthens patterns and outlines. | Review in protanopia, deuteranopia and tritanopia simulation: all beam, shard, stress, slot, node and link states remain distinguishable by icon + pattern + text; no gameplay state relies on hue alone. |
| Sound-off play | The whole game (tutorial, 24 puzzles, story, choice, epilogues, settings) is completable with audio muted. | Full sound-off playthrough test `TC-A11Y-003`; every critical audio cue has a visual/text/icon substitute in `animation-audio.md`; no puzzle solution depends on sound. |
| Reduced motion | A `Reduced Motion` toggle removes screen shake, camera zoom/bounce, slow-motion, parallax/ambient drift, particles, button bounce/translate, card rise and environment sweeps; replaces them with instant swaps or 80–120 ms cross-fades plus colour, outline, icon, text and sound. | Compare every `ANM-*` row in `animation-audio.md` with mode on; no disallowed motion; full level solved and story/choice screen completed in reduced motion (`TC-A11Y-006`). |
| Text size | `Text Scale` setting at **100% / 125% / 150%** of body size (24 px → 30 px → 36 px at 1080p); UI layout reflows without clipping or losing actions. | Layout test at all three scales on 6-resolution matrix; no clipped labels, no hidden buttons, no overlap (`TC-A11Y-002`). |
| Screen reader and semantics | Every interactive element has a label, role and state; focus changes and beam/mass/goal state changes are announced. | Windows OS speech bridge (platform text-to-speech behind an interface) reads focused labels and live announcements; an on-screen high-contrast text readout mirrors announcements; pass on menu, gameplay, settings and consent (`TC-A11Y-005`; bridge validation in OQ-011). |
| Keyboard and navigation | Complete game and all menus/overlays playable with keyboard only, and with gamepad only; visible focus, logical tab order, no focus trap; focus is restored when popups close. | Full menu, tutorial, a level, settings, consent and choice completed with keyboard only and with gamepad only (`TC-A11Y-005`, `TC-PLAT-001`). |
| Touch targets and pointing | Minimum **48×48 px** interactive target at 1920×1080 for mouse/gamepad focus, ≥16 px gap; no action requires pixel-precise dragging (slot snapping radius 0.45 sp and keyboard/gamepad alternatives exist). | Measure every interactive bound in prefab/layout; gamepad/keyboard-only pass; no precision-only interaction. Touch/phone one-hand play is `N/A — no touch/mobile launch platform (ASM-002)`. |
| Haptics toggle | Independent `Haptics` toggle, default **Off**; haptics are never the only feedback. | Toggle test: haptics on/off changes only haptic output; visual/audio feedback unchanged; all critical feedback remains with haptics off. |
| High contrast | `High Contrast Outlines` adds 6 px `#F7EFE2` silhouette outline with 2 px `#17263A` outer ring to gameplay objects, characters, slots and interactive UI, and raises dim UI text to `#F7EFE2`. | Visual check in bright and low-light rooms; all gameplay objects readable in high-contrast mode; no essential information lost. |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; glow confined to affected element; no strobing. | Frame-by-frame review of all `ANM-VFX-*`, `ANM-UI-015-solved-in`, world restorations and screen transitions; luminance-pulse count ≤2 per event; `TC-A11Y-006`. |
| Captions and text alternatives | All story and dialogue is on-screen text; every meaningful non-story audio cue has a visual/text/icon equivalent; no meaning is carried only by sound. | Story beats are captions themselves; SFX table in `animation-audio.md` lists a sound-off substitute for every base SFX; audio cue review pass. |
| Accessible tutorial | Tutorial uses short prompts, one idea at a time, no timer, skippable and replayable, and is verified in standard, sound-off, reduced-motion, 150% text and keyboard/gamepad modes. | `TC-GP-013`, `TC-GP-014`, `TC-A11Y-004`; prompts have visual/icons and text, never audio-only. |
| Pause and exit | Player can pause or leave at any time without losing major progress; focus loss auto-pauses; leaving mid-puzzle confirms and preserves Echo Log/story. | `TC-UI-002`; `TC-GP-018`; pause/popup focus tests; no forced timer. |
| Control remapping | Keyboard and gamepad share intent layer; input preset selection is available; full remapping is pending OQ-009. | At minimum both input devices work without remapping; if OQ-009 resolves to full remap, add remap UI and test before UI lock. |
| Motion comfort / camera | Camera focus zoom is 6% max and ≤320 ms; no head-bob, no FOV motion, no rotational camera; reduced motion disables zoom and parallax. | Visual review and `TC-A11Y-006`; no motion-only cues. |

## 2. Verified colour tokens and contrast

Token values are owned by `screens-and-ui.md` §4. Measured ratios below were computed with the WCAG relative-luminance formula on 2026-12-23; the final in-engine sampler must re-verify rendered text at 100% and 150%.

| Foreground token (hex) | Background token (hex) | Ratio | Required | Result |
|---|---|---|---|---|
| `COL-TEXT` `#F7EFE2` | `COL-SURFACE` `#26384B` | **10.52:1** | ≥4.5 normal text | PASS |
| `COL-TEXT-2` `#C7D0D6` | `COL-SURFACE` `#26384B` | **7.67:1** | ≥4.5 normal text | PASS |
| `COL-TEXT-3` `#A8B5BF` | `COL-SURFACE` `#26384B` | **5.73:1** | ≥4.5 normal text | PASS |
| `COL-TEXT` `#F7EFE2` | `COL-SURFACE-HI` `#31485C` | **8.32:1** | ≥4.5 normal text | PASS |
| `COL-TEXT` `#F7EFE2` | `COL-BG-DEEP` `#17263A` | **13.38:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-BRASS` `#C9984A` (primary button label) | **5.87:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-BRASS-HI` `#F1CE7A` | **10.07:1** | ≥4.5 normal text | PASS |
| `COL-TEXT` `#F7EFE2` | `COL-TEAL` `#3F6C73` (secondary button label) | **5.11:1** | ≥4.5 normal text | PASS |
| `COL-CREAM` `#F2E8D5` | `COL-SURFACE` `#26384B` | **9.88:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-CREAM` `#F2E8D5` (Memory Card text) | **12.57:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-SUCCESS` `#6BCB8B` | **7.67:1** | ≥3 essential UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-WARNING` `#E8B45C` | **8.08:1** | ≥3 essential UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-DANGER` `#D96B5B` | **4.51:1** | ≥4.5 normal text / ≥3 essential UI | PASS (icons/labels also present) |
| `COL-BG-DEEP` `#17263A` | `COL-FOCUS` `#8EC5FF` | **8.42:1** | ≥3 non-text UI, ≥4.5 text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-SELECTED` `#FFD36A` (Radiant label/icon) | **10.75:1** | ≥4.5 text | PASS |
| `#FFFFFF` | `COL-BURDEN` `#6F55A3` (Burden chip label) | **5.99:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-RELEASE` `#7ED6C2` (Release chip label) | **8.94:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-LIVING` `#F2A6A0` (Living chip label) | **7.81:1** | ≥4.5 normal text | PASS |
| `COL-BG-DEEP` `#17263A` | `COL-DISABLED` `#6B7885` (disabled non-essential, paired with lock glyph/text) | **3.38:1** | non-essential disabled state, paired with icon/text | PASS with non-colour cues |

Colourblind pattern backup table (also in `screens-and-ui.md` §4):

| Gameplay meaning | Colour token | Pattern / band | Icon / shape | Text label |
|---|---|---|---|---|
| Burden shard / heavy | `#6F55A3` violet | Dotted band | Upward double chevron (`AST-UI-030`) | "Burden +X.X st" |
| Radiant shard / lift | `#FFD36A` gold | Solid ring | Sun-teardrop (`AST-UI-031`) | "Radiant −X.X st" |
| Release shard / zero | `#7ED6C2` mint | Diagonal hatch | Open ring with bar (`AST-UI-032`) | "Released 0.0 st" |
| Living weight | `#F2A6A0` coral | Scalloped edge | Person silhouette (`AST-UI-034`) | "Living −X.X st" |
| Balanced | `#6BCB8B` green | Solid arc | Check (`AST-UI-029`) | "Balanced" |
| Overload | `#D96B5B` rust | Dashed arc + cross-triangle | Cross-triangle (`AST-UI-036`) | "Overload X.X st·sp" |
| Valid slot | `#6BCB8B` green | Solid ring | Check (`AST-UI-045-valid`) | "Valid slot" |
| Invalid slot | `#D96B5B` rust | Dashed ring | Cross (`AST-UI-045-invalid`) | "Occupied" / "Blocked" |
| Locked | neutral brass | Closed lock | Lock (`AST-UI-028`) | "Locked — complete LVL-xx-xx" |

## 3. Keyboard, gamepad, focus and pointer rules

- **Default focus:** when a screen opens, focus lands on the primary safe action (`Continue`/`Start`/`Resume`) or the first node on the map; when a popup opens, focus is trapped inside and returns to the invoking control when closed.
- **Focus order:** top-to-bottom, left-to-right within screen; modals precede parent; no hidden or off-screen controls receive focus. Focus ring: 4 px `#8EC5FF` outer + 2 px `#F7EFE2` inner, plus 2 px lift/outline change (not colour-only).
- **Tab order:** `Tab`/`Shift+Tab` on menus and settings; controller D-pad/stick; keyboard gameplay uses arrows/WASD, `Q/E` cycle beam objects, `Space` confirms, `Esc` pauses/backs.
- **Back/escape:** closes top popup first, then parent; in gameplay opens Pause and never discards progress; in `SCR-SYSTEM-01` maps to the safe default (`Stay`/Cancel), except Save Recovery where `Continue` is the only action.
- **Debounce:** navigation and confirm controls debounce 300 ms; placement debounce 150 ms; hold-to-reset 0.5 s shows a radial progress ring; repeated undo allowed while held after 400 ms.
- **Pointer precision:** slots snap to nearest valid slot; invalid drops cancel safely; no pixel-perfect dragging required; all Focus actions have keyboard/gamepad equivalents (`CTRL-01..CTRL-14`).
- **Screen-reader bridge:** `IAnnouncementService` sends label/role/state and live state changes to the Windows OS speech bridge and mirrors them in an on-screen `Narrator readout` overlay; beam balance announcements throttle to at most once per 0.5 s. The exact bridge choice is OQ-011; the fallback on-screen readout plus full text UI is always available.

## 4. Reduced motion and photosensitivity

- **Reduced Motion removes:** screen shake; camera focus zoom; slow-motion on Solved; parallax drift and ambient background/foreground motion; drifting motes/petals/confetti; card rise/lift/scale; button hover/press translation and spring bounce; world restoration sweeps; modal scale; focus ring pulse; tutorial hand bounce; loading spinner rotation (static gear + text).
- **Reduced Motion keeps/replaces with:** instant state swap or 80–120 ms cross-fade; static outlines and shape/pattern changes; icon and text updates; numeric count-up replaced by final value; audio cues unchanged; static before/after art swap with caption for restorations; static badge for rewards.
- **Photosensitivity:** all reward VFX are element-local (not full-screen); at most 2 luminance pulses per event; events spaced per `reward-map.md`; no strobing; no white full-screen flash; world restoration glow is a slow 3–6 s gradient, not repeated flashing. High-contrast mode does not add flashes. A frame-by-frame review of every `ANM-VFX-010..015`, `ANM-UI-015-solved-in`, `ANM-WORLD-*`, `ANM-UI-016-slip-in` is required before release (`TC-A11Y-006`).
- **Motion comfort:** camera zoom max 6%, 320 ms; no rotational/FOV motion, no head-bob, no motion-only cues.

## 5. Captions and audio accessibility

- **Story captions:** every `STB-*` beat is text; characters use wordless vocalisations so no meaning is locked in speech. Text is shown at 100/125/150% scale with speaker names.
- **Critical audio cues and visual substitutes:** the SFX table in `animation-audio.md` lists a visual/text substitute for every SFX base; key examples: balance click → torque arc centre + "Balanced" + check; overload creak → dashed rust arc + cross-triangle + numeric margin; resonance → Memory Card + mass chip delta + icon/pattern; slip → modal text + icon; restoration → art swap + caption; optional echo → counter increment + badge.
- **Captions for non-speech audio:** the HUD/toast system announces state changes as text (e.g., "Cage open", "Link balanced", "Progress saved") and can be enabled independently of sound; `Narrator readout` exposes them to screen readers.
- **Sound-off completeness:** all puzzles including `LVL-02-03` (Radiant lift), `LVL-03-06` (cage + Pip) and `LVL-04-06` (finale) have been designed solvable without audio; the final verification is `TC-A11Y-003` in the build.

## 6. Settings and accessibility controls

`SCR-SETTINGS-01` exposes, with immediate apply and persistence: Music toggle + volume 0–100%; SFX toggle + volume 0–100%; Haptics toggle (default Off); Text Scale 100/125/150%; Reduced Motion toggle; Colourblind Patterns toggle; High Contrast Outlines toggle; Input Preset (Keyboard/Mouse or Gamepad prompts); Replay Tutorial; Consent; Reset to Defaults. All labels are readable by screen reader and have non-colour state text ("On"/"Off"). Settings survive restart and are not reset by story or level progress.

## 7. Localization

- **Launch languages:** **English (en)** only at v1.0 (ASM-008; DEC-010). The string system is localization-ready, but no other language is claimed or shipped. A future language must add its locale, font coverage, qualified translation, in-context QA and store metadata before release.
- **String keys:** every player-facing string is in a keyed table (`ui.*`, `screen.*`, `level.<ID>.title`, `story.STB-xxx.line1/line2`, `epilogue.EPI-xxx.*`, `choice.*`, `hint.*`, `error.*`); no text is baked into images except `AST-LOGO-001` wordmark and `AST-UI-040` glyph symbols. Build scan `TC-LOC-001` fails on hard-coded English in scenes/prefabs.
- **Fonts:** `AST-FONT-001` Fraunces (display; SIL OFL 1.1, proof pending in licence register) and `AST-FONT-002` Atkinson Hyperlegible (body; SIL OFL 1.1, proof pending). Fallbacks: Georgia/serif and Segoe UI/Arial/sans. Latin Extended coverage is required for English punctuation and accented names (Aetheria, Gráinne); missing glyph check must pass on all English source strings.
- **Text expansion and wrapping:** allow **35%** expansion for body/button/story strings; test with pseudo-localization (pseudo-locale generated by wrapping strings in `[!! ... !!]` and adding 35% filler). Story panel wraps up to 3 visual rows at 150% text without adding a third narrative line; buttons grow vertically; no clipping.
- **Number/date/formatting:** torque/mass numbers use ASCII digits, explicit sign and unit (e.g., `−2.5 st·sp`), invariant decimal point for puzzle clarity; dates in credits/save metadata use locale formatting; no currency, no plural-heavy copy except optional echo count (`0/12`, `1/12`, `12/12` uses invariant numeric form). Choose `en` plural rules if future strings need plurals.
- **Right-to-left:** `N/A — Arabic/Hebrew are not launch languages`; layouts use logical anchors, but RTL mirroring and fonts would require a new plan before adding an RTL locale.
- **Workflow:** author English keys → automated key/unused-key scan → pseudo-localization → translation (future) → in-context screenshot QA at 100% and 150% → store metadata localization if a new locale ships. Content check ensures age-appropriate language in every locale.
- **Store listing:** English-only metadata; future localized store pages follow `release-legal.md` §3.

## 8. Accessibility and localization test plan and acceptance criteria

| Test ID | Scope | Expected result |
|---|---|---|
| `TC-A11Y-001` | Contrast audit of rendered UI and gameplay indicators | All pairs in §2 meet thresholds; no text below 4.5:1; essential indicators ≥3:1. |
| `TC-A11Y-002` | Layout at Text Scale 100/125/150% × 6-resolution matrix | No clipped text, no hidden actions, no overlap; story card wraps cleanly. |
| `TC-A11Y-003` | Full sound-off playthrough (all 24 levels, tutorial, story, choice) | Every level solvable and story/choice completable with audio muted; all critical cues have visual/text substitutes. |
| `TC-A11Y-004` | Tutorial in sound-off, reduced motion, 150% text, keyboard-only and gamepad-only | All prompts readable, skippable/replayable, no audio-only or precision-only step. |
| `TC-A11Y-005` | Keyboard-only + gamepad-only full flow; screen-reader labels/announcements | All screens/actions reachable; focus visible and restored; labels/roles/states announced; no focus trap. |
| `TC-A11Y-006` | Reduced-motion and photosensitivity review of all animations/VFX | Disallowed motion removed/replaced; ≤3 flashes/s; no full-screen white flash; mode complete playthrough. |
| `TC-LOC-001` | Build scan for hard-coded strings and missing keys | Zero unlocalized player-facing strings; zero missing keys; all keys resolve. |
| `TC-LOC-002` | Pseudo-localization 35% expansion, glyph coverage, 150% text, font fallback | No clipping/overflow; all English/pseudo glyphs present; fallbacks render if font missing. |

- [x] Every accessibility item has a measurable acceptance criterion and a linked test.
- [x] Sound-off, reduced-motion, keyboard-only and gamepad-only flows are in the test plan.
- [x] Colourblind modes, high contrast, photosensitivity limits, contrast ratios and focus rules are specified.
- [x] Launch language (English), fonts, expansion 35%, string-key workflow, plural/number rules and RTL N/A are specified.
- [x] No text is baked into images except approved logo/glyphs; all other text uses keys.
- [x] Settings contain independent sound, music, haptics, reduced-motion, text-scale, patterns, high-contrast and input-preset controls.
- [x] Touch targets are 48×48 px at 1080p; touch/mobile platform is explicitly N/A, so phone one-hand validation is not claimed.
- [x] Screen-reader bridge implementation is flagged in OQ-011 rather than falsely marked verified; build tests are `HOLD` pending execution.
