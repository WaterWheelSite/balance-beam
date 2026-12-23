# Release, Legal and Production — Standard Checklist Package

Owner of platform policy summary, production plan, scope/cut list, roles, milestones, budget assumptions, store/launch assets and copy, soft-launch gates, post-launch plan, privacy/data inventory, licence register, IP clearance, support/incident handling and sign-off. Platform rule rows live in `registers/policy-register.md`; ethics audit lives in `ethics-audit.md`; technical build details live in `technical-plan.md`. The Standard preset provides checklist-level legal and production outputs; final legal review and official age rating are pending (OQ-001, OQ-005) and are not claimed complete.

## 1. Policy summary

- **Business model:** premium one-time purchase, Windows PC (Steam) launch, English only, offline single-player; no ads, IAP, subscriptions, loot boxes, events, accounts, cloud save or network service (ASM-002, ASM-003, ASM-008; DEC-006, DEC-010).
- **Policy register:** 12 consulted/recorded rows `POL-001..POL-012` in `registers/policy-register.md` cover Steam store assets, store page text, age/content survey, controller support, cloud save (optional post-launch), GDPR-style data protection, CCPA/CPRA, COPPA, WCAG 2.2 AA, ESRB/PEGI ratings, Windows 10/11 support and Unity licence terms. Each row has source URL, date recorded, conservative value, owner and review date; values must be re-verified at submission because platform rules change. **"Verify current platform policy"** applies to every storefront/rating row.
- **Ethics summary:** `ethics-audit.md` records 62 audit rows (`ETH-001..ETH-062`), all PASS at design stage, zero open FIX. Final re-audit on the release candidate is required at Gate 6 (`TC-ETH-002`). No mechanic launches with an open FIX.
- **Age/content posture:** non-violent, gentle emotional themes (memory loss, grief, civic forgetting), no gore/horror/gambling/romance/strong language. Intended 10+ / E10+; official ESRB/PEGI rating and descriptors are pending the platform questionnaire (OQ-005).
- **No ads/IAP disclosure:** store listing plainly states "No ads. No in-app purchases. Premium single-player." There are no purchase prompts, virtual currency or loot boxes to disclose.
- **Jurisdiction:** worldwide English digital distribution is the target; legal reviewer must verify GDPR/UK GDPR, CCPA/CPRA, COPPA, platform data-safety and consumer-law requirements before store page publication.

## 2. Production plan and scope

### MVP scope (v1.0)

- **Gameplay:** 24 handcrafted puzzles across 4 chapters (`LVL-01-01..LVL-04-06`), Explore + Focus Beam view, torque/pivot/counterweight/living-weight/memory-shard/Release mechanics, linked beams, Memory Cages, 3 soft-slip-enabled non-relax/non-tutorial chapters, 4 Relax levels, 12 optional memory shards, Attuned marks, Echo Log/Story Log/Echo Theatre, three endings and epilogues.
- **Systems:** `SYS-001..SYS-018` (input, deterministic simulation, memory rules, session FSM, content loader/validator, solver/hint tool, save/backup/migration, UI stack/HUD, camera/parallax, audio/haptics, story/choice, analytics consent wrapper, settings/accessibility, localization, diagnostics, build pipeline, error handling).
- **Screens:** all 17 `SCR-*` screens/overlays in `screens-and-ui.md`.
- **Content:** 28 story beats + 3 epilogues + 4 cast; 120 base `AST-*` assets expanded to 193 visual outputs; 148 ANM sheets; 86 SFX outputs; 22 music stems; 12 store assets; 2 open-licence fonts.
- **Platform/build:** Windows 10/11 x64 standalone, keyboard+mouse and gamepad, 16:9–21:9, 60 FPS target/30 floor, local save with backup/migration, English launch, offline play; optional analytics opt-in.
- **Definition of Done — feature:** requirement(s) linked; design section and DEC recorded if rule changed; code + tests; accessibility/state/error paths; no new P0/P1; reviewed; docs/traceability updated.
- **Definition of Done — level:** data passes `balance-level/1` validator, solver solution/hint match, 100-run determinism, human playtest within ±1.5 min of target or adjusted, story/music/restoration IDs resolve, optional shard count global total stays 12, no TEMP-ASSET in candidate.
- **Definition of Done — screen:** ID/layout/elements/states/edges/accessibility/back behaviour implemented per `screens-and-ui.md`; keyboard and gamepad pass; 100/125/150% text and 6-resolution matrix pass; no placeholder art/font; analytics IDs fire only with consent.
- **Definition of Done — asset:** contract row complete; prompt output passes acceptance check; imported in actual camera at target scale; 2.5D look review pass; licence/source recorded; no TEMP-ASSET; asset ID in registry.
- **Definition of Done — build:** clean CI compile/tests/content/asset validation pass; Windows artifact size/performance/soak pass; debug menu stripped; ethics/legal checks pass; smoke list 12/12; build manifest and rollback artifact stored.

### Cut list (not in v1.0)

