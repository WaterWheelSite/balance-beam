# Analytics and Privacy — Opt-in, Minimal, PII-free

Owner of event schema, consent gating, KPI definitions, warning-sign decision rules, technical health and experiment safeguards. Legal disclosure/data inventory live in `release-legal.md` §5; platform services sit behind interfaces per `technical-plan.md`; ethics rules live in `references/ethics.md` (rules 13–14). Analytics is active only for optional tuning and playtest evidence; there are no ads, purchases, user accounts, cloud services or live operations.

## 1. Principles and privacy

- **Opt-in only.** `analyticsConsent` defaults to **false**. No event is sent, persisted or queued before explicit acceptance on `SCR-CONSENT-01`. Declining is visually identical in weight to accepting and leaves the whole game playable. Withdrawal is available in Settings and clears the pending queue.
- **Minimal schema.** Exactly 22 events answer stated design questions. No personal data, precise location, contacts, account identifiers, IP-based profiling, advertising IDs, free-text, device fingerprints, file paths or tokens are collected.
- **No ads, no purchases, no tracking across apps.** No ad personalisation SDK, no purchase events, no third-party trackers. The event wrapper is vendor-neutral and routes through an abstract `IAnalytics` interface (`SYS-013`).
- **Offline-first queue.** Events are tagged with a random per-session `session_id` (not persisted across restarts) and a per-event dedupe key. Queue cap **100** events; when full, drop the oldest; queue is saved only if consent is true; on withdrawal or consent set false, queue is cleared immediately. Sending is best-effort; failure never affects play.
- **PII-free logs.** Errors are logged as sanitized `error_key` + `screen_id` + build version only; no stack paths, usernames or save contents. Diagnostics logs rotate at 1 MB.
- **Healthy engagement, not pressure.** Retention metrics are observed for learning, never converted into streaks, notifications, ads or pressure. If warning signs appear, fix the design; never add pressure, ads or grind (`modules/analytics-and-privacy.md` §1).
- **Child safety.** No behavioural advertising, no account, no social features, no purchase prompts and no unnecessary data. The same minimal opt-in schema applies to all players; if age-rating review changes child-directed status, analytics may be disabled entirely and only local playtests used.

## 2. Event schema

