#!/usr/bin/env python3
"""Validate Balance Beam design package: files, IDs, story lines, level JSON, prompts, traceability."""
from __future__ import annotations
import csv
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_audio import SFX, MUSIC, HAPTICS  # noqa: E402
from spec_anim import ANIMS  # noqa: E402
from spec_assets import ASSETS, STORE, FONTS  # noqa: E402

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "simulation.md", "art-assets.md", "animation-audio.md",
    "technical-plan.md", "accessibility-localization.md", "analytics-privacy.md", "release-legal.md",
    "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv",
    "data/levels/LVL-01-02.json", "data/levels/LVL-04-06.json", "data/asset-register.csv",
]

for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 50:
        err(f"missing or empty deliverable: {rel}")

# ---------------------------------------------------------------- helpers
def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# ---------------------------------------------------------------- requirements/registers
req_ids = ids_from_table("registers/requirements.md", "REQ-")
if len(req_ids) != 32 or len(set(req_ids)) != 32:
    err(f"requirements: expected 32 unique REQs, got {len(req_ids)} rows / {len(set(req_ids))} unique")
asm_ids = ids_from_table("registers/assumptions.md", "ASM-")
dec_ids = ids_from_table("registers/decision-log.md", "DEC-")
oq_ids = ids_from_table("registers/open-questions.md", "OQ-")
risk_ids = ids_from_table("registers/risk-register.md", "RSK-")
pol_ids = ids_from_table("registers/policy-register.md", "POL-")
for name, ids_, expected in [("ASM", asm_ids, 24), ("DEC", dec_ids, 15), ("OQ", oq_ids, 11), ("RSK", risk_ids, 14), ("POL", pol_ids, 12)]:
    if len(ids_) != expected or len(set(ids_)) != expected:
        err(f"{name}: expected {expected} unique rows, got {len(ids_)} rows / {len(set(ids_))} unique")
if len(risk_ids) < 10:
    err("risk register has fewer than 10 active risks")

# ---------------------------------------------------------------- tests and traceability
tc_rows = ids_from_table("test-notes.md", "TC-")
tc_set = set(tc_rows)
if len(tc_rows) < 60:
    err(f"test-notes: expected at least 60 test cases, got {len(tc_rows)}")
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs = set()
with trace_path.open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        trace_reqs.add(row["requirement_id"])
        if row["test_id"] not in tc_set:
            err(f"traceability references unknown test {row['test_id']} for {row['requirement_id']}")
        if not row["design_id"] or not row["system_id"] or not row["component_id"] or not row["asset_or_data_id"]:
            err(f"traceability missing link field for {row['requirement_id']}")
for r in req_ids:
    if r not in trace_reqs:
        err(f"traceability missing requirement {r}")

# ---------------------------------------------------------------- screens / levels / narrative
screen_rows = ids_from_table("screens-and-ui.md", "SCR-")
if len(screen_rows) != 17 or len(set(screen_rows)) != 17:
    err(f"screens-and-ui: expected 17 unique screens, got {len(screen_rows)} / {len(set(screen_rows))}")

levels_md = (DOCS / "levels.md").read_text(encoding="utf-8")
level_rows = re.findall(r"^\|\s*`(LVL-\d{2}-\d{2})`\s*\|", levels_md, re.M)
expected_levels = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
if sorted(set(level_rows)) != expected_levels:
    err(f"levels.md launch map IDs mismatch: got {sorted(set(level_rows))}")
# optional shard count in launch map rows
opt_by_level = {lvl: 0 for lvl in expected_levels}
for line in levels_md.splitlines():
    m = re.match(r"^\|\s*`(LVL-\d{2}-\d{2})`\s*\|", line)
    if m:
        opt_by_level[m.group(1)] += line.count("`opt")
total_optional = sum(opt_by_level.values())
if total_optional != 12:
    err(f"optional shard count in launch map expected 12, got {total_optional}: {[k for k,v in opt_by_level.items() if v]}")