- Full voice-over (text + wordless vocalisations only; OQ-006).
- Launch languages other than English; RTL layouts (DEC-010).
- Cloud save / accounts / achievements / leaderboards / photo mode.
- Mobile, console, macOS, Linux, WebGL ports.
- Controller button remapping beyond preset selection (OQ-009; keyboard/gamepad parity retained).
- Additional epilogue scenes beyond the shared epilogue set + three variant cards (OQ-007).
- Post-game memory gallery room / extra optional shard reward scene (OQ-008).
- Live operations, daily puzzles, seasonal events, ads, IAP, subscriptions or user-generated content.
- Steam Workshop/mod support, multiplayer/network, speedrun timer/score mode.

### Post-launch backlog (maintenance only; no live ops)

| Update | Target window (`ASM`) | Scope | Go/no-go rule |
|---|---|---|---|
| Update 1 — Stability & accessibility | Weeks 1–4 after launch | Fix P0/P1/P2 defects; screen-reader bridge improvements (OQ-011); text/layout polish; performance tuning. | Ship only when CI, smoke 12/12 and regression tests pass; rollback artifact retained. |
| Update 2 — Localization pack (conditional) | Weeks 5–10 | Add 2–4 languages if demand and budget justify; font coverage, qualified translation, in-context QA, localized store metadata. | Go only if translation QA, 35% expansion and font glyph checks pass; no partial ship. |
| Update 3 — Content/quality pack (conditional) | Weeks 9–16 | Optional epilogue vignette or 2–3 bonus levels if OQ-008/scope approved; no paid randomness, no live events. | Go only if new levels pass validator/solver/determinism/playtest; save compatible. |
| Maintenance | Ongoing 90 days | Review responses within 3 business days (`ASM`), support triage, hotfix process. | Any P0 triggers hotfix, previous build rollback available. |

### Roles and responsibilities (RACI-style, small team)

| Role | Key deliverables | Approval authority | Primary owner |
|---|---|---|---|
| Product owner / producer | Scope, schedule, budget, store/legal sign-off, release decision | Final go/no-go, scope changes, store submission | Producer (shared with product owner) |
| Game / system designer | `mechanics.md`, `simulation.md`, `levels.md`, `reward-map.md`, balance tuning | Design rule changes (`DEC`), difficulty curve | Game designer |
| Narrative / level designer | `narrative.md`, story beats, level data, playtest copy | Story/copy lock, ending wording | Narrative/level designer |
| Unity gameplay developer | Domain/application/infrastructure, save, solver tools, content validator | Technical architecture, save schema | Technical lead |
| Unity UI / tools developer | UI stack, HUD, settings/accessibility UI, localization integration, editor tooling | UI pattern and focus behavior | UI developer |
| Technical artist / animator | 2.5D art pipeline, backgrounds, characters, VFX, animation sheets | Art direction and asset acceptance | Art director |
| Audio designer (contractor) | SFX, music, stems, mixing, loudness verification | Audio direction and final mix | Audio lead (contractor) |
| QA / playtest lead | Test cases, solver validation, device/performance/a11y passes, playtest moderation, defect tracking | Release test sign-off; P0/P1 blocking | QA lead |
| Legal / privacy reviewer (external or shared) | Privacy policy, terms/EULA, IP/trademark check, age-rating guidance, licence proofs | Legal/privacy sign-off and store compliance | Producer + legal reviewer |

### Milestones (durations `ASM`, measured from kickoff T0; no calendar date claimed)

| Milestone | Target relative time | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Design baseline | Complete 2026-12-23 | This package: Gates 1–3, 5, `asset-engine.md`, registers, traceability | User approval of design baseline; any design change via `DEC` | User brief, skill, org repos |
| M1 — Prototype | T0 + 2 weeks | Unity greybox 3-level slice, deterministic domain, HUD, solver stub, Gate 4 test | Gate 4 `PASS` (≥4/5 thresholds) or `REVISE` with fix plan; zero P0 | M0 baseline, Unity project bootstrap (`BUILD.md`, package pinning) |
| M2 — Vertical slice | T0 + 7 weeks | Chapter 1 + `LVL-02-02` + `LVL-03-03` with near-final art/audio/UI, save/migration, content validator, solver, analytics consent wrapper | Round 2 playtest thresholds; content validator/solver on slice; performance within 20% target; no P0/P1 | M1 PASS, art/audio production started, OQ-002/006 resolved |
| M3 — Content production | T0 + 21 weeks | All 24 levels, 120 base assets/193 outputs, 148 ANMs, 86 SFX outputs, 22 music stems, 28 beats, 3 endings, all 17 screens | Content freeze: all levels pass validator/solver 100-run; all assets accepted; all text keyed; localization pseudo-loc pass; ethics design re-check | M2 exit, production pipeline stable, content rate ≥1.5 levels/designer-week (`ASM`) |
| M4 — Beta & polish | T0 + 25 weeks | Release candidate build, full test pass, 3 PC performance tiers, 30-min soak, accessibility full pass, store assets, privacy/licence drafts | Zero open P0/P1; all applicable tests pass; 30-min soak pass; ethics re-audit PASS; a11y/loc pass; store assets complete | M3 content freeze, QA device matrix, OQ-003/005/009/011 progress |
| M5 — Soft launch / demo | T0 + 28 weeks | Closed playtest + public demo/Steam page, 2–4 week measurement, survey, support readiness | Soft-launch gates §4: Proceed/Tune/Fix/Stop decision recorded in `DEC` | M4 beta pass, store page and demo build, legal/privacy sign-off, OQ-001/003 resolved |
| M6 — Launch | T0 + 29–32 weeks | v1.0 release build, store submission, launch announcement, rollback artifact, support channel | Store accepted, release smoke 12/12, zero open P0/P1, policies current | M5 Proceed decision, store approval |
| M7 — Post-launch 90 days | Launch + 90 days | Hotfixes, tuning from evidence, optional Update 1–3, reviews/support | Stability/satisfaction review; no open P0/P1; update rollback ready | M6 launch |
| Buffer | Up to T0 + 36–48 weeks | Scope contingency, retests, localization/port decisions | Release v1.0 within the 9–12 month `ASM-007` envelope | All above |