Event names are `snake_case`, version `1`, documented below. The abstract analytics wrapper validates event name/version/parameter types before queuing; unknown fields are dropped. Consent category `Analytics` and `Technical` are both gated by the single optional analytics consent; `Consent` denotes the local consent transition event that is only sent after consent is granted.

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App launch to Main Menu when consent is already true; first launch after accepting consent also queues one `app_open`. | `build_version: string, required`; `locale: string, required`; `save_present: bool, required`; `first_run: bool, required` | Analytics | Yes | `app_open:<session_id>:<launch_index>` | Technical health and onboarding funnel start. |
| `ANL-002` | `session_start` | 1 | Entering Main Menu from splash/reload; not fired again for overlay returns. | `session_id: string, required`; `entry_screen: string, required`; `consent_state: bool, required` | Analytics | Yes | `session_start:<session_id>` | Session length and flow. |
| `ANL-003` | `session_end` | 1 | App closes/returns to desktop, or focus loss ends a session after 60 s pause. | `session_id: string, required`; `duration_ms: int, required`; `end_reason: string, required` (`level_complete`, `user_quit`, `app_backgrounded`, `error`); `levels_completed: int, required`; `screen_id: string, required` | Analytics | Yes | `session_end:<session_id>` | Session health; detect unusually long sessions with falling enjoyment. |
| `ANL-004` | `consent_changed` | 1 | User accepts consent (sent); decline is stored locally only and not sent. | `granted: bool, required`; `source: string, required` (`first_launch`, `settings`, `withdrawal`) | Consent | Yes | `consent_changed:<session_id>:<sequence>` | Audit consent state changes; count opt-in rate without pressure. |
| `ANL-005` | `tutorial_step` | 1 | Tutorial prompt shown or step completed in `LVL-01-01..LVL-01-03`. | `tutorial_id: string, required`; `step_id: string, required`; `step_state: string, required` (`shown`, `completed`, `wrong_input`) | Analytics | Yes | `tutorial_step:<session_id>:<tutorial_id>:<step_id>:<step_state>` | Locate tutorial confusion points. |
| `ANL-006` | `tutorial_complete` | 1 | Tutorial flag set (completed or skipped) after `LVL-01-03` or Skip Tutorial. | `completed: bool, required`; `skipped: bool, required`; `duration_ms: int, required` | Analytics | Yes | `tutorial_complete:<session_id>` | Onboarding funnel; target completion ≥85%. |
| `ANL-007` | `level_start` | 1 | `SCR-GAME-01` becomes playable (`Explore` entered) for a level. | `level_id: string, required`; `tier: string, required`; `type: string, required`; `attempt_index: int, required`; `from_retry: bool, required` | Analytics | Yes | `level_start:<session_id>:<level_id>:<attempt_index>` | Level funnel, first-attempt rate, quit points. |
| `ANL-008` | `level_solved` | 1 | `Solved` fires and save succeeds. | `level_id: string, required`; `duration_ms: int, required`; `slips: int, required`; `hints_used: int, required`; `resets: int, required`; `optional_found: int, required`; `optional_total: int, required`; `attuned: bool, required`; `assist_used: bool, required` | Analytics | Yes | `level_solved:<session_id>:<level_id>:<attempt_index>` | Difficulty, hint dependency, optional-shard engagement. |
| `ANL-009` | `level_quit` | 1 | `Leave to Map` confirmed or app closes while a level is in progress and not Solved. | `level_id: string, required`; `duration_ms: int, required`; `resets: int, required`; `undo_count: int, required`; `solved: bool (false), required` | Analytics | Yes | `level_quit:<session_id>:<level_id>:<entry_sequence>` | Identify levels with high abandonment; never used to pressure. |
| `ANL-010` | `memory_resonated` | 1 | A memory shard changes to Revealed (required or optional). | `level_id: string, required`; `shard_id: string, required`; `shard_type: string, required` (`Burden`/`Radiant`/`Release`); `optional: bool, required`; `order_index: int, required` | Analytics | Yes | `memory_resonated:<session_id>:<level_id>:<shard_id>` | Check whether players engage with resonance before moving; support core-fun validation. |
| `ANL-011` | `hint_used` | 1 | Hint panel opens or Next Tier is pressed. | `level_id: string, required`; `tier: int, required 1..3`; `context: string, required` (`explore`, `focus`, `pause`, `cycle`); `beam_id: string, optional` | Analytics | Yes | `hint_used:<session_id>:<level_id>:<tier>:<entry_sequence>` | Hint accessibility and clarity issues; target hint rate ≤40% of attempts. |
| `ANL-012` | `undo_used` | 1 | Undo applies a spatial action. | `level_id: string, required`; `action_type: string, required` (`moveObject`, `shiftPivot`, `inviteLiving`); `history_depth_after: int, required` | Analytics | Yes | `undo_used:<session_id>:<level_id>:<sequence>` | Friction signal; high undo can mean unclear feedback. |
| `ANL-013` | `reset_used` | 1 | Reset or Restart Level confirmed. | `level_id: string, required`; `moves_since_start: int, required`; `resets_in_attempt: int, required` | Analytics | Yes | `reset_used:<session_id>:<level_id>:<resets_in_attempt>` | Frustration/difficulty signal. |
| `ANL-014` | `slip_occurred` | 1 | Stress accumulator reaches 60 ticks and `Slip` modal opens. | `level_id: string, required`; `beam_id: string, required`; `overload_centi: int, required`; `attempt_slip_index: int, required` | Analytics | Yes | `slip_occurred:<session_id>:<level_id>:<attempt_slip_index>` | Tune overload threshold/stress window; target slip rate ≤30%. |
| `ANL-015` | `assist_offered` | 1 | Quiet lower-load assist card is shown after 3 slips on the same level in a session. | `level_id: string, required`; `slip_count: int, required (3)` | Analytics | Yes | `assist_offered:<session_id>:<level_id>:<offer_index>` | Check assist reach and fairness. |
| `ANL-016` | `assist_used` | 1 | Player accepts or declines the assist card. | `level_id: string, required`; `accepted: bool, required`; `slip_count: int, required` | Analytics | Yes | `assist_used:<session_id>:<level_id>:<offer_index>` | Understand whether assist helps or signals an unfair level. |
| `ANL-017` | `story_beat` | 1 | A story beat is advanced to its last line, skipped, or replayed; epilogues included with `beat_id=EPI-*`. | `beat_id: string, required`; `skipped: bool, required`; `replay: bool, required`; `level_id: string, optional` | Analytics | Yes | `story_beat:<session_id>:<beat_id>:<replay>:<entry_sequence>` | Pacing and skip rate; high skip rate on a beat flags copy length/clarity. |
| `ANL-018` | `setting_changed` | 1 | Any Settings control changes (debounced 500 ms). | `setting_key: string, required`; `value_bucket: string, required`; `screen_id: string, required` | Analytics | Yes | `setting_changed:<session_id>:<setting_key>:<value_bucket>:<minute_bucket>` | Accessibility adoption (reduced motion, text scale, patterns, high contrast, volumes) without sensitive values. |
| `ANL-019` | `echo_log_opened` | 1 | Echo Log / Story Log / Echo Theatre opens. | `tab: string, required` (`echo`, `story`, `theatre`); `optional_found: int, required 0..12` | Analytics | Yes | `echo_log_opened:<session_id>:<tab>:<minute_bucket>` | Whether optional echoes and story logs are discovered. |
| `ANL-020` | `ending_chosen` | 1 | Final ending confirmed on `SCR-CHOICE-01`. | `ending_id: string, required` (`ENDING-01`/`ENDING-02`/`ENDING-03`); `optional_found: int, required 0..12`; `attempts_finale: int, required` | Analytics | Yes | `ending_chosen:<session_id>:<ending_id>` | Understand ending distribution and whether optional shards gate is discovered; no moral ranking. |
| `ANL-021` | `error_logged` | 1 | Handled error modal or failed save/load/asset load occurs. | `error_key: string, required`; `screen_id: string, required`; `build_version: string, required`; `severity: string, required` (`warn`/`error`) | Technical | Yes | `error_logged:<session_id>:<error_key>:<occurrence>` | Stability and save health; no stack/PII. |
| `ANL-022` | `perf_sample` | 1 | Every 60 s of active gameplay during QA/playtest builds (release sampling optional, consent-gated). | `level_id: string, optional`; `avg_fps_bucket: string, required`; `p95_frame_ms_bucket: string, required`; `memory_mb_bucket: string, required`; `build_version: string, required` | Technical | Yes | `perf_sample:<session_id>:<sample_index>` | Device performance distribution; no device identifiers. |