for lvl, v in opt_by_level.items():
    if v > 1:
        # one row may mention 'opt' once only; flag odd counts for review
        err(f"level {lvl} launch row lists {v} optional markers, expected 0 or 1 per level row")

narr = (DOCS / "narrative.md").read_text(encoding="utf-8")
_deliv_start = narr.index("## 4. Story delivery table")
_deliv_end = narr.index("## 5. Mystery boxes", _deliv_start)
delivery_section = narr[_deliv_start:_deliv_end]
delivery_rows = []
for line in delivery_section.splitlines():
    m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
    if not m:
        continue
    if '"' not in line:
        continue  # story arc summary table, not delivery table
    cols = [c.strip() for c in line.strip().strip("|").split("|")]
    quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
    delivery_rows.append((m.group(1), quoted))
if len(delivery_rows) != 28:
    err(f"narrative delivery table: expected 28 beats, got {len(delivery_rows)}")
seen_beats = set()
for bid, quoted in delivery_rows:
    if bid in seen_beats:
        err(f"duplicate story beat {bid}")
    seen_beats.add(bid)
    if len(quoted) != 2:
        err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
    for q in quoted:
        if len(q) > 72:
            err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
if seen_beats != {f"STB-{i:03d}" for i in range(1, 29)}:
    err("story beat IDs are not exactly STB-001..STB-028")
if len(re.findall(r"^\|\s*`EPI-\d{3}`\s*\|", narr, re.M)) < 3:
    err("narrative epilogue table missing EPI rows")

# ---------------------------------------------------------------- asset-engine coverage
ae = (DOCS / "asset-engine.md").read_text(encoding="utf-8")
ae_ids = re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", ae, re.M)
expected_visual = []
for a in ASSETS:
    if a["id"] in {f[0] for f in FONTS}:
        continue
    vs = a["variants"]
    for v in vs:
        expected_visual.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
expected_sfx = []
for s in SFX:
    for v in s["variants"]:
        expected_sfx.append(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}")
expected_music = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
expected_anim = [a["id"] for a in ANIMS]
expected_store = [st["id"] for st in STORE]
expected_fonts = [f[0] for f in FONTS]
expected_all = expected_visual + expected_anim + expected_sfx + expected_music + expected_store + expected_fonts
ae_id_set = set(ae_ids)
for group_name, group in [("visual", expected_visual), ("anim", expected_anim), ("sfx", expected_sfx), ("music", expected_music), ("store", expected_store), ("fonts", expected_fonts)]:
    missing = [x for x in group if x not in ae_id_set]
    if missing:
        err(f"asset-engine missing {group_name} rows: {missing[:8]}")
extra = sorted(ae_id_set - set(expected_all))
if extra:
    err(f"asset-engine has unexpected row IDs: {extra[:10]}")
dups = sorted({x for x in ae_ids if ae_ids.count(x) > 1})
if dups:
    err(f"asset-engine duplicate row IDs: {dups[:10]}")
if len(expected_all) != 461 + len(expected_fonts):
    err(f"unexpected total generated outputs structure: {len(expected_visual)}+{len(expected_anim)}+{len(expected_sfx)}+{len(expected_music)}+{len(expected_store)} + {len(expected_fonts)} fonts")
if "Coverage result: PASS — zero missing prompts." not in ae:
    err("asset-engine missing coverage PASS statement")

# asset register
with (DOCS / "data" / "asset-register.csv").open(encoding="utf-8") as f:
    reg_rows = list(csv.DictReader(f))
reg_ids = {r["asset_id"] for r in reg_rows}
expected_reg = {a["id"] for a in ASSETS} | {f[0] for f in FONTS}
if reg_ids != expected_reg:
    err(f"asset register mismatch: missing {sorted(expected_reg - reg_ids)[:5]}, extra {sorted(reg_ids - expected_reg)[:5]}")