### Work breakdown, pipelines and cadence

- **Content pipeline:** level idea → `balance-level/1` JSON in editor → validator/solver → internal playtest → art/audio beat assignment → acceptance → content lock. Story beats authored in string tables with ID checks.
- **Asset pipeline:** prompt/commission → generate/draw → 2.5D look review at actual camera → import preset/atlas → asset register update → acceptance log. Batch order matches `asset-engine.md` Batch 1–5.
- **Audio pipeline:** SFX/MUS prompt/commission → variant/render → loudness/loop check → mix integration → event-ID smoke log.
- **QA pipeline:** feature-level tests in PR/CI → content/solver validation → weekly exploratory charters → milestone full suite → release smoke 12/12.
- **Localization workflow:** keyed English strings → pseudo-locale/35% test → (conditional) translation → in-context QA at 100/150% → store metadata.
- **Communication cadence (`ASM`):** weekly design/engineering 45-min review; biweekly art review; weekly QA triage during M3–M6; milestone gate review with written decision; design changes to owning files and `DEC` within one working day.
- **Change control:** any change to scope, torque constants, level schema, save schema, controls, business model or platform requires `DEC` entry, affected doc/tests/traceability update, and re-run of relevant CI gates.

### Budget and cost assumptions (`ASM`, verify with contractors/vendors)

| Cost line | Assumption | Estimated range (`ASM`) | Notes |
|---|---|---|---|
| Core team person-weeks | ~208 person-weeks across 9–12 months: designer 36, gameplay dev 40, UI/tools dev 32, technical artist/animator 34, narrative/level designer 30, QA 18, producer/legal 8, audio contractor 10 | $250k–$400k total at blended internal/contract rates, verify with actual team | Includes M1–M7; excludes marketing spend and post-launch localization unless Update 2 proceeds. |
| Audio contractor | 86 SFX outputs, 22 music stems, mixing and loudness verification | $15k–$30k | Commission original audio; written IP assignment + generated-tool disclosure if any. |
| Fonts/tools | Open-licence fonts free; Unity seats per org licence; Git LFS free tier; 3D/2D tools under existing licences | $0–$8k extension costs | Verify Unity licensing tier and any plugin licences (POL-012). |
| QA hardware | 3 Windows PC classes + gamepad + display + headphones | $3k–$7k | Existing office hardware can reduce to $0. |
| Store/legal/ratings | Store submission fee, trademark search, privacy/terms review, rating questionnaires | $5k–$15k | Store fee is controlled by platform; verify current amount (POL-001). |
| Contingency | 15% of above | ~$40k–$65k | Covers retest, rework, schedule buffer. |
| **Total budget envelope** | All-in before marketing | **$280k–$450k** (wide `ASM` range) | Verify with vendors; no revenue or ROI promise is made. |

**Build-start gate:** design baseline signed off (M0); no open P0/P1 design gaps; prototype plan and Gate 4 thresholds agreed; Unity bootstrap `BUILD.md` created with exact patch/package versions; OQ-002/004 tracked. Any scope change after sign-off goes to Decision Log and re-runs affected requirements/tests.

**Risk summary:** `registers/risk-register.md` has 14 active risks (`RSK-001..RSK-014`) covering core fun/reading tax, torque readability, hidden-weight fairness, difficulty spikes, art production, determinism drift, save corruption, low-end performance, accessibility gaps, scope creep, narrative tone, policy change, solver lateness and privacy/consent. Owners and mitigations are recorded there; no risk is marked closed without evidence.

## 3. Store and launch assets (Steam checklist)

Verify current Steamworks requirements at submission (`POL-001..005`); dimensions below are the conservative working set recorded on 2026-12-23 and must be re-checked before upload.

