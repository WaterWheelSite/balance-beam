"""Build registers/traceability.csv linking every requirement to design, system, component, asset/data and tests."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "registers" / "traceability.csv"

# requirement_id: (design, system, component, asset_or_data, tests, evidence)
ROWS = {
    "REQ-001": ("MECH-001, MECH-002; mechanics.md §1–2; simulation.md §3", "SYS-002, SYS-003, SYS-005", "CMP-001, CMP-006, CMP-008", "CTRL-01..14; AST-UI-003, AST-UI-041; SCR-GAME-01", ["TC-INP-001", "TC-INP-002", "TC-GP-001"], "mechanics.md §2; controls table; traceability design row"),
    "REQ-002": ("MECH-002; simulation.md §2–5; VAL-SIM-01/05", "SYS-003", "CMP-002", "PARAM-02..10; balance-level/1 beams", ["TC-GP-002", "TC-GP-003", "TC-GP-004"], "simulation.md §2–4; integer torque rule"),
    "REQ-003": ("MECH-004; mechanics.md §4; simulation.md §2–4; VAL-SIM-02", "SYS-003, SYS-004", "CMP-002, CMP-003, CMP-008", "OBJ-005..OBJ-008; AST-UI-011, AST-UI-012; AST-VFX-003..006", ["TC-GP-005", "TC-GP-006", "TC-GP-007"], "mechanics.md §4 objects; simulation.md effective mass"),
    "REQ-004": ("MECH-007; mechanics.md §3; simulation.md §4; VAL-SIM-04", "SYS-003, SYS-005", "CMP-002, CMP-006", "OBJ-002, OBJ-011, OBJ-012; levels goals", ["TC-GP-008", "TC-GP-009"], "mechanics.md §3 win condition; simulation.md update order"),
    "REQ-005": ("MECH-008; mechanics.md §3, §8; simulation.md §4; VAL-SIM-03", "SYS-003, SYS-005, SYS-008", "CMP-002, CMP-006, CMP-008", "OBJ-015; SCR-SLIP-01; PARAM-05/06; DM-013", ["TC-GP-010", "TC-GP-011", "TC-GP-012"], "mechanics.md §3 fail condition; ASM-011"),
    "REQ-006": ("MECH-001..MECH-011; mechanics.md §6; levels.md LVL-01-01..03", "SYS-005, SYS-012, SYS-014", "CMP-006, CMP-011, CMP-013", "LVL-01-01..LVL-01-03; SCR-LEVEL-INTRO-01; AST-UI-041/042", ["TC-GP-013", "TC-GP-014", "TC-A11Y-004"], "mechanics.md §6 tutorial table"),
    "REQ-007": ("MECH-010; mechanics.md §7; levels.md §5", "SYS-007", "CMP-005, CMP-008", "SCR-HINT-01; level hintSolution data", ["TC-GP-015", "TC-GP-016"], "mechanics.md §7; solver in levels.md §5"),
    "REQ-008": ("MECH-010; mechanics.md §3, §8; simulation.md §4", "SYS-005, SYS-003", "CMP-006, CMP-002", "CTRL-09, CTRL-10; SCR-PAUSE-01; DM-018", ["TC-GP-017", "TC-GP-018"], "mechanics.md §3 reset/restart rules"),
    "REQ-009": ("levels.md §1–2; 24-level launch map", "SYS-006, SYS-008", "CMP-004, CMP-007", "LVL-01-01..LVL-04-06; SCR-MAP-01; data/levels", ["TC-LVL-001", "TC-LVL-002"], "levels.md §2 table; 24 IDs"),
    "REQ-010": ("levels.md §3, §5; balance-level/1; VAL-SIM-05/06", "SYS-006, SYS-007, SYS-017", "CMP-004, CMP-005", "data/levels/LVL-01-02.json; data/levels/LVL-04-06.json", ["TC-LVL-003", "TC-LVL-004", "TC-LVL-005"], "levels.md §3 validation rules; §5 pipeline"),
    "REQ-011": ("narrative.md §1–4; 28 STB beats; CH-01..04", "SYS-012, SYS-015", "CMP-013, CMP-011", "STB-001..STB-028; SCR-STORY-01; CH-01..CH-04", ["TC-NAR-001", "TC-NAR-002"], "narrative.md §2–4"),
    "REQ-012": ("narrative.md §3, §8; MECH-011; DEC-007", "SYS-012, SYS-008, SYS-014", "CMP-013, CMP-007, CMP-008", "SCR-CHOICE-01; SCR-EPILOGUE-01; EPI-001..EPI-003; ENDING-01..03", ["TC-NAR-003", "TC-NAR-004"], "narrative.md §8 choice rules; ASM-016"),
    "REQ-013": ("narrative.md §6; RESTORE-01A..08; art-assets.md §5", "SYS-012, SYS-009", "CMP-013, CMP-008, CMP-009", "RESTORE-01A..08; AST-WORLD-001A..008; ANM-WORLD-001A..008; ANM-BG-*", ["TC-NAR-005", "TC-UI-005"], "narrative.md §6 restoration milestones"),
    "REQ-014": ("technical-plan.md §3; save_v1 schema; migration chain", "SYS-008, SYS-001, SYS-018", "CMP-007, CMP-011", "save_v1.json; SCR-SYSTEM-01; CMP-007", ["TC-SAVE-001", "TC-SAVE-002", "TC-SAVE-003", "TC-SAVE-004"], "technical-plan.md §3 atomic save/migration"),
    "REQ-015": ("screens-and-ui.md §1–2, §7–9; 17 screens", "SYS-009, SYS-001", "CMP-008", "SCR-SPLASH-01..SCR-SYSTEM-01; AST-UI-*; ANM-UI-*", ["TC-UI-001", "TC-UI-002", "TC-UI-003", "TC-UI-004"], "screens-and-ui.md §1–2 screen map/specs"),
    "REQ-016": ("accessibility-localization.md §1–6; ethics EQ-19; TC-A11Y", "SYS-014, SYS-009, SYS-011", "CMP-011, CMP-008, CMP-010", "AST-UI-*; ANM-*; SFX-*; AST-VFX-*; settings data", ["TC-A11Y-001", "TC-A11Y-002", "TC-A11Y-003", "TC-A11Y-004", "TC-A11Y-005", "TC-A11Y-006"], "accessibility-localization.md §1–6"),
    "REQ-017": ("accessibility-localization.md §7; DEC-010; ASM-008", "SYS-015, SYS-014", "CMP-011", "AST-FONT-001/002; localization string tables; AST-LOGO-001", ["TC-LOC-001", "TC-LOC-002"], "localization keys/wrapping rules; no baked text"),
    "REQ-018": ("ethics-audit.md ETH-001..062; DEC-006; product model", "SYS-005, SYS-013", "CMP-006, CMP-012", "No monetization assets; all screens; release-legal.md §1", ["TC-ETH-001", "TC-ETH-002"], "ethics-audit.md; module-activation.md N/A rows"),
    "REQ-019": ("analytics-privacy.md §1–2, §5; DEC-014; 22 events", "SYS-013, SYS-014", "CMP-012, CMP-011", "ANL-001..ANL-022; SCR-CONSENT-01; SCR-SETTINGS-01", ["TC-ANL-001", "TC-ANL-002", "TC-ANL-003"], "analytics-privacy.md event schema/consent"),
    "REQ-020": ("animation-audio.md §5–6; SFX/MUS/HAP tables; DM rows", "SYS-011", "CMP-010", "SFX-* (86 outputs); MUS-* (22 stems); HAP-001..003", ["TC-AUD-001", "TC-AUD-002", "TC-AUD-003"], "animation-audio.md §5–6; asset-engine Batch 3–4"),
    "REQ-021": ("animation-audio.md §1–4; reward-map.md; ANM register", "SYS-009, SYS-010, SYS-011", "CMP-008, CMP-009, CMP-010", "ANM-* (148); AST-VFX-*; AST-CHAR-*; AST-BG-*", ["TC-ANM-001", "TC-ANM-002", "TC-ANM-003"], "animation-audio.md §2 animation register"),
    "REQ-022": ("art-assets.md §1–4, §6; data/asset-register.csv", "SYS-009, SYS-010", "CMP-009, CMP-014", "AST-* (120 base, 193 outputs); STORE-001..012; asset register", ["TC-ART-001", "TC-ART-002", "TC-ART-003"], "art-assets.md 2.5D look system/register"),
    "REQ-023": ("technical-plan.md §5 budgets; ASM-017", "SYS-016", "CMP-002, CMP-010, CMP-014", "Perf budgets in tech plan; quality config", ["TC-PERF-001", "TC-PERF-002", "TC-PERF-003"], "technical-plan.md §5 performance budgets"),
    "REQ-024": ("technical-plan.md §1, §6; profile platform; ASM-002", "SYS-001, SYS-002, SYS-008", "CMP-001, CMP-007, CMP-009", "Windows build; input presets; screen layouts; POL-011", ["TC-PLAT-001", "TC-PLAT-002", "TC-PLAT-003"], "technical-plan.md §6 platform adaptation"),
    "REQ-025": ("profile.md §Smallest prototype; test-notes.md §5; VAL-GATE4", "SYS-005, SYS-007", "CMP-002, CMP-005, CMP-006", "Prototype 3-level greybox; TEMP-ASSET list", ["TC-PT-001"], "test-notes.md §5 protocol/outcome HOLD"),
    "REQ-026": ("test-notes.md §1–2, §7; registers/traceability.csv; QA module", "SYS-017", "CMP-005, CMP-012", "60 test cases; 12-case smoke list; traceability.csv", ["TC-QA-001"], "test-notes.md §1–2; traceability validator"),
    "REQ-027": ("asset-engine.md coverage; modules/asset-prompts.md", "SYS-017", "CMP-014", "asset-engine.md 461 prompts; data/asset-register.csv; AST-FONT-*", ["TC-AS-001"], "asset-engine.md summary/coverage audit"),
    "REQ-028": ("release-legal.md §1–6; policy-register.md; manifest", "SYS-017", "CMP-018", "POL-001..012; STORE-001..012; LIC-001..015; deliverable-manifest.md", ["TC-REL-001"], "release-legal.md §1–6; policy register"),
    "REQ-029": ("MECH-009; DEC-008; narrative.md §6–8; DM-010", "SYS-012, SYS-009", "CMP-006, CMP-013, CMP-008", "SCR-ECHO-LOG-01; AST-ECHO-001..012; SCR-SOLVED-01; DM-010/016/017", ["TC-GP-019", "TC-UI-006"], "mechanics.md §3; narrative.md §8; reward-map.md"),
    "REQ-030": ("screens-and-ui.md SCR-SETTINGS-01; accessibility-localization.md §6", "SYS-014, SYS-009", "CMP-011, CMP-008", "SCR-SETTINGS-01; AST-UI-007/008; settings data", ["TC-UI-007", "TC-A11Y-005"], "screens-and-ui.md settings screen; a11y §6"),
    "REQ-031": ("narrative.md §8; screens-and-ui.md SCR-ECHO-LOG-01/SCR-STORY-01", "SYS-012, SYS-008", "CMP-013, CMP-007", "SCR-ECHO-LOG-01; SCR-STORY-01; STB-001..028; EPI-001..003", ["TC-NAR-005"], "narrative.md §8 replay rules; Echo Theatre"),
    "REQ-032": ("technical-plan.md §7; DEC-015; OQ-010; CI pipeline", "SYS-017, SYS-018", "CMP-018, CMP-005, CMP-012", "tools/*; CI scripts; release artifact; debug strip scan", ["TC-REL-002", "TC-REL-003"], "technical-plan.md §7–8; §9 coding/build hygiene"),
}

with OUT.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"])
    n = 0
    for req, (design, system, component, asset, tests, evidence) in ROWS.items():
        for t in tests:
            w.writerow(["requirement", req, req, design, system, component, asset, t, "Specified - verification pending", evidence])
            n += 1
print(f"Wrote {OUT.name}: {len(ROWS)} requirements, {n} links")