**Funnel coverage:** onboarding `ANL-001/002/005/006/007/008`; level funnel `ANL-007/008/009/011..016`; engagement `ANL-003/017/019`; fairness/frustration `ANL-005/009/011..016`; finale `ANL-019/020`; technical health `ANL-021/022`; consent `ANL-004`. Ad and purchase funnels are `N/A — no ads, IAP, subscriptions or live ops (DEC-006)`.

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values; validate in prototype, vertical slice and soft launch. A small sample or convenience playtest never proves statistical confidence; report sample size and limitations.

| KPI | Formula | Window / segment | Target (`ASM`) | Use |
|---|---|---|---|---|
| Tutorial completion | sessions with `tutorial_complete` where `completed=true` and `skipped=false`, divided by sessions with a first `level_start` for `LVL-01-01` | First session | ≥85% | Onboarding clarity. |
| Tutorial skip rate | `tutorial_complete` with `skipped=true` / all `tutorial_complete` | First session | ≤20% | Detects long/confusing tutorial; skip is allowed but high skip signals friction. |
| First-attempt solve rate (per level) | count `level_solved` with `attempt_index=1` / count `level_start` with `attempt_index=1` | Per level | Tutorial ≥85%; Easy ≥80%; Medium 60–75%; Hard 50–65%; Expert 45–55%; Relax ≥85% | Difficulty curve calibration. |
| Level abandon rate | count `level_quit` / count `level_start` (unique attempt) | Per level | ≤15% (non-Relax), warning >25% | Find unfair or confusing levels; fix design, never pressure. |
| Slip rate | attempts with ≥1 `slip_occurred` / `level_start` attempts | Non-tutorial, non-Relax | ≤30% (warning >40%) | Tune overload threshold/stress window/assist. |
| Hint usage rate | attempts with ≥1 `hint_used` / `level_start` attempts | Per level | ≤40% (warning >60%) | Check rule clarity and hint quality. |
| Assist acceptance | `assist_used.accepted=true` / `assist_offered` | Per level | 25–50% (warning offers >15% of attempts) | Verify assist is helpful without becoming the default path. |
| Memory-before-move rate | levels with `memory_resonated` before first `ANL-012/013`? Use event order in session | `LVL-01-02`, `LVL-02-02`, `LVL-03-03` | ≥50% reveal the required shard before first reset | Check the "listen first" intended behavior. |
| Session length | median of `session_end.duration_ms` | First week | 20–35 min; warning >60 min with falling satisfaction | Pacing; no forced length target. |
| Chapter continuation | sessions with `level_start` chapter N+1 / sessions with `level_solved` last level of chapter N | First week | ≥70% (soft-launch gate) | Story pull and chapter-end clarity. |
| Optional-shard discovery | median `optional_found` at `ending_chosen` / 12 | Finale | 35–70%; all-12 rate observed separately | Whether optional echoes are inviting, not compulsory. |
| Ending distribution | count `ending_chosen` by `ending_id` | Finale | Observe; no target ranking | Ensure all choices feel available; Perfect Balance gate clarity. |
| Crash-free sessions | sessions without `error_logged.severity=error` crash/abnormal exit / all sessions | Rolling 7 days | ≥99.5% | Release gate; P0 blocker if below. |
| Save failure rate | sessions with save-related `error_logged.error_key` / all sessions | Rolling 7 days | ≤0.1% (0 during QA gate) | Save reliability. |
| Performance health | `perf_sample` p95 frame-time bucket ≤22 ms on min-spec | Per build/device class | ≥90% of samples | Performance budget validation. |
| Consent opt-in rate | accepted consents / consent screens shown | First launch | Observe only; never optimise with pressure | Understand sample bias; no incentive or gate. |