| Asset | Working spec | File / source | Status |
|---|---|---|---|
| App icon | 512×512 PNG/ICO source, no text | `AST-ICON-001` prompt in `asset-engine.md` | Prompt ready; art pending |
| Header capsule | 920×430 PNG, no text baked in | `STORE-001` (+ `AST-LOGO-001` overlay in store builder) | Prompt ready |
| Small capsule | 462×174 PNG | `STORE-002` | Prompt ready |
| Main capsule | 1232×706 PNG | `STORE-003` | Prompt ready |
| Library capsule | 600×900 PNG | `STORE-004` | Prompt ready |
| Library hero | 3840×1240 PNG | `STORE-005` | Prompt ready |
| Screenshots | 5 × 1920×1080 PNG, real gameplay only, first screen shows puzzle + golden beam | `STORE-006..STORE-010` background plates composited with real in-engine UI and captions | Prompts/plan ready; capture after build |
| Preview video | 15–30 s, gameplay only, hook in first 3 s | Storyboard `STORE-011`; final edited from real capture | Storyboard ready; capture after build |
| Trailer thumbnail | 1280×720 PNG | `STORE-012` | Prompt ready |
| Short description | ≤300 characters (below) | Store builder text | Draft ready |
| Long description | Store page text limit unknown until current policy check; keep ~1,200–1,800 characters | Store builder text | Draft ready |
| Feature bullets | 6 bullets | Store builder text | Draft ready |
| What's New template | Patch notes template | Store builder text | Draft ready |
| Keywords/tags | 15–20 tags, no misleading tags | Store builder text | Draft ready |
| Category | Adventure, Puzzle; Single-player; Full controller support; no Steam Achievements/Cloud claimed at launch unless implemented | Store builder metadata | Draft ready; verify policy |
| Age rating | ESRB/PEGI questionnaires; target E10+/7–12 pending | Questionnaire prep | Pending OQ-005 |
| Privacy notice / data safety | Privacy policy URL, opt-in analytics disclosure, no ads/IAP statement | `release-legal.md` §5 + legal review | Outline ready; sign-off pending |
| System requirements | Min/recommended specs from `technical-plan.md` §5 | Store builder metadata | Draft ready |
| Credits / licences | `SCR-CREDITS-01` + licence register | Build + legal | Register draft ready; proofs pending |
| Localized metadata | English only at launch | — | Ready for English; future languages conditional |

### Store copy

**Short description (≤300 characters):** "A 2.5D story puzzle about a small caretaker balancing a floating world by uncovering what objects remember. Solve 24 handcrafted memory-weight puzzles across four chapters." (172 characters.)

**Long description (draft, truthful, no guaranteed-retention/revenue claims):**

> Aetheria floats on ancient golden Balance Beams that weigh memories. Happy memories are light, painful memories are heavy, and forgotten memories can lose their weight entirely. When one side of the floating city becomes too heavy, Balan — a small mechanical caretaker — sets out to restore balance.
>
> Explore four handcrafted chapters of floating islands, workshops, villages, and vaults. Resonate an object's memory shards to discover what it carries, then move weights, shift pivots, invite living helpers, and balance linked beams. A tiny music box may be heavier than it looks; a giant stone may become weightless once its forgotten story is heard.
>
> Solve at your own pace with free hints, unlimited undo, and lossless recovery. Meet Wren, Pip, and the First Keeper, uncover what the city chose to forget, and decide what Aetheria should carry into its dawn. No ads. No in-app purchases. No combat.

**Feature bullets:**
- 24 handcrafted puzzles across four story chapters, from a gentle first tilt to the four-beam finale.
- A unique memory-weight twist: reveal what an object remembers to change how much it weighs.
- Move counterweights, shift pivots, and invite living helpers (including a happy memory that can lift).
- Deterministic, readable torque with a signed-mass HUD, three free hint tiers, unlimited undo, and lossless soft-slip recovery.
- Four Relax levels with no fail state, optional memory echoes, and three endings shaped by what you discover.
- Premium offline single-player for Windows PC; keyboard/mouse and controller; no ads, no purchases, no account.

**What's New template:** "Patch {version} — {date}. Fixed: {P1/P2 fixes}. Improved: {accessibility/performance/UI improvements}. Known issues: {list or 'None known'}. Save data remains compatible with v1.x." Never include manipulative or unverified claims.

**Keywords/tags (draft):** puzzle adventure, story rich, 2.5D, relaxing, cozy, single player, no combat, physics puzzle, narrative, exploration, atmospheric, stylized, controller, keyboard, offline, premium. Do not use tags for features not present (e.g., multiplayer, achievements).

**Competitor differentiation:** tactile memory-as-weight twist where story discovery is the mechanical tool; transparent deterministic torque instead of hidden physics; four explicitly no-fail Relax levels; premium no-ads/no-IAP calm design. Do not name or compare against specific competitor games in store copy without legal review.

**Trademark/similarity summary:** title `Balance Beam — The Weight of Memories` requires a trademark and store-search clearance before store page creation (OQ-001). Characters, story, names, art and music are original to this project; no existing game assets or melodies are reused. Preliminary search is not yet complete; no clearance is claimed.

### Preview video storyboard (15–30 s, real gameplay only)