if len(reg_rows) != len(expected_reg):
    err(f"asset register duplicate rows: {len(reg_rows)} rows for {len(expected_reg)} IDs")

# art-assets inventory contains all base assets
art = (DOCS / "art-assets.md").read_text(encoding="utf-8")
for a in ASSETS:
    if f"`{a['id']}`" not in art:
        err(f"art-assets inventory missing base asset {a['id']}")
for f_ in FONTS:
    if f"`{f_[0]}`" not in art:
        err(f"art-assets missing font {f_[0]}")

# ---------------------------------------------------------------- level JSON validation + solver replay
def validate_level_json(path: Path):
    try:
        lvl = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{path.name}: invalid JSON: {e}")
        return
    needed = ["schema", "id", "chapter", "index", "titleKey", "title", "tier", "type", "slipEnabled", "winEnabled", "estimatedMinutes",
              "actionBudget", "minSolutionActions", "music", "storyBefore", "storyAfter", "beams", "objects", "living", "bells",
              "links", "cages", "goals", "lensPosts", "optionalShardCount", "hintSolution"]
    for k in needed:
        if k not in lvl:
            err(f"{path.name}: missing field {k}")
            return
    if lvl["schema"] != "balance-level/1":
        err(f"{path.name}: schema must be balance-level/1")
    beams = {b["id"]: b for b in lvl["beams"]}
    objects = {o["id"]: o for o in lvl["objects"]}
    living = {l["id"]: l for l in lvl["living"]}
    links = {l["id"]: l for l in lvl["links"]}
    cages = {c["id"]: c for c in lvl["cages"]}
    shards = {}
    for o in lvl["objects"]:
        for s in o.get("shards", []):
            shards[s["id"]] = (o["id"], s)
    for l in lvl["living"]:
        for s in l.get("shards", []):
            shards[s["id"]] = (l["id"], s)
    if len(beams) != len(lvl["beams"]) or len(objects) != len(lvl["objects"]) or len(living) != len(lvl["living"]):
        err(f"{path.name}: duplicate entity IDs")
    # optional count
    opt_actual = sum(1 for _, s in shards.values() if s.get("optional"))
    if opt_actual != lvl["optionalShardCount"]:
        err(f"{path.name}: optionalShardCount {lvl['optionalShardCount']} != actual {opt_actual}")
    # all referenced beams exist, allowed slots valid
    for o in lvl["objects"]:
        if o["beam"] not in beams:
            err(f"{path.name}: object {o['id']} unknown beam")
        if o["startSlot"] not in o["allowedSlots"]:
            err(f"{path.name}: object {o['id']} startSlot not in allowedSlots")
    for l in lvl["living"]:
        if l["beam"] not in beams:
            err(f"{path.name}: living {l['id']} unknown beam")
    for ln in lvl["links"]:
        for b in ln["beamIds"]:
            if b not in beams:
                err(f"{path.name}: link {ln['id']} unknown beam {b}")
    for c in lvl["cages"]:
        if c["linkId"] not in links:
            err(f"{path.name}: cage {c['id']} unknown link")
        for sid in c["shardIds"]:
            if sid not in shards:
                err(f"{path.name}: cage {c['id']} unknown shard {sid}")
    # state
    pivots = {bid: b["pivot"] for bid, b in beams.items()}
    obj_slots = {oid: o["startSlot"] for oid, o in objects.items()}
    anchors = {lid: l.get("startAnchor") for lid, l in living.items()}
    revealed = set()
    open_cages = set()

    def effective_mass(owner_id):
        base = objects[owner_id]["baseMassCenti"] if owner_id in objects else living[owner_id]["baseMassCenti"]
        owned = [(sid, s) for sid, (own, s) in shards.items() if own == owner_id and sid in revealed]
        if any(s["type"] == "Release" for _, s in owned):
            return 0
        m = base
        for _, s in owned:
            if s["type"] in ("Burden", "Radiant"):
                m += s["deltaCenti"]
        can_lift = objects[owner_id]["canLift"] if owner_id in objects else living[owner_id]["canLift"]
        return max(-300, min(1200, m)) if can_lift else max(0, min(1200, m))

    def beam_result(bid):
        b = beams[bid]
        t = b["fixedTorqueCenti"]
        for oid, o in objects.items():
            if o["beam"] == bid and obj_slots[oid] is not None:
                t += effective_mass(oid) * (obj_slots[oid] - pivots[bid])
        for lid, l in living.items():
            if l["beam"] == bid and anchors[lid] is not None:
                t += effective_mass(lid) * (anchors[lid] - pivots[bid])
        return t, abs(t) <= b["toleranceCenti"]

    def link_active(lid):
        return all(beam_result(b)[1] for b in links[lid]["beamIds"])

    def update_cages():
        for cid, c in cages.items():
            if link_active(c["linkId"]):
                open_cages.add(cid)

    def occupied(beam_id, slot, ignore=None):
        for oid, o in objects.items():
            if oid != ignore and o["beam"] == beam_id and obj_slots[oid] == slot:
                return True
        for lid, l in living.items():
            if l["beam"] == beam_id and anchors[lid] == slot:
                return True
        return False

    update_cages()
    for idx, a in enumerate(lvl["hintSolution"], 1):
        act = a.get("action")
        if act == "resonate":
            sid = a["shard"]
            if sid not in shards:
                err(f"{path.name}: hint action {idx} unknown shard {sid}")
                break
            owner, s = shards[sid]
            if sid in revealed:
                err(f"{path.name}: hint action {idx} reveals already revealed shard {sid}")
            if s.get("cage") and s["cage"] not in open_cages:
                err(f"{path.name}: hint action {idx} tries to resonate caged shard {sid} before {s['cage']} opens")
            revealed.add(sid)
        elif act == "moveObject":
            eid = a["entity"]
            if eid not in objects:
                err(f"{path.name}: hint action {idx} unknown object {eid}")
                break
            o = objects[eid]
            to = a["toSlot"]
            if o["pinned"]:
                err(f"{path.name}: hint action {idx} moves pinned object {eid}")
            if to not in o["allowedSlots"] or not (-6 <= to <= 6):
                err(f"{path.name}: hint action {idx} invalid target slot {to} for {eid}")
            if occupied(o["beam"], to, ignore=eid):
                err(f"{path.name}: hint action {idx} target slot {o['beam']}:{to} occupied")
            obj_slots[eid] = to
        elif act == "shiftPivot":
            bid = a["beam"]
            to = a.get("pivotTo")
            if bid not in beams or to not in beams[bid]["pivotAllowed"]:
                err(f"{path.name}: hint action {idx} invalid pivot shift on {bid} to {to}")
            else:
                pivots[bid] = to
        elif act == "inviteLiving":
            eid = a["entity"]
            to = a.get("anchorTo")
            if eid not in living:
                err(f"{path.name}: hint action {idx} unknown living {eid}")
                break
            l = living[eid]
            if to is not None:
                if to not in l["anchorSlots"]:
                    err(f"{path.name}: hint action {idx} invalid anchor {to} for {eid}")
                if occupied(l["beam"], to):
                    err(f"{path.name}: hint action {idx} anchor {l['beam']}:{to} occupied")
            anchors[eid] = to
        else:
            err(f"{path.name}: hint action {idx} unknown action {act}")
            break
        update_cages()
    # goals
    g = lvl["goals"]
    ok = True
    for lid in g.get("requiredLinkIds", []):
        if lid not in links or not link_active(lid):
            ok = False
            err(f"{path.name}: goal link {lid} not active after canonical solution")
    for bid in g.get("requiredBalanceBeams", []):
        if bid not in beams or not beam_result(bid)[1]:
            ok = False
            err(f"{path.name}: goal beam {bid} not balanced after canonical solution")
    for sid in g.get("requiredShards", []):
        if sid not in revealed:
            ok = False
            err(f"{path.name}: goal shard {sid} not revealed after canonical solution")
    if g.get("anyOf"):
        cnt = sum(1 for b in g["anyOf"]["beams"] if beam_result(b)[1])
        if cnt < g["anyOf"]["count"]:
            ok = False
            err(f"{path.name}: anyOf goal not met ({cnt}/{g['anyOf']['count']})")
    if not ok:
        err(f"{path.name}: canonical hintSolution does not satisfy goals")
    if len(lvl["hintSolution"]) != lvl["minSolutionActions"]:
        err(f"{path.name}: minSolutionActions {lvl['minSolutionActions']} != solution length {len(lvl['hintSolution'])}")
    if len(lvl["hintSolution"]) > lvl["actionBudget"]:
        err(f"{path.name}: canonical solution exceeds actionBudget")
    if lvl["type"] in ("Tutorial", "Relax") and lvl["slipEnabled"]:
        err(f"{path.name}: tutorial/relax level must have slipEnabled=false")
    if lvl["type"] not in ("Tutorial", "Relax") and not lvl["slipEnabled"]:
        err(f"{path.name}: non-tutorial non-relax level must have slipEnabled=true")
    for ref_key in ("music",):
        pass
    if not re.fullmatch(r"MUS-\d{3}", lvl["music"]):
        err(f"{path.name}: invalid music ID {lvl['music']}")


