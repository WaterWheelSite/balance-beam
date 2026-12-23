# Balance Beam — The Weight of Memories

A 2.5D story-driven puzzle adventure about **Balan**, a small mechanical caretaker who balances a floating world by uncovering what objects and people remember.

> Some things are heavy because of what they are. Others are heavy because of what they carry.

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package, not a Unity project or playable build.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document, register snapshots, traceability summary and self-check.
- **Progress & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — 461 generated-output prompts (visual, animation, SFX, music, store) plus 2 source-only fonts.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, objects, tutorial, recovery | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic torque, memory mass, update order | [`simulation.md`](.docs/gameplan/simulation.md) |
| 24 levels, difficulty curve, 8 full samples, data format | [`levels.md`](.docs/gameplan/levels.md) |
| Cast, 28 story beats, 3 endings, restoration milestones | [`narrative.md`](.docs/gameplan/narrative.md) |
| 17 screens, UI tokens, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| 6-step reward colour ladder and 18 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| Art direction, 2.5D look, asset register inventory | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 148 animations, 86 SFX outputs, 22 music stems, haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, systems, save, performance, CI | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Accessibility and English localization workflow | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Opt-in analytics, privacy, KPIs | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| Ethics audit (`EQ-01..EQ-21`, 62 rows) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| 76 test cases, playtest protocol, gate outcomes | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store, legal, privacy, licences, production plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; 3D-rendered sprites on layered 2D sets.
- **Scope:** 4 chapters × 6 handcrafted puzzles = 24 levels; 12 optional memory shards; 3 endings.
- **Core rule:** `netTorque = fixedTorque + Σ(effectiveMass × (slot − pivot))`; balanced at `abs(netTorque) <= 0.5 st·sp`; memory shards change effective mass (Burden heavy, Radiant lift, Release weightless).
- **Platform / model (assumption, pending confirmation):** Windows PC (Steam), keyboard+mouse and gamepad, English, premium one-time purchase; no ads, IAP, subscriptions, live ops or notifications.
- **Assets:** 120 base `AST-*` assets → 193 visual outputs; 148 animation sheets; 86 SFX variants; 22 music stems; 12 store assets; 2 open-licence font families; **461 generated prompts + 2 source-only fonts, zero missing**.

## Status

- **Design package:** complete (Gates 1, 2, 3 and 5 pass at design level).
- **Prototype result:** `HOLD — awaiting prototype test results` (no prototype build or playtest has been run).
- **Release readiness:** `HOLD — verification pending` (no build, automated test run, performance run, legal/trademark or age-rating sign-off yet).
- **Next steps:** review and confirm `ASM-001..ASM-024`, resolve the 11 open questions by milestone, bootstrap Unity, run the 3-level greybox prototype Gate 4 playtest, then proceed to vertical slice and production.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
python tools/validate_package.py
python tools/verify_level_solutions.py
```

`validate_package.py` checks required deliverables, registers, 17 screens, 24 levels, 28 story beats, 12 optional shards, 461 prompt rows + 2 fonts, asset register, traceability, ID references and the two JSON level samples (including canonical-solution replay). `verify_level_solutions.py` checks the arithmetic of all 24 canonical solutions.

Regenerate generated docs after changing the structured specs:

```powershell
python tools/build_animation_audio.py
python tools/build_assets.py
python tools/build_traceability.py
python tools/build_id_registry.py
```

## Working assumptions

All values marked `ASM` in `.docs/gameplan/registers/assumptions.md` are starting assumptions pending user confirmation or measured evidence — notably the Standard preset, Windows PC launch, premium model, audience, team size/timeline, balance constants, 3D-rendered sprite pipeline and English-only launch. See `registers/decision-log.md` for resolved decisions and `registers/open-questions.md` for items awaiting owners.