| Time | Visual | On-screen text (short) | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | Tilted floating city skyline; a beam dips heavily; Balan turns to listen. | "Some things are heavier than they look." | `MUS-003` soft opening + `SFX-GP-007` gentle creak. | Hook in first 3 s: tilted world + unusual premise. |
| 3–7 s | Focus view on music box; press Resonate; violet thread rises; mass chip jumps 1.0 → 4.0 st; beam dips. | "Hear what it remembers." | `SFX-MEM-001`, `SFX-MEM-003`, `MUS-006` phrase. | Show the core twist and immediate weight change. |
| 7–11 s | Balan drags brass block to slot +6; torque arc centres; beam clicks level; bridge aligns. | "Find the balance." | `SFX-GP-002`, `SFX-GP-008`, `SFX-GP-009`. | Show readable, satisfying cause and effect. |
| 11–15 s | Pip sits on far anchor with Gran's lantern; Radiant chip shows negative mass; beam rises. | "Joy can lift." | `SFX-LIVE-002`, `SFX-MEM-004`, `MUS-004`. | Show living weights and emotional range. |
| 15–20 s | House windows light, flower boxes bloom, island lifts (`RESTORE-03`); Balan and Pip cheer; petals drift. | "Bring the world back into balance." | `SFX-WORLD-003`, `MUS-004` melody layer. | Show restoration payoff and warmth. |
| 20–26 s | Vault gears, First Balance rings waking, four islands gather at dawn; brief glimpse of three choice cards (no "best" label). | "Every memory has a weight." | `MUS-010` swell, `SFX-WORLD-007`. | Stakes, scale, story and final choice. |
| 26–30 s | Logo lockup `AST-LOGO-001` over dawn balance rings; short "Out now on Windows PC" card. | "Balance Beam: The Weight of Memories — Out now" | `MUS-013` logo sting / final chord. | Title recall and call to action. |

**Screenshot plan:**

| # | Screenshot asset | Caption | Feature proved | Capture method |
|---|---|---|---|---|
| 1 | `STORE-006` | "Every beam remembers." | Core Explore/Focus view, torque arc, Balan, memory object, floating yard. | Real build capture at 1920×1080 composited over plate; no invented UI. |
| 2 | `STORE-007` | "A tiny music box can carry a heavy memory." | Memory shard resonance, violet thread, mass change, Memory Card. | Real build capture of `LVL-01-02`. |
| 3 | `STORE-008` | "Joy can lift a whole span." | Living weight Radiant negative mass, Trust Bell, lift. | Real build capture of `LVL-02-03`. |
| 4 | `STORE-009` | "A floating world worth balancing." | Chapter 4 scale, First Balance rings, restoration. | Real build capture of `LVL-04-06`/map. |
| 5 | `STORE-010` | "Decide what Aetheria carries." | Three-ending choice, optional 12/12 requirement clearly visible if locked. | Real build capture of `SCR-CHOICE-01`; show honest optional count. |

All screenshots use real gameplay; captions are composited text and not baked into the plate prompts. No misleading staged content.

## 4. Soft launch and launch/update checklist

### Soft launch plan (2–4 weeks, `ASM`)

- **Window:** 2–4 weeks before launch; includes closed playtest (10–20 players) plus public demo/Steam page with wishlist capture. Markets: global English storefront; focus feedback from English-speaking puzzle/adventure players.
- **Traffic/sample:** target at least **300 demo players** and **30 completed post-demo surveys** (`ASM`); do not claim statistical confidence from small samples; report limitations.
- **Metrics and gates:**

| Metric | Target / gate (`ASM`) | Decision rule |
|---|---|---|
| Demo tutorial completion | ≥85% of demo starters complete `LVL-01-01` | Fix tutorial if <70%; tune 70–84%; Proceed if ≥85%. |
| Demo Chapter 1 completion (levels 01-01..01-06) | ≥65% of demo starters who finish tutorial | Tune if 50–64%; Fix if <50%. |
| Want to play more (survey) | ≥75% yes | Tune/Fix if <60%; Proceed ≥75%. |
| Enjoyment / fairness median (survey 1–5) | ≥4 / ≥4 | Fix if <3.5; tune 3.5–3.99. |
| Session length | median 20–35 min; no spike >60 min with fatigue comments | Fix pacing if warning. |
| Crash-free sessions (opt-in analytics) | ≥99.5% | Any P0 crash = Stop/Fix before launch. |
| Save recovery failures | 0 reproducible | Any reproducible save loss = Stop/Fix. |
| Store page conversion/wishlists | Observe only; no guaranteed target | Use to plan launch messaging; never manipulate with fake urgency/discount pressure. |
| Review/feedback negative mentions | <5% mentioning unfairness, bugs, greed or ads | Fix root cause; no added pressure. |

- **Decision gates:** `Proceed` = all must-pass gates pass and no open P0/P1; `Tune` = only P2/metrics in tune band, ship patch before launch; `Fix` = one or more must-pass gates fail, fix and re-run affected checks/soft launch segment; `Stop` = core fun/safety/legal/technical issue cannot be resolved within scope, hold launch and reassess. Record decision in Decision Log with evidence and owners.
- **Support readiness:** support contact, FAQ, save-location instructions, crash-report path, review-response templates, rollback build.
- **Exit criteria:** Proceed decision recorded; legal/privacy sign-off; store page approved; final release candidate built from same content; launch date set.

### Launch/update checklist