for jf in sorted((DOCS / "data" / "levels").glob("*.json")):
    validate_level_json(jf)

# ---------------------------------------------------------------- document text hygiene
for p in sorted(DOCS.rglob("*.md")):
    if p.name in ("id-registry.md",):
        continue
    txt = p.read_text(encoding="utf-8")
    for pat, label in [(r"\bTBD\b", "TBD"), (r"\betc\.", "etc."), (r"and so on", "and so on")]:
        if re.search(pat, txt, re.I):
            # allow explicit prohibition mentions in checklists? report as error to keep docs clean
            err(f"{p.relative_to(DOCS)} contains forbidden placeholder phrase '{label}'")

# ---------------------------------------------------------------- reference resolution for key ID families
texts = []
for p in sorted(DOCS.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".csv"):
        continue
    rel = p.relative_to(DOCS).as_posix()
    if rel in ("registers/id-registry.md", "asset-engine.md", "GAME-DESIGN.md"):
        continue
    texts.append((rel, p.read_text(encoding="utf-8", errors="replace")))

defined_anm = {a["id"] for a in ANIMS}
defined_sfx_base = {s["id"] for s in SFX}
defined_sfx_out = set(expected_sfx)
defined_mus = {m["id"] for m in MUSIC} | set(expected_music)
defined_ast_base = {a["id"] for a in ASSETS} | {f[0] for f in FONTS}
defined_ast_out = set(expected_visual) | {f[0] for f in FONTS}
defined_store = set(expected_store)
defined_hap = {h["id"] for h in HAPTICS}
defined_tc = tc_set
defined_scr = set(screen_rows)
defined_lvl = set(expected_levels)
defined_stb = {f"STB-{i:03d}" for i in range(1, 29)}
defined_epi = {"EPI-001", "EPI-002", "EPI-003"}
defined_dm = {f"DM-{i:03d}" for i in range(1, 19)}
defined_eth = {f"ETH-{i:03d}" for i in range(1, 63)}
defined_anl = {f"ANL-{i:03d}" for i in range(1, 23)}
defined_lic = {f"LIC-{i:03d}" for i in range(1, 16)}
defined_ch = {"CH-01", "CH-02", "CH-03", "CH-04"}

