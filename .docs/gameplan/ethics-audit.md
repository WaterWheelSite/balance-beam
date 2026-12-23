# Ethics Audit — Balance Beam: The Weight of Memories

Owner of the `ETH-<NNN>` audit. Hard rules, `EQ-01..EQ-21`, the Thank You Test and audit rules are owned by `references/ethics.md`; this file records results and concrete evidence, not a second copy of the rules.

Audit date: 2026-12-23 · Preset: **Standard** (full audit) · Auditor: design/QA review · Sign-off owner: Product owner.

**Scope:** every active mechanic (`MECH-001..MECH-011`), every screen/overlay (`SCR-*`), the narrative and endings (`STB-*`, `CH-*`, `EPI-*`), analytics (`ANL-*`), accessibility, audio/animation/art, purchase/ad/notification/retention features (all absent), and the overall product promise. Runtime/build verification of each PASS is tracked in `test-notes.md`; no build test result is claimed here. At this design stage all rows are **PASS (design)** with **0 open FIX**; final re-audit on the release candidate is required at Gate 6.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Overall reward model | `EQ-01` | PASS | `reward-map.md` §1–3: all rewards come from reading, resonating, balancing and discovering; no payment, chance or loot. `reuse-register.csv` and `profile.md` DEC-006 confirm no monetization features. | — | — |
| `ETH-002` | Visual/audio language | `EQ-02` | PASS | `art-assets.md` §1 "avoid" list forbids gambling/slot imagery; `animation-audio.md` audio direction forbids casino sounds; no multipliers, spins or coin-spend visuals exist. | — | — |
| `ETH-003` | Timers, countdowns, offers | `EQ-03` | PASS | No store, offers, daily rewards or countdowns exist (`screens-and-ui.md` §1 N/A list). The 3.0 s stress timer is a lossless skill rule (`mechanics.md` §3), not a scarcity offer; no pre-level reward over-promises. | — | — |
| `ETH-004` | Difficulty and help | `EQ-04` | PASS | No purchases exist. Hints are free unlimited (`mechanics.md` §7); auto-assist is offered after 3 slips with no cost and no difficulty spike built to sell help; levels have relief levels and an action-budget philosophy. | — | — |
| `ETH-005` | Completion access | `EQ-05` | PASS | Premium one-time purchase (ASM-003; DEC-006); no IAP, DLC gate or paid hint. All 24 levels (`LVL-01-01..LVL-04-06`), three endings and Echo Log are included in the base game; `release-legal.md` §2 confirms no paywalled content. | — | — |
| `ETH-006` | Copy and tone | `EQ-06` | PASS | `mechanics.md` §8 slip copy "The beam slipped — nothing is lost."; retry comfort `DM-013`; `narrative.md` §1 tone has no guilt, scolding, panic or begging; no notifications exist. | — | — |
| `ETH-007` | Streaks / time away | `EQ-07` | PASS | No daily loop, streak, event or offline timer exists (`module-activation.md` Retention N/A; `analytics-privacy.md` §1). Missing a day costs nothing. | — | — |
| `ETH-008` | Session stopping points | `EQ-08` | PASS | `mechanics.md` §1 natural stopping point after each level afterglow; `SCR-SOLVED-01` shows "Progress saved"; `screens-and-ui.md` `SCR-PAUSE-01` confirms leaving; no forced continuation or trap. | — | — |
| `ETH-009` | Near-miss feedback | `EQ-09` | PASS | `mechanics.md` §3 allows only truthful numeric margin "X.X st·sp from balance" when `0 < abs(netTorque) <= 1.0`, generated from `SYS-003`; no fake percentage, chance or paid outcome; no near-miss prompts on Relax levels. | — | — |
| `ETH-010` | Purchase prompts in play/tutorial/failure | `EQ-10` | PASS | No shop or IAP UI exists; `screens-and-ui.md` §1 inventories 17 screens with no store/purchase screen; `SCR-GAME-01`, `SCR-STORY-01`, `SCR-SLIP-01`, `SCR-LEVEL-INTRO-01` contain no purchase path. | — | — |
| `ETH-011` | Ads | `EQ-11` | PASS | `monetization.md` is N/A — premium offline product, no ads of any kind (DEC-006); `screens-and-ui.md` §1 confirms no ad UI; `POL-001..012` contain no ad policy dependency. | — | — |
| `ETH-012` | Tutorial ad-free | `EQ-12` | PASS | No ads exist anywhere; tutorial `LVL-01-01..LVL-01-03` has only prompts, hints and Skip (`mechanics.md` §6). | — | — |
| `ETH-013` | Failure/retry screen | `EQ-13` | PASS | `SCR-SLIP-01` primary action is Try Again; copy is lossless; Undo/Reset secondary; no ad, purchase prompt or interstitial exists; `DM-013` uses a gentle descending two-note cue. | — | — |
| `ETH-014` | Rewarded continue-after-fail | `EQ-14` | PASS | No rewarded ads or continue purchase exist; `SCR-SLIP-01` has free Try Again, Undo and Reset only. N/A features verified absent in `module-activation.md` Monetization N/A. | — | — |
| `ETH-015` | Paid hints | `EQ-15` | PASS | Hints are free and unlimited (`mechanics.md` §7; `SCR-HINT-01` label "Free · Tier 1 of 3"); no hint purchase, no in-play/failure hint prompt; auto-assist after 3 slips is free. | — | — |
| `ETH-016` | Core mechanics satisfy needs | `EQ-16` | PASS | Every `MECH-001..MECH-011` carries need + principle + evidence strength in `mechanics.md` §9: curiosity, competence, relatedness and calm; needs not targeted are listed in `profile.md` §Player Needs Profile. | — | — |
| `ETH-017` | Notifications | `EQ-17` | PASS | No notification system or permissions exist (`module-activation.md` Retention N/A; `screens-and-ui.md` §1). | — | — |
| `ETH-018` | Children and pressure | `EQ-18` | PASS | No ads, IAP, accounts, social features, chat, leaderboards, purchases or external links; no data needed to play; age-appropriate non-violent art (`art-assets.md` §1); consent is optional and minimal (`analytics-privacy.md` §1). | — | — |
| `ETH-019` | Accessibility completeness | `EQ-19` | PASS | `accessibility-localization.md` specifies contrast ratios, colourblind patterns, sound-off playthrough, reduced motion, 150% text, keyboard/gamepad, screen-reader bridge, high contrast and flash limits; `test-notes.md` includes `TC-A11Y-001..006` and `TC-LOC-001..002`. | — | — |
| `ETH-020` | Consent gating | `EQ-20` | PASS | `analytics-privacy.md` §1: analytics consent default false, no event before consent, reject as easy as accept, withdrawal in Settings clears queue; no ad consent exists because no ads exist. `SCR-CONSENT-01` equal buttons and Back = Decline. | — | — |
| `ETH-021` | Thank You Test | `EQ-21` | PASS | Player will be glad tomorrow: calm tactile puzzles, fair aha, earned stories, optional mastery, clean stops, no spending beyond purchase, no ads/FOMO; assessed in `profile.md` and to be verified with playtest question `TC-PT-001` (not yet run). | — | — |
| `ETH-022` | Focus Beam view & placement (`MECH-001`, `MECH-002`) | `EQ-16` | PASS | `mechanics.md` §9: reduces motor noise, gives clear causal feedback and competence; reduced-motion and non-colour state cues in `accessibility-localization.md`; no timers inside Focus. | — | — |
| `ETH-023` | Pivot shift (`MECH-003`) | `EQ-16` | PASS | One extra lever gives autonomy and multiple valid paths (`mechanics.md` §9); no punishment for using or ignoring it; hint tier 3 only when relevant. | — | — |
| `ETH-024` | Memory resonance (`MECH-004`) | `EQ-16` | PASS | Story and physical weight are the same action (`mechanics.md` §6–9); one-line skippable text + immediate mass/torque feedback avoids reading tax (RSK-001); no manipulation, no guilt. | — | — |
| `ETH-025` | Counterweights (`MECH-005`) | `EQ-16` | PASS | Scaffolds mastery before the memory twist (`mechanics.md` §9); visible mass chips; no hidden values or surprise weights. | — | — |
| `ETH-026` | Living weights & Trust Bell (`MECH-006`) | `EQ-16` | PASS | Characters are invited via a bell, volunteer, and remain people (`mechanics.md` §4–9; `narrative.md` CH-03); no harm or coercion; sound-off and text labels exist. | — | — |
| `ETH-027` | Linked beams & environmental balance (`MECH-007`) | `EQ-16` | PASS | Multi-beam systems build competence with persistent side chips, relief levels and linked check badges (`mechanics.md` §9; `levels.md` §2); no timer pressure to think. | — | — |
| `ETH-028` | Soft slip tone (`MECH-008`) | `EQ-06` | PASS | Copy "The beam slipped — nothing is lost."; no shame, no lost shards/story, no harsh sound (`mechanics.md` §8; `DM-013`); Relax/Tutorial never slip; assist offered quietly after 3 slips. | — | — |
| `ETH-029` | Soft slip fairness (`MECH-008`) | `EQ-04` | PASS | Threshold 18 st·sp for 3.0 s outside Focus only, visible stress dial with numeric margin, lossless snapshot restore, assist doubles timer to 6.0 s; no purchase path. Calibrated by `ASM-011` playtest and `ANL-014`. | — | — |
| `ETH-030` | Hints, undo, assist (`MECH-010`) | `EQ-15` | PASS | Free unlimited solver-derived hint tiers; unlimited spatial undo; hold-to-reset; automatic assist after 3 slips with no cost; no hint purchase anywhere. | — | — |
| `ETH-031` | Attuned mark & Echo Log (`MECH-009`) | `EQ-16` | PASS | Optional mastery/curiosity only; no currency, no leaderboard, no score pressure (`DEC-008`); Echo Log reveals no spoilers; Perfect Balance shows exact missing count. | — | — |
| `ETH-032` | Final choice (`MECH-011`) | `EQ-16` | PASS | Three dignified endings; no moral score or "best" label; player can cancel and seek optional echoes; Wren's motive is humanized (`narrative.md` §3, §8; `SCR-CHOICE-01`); autonomy-supportive. | — | — |
| `ETH-033` | Relax levels (`LVL-01-06`, `LVL-02-05`, `LVL-03-05`, `LVL-04-04`) | `EQ-04` | PASS | `slipEnabled=false`, any 2-of-3 beams, no required new mechanic, no timer (`levels.md` §2); calm/autonomy need served; no hint purchase needed. | — | — |
| `ETH-034` | `SCR-SPLASH-01` | `EQ-10` | PASS | Boot splash with logo/loading only; no purchase prompt, no ad, no consent dark pattern; skip after 0.8 s; reduced-motion fade (`screens-and-ui.md`). | — | — |
| `ETH-035` | `SCR-MENU-01` | `EQ-05` | PASS | Menu actions are Continue/New Game/Chapter Select/Echo Theatre/Settings/Consent/Credits/Quit; no store, IAP or paid content entry; entire game reachable (`screens-and-ui.md`). | — | — |
| `ETH-036` | `SCR-CONSENT-01` | `EQ-20` | PASS | Equal-sized Accept/Decline, no preselection, Back = Decline, rejection fully playable, withdrawal in Settings; copy states no personal data/ads (`screens-and-ui.md`; `analytics-privacy.md` §1). | — | — |
| `ETH-037` | `SCR-MAP-01` | `EQ-08` | PASS | Shows next level, Attuned marks and optional echoes; no timers, no FOMO banners, no purchase entry; locked nodes show unlock condition (`screens-and-ui.md`). | — | — |
| `ETH-038` | `SCR-LEVEL-INTRO-01` | `EQ-03` | PASS | Goal card lists exact goals, beams, required/optional shards, Relax/Tutorial no-fail status; preview matches actual rewards and optional counts (`levels.md` data). No countdown. | — | — |
| `ETH-039` | `SCR-GAME-01` | `EQ-19` | PASS | Non-colour cues for every state; numeric torque/mass/stress; sound-off substitutes; reduced-motion replacements; keyboard/gamepad parity; focus loss pauses (`screens-and-ui.md`; `accessibility-localization.md`). | — | — |
| `ETH-040` | `SCR-STORY-01` | `EQ-06` | PASS | Max two short lines, skippable/advanceable at own pace, warm tone, no guilt/shame; no purchase prompt; captions are the text itself (`narrative.md`; `screens-and-ui.md`). | — | — |
| `ETH-041` | `SCR-PAUSE-01` | `EQ-08` | PASS | Resume/Restart/Hint/Story Log/Settings/Leave/Quit; leaving confirms if dirty and preserves discovered memories; clean stop (`screens-and-ui.md`). | — | — |
| `ETH-042` | `SCR-HINT-01` | `EQ-15` | PASS | Free unlimited 3-tier hints from solver; no cost, no ad, no purchase prompt; target described in words and highlight; can close at any time (`screens-and-ui.md`; `mechanics.md` §7). | — | — |
| `ETH-043` | `SCR-SLIP-01` | `EQ-13` | PASS | Title/copy lossless; primary Try Again, secondary Undo/Reset; no ad, interstitial or purchase; Back = Try Again; no red flash/shake (`screens-and-ui.md`; `DM-013`). | — | — |
| `ETH-044` | `SCR-SOLVED-01` | `EQ-09` | PASS | Stats are exact from domain/save: slips, optional n/m, Attuned condition; "Progress saved" only after successful write; no fake near-miss or inflated reward claims (`screens-and-ui.md`; `reward-map.md` DM-009). | — | — |
| `ETH-045` | `SCR-SETTINGS-01` | `EQ-19` | PASS | Independent music/SFX/haptics, text scale 100/125/150, reduced motion, colourblind patterns, high contrast, input preset, tutorial replay, consent, reset; all labels + non-colour states (`screens-and-ui.md`; `accessibility-localization.md` §6). | — | — |
| `ETH-046` | `SCR-ECHO-LOG-01` | `EQ-16` | PASS | Optional Echo Log shows discovered vs undiscovered without spoilers; n/12 truthful; Echo Theatre replay never overwrites chosen ending; no currency or leaderboard (`screens-and-ui.md`). | — | — |
| `ETH-047` | `SCR-CHOICE-01` | `EQ-16` | PASS | Three endings presented with dignity; no "best" label or moral score; Perfect Balance locked until exact 12/12 with missing count; Cancel allowed before confirm (`narrative.md` §8; `screens-and-ui.md`). | — | — |
| `ETH-048` | `SCR-EPILOGUE-01` | `EQ-06` | PASS | Two-line resolution per ending, each respectful and hopeful; no shaming of either primary choice; replay doesn't alter chosen ending unless confirmed again (`narrative.md` §4; `screens-and-ui.md`). | — | — |
| `ETH-049` | `SCR-CREDITS-01` | `EQ-06` | PASS | Credits and licences only; no external links auto-launched, no trackers, no guilt or upsell (`screens-and-ui.md`; `release-legal.md` §5). | — | — |
| `ETH-050` | `SCR-SYSTEM-01` | `EQ-06` | PASS | Friendly plain-language confirm/error/recovery dialogs; raw error codes never shown; safe default focus on Stay/Cancel; no purchase prompts (`screens-and-ui.md`). | — | — |
| `ETH-051` | Story beats `STB-001..STB-028` | `EQ-06` | PASS | Every beat max two short lines, skippable, replayable, warm; no begging, scolding, guilt or urgency (`narrative.md` §4); high-skip beats reviewed via `ANL-017` without pressure. | — | — |
| `ETH-052` | Cast `CH-01..CH-04` | `EQ-18` | PASS | Balan, Wren, Pip and First Keeper are gentle, non-violent, age-appropriate; Wren is a friendly antagonist; Pip is a volunteering child with agency; no scary or harmful content (`narrative.md` §2). | — | — |
| `ETH-053` | Endings `EPI-001..EPI-003` | `EQ-21` | PASS | Keep Every Weight, Let the Pain Go and Perfect Balance are all dignified; third ending earned by optional curiosity, not obedience; no ending shames the player (`narrative.md` §3–4). Playtest checks emotional response. | — | — |
| `ETH-054` | Antagonist framing (Wren) | `EQ-06` | PASS | Wren's motive is humanized, no villain caricature, no manipulation; story lets both sides speak (`STB-014`, `STB-020`, `STB-021`, `STB-024`, `STB-026`). | — | — |
| `ETH-055` | Analytics consent and events (`ANL-001..ANL-022`) | `EQ-20` | PASS | All events opt-in, zero events before consent, reject equal, withdrawal clears queue, no ad/purchase events; `analytics-privacy.md` §1–2; `TC-ANL-001..003`. | — | — |
| `ETH-056` | Analytics data minimisation | `EQ-18` | PASS | No personal data, location, contacts, device IDs or free text; 22 events only; no ads/no behavioural targeting; queue capped and cleared on withdrawal (`analytics-privacy.md` §1). | — | — |
| `ETH-057` | Warning-sign response | `EQ-21` | PASS | `analytics-privacy.md` §4 explicitly says fix the design, never add pressure/ads/grind; all warning thresholds trigger owner-assigned design actions. | — | — |
| `ETH-058` | Animation/audio accessibility (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`) | `EQ-19` | PASS | Every ANM row has a reduced-motion alternative; every SFX base has a sound-off substitute; haptics default off and never sole feedback; flash limits in `accessibility-localization.md` §4. | — | — |
| `ETH-059` | Reward VFX colour steps (`AST-VFX-001..006`, `ANM-VFX-010..015`) | `EQ-19` | PASS | `reward-map.md` §2: no full-screen white flash, ≤2 pulses/event, <3 flashes/s, non-colour shape/icon/text backups, reduced-motion static replacements, no paid/chance tie. | — | — |
| `ETH-060` | Art content and age-appropriateness (`AST-*`) | `EQ-18` | PASS | `art-assets.md` §1 avoid-list bans gore, horror, gambling, suggestive or real-world religious imagery and existing IP; character/cast art is gentle and non-threatening. | — | — |
| `ETH-061` | Sound-off and reduced-motion settings | `EQ-19` | PASS | `SCR-SETTINGS-01` independent music/SFX/haptics toggles, reduced motion, text scale, patterns, high contrast; `TC-A11Y-003` full sound-off playthrough and `TC-A11Y-006` reduced-motion review. | — | — |
| `ETH-062` | Consent withdrawal and truthfulness | `EQ-20` | PASS | Withdrawal stops future events and clears queue; `SCR-CONSENT-01` explains exactly what is collected and why; no preselected accept; option reopened from Settings (`screens-and-ui.md`; `analytics-privacy.md` §1). | — | — |

## Thank You Test statement

> **Would the player be glad tomorrow that they played and that they spent what they spent?** Yes, by design: they leave with a fair personal "aha" about what an object or person carries, a warm memory of Balan, Wren, Pip and the First Keeper, optional mastery they chose rather than were pushed into, and a clean stopping point with no ad, dark pattern, purchase prompt or guilt. Final confirmation requires real playtest evidence (`TC-PT-001`, `OQ-004`); no runtime result is claimed here.

## Audit summary

| Metric | Value |
|---|---|
| Rows audited | 62 (`ETH-001..ETH-062`) |
| Questions covered | `EQ-01..EQ-21`, all checked |
| Rows PASS | 62 |
| Rows FIX / open FIX | 0 |
| Ads / IAP / purchase placements | 0 (N/A) |
| Notification / retention features | 0 (N/A) |
| Build/runtime re-audit | `HOLD — verification pending` until Gate 6 on the release candidate |

**Re-audit rule:** re-run this audit whenever a mechanic, screen, narrative beat, ending, consent flow, analytics event or asset change lands. Any future change that introduces ads, IAP, notifications, streaks, timed events or purchases requires a new module package and a fresh full audit before implementation.