- [ ] Store assets in required formats and current dimensions (verify current platform policy, `POL-001..005`).
- [ ] Store copy accurate, no guaranteed retention/revenue/addiction claims, no misleading screenshots/tags (ethics rule 15).
- [ ] Privacy policy URL, terms/EULA outline, consent flow, data notice, age rating, system requirements complete.
- [ ] Soft-launch decision Proceed recorded in Decision Log.
- [ ] CI green, smoke 12/12, zero open P0/P1, ethics re-audit PASS, accessibility/loc tests pass, performance/soak pass.
- [ ] Debug/cheat stripped from release (`TC-REL-003`); rollback artifact retained.
- [ ] Support channel and review-response owner ready (response within 3 business days `ASM`).
- [ ] If updating: version/build number incremented, What's New drafted, save compatibility tested, update pipeline uses same CI gates, rollback verified.

## 5. Legal, privacy and compliance

### Age rating and content descriptors

- **Intended audience:** 10+ / E10+ (ASM-004); core audience 16–35 puzzle/adventure players.
- **Content questionnaire prep:** thematic elements (memory, grief, civic forgetting), mild peril of a tilting floating world (no one is harmed), no violence, no blood, no foul language, no sexual content, no drugs/alcohol/tobacco, no gambling, no scary/horror imagery, no user-generated content, no ads, no in-game purchases, optional online analytics (not required).
- **Descriptors to anticipate:** "Mild thematic elements" / "Use of Alcohol and Tobacco: none" / "In-Game Purchases: none" / "Users Interact: no". Final descriptors depend on ESRB/PEGI questionnaires (`POL-010`; OQ-005).
- **Child-directed status:** not specifically directed to children under 13; audience 10+ and general puzzle players. No behavioural advertising, no accounts, no social features, no purchase prompts, no personal data required. If legal review determines child-directed status, disable optional analytics in that build and add any required parent notice before launch.

### Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis (indicative) | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save: progress, story flags, settings, ending choice, Echo Log | Game functionality and persistence | Yes (local only) | Contract / legitimate interest (local device storage) | Player device | Nobody (not transmitted) | Until player deletes save/uninstalls | Delete `save_v1.json` and backup from AppData LocalLow; uninstall removes them; support FAQ provides manual path; dev builds provide a reset-save command | Not applicable (local essential storage) | Same; no personal data. |
| Local settings/consent state | Apply preferences and remember analytics choice | Yes (local only) | Consent/legitimate interest | Player device | Nobody | Until changed/overwritten | Change in Settings or uninstall | Not applicable (local) | Same. |
| Optional analytics events (`ANL-001..022`) | Tune tutorial, difficulty, hints, accessibility adoption, stability and performance; answer design questions | No — opt-in | Consent | Player device during play | Analytics collection endpoint / processor under data-processing agreement; no ad networks | 90 days at collector (`ASM`; confirm in policy) | Withdraw consent in Settings clears local queue and stops future events; request deletion via support with session ID where available; automatic 90-day expiry | Analytics (single opt-in gate covers Technical events) | Default off; no account/device identifier; if child-directed build, disable analytics entirely. |
| Local analytics queue (≤100 events) | Hold events offline until sent | No — opt-in | Consent | Player device | Nobody until sent | Until sent, withdrawn, or app data cleared | Withdrawal clears queue immediately; uninstall removes file | Analytics | Same. |
| Sanitized local error/perf log (≤1 MB rotating) | Diagnose local errors and performance without PII | Yes (local technical) | Legitimate interest / technical necessity | Player device | Nobody (no automatic upload) | Rotated ≤1 MB; overwritten | Delete log file or uninstall | Not applicable (no PII) | No PII; same. |
| Playtest notes and consent forms (moderated sessions) | Evaluate usability, fun, accessibility; document consent | For participants only | Consent | Participant/guardian | Research team only; stored separately from game repo | 12 months after study (`ASM`), then destroyed | Anonymized notes can be deleted on request; consent forms stored securely by producer | Research consent (separate from analytics) | Guardian consent + age-appropriate assent for minors; no recordings of minors without guardian consent. |
| Store/platform purchase and account data | Storefront sale, download, refunds, platform account | Controlled by storefront, not the game | Storefront contract | Storefront platform | Storefront only | Per storefront policy | Via storefront/support | Not collected by game | Storefront age rules apply. |
| Support emails/messages | Respond to player support and privacy requests | Optional user-initiated | Consent/legitimate interest | Player contacting support | Support team / email provider | 12 months after resolution (`ASM`) | Delete after closure or on request | Support | Parent/guardian handles minors' requests. |

**Privacy policy outline (to be drafted/reviewed by legal before store page):** (1) who we are and contact; (2) what the game stores locally and why; (3) optional analytics: what is collected (22 event names, general parameters), what is never collected (no name, email, precise location, contacts, account, device advertising ID, free text), consent and withdrawal; (4) legal bases; (5) retention and deletion; (6) who processes data (analytics endpoint/processor under agreement; no ad networks; storefront handles purchases); (7) international transfers if any; (8) user rights (access, deletion, objection/withdrawal, complaint to authority) and how to exercise them; (9) children's privacy and age rating; (10) security measures (PII-free logs, encrypted transport if transmitted, access controls); (11) changes to policy and effective date; (12) third-party links/storefronts not controlled by us.