## 4. Warning-sign decision rules

| KPI / signal | Warning threshold (`ASM`) | Likely cause | Design action | Owner | Review cadence |
|---|---|---|---|---|---|
| Tutorial completion | <70% or wrong-input `tutorial_step` >2 per session | Prompt timing, unclear target, control confusion | Simplify prompt, increase highlight contrast, add keyboard/gamepad glyph, re-test | Game designer + UI | Per playtest/build |
| Level abandon rate | >25% on a non-Relax level | Unclear goal, excessive steps, too many shards, stress anxiety | Add clarity/hint, lower action complexity, adjust slip/stress, consider relief variant | Level designer | Weekly during content/soft launch |
| Slip rate | >40% on a non-tutorial/non-Relax level | Overload threshold too tight, stress timer too short, warning invisible | Increase stress window/assist, strengthen warning, re-run solver/playtest | Game designer | Weekly |
| Hint usage | >60% on a level | Rule not readable or solution non-obvious | Improve HUD/mass labels, add worked prompt, simplify level | Game designer + UI | Weekly |
| Assist offered | >15% of attempts on a level | Level unfair or difficulty spike | Redesign level or lower load; do not sell help | Level designer | Weekly |
| Memory-before-move rate | <30% on a memory tutorial level | Reveal action not salient or seems optional | Strengthen prompt/shine, make required shard objective visible, test | Game designer | Prototype/vertical slice |
| Chapter continuation | <55% at chapter boundary | Story beat pacing or chapter closure unclear | Improve chapter closer, show next chapter preview truthfully, check save/transition | Narrative designer | Soft launch |
| Optional-shard discovery | Median <2/12 at finale | Optional markers too hidden or counterintuitive | Increase optional marker visibility, Echo Log hints, no forced grind | Level designer | Soft launch |
| Session length + satisfaction | Median >60 min with negative survey/feedback or fatigue comments | Sections too long, no clear stopping point | Strengthen session closure and save messaging, split levels | Game designer | Playtest/soft launch |
| Crash-free sessions | <99.5% | Code/asset/save defect | Stop release, fix P0, hotfix, verify | Technical lead | Per build / daily launch |
| Save failures | Any reproducible failure or rate >0.1% | Disk write/corruption/migration bug | Block release; fix save/migration; test backups | Technical lead | Per build / daily |
| Performance p95 | >22 ms on min-spec >10% samples | Background/particles/audio over budget | Reduce effects/quality tier, pool, re-profile | Technical lead | Per build / weekly |
| Consent opt-in | <15% after 2 weeks | Consent copy unclear | Clarify purpose/value in plain language; never gate play or incentivise | Producer | Monthly |
| Reviews/feedback | Negative mentions of unfairness, ads, greed, bugs >5% of new reviews | Design/quality issue | Fix root cause; no added monetisation/pressure | Producer + designer | Weekly launch / monthly after |

