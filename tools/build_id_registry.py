"""Generate registers/id-registry.md by scanning every ID in the package plus the structured specs."""
from pathlib import Path
import re
import sys
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402

# Patterns ordered from most specific to group prefixes.
PATTERNS = [
    ("Requirement", r"REQ-\d{3}"),
    ("Assumption", r"ASM-\d{3}"),
    ("Decision", r"DEC-\d{3}"),
    ("Open question", r"OQ-\d{3}"),
    ("Risk", r"RSK-\d{3}"),
    ("Policy", r"POL-\d{3}"),
    ("Deliverable", r"DEL-\d{3}"),
    ("Test case", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Mechanic", r"MECH-\d{3}"),
    ("Control", r"CTRL-\d{2}"),
    ("Object", r"OBJ-\d{3}"),
    ("System", r"SYS-\d{3}"),
    ("Component", r"CMP-\d{3}"),
    ("Simulation parameter", r"PARAM-\d{2}"),
    ("Simulation validation", r"VAL-SIM-\d{2}"),
    ("Screen", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Level", r"LVL-\d{2}-\d{2}"),
    ("Story beat", r"STB-\d{3}"),
    ("Epilogue", r"EPI-\d{3}"),
    ("Ending", r"ENDING-\d{2}"),
    ("Character", r"CH-\d{2}"),
    ("Chapter", r"CHAP-\d{2}"),
    ("Restoration milestone", r"RESTORE-\d{2}[A-Z]?"),
    ("Reward moment", r"DM-\d{3}"),
    ("Ethics audit row", r"ETH-\d{3}"),
    ("Ethics question", r"EQ-\d{2}"),
    ("Analytics event", r"ANL-\d{3}"),
    ("Animation", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Music", r"MUS-\d{3}(?:-[a-z_]+)?"),
    ("Haptic", r"HAP-\d{3}"),
    ("Asset", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Store asset", r"STORE-\d{3}"),
    ("Licence", r"LIC-\d{3}"),
    ("Colour token", r"COL-[A-Z0-9]+(?:-[A-Z0-9]+)*"),
    ("Elevation token", r"ELEV-\d"),
    ("HUD icon", r"HUD-ICON-[A-Z]+"),
    ("Character motif", r"MOTIF-[A-Z]+"),
    ("Prototype placeholder", r"TEMP-ASSET-[A-Z0-9]+(?:-[A-Za-z0-9]+)*"),
]
COMPILED = [(t, re.compile(r"\b(" + p + r")\b")) for t, p in PATTERNS]


def classify(id_):
    for t, rx in COMPILED:
        if rx.fullmatch(id_):
            return t
    return "Other"


def owning(id_, t):
    if t == "Requirement": return "registers/requirements.md"
    if t == "Assumption": return "registers/assumptions.md"
    if t == "Decision": return "registers/decision-log.md"
    if t == "Open question": return "registers/open-questions.md"
    if t == "Risk": return "registers/risk-register.md"
    if t == "Policy": return "registers/policy-register.md"
    if t == "Deliverable": return "deliverable-manifest.md"
    if t == "Test case": return "test-notes.md"
    if t in ("Mechanic", "Control", "Object", "HUD icon"): return "mechanics.md"
    if t in ("System", "Component"): return "technical-plan.md / reuse-register.csv"
    if t in ("Simulation parameter", "Simulation validation"): return "simulation.md"
    if t == "Screen": return "screens-and-ui.md"
    if t in ("Level", "Chapter"): return "levels.md"
    if t in ("Story beat", "Epilogue", "Ending", "Character", "Restoration milestone", "Character motif"): return "narrative.md"
    if t == "Reward moment": return "reward-map.md"
    if t in ("Ethics audit row", "Ethics question"): return "ethics-audit.md"
    if t == "Analytics event": return "analytics-privacy.md"
    if t in ("Animation", "SFX", "Music", "Haptic"): return "animation-audio.md"
    if t == "Asset":
        base = id_
        # base asset ids are short (AST-AREA-NNN); variant outputs longer
        if any(base == a["id"] for a in ASSETS) or base.startswith("AST-FONT"):
            return "art-assets.md"
        return "asset-engine.md"
    if t == "Store asset": return "release-legal.md"
    if t == "Licence": return "release-legal.md"
    if t == "Colour token": return "screens-and-ui.md / art-assets.md"
    if t == "Elevation token": return "art-assets.md"
    if t == "Prototype placeholder": return "test-notes.md"
    return "package"


# Collect files to scan (exclude registry itself, master doc and generated prompt pack from defining, but they still reference IDs)
files = []
for p in sorted(DOCS.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".json", ".csv"):
        rel = p.relative_to(DOCS).as_posix()
        if rel in ("registers/id-registry.md", "GAME-DESIGN.md"):
            continue
        files.append((rel, p.read_text(encoding="utf-8", errors="replace")))

found = defaultdict(set)
for rel, txt in files:
    for t, rx in COMPILED:
        for m in rx.finditer(txt):
            id_ = m.group(1).rstrip(".,")
            # reject obvious wildcard/range artefacts
            if any(x in id_ for x in ("*", "<", ">")):
                continue
            found[id_].add(rel)

# Add structured spec IDs not necessarily in markdown (base + variants)
def add_id(id_, rel="animation-audio.md / asset-engine.md"):
    found[id_].add(rel)

for s in SFX:
    add_id(s["id"], "animation-audio.md")
    for v in s["variants"]:
        add_id(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}", "asset-engine.md")
for m in MUSIC:
    add_id(m["id"], "animation-audio.md")
    for ln, _ in m["layers"]:
        add_id(f"{m['id']}-{ln}", "asset-engine.md")
for h in HAPTICS:
    add_id(h["id"], "animation-audio.md")
for a in ANIMS:
    add_id(a["id"], "animation-audio.md")
for a in ASSETS:
    add_id(a["id"], "art-assets.md")
    for v in a["variants"]:
        oid = a["id"] if len(a["variants"]) == 1 else f"{a['id']}-{v}"
        add_id(oid, "asset-engine.md")
for st in STORE:
    add_id(st["id"], "release-legal.md")
for f in FONTS:
    add_id(f[0], "art-assets.md")

# Remove junk/over-capture IDs that are prefixes of prose or ranges
BAD_SUBSTR = ("TBD",)
ids = []
for id_, refs in found.items():
    if any(b in id_ for b in BAD_SUBSTR):
        continue
    # SFX/MUS/ANM/AST must have plausible structure
    t = classify(id_)
    if t == "Other":
        continue
    ids.append((id_, t, refs))

ids.sort(key=lambda x: (x[1], x[0]))
by_type = defaultdict(int)
lines = []
lines.append("# ID Registry")
lines.append("")
lines.append("Generated by `tools/build_id_registry.py` from every identifier in the package (documents, structured specs, level JSON and asset register). Every entity ID used anywhere in the package is listed here with its type, owning file, reference count and status. Status values: `Specified` (defined in the design package), `Planned` (production output/test to be created or executed). No ID is `Tested` because no build/test evidence exists yet; no ID is `Blocked`.")
lines.append("")
lines.append("| Entity ID | Type | Owning file | Referenced in files | Status |")
lines.append("|---|---|---|---|---|")
for id_, t, refs in ids:
    by_type[t] += 1
    status = "Planned" if t in ("Asset", "Animation", "SFX", "Music", "Prototype placeholder") else "Specified"
    ref_count = len(refs)
    lines.append(f"| `{id_}` | {t} | {owning(id_, t)} | {ref_count} | {status} |")
lines.append("")
lines.append("## Counts by type")
lines.append("")
lines.append("| Type | Count |")
lines.append("|---|---|")
for t in sorted(by_type):
    lines.append(f"| {t} | {by_type[t]} |")
lines.append(f"| **Total** | **{len(ids)}** |")
lines.append("")
(DOCS / "registers").mkdir(parents=True, exist_ok=True)
(DOCS / "registers" / "id-registry.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote id-registry.md: {len(ids)} IDs across {len(by_type)} types")
for k in sorted(by_type):
    print(f"  {k}: {by_type[k]}")