- **Consent flow summary:** first launch shows optional `SCR-CONSENT-01`; Accept and Decline equal; decline = analytics off and full play; consent saved locally; withdrawal in Settings stops events and clears queue; no dark patterns, no preselected accept, no gating content on consent.
- **Regional requirements:** GDPR/UK GDPR-style consent and rights (EU/UK), CCPA/CPRA notice/opt-out/deletion (California), COPPA (US under 13 if child-directed), Canadian PIPEDA-style transparency, platform data-safety disclosures. Legal reviewer must confirm before launch (`POL-006..008`); no claim of legal compliance sign-off is made in this design package.
- **Data minimization:** the game never asks for account creation, email, location, contacts, camera, microphone or photos; no unnecessary permissions; no client secrets; no PII in logs; no third-party trackers.
- **Retention/deletion process:** local uninstall removes files; support/privacy deletion requests handled within 30 days (`ASM`, verify legal requirement); analytics rows expire at 90 days; playtest notes destroyed 12 months after study.
- **Children's data:** no behavioural advertising, no accounts, no social sharing, no purchase prompts, no analytics requirement; if target audience or rating makes the app child-directed, analytics is turned off by default policy and parent notice/COPPA review completed before release.
- **Ads/IAP disclosures:** the game contains **no ads** and **no in-app purchases**; store listing states this in the short/long description and feature bullets. No purchase prompt, virtual currency, paid randomness or loot box exists.

### Licence register

All third-party assets, packages and tools used in the build must appear here with proof stored in the project licence folder; rows marked pending must be completed before beta/release.

| Licence ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Unity Editor + Windows Player | Unity Technologies | Engine | Unity licence terms (org seats; verify tier) | Yes under valid licence | Per Unity terms | Per Unity terms | Unity account/org proof at bootstrap | Pending bootstrap |
| `LIC-002` | URP 2D Renderer package | Unity Technologies | Code / package | Unity Companion License | Yes with Unity | No | Yes | `Packages/manifest.json` + Unity licence | Pending bootstrap |
| `LIC-003` | Input System package | Unity Technologies | Code / package | Unity Companion License | Yes with Unity | No | Yes | `Packages/manifest.json` | Pending bootstrap |
| `LIC-004` | TextMeshPro / uGUI | Unity Technologies | Code / package | Unity Companion License (verify package notices) | Yes with Unity | No | Yes | `Packages/manifest.json` + notices | Pending bootstrap |
| `LIC-005` | Unity Localization package | Unity Technologies | Code / package | Unity Companion License | Yes with Unity | No | Yes | `Packages/manifest.json` | Pending bootstrap |
| `LIC-006` | Unity Test Framework | Unity Technologies | Code / package | Unity Companion License | Yes with Unity | No | Yes | `Packages/manifest.json` | Pending bootstrap |
| `LIC-007` | Unity Addressables package | Unity Technologies | Code / package | Unity Companion License | Yes with Unity | No | Yes | `Packages/manifest.json` | Pending bootstrap |
| `LIC-008` | Fraunces font family | Undercase Type / open source project (`AST-FONT-001`) | Font | SIL Open Font License 1.1 (verify source file; OFL permits commercial use and requires licence/attribution retention, not in-game credit necessarily) | Yes under OFL | Retain OFL notice in credits/licence file | Yes under OFL | Download source + OFL.txt stored in `Licences/` | Pending download |
| `LIC-009` | Atkinson Hyperlegible font family | Braille Institute (`AST-FONT-002`) | Font | SIL Open Font License 1.1 (verify source file) | Yes under OFL | Retain OFL notice in credits/licence file | Yes under OFL | Download source + OFL.txt stored in `Licences/` | Pending download |
| `LIC-010` | Original art assets (`AST-*`, `STORE-*`) | Project/commissioned artists; generated outputs per `asset-engine.md` | Art | Project-owned; commissioned work requires written IP assignment | Yes | No (unless artist contract requires credit) | Yes | Signed artist/contractor agreements; generation tool disclosures | Pending production |
| `LIC-011` | Original music, SFX and character vocalisations (`MUS-*`, `SFX-*`) | Project/commissioned audio; AI/generative tools if used | Audio | Project-owned; contractor IP assignment | Yes | No (credit given in credits) | Yes | Signed audio agreements; generated-tool disclosure | Pending production |
| `LIC-012` | `WaterWheelSite/unity-publishing-pipeline` | WaterWheelSite (org-owned private repo) | Build tool | Internal org licence; not distributed | Yes (internal) | No | Per org policy | Repository README/ownership | 2026-12-23 (repo inspected) |
| `LIC-013` | Git LFS | GitHub/open source | Tool | MIT | Yes | No | N/A | Tool licence in dev dependencies | Pending bootstrap |
| `LIC-014` | 3D/2D source tooling (e.g., Blender and layered-art editor) | Open-source/commercial vendors | Tool | GPL/commercial licences as applicable; tools not distributed with game | Yes for tool use | Per tool licence | N/A | Tool licence records at studio | Pending bootstrap |
| `LIC-015` | Fonts/audio generation tools if used | Tool vendors | Tool/service | Verify commercial-use and output-ownership terms before use | Only if terms permit | Per terms | N/A | Stored terms + disclosure in credits/register | Pending production |