If warning signs appear, always fix the design first. Never respond with more pressure, more ads, more grind, notifications or manipulative copy.

## 5. Technical health, experimentation and safeguards

- **Technical events:** `ANL-021 error_logged` and `ANL-022 perf_sample` cover crashes/abnormal exits (via next-launch session markers), startup/level load time buckets, FPS/frame-time/memory samples, save failures, analytics queue drops and offline queue depth (local-only diagnostics). Logs are sanitized; no full paths, usernames, tokens or save content.
- **Sampling:** QA/playtest builds sample perf every 60 s; release sampling is optional and consent-gated. Queue drops are counted locally and reported only as a count bucket.
- **Feature flags / kill switches:** the product is offline and content is versioned in the build; runtime flags exist only for QA (debug menu) and are stripped from release. No remote config, ad switch, event switch or content server exists. If future updates add optional telemetry, a local kill switch `analyticsEnabled` defaults false when config is missing.
- **A/B tests:** only presentation, tutorial wording, hint wording or reward presentation, within ethical guardrails. No tests of manipulative pressure, pay-to-win, hidden costs, fake urgency, consent dark patterns or variable paid rewards. Each test pre-registers sample size, primary metric, guardrail metrics (tutorial completion, fairness, satisfaction, crash-free) and rollback rule; results go in the Decision Log. At Standard prescriptive scope, no A/B tests are planned before release; the framework is documentation only.
- **Playtest measurement:** moderated prototype and vertical-slice sessions follow `test-notes.md` §4; telemetry is supplementary, not a substitute for observed comprehension and Thank You Test.
- **Data retention/deletion:** collector retains event rows for **90 days** (`ASM`; confirm in privacy policy) then deletes; no persistent user identifier means deletion-by-session is immediate via support request if a session id is supplied. Local queue/consent cleared on withdrawal; uninstall removes local files. Data inventory is in `release-legal.md` §5.

## 6. Acceptance criteria

- [x] Event schema covers required tracking (sessions, tutorial, level start/win/fail-or-quit, hints, settings, consent, errors) with version, parameters, consent category, offline rule, dedupe key and purpose; 22 events `ANL-001..ANL-022`.
- [x] No event fires before required consent; reject is as easy as accept and play is unchanged; withdrawal clears queue and stops future events.
- [x] Event names are `snake_case`, versioned and routed through an abstract wrapper; no vendor is named.
- [x] Funnels and KPIs have formulas, targets labelled `ASM` and decision rules.
- [x] Technical health events and log sanitization are specified.
- [x] Experiments have guardrails and rollback; no manipulative tests are permitted.
- [x] Warning-sign rule is explicit: fix the design, not pressure/ads.
- [ ] Build/consent execution evidence is pending (`HOLD — verification pending`; `TC-ANL-001..003`).