CHECK_PATTERNS = [
    ("ANM", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_anm or any(a.startswith(x + "-") for a in defined_anm)),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_sfx_out or x in defined_sfx_base or any(a.startswith(x + "-") for a in defined_sfx_out)),
    ("MUS", r"MUS-\d{3}(?:-[a-z_]+)?", lambda x: x in defined_mus),
    ("AST", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+", lambda x: x in defined_ast_out or x in defined_ast_base or any(a.startswith(x + "-") for a in defined_ast_out)),
    ("STORE", r"STORE-\d{3}", lambda x: x in defined_store),
    ("HAP", r"HAP-\d{3}", lambda x: x in defined_hap),
    ("SCR", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in defined_scr),
    ("LVL", r"LVL-\d{2}-\d{2}", lambda x: x in defined_lvl),
    ("STB", r"STB-\d{3}", lambda x: x in defined_stb),
    ("EPI", r"EPI-\d{3}", lambda x: x in defined_epi),
    ("DM", r"DM-\d{3}", lambda x: x in defined_dm),
    ("ETH", r"ETH-\d{3}", lambda x: x in defined_eth),
    ("ANL", r"ANL-\d{3}", lambda x: x in defined_anl),
    ("LIC", r"LIC-\d{3}", lambda x: x in defined_lic),
    ("TC", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+", lambda x: x in defined_tc),
]
for rel, txt in texts:
    # remove inline wildcard/range fragments before extraction by matching identifiers inside backticks or plain words
    for fam, pat, ok in CHECK_PATTERNS:
        rx = re.compile(r"\b(" + pat + r")\b")
        for m in rx.finditer(txt):
            val = m.group(1).rstrip(".,")
            if any(ch in val for ch in "*<>"):
                continue
            if not ok(val):
                # ignore obvious wildcard/group ranges such as ANM-GP-001..013 or AST-UI-020..026 already caught by regex boundaries
                err(f"{rel}: unresolved {fam} reference '{val}'")

# id registry coverage of main base IDs
registry = (DOCS / "registers" / "id-registry.md").read_text(encoding="utf-8")
reg_set = set(re.findall(r"^\|\s*`([A-Z][A-Za-z0-9_-]+)`\s*\|", registry, re.M))
must_be_in_registry = (
    set(req_ids) | set(asm_ids) | set(dec_ids) | set(oq_ids) | set(risk_ids) | set(pol_ids) |
    set(tc_set) | defined_scr | defined_lvl | defined_stb | defined_epi | defined_dm | defined_eth | defined_anl |
    defined_anim if False else defined_anm | defined_sfx_out | defined_music if False else defined_mus |
    defined_ast_base | defined_ast_out | defined_store | defined_hap | defined_lic
)
missing_reg = sorted(x for x in must_be_in_registry if x not in reg_set)
if missing_reg:
    err(f"id-registry missing {len(missing_reg)} IDs, first: {missing_reg[:12]}")

# ---------------------------------------------------------------- summary
print("Balance Beam package validation")
print(f"  requirements: {len(req_ids)} | tests: {len(tc_rows)} | screens: {len(screen_rows)} | levels: {len(set(level_rows))} | story beats: {len(delivery_rows)} | optional shards: {total_optional}")
print(f"  asset-engine rows: {len(ae_ids)} | expected outputs: {len(expected_visual)}+{len(expected_anim)}+{len(expected_sfx)}+{len(expected_music)}+{len(expected_store)}={len(expected_visual)+len(expected_anim)+len(expected_sfx)+len(expected_music)+len(expected_store)} + {len(expected_fonts)} fonts")
print(f"  traceability links: {sum(1 for _ in csv.DictReader(trace_path.open(encoding='utf-8')))} | registry IDs: {len(reg_set)}")
if warnings:
    print("WARNINGS:")
    for w in warnings[:20]:
        print("  -", w)
if errors:
    print(f"FAILED with {len(errors)} error(s):")
    for e in errors[:80]:
        print("  ERROR:", e)
    sys.exit(1)
print("PASS: zero validation errors")