### IP clearance and support

- **Trademark/name:** search `Balance Beam` and `Balance Beam: The Weight of Memories` in target storefronts, trademark databases and general web before store page creation; record results and any retitle decision in `DEC` (OQ-001). Title may be generic in the puzzle category, so clearance is a launch gate.
- **Similarity check:** original characters Balan, Wren, Pip, the First Keeper; original setting Aetheria; original mechanics expression; no copied art, UI layouts, music, melodies, sound effects, story text or existing game names. Review art/characters against well-known IP before content lock. Commissioned work requires written ownership assignment and licence proof in `Licences/`.
- **AI-generated content disclosure:** if art/audio/text generation tools are used, record tool, date, prompt/asset IDs and terms in the licence register; comply with storefront AI disclosure requirements (verify current policy) and ensure no third-party IP/voice imitation. Human review/editing required before acceptance.
- **Terms/EULA outline:** licence to use game for personal entertainment; no reverse engineering except permitted; no warranty to extent permitted; local save data responsibility; support/refund via storefront policy; privacy policy incorporated; age/rating notice. Legal reviewer drafts before launch; not required for design baseline.
- **Support:** support contact and FAQ URL configured by producer before store page (do not ship a dead contact); response target 3 business days (`ASM`); include save location, backup recovery, refund routing to storefront, accessibility feedback, privacy/deletion requests.
- **Security:** no secrets/keys in client; no PII in logs; no unnecessary OS permissions; local save has no sensitive data; any future analytics endpoint uses encrypted transport and access control; third-party packages pinned and reviewed.
- **Incident process:** detect (reviews/support/telemetry/crash) → assess severity (privacy/purchase/ad/policy = P0) → disable affected feature via local build flag/config kill switch if applicable → notify owner/legal within 24 hours → fix → test → patch → document in Decision Log and incident record. For a storefront policy issue, consult `policy-register.md` and storefront support; for privacy incident, follow legal notification obligations.

## 6. Sign-off and handoff

| Role | Name / owner | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | WaterWheelSite product owner (to confirm) | Design baseline accepted (pending user review) | 2026-12-23 (package issued) | Budget/staffing `ASM` (OQ-002); launch date set by producer at M5/M6 gate |
| Game / narrative design | Design lead (Claude package author for this run) | Design complete; prototype/playtest pending | 2026-12-23 | Gate 4 `HOLD` (OQ-004); OQ-006/007/008 creative choices open |
| Technical lead | Technical lead (assign at bootstrap) | Technical plan accepted for bootstrap | 2026-12-23 | Unity patch/package versions pinned at bootstrap; Windows pipeline lane OQ-010 |
| Art director | Art director (assign at kickoff) | Art direction and asset prompt pack accepted | 2026-12-23 | Asset production and visual review pending; font proofs pending |
| QA lead | QA lead (assign at bootstrap) | Test plan and gate protocol accepted | 2026-12-23 | All execution/evidence `HOLD`; prototype and release tests not yet run |
| Legal / privacy reviewer | External/shared reviewer (assign before store page) | Placeholder review required | Pending | Privacy policy, EULA, trademark search, age rating, licence proofs pending (OQ-001, OQ-005) |
| User / owner authorized in chat | User (`hanzala`, WaterWheelSite) | Authorized creation of repo and design package; design approval to confirm at review | 2026-12-23 | No approval was requested during generation; final sign-off remains the user's |

**Handoff note:** this Standard package is design-complete. Gate 4 prototype result and Gate 6 release readiness are honestly `HOLD` until real build/playtest/legal evidence exists. Next actions: (1) user reviews the package and confirms/revises `ASM-001..020`; (2) bootstrap Unity project and pin package versions; (3) run 2-week prototype and Gate 4 playtest; (4) resolve OQ-001..011 by owners; (5) then proceed to vertical slice and production.

## 7. Acceptance criteria

- [x] Policy register has `POL-001..POL-012` with source URL, date recorded, conservative value, owner and review date; every platform-specific claim points to it and says verify current policy where unverified.
- [x] MVP scope, cut list, post-launch backlog, definitions of done, roles, milestones, budget assumptions, build-start gate and 14 risks are recorded; all durations/cost figures labelled `ASM`.
- [x] Store checklist, copy, feature bullets, What's New template, keywords, differentiation, IP summary, preview video storyboard, screenshot plan and store asset prompts are delivered.
- [x] Soft-launch plan has 2–4 week window, metrics and Proceed/Tune/Fix/Stop decision gates (`ASM`).
- [x] Age rating prep, privacy policy outline, data inventory, consent flow, children's rules, no-ads/no-IAP disclosures and regional review notes are specified.
- [x] Licence register covers engine, packages, fonts, art, audio, tools; pending proofs are flagged, not fabricated.
- [x] IP/trademark clearance is recorded as pending (OQ-001), not claimed complete.
- [x] 90-day post-launch plan includes rollback/kill-switch and review cadence.
- [x] Legal/privacy sign-off owner and pending status are recorded; no store copy promises retention, revenue or addiction.
