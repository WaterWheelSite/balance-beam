"""Build animation-audio.md from the structured audio and animation specs."""
from pathlib import Path
import math
from spec_audio import SFX, MUSIC, HAPTICS
from spec_anim import ANIMS

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"


def sheet(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return f"{a['frame_w']}x{a['frame_h']} px/frame, {a['frames']} frames, {cols}x{rows} grid = {a['frame_w']*cols}x{a['frame_h']*rows} px"


def md_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def anim_table(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority | Frame / sheet layout |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        loop = "Yes" if a["loop"] else "No"
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md_cell(a["target"]), md_cell(a["trigger"]), md_cell(a["desc"]), a["duration_ms"],
            md_cell(a["easing"]), loop, md_cell(a["layers"]), md_cell(a["interrupt"]), md_cell(a["reduced"]),
            md_cell(a["sound"]), md_cell(a["haptic"]), a["priority"], sheet(a)))
    return "\n".join(out)


def sfx_table(rows):
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in rows:
        variants = "single" if s["variants"] == [""] else ", ".join(s["variants"])
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            s["id"], md_cell(s["target"]), md_cell(s["action"]), md_cell(s["desc"]), variants,
            s["length_ms"], md_cell(s["pitch_range"]), s["priority"], s["mix_group"], md_cell(s["sound_off"])))
    return "\n".join(out)


def music_table(rows):
    out = ["| Music ID | Track / layers | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for m in rows:
        layers = "; ".join(f"**{name}**: {desc}" for name, desc in m["layers"])
        out.append("| `{}` | **{}** — {} | {} | {} | {} | {} | {} | {} | {} |".format(
            m["id"], md_cell(m["track"]), md_cell(layers), md_cell(m["when"]), md_cell(m["mood"]),
            m["bpm"], m["key"], m["length"], md_cell(m["loop"]), m["fade"]))
    return "\n".join(out)


def hap_table(rows):
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for h in rows:
        out.append("| `{}` | {} | {} | {} | {} | {} |".format(
            h["id"], md_cell(h["event"]), md_cell(h["pattern"]), md_cell(h["strength"]), md_cell(h["support"]), md_cell(h["off"])))
    return "\n".join(out)


by_cat = {}
for a in ANIMS:
    by_cat.setdefault(a["category"], []).append(a)

char_anims = [a for a in ANIMS if a["category"] == "character"]
cam_anims = [a for a in ANIMS if a["category"] == "camera"]
bg_anims = [a for a in ANIMS if a["category"] == "background"]
world_anims = [a for a in ANIMS if a["category"] == "world"]
gp_anims = [a for a in ANIMS if a["category"] == "gameplay"]
vfx_anims = [a for a in ANIMS if a["category"] == "vfx"]
ui_anims = [a for a in ANIMS if a["category"] == "ui"]
world_anim_ids = {a["id"] for a in world_anims}

ui_sfx = [s for s in SFX if s["id"].startswith("SFX-UI")]
move_sfx = [s for s in SFX if s["id"].startswith("SFX-MOVE")]
gp_sfx = [s for s in SFX if s["id"].startswith("SFX-GP")]
mem_sfx = [s for s in SFX if s["id"].startswith("SFX-MEM")]
live_sfx = [s for s in SFX if s["id"].startswith("SFX-LIVE")]
char_sfx = [s for s in SFX if s["id"].startswith("SFX-CHAR")]
world_sfx = [s for s in SFX if s["id"].startswith("SFX-WORLD")]
win_sfx = [s for s in SFX if s["id"].startswith("SFX-WIN")]

md = []
md.append("# Animation and Audio Specification — Balance Beam: The Weight of Memories")
md.append("")
md.append("Owner of animation and audio specifications, music layering, mixing, sound-off substitutes, haptics and asset ID lists. Feedback intensity, colour-combo values and reward mapping are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits are owned by `accessibility-localization.md`; every generated output has a standalone prompt in `asset-engine.md`.")
md.append("")
md.append("## 1. Animation principles")
md.append("")
md.append("- **Animate what communicates.** Feedback starts within **100 ms** of input for every action, selection and state change. Ambient motion stays subtle and pauses whenever Pause, story, hint, slip or choice overlays are open.")
md.append("- **Cause and effect.** Every animation clarifies what changed: mass chip update, torque arc, beam tilt, icon/pattern change and text label appear together; effects never hide the beam slots, HUD numbers or target icons.")
md.append("- **Deterministic end state.** Every animation has an interrupt rule and ends in the state owned by the domain model. Domain results are authoritative; a half-played animation can never change a beam result or block input longer than its interrupt window.")
md.append("- **No back-to-back peaks.** Reward VFX steps 5 and 6 do not overlap; intensity 4–6 feedback is spaced exactly as `reward-map.md` §1 states.")
md.append("- **Accessibility built in.** Every row has a reduced-motion alternative, and every critical audio cue has a visual, text or icon substitute. No effect exceeds 3 luminance flashes per second, uses a full-screen white flash, or requires colour alone.")
md.append("- **Naming:** `ANM-<AREA>-<NNN>[-state]`, `SFX-<AREA>-<NNN>[-vN]`, `MUS-<NNN>[ layer]`, `HAP-<NNN>`; every ID appears in `registers/id-registry.md` and every generated sheet/audio output in `asset-engine.md`.")
md.append("")
md.append("## 2. Animation register")
md.append("")
md.append(f"Total animations: **{len(ANIMS)}** — characters {len(char_anims)}, camera {len(cam_anims)}, background ambient {len(bg_anims)}, world restoration {len(world_anims)}, gameplay {len(gp_anims)}, VFX {len(vfx_anims)}, UI {len(ui_anims)}. Sprite sheet sizes below are the exact target specs used in `asset-engine.md`; camera overlays and world overlays are transparent PNG frame sheets, not runtime meshes.")
md.append("")
md.append("### 2.1 Character animations")
md.append("")
md.append(anim_table(char_anims))
md.append("")
md.append("### 2.2 Camera and ambient overlays")
md.append("")
md.append(anim_table(cam_anims))
md.append("")
md.append("### 2.3 Chapter background and foreground ambient loops (4 layers x 4 chapters)")
md.append("")
md.append("Each chapter has a far, mid, near and foreground ambient overlay. Base plates live in `art-assets.md` §5; ambient overlays add slow cloud, petal, lamp or dust motion and pause with overlays.")
md.append("")
md.append(anim_table(bg_anims))
md.append("")
md.append("### 2.4 World restoration animations")
md.append("")
md.append(anim_table(world_anims))
md.append("")
md.append("### 2.5 Gameplay object and mechanism animations")
md.append("")
md.append(anim_table(gp_anims))
md.append("")
md.append("### 2.6 VFX and colour-combo animations")
md.append("")
md.append("Colour steps 1–6 in `reward-map.md` §2 map one-to-one to `ANM-VFX-010..015`. No step uses a full-screen flash or more than two luminance pulses.")
md.append("")
md.append(anim_table(vfx_anims))
md.append("")
md.append("### 2.7 UI, button, screen and overlay animations")
md.append("")
md.append("Every interactive component has real state animations; buttons move down by their bevel height (8 px primary, 6 px secondary/icon), shrink the shadow and spring back with at most 2 px overshoot. In reduced motion all state changes swap instantly or cross-fade and retain colour, outline, icon and text changes.")
md.append("")
md.append(anim_table(ui_anims))
md.append("")
md.append("## 3. 2.5D animation rules")
md.append("")
md.append("- Depth comes from the 2.5D look system in `art-assets.md` §3: top-left 45° light, layered highlights/shadows, soft shadow offset (+6/+8 px, 35% `#0E1620`) and 4 px `#1A1C22` outline. Animation never flips or rotates the light direction.")
md.append("- Parallax factors: far 0.15, mid 0.35, near 0.70, foreground 1.15 (`ASM`, visual validation). Camera slow-pan and drift move layers at these factors; world gameplay stays on its 2D plane and never moves the slot targets with parallax.")
md.append("- Sprite squash/stretch is capped at ±4% for objects and buttons; characters use 2–4 px bob/hop; no limb or cloth stretches beyond 6% so silhouettes stay readable.")
md.append("- Shadows follow light: when an object lifts, its contact shadow shrinks 20% and shifts 2 px away from the light; on placement it returns to the +6/+8 px offset in 160–180 ms.")
md.append("- Each background layer and foreground layer has its own ambient loop in §2.3. Ambient layers stay under 12 px/s drift, under 15% opacity contribution, and never cross over beam slots or Focus-view readouts.")
md.append("")
md.append("## 4. Reduced motion, photosensitivity and sound-off")
md.append("")
md.append("- **Reduced Motion setting:** removes screen shake, camera zoom/bounce, parallax drift, ambient particles, slow-motion, card rise/lift, button translate/bounce, confetti and environment sweep. Replaces them with instant state swaps or 80–120 ms cross-fades plus static outlines, icons, text labels and the same audio cues. Every animation row in §2 lists its exact replacement.")
md.append("- **Photosensitivity:** no full-screen white flash; each reward event produces at most 2 luminance pulses around the affected element; event durations enforce <3 flashes per second; the app never strobes. Step-5 and step-6 never overlap.")
md.append("- **Sound-off play:** the whole game (24 puzzles, tutorial, story, choice, settings) is completable with audio fully muted. Every critical state has a visual/text substitute in the SFX table; subtitles are the story text itself; no puzzle solution depends on an audio cue. A sound-off playthrough is mandatory in `TC-A11Y-003`.")
md.append("- **Haptics:** optional, default off, independent toggle in Settings, never the only feedback. Only gamepad rumble motors are used; no haptic fires from game logic directly, only through the audio/haptics manager event map.")
md.append("")
md.append("## 5. Audio direction and sound specification")
md.append("")
md.append("### Direction")
md.append("")
md.append("- **Mood:** warm hand-worn clockwork gentle adventure; acoustic chamber palette of celesta/music box, harp, felt piano, soft strings, wooden flute-like/synth reed, muted brass, small bells, soft gears and hands of wood/brass. No harsh alarms, no EDM drops, no casino/gambling sound imagery, no vocals with lyrics.")
md.append("- **Instrument logic:** Balan = celesta, spring ticks, soft hums; Wren = low warm hum, lantern glass, cello-like strings; Pip = breathy flute-like lead, light bells, boot taps; First Keeper = low strings, slow brass bell, clockwork sigh. Each character has a short motif woven into chapter cues (`MOTIF-BALAN`, `MOTIF-WREN`, `MOTIF-PIP`, `MOTIF-KEEPER`).")
md.append("- **Tempo and loudness:** 60–88 BPM; master -16 LUFS integrated, true peaks below -1 dBTP (`ASM`, verify per platform). Menu/map/gameplay are calm; payoff chord is the loudest musical moment in a level, preceded by a 200 ms quiet dip.")
md.append("- **Variants and pitch:** repeated actions use 3–5 variants with 2–4% random pitch variation as specified per row; notable one-shots have 1 variant. Variant rotation avoids immediate repeat (last variant never the next).")
md.append("- **Noise/voice constraint:** all character sounds are wordless vocalisations or mechanical tones; no spoken language, so no voice-over localization cost and no voice-baked text.")
md.append("")
md.append("### 5.1 UI sounds")
md.append("")
md.append(sfx_table(ui_sfx))
md.append("")
md.append("### 5.2 Movement and gameplay sounds")
md.append("")
md.append(sfx_table(move_sfx + gp_sfx))
md.append("")
md.append("### 5.3 Memory and living-weight sounds")
md.append("")
md.append(sfx_table(mem_sfx + live_sfx))
md.append("")
md.append("### 5.4 Character sounds")
md.append("")
md.append(sfx_table(char_sfx))
md.append("")
md.append("### 5.5 World restoration and payoff sounds")
md.append("")
md.append(sfx_table(world_sfx + win_sfx))
md.append("")
md.append("### 5.6 Music system")
md.append("")
md.append(music_table(MUSIC))
md.append("")
md.append("- **Adaptive music:** chapter cues crossfade between `base` and `melody` layers when a restoration milestone is active; `MUS-008` (soft strain drone) fades in at 300 ms when any beam enters warning/overload and fades out at 500 ms when safe; `SCR-CHOICE-01` crossfades to `MUS-010` `choice_pad` layer (melody and percussion drop out over 800 ms).")
md.append("- **Transitions:** Menu ↔ Map 600 ms; Map → level Intro 800 ms; Intro → gameplay 600 ms; gameplay → Solved/Slip ducks/stops over 300/200 ms then stinger; chapter change crossfades 1200 ms; Pause ducks -8 dB over 120 ms and resumes over 250 ms; ending → Epilogue 1000 ms crossfade.")
md.append("- **Silence rules:** 200 ms quiet dip immediately before `SFX-WIN-001` payoff chord; 120 ms dip before `SFX-MEM-005` if it triggers a balance; music ducks -6 dB under story beats and slip/choice modals; no music during splash logo? **Rule:** `MUS-013` logo sting plays with a silent bed, then menu theme fades in 600 ms.")
md.append("")
md.append("## 6. Mixing, technical, sound-off and haptics")
md.append("")
md.append("### Mixer and loudness")
md.append("")
md.append("| Mix group | Default level | Contents | Ducking / notes |")
md.append("|---|---|---|---|")
md.append("| Master | 0 dB | Everything | Master volume slider 0–100% in Settings; peaks below -1 dBTP. |")
md.append("| Music | -6 dB | `MUS-*` cues and layers | Ducks -6 dB under story/choice/slip, -8 dB in Pause; fades as above. |")
md.append("| SFX | -3 dB | Gameplay, world restoration, living, win payoff | Payoff chord may briefly sit +2 dB above base; no clipping. |")
md.append("| UI | -8 dB | `SFX-UI-*` | Never masks story character hums or puzzle placement ticks. |")
md.append("| Characters | -7 dB | `SFX-CHAR-*` | Ducks -3 dB under story text advance and core SFX. |")
md.append("| SFX-Live | -4 dB | `SFX-LIVE-*` (sub-group of SFX) | Independent bus inside SFX; balanced against placement ticks. |")
md.append("")
md.append("- **Loudness target:** `-16 LUFS` integrated programme loudness with true peaks below `-1 dBTP` (`ASM`); verify on Windows with platform audio output and headphones/speakers at build gate.")
md.append("- **Voice limit and priority:** maximum 24 simultaneous one-shot voices (8 UI, 12 SFX/world, 4 character); `High` priority never stolen, `Medium` may steal `Low`, same sound capped at 2 concurrent and 3 within 150 ms; oldest low-priority fades 40 ms.")
md.append("- **Formats/import:** music Ogg Vorbis 48 kHz stereo, streamed from disk, loop metadata set; SFX WAV 48 kHz 16-bit mono except wide world whooshes stereo, compressed in memory, normalized to -18 LUFS short-term with peak trim; no pre-existing copyrighted melodies; all audio original or commissioned under licence recorded in `release-legal.md`.")
md.append("- **Audio focus/lifecycle:** window focus loss pauses music/SFX and mutes output; focus gain resumes from Pause with no burst; gamepad disconnect does not affect audio; no network audio; no ads or interruption systems exist.")
md.append("- **Memory budget:** streamed music ≤24 MB loaded at once, SFX/UI/characters ≤128 MB compressed in memory; load chapter audio during `SCR-LEVEL-INTRO-01`, unload previous chapter after map transition.")
md.append("")
md.append("### Haptics map")
md.append("")
md.append(hap_table(HAPTICS))
md.append("")
md.append("## 7. Audio and animation asset list, source and licences")
md.append("")
md.append(f"- **Animation outputs:** {len(ANIMS)} ANM outputs, each with a standalone prompt in `asset-engine.md`; character/environment source 3D rigs are working files, not shipped assets.")
md.append(f"- **SFX bases:** {len(SFX)}; variant outputs are listed one-by-one in `asset-engine.md` (base row shown in register tables above).")
md.append(f"- **Music cues:** {len(MUSIC)} with {sum(len(m['layers']) for m in MUSIC)} layer stems, every stem prompted in `asset-engine.md`.")
md.append(f"- **Haptics:** {len(HAPTICS)} patterns; no audio file is required for haptics, only the runtime pattern table.")
md.append("- **Source/licence:** all SFX, music and character vocalisations are original or commissioned for this project (licence register `LIC-001..` in `release-legal.md`); generated audio tools used during production must be disclosed in the licence register. Fonts are source-only (see `screens-and-ui.md` §5 and licence register). No copied sound or melody from existing games or media is permitted.")
md.append("- **Import/acceptance checks:** each SFX file has exact ID, duration within ±10%, no clipping (true peak below -1 dBTP), loop seam click test for loops, variant pitch difference 2–4% verified; music cues loop seamlessly with 1.5–2.5 s tails, stems align to the same bar grid, and loudness is measured; acceptance checks are repeated per generated row in `asset-engine.md`.")
md.append("")
md.append("## 8. Acceptance criteria")
md.append("")
md.append(f"- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute where relevant; totals: {len(ANIMS)} ANMs and {len(SFX)} SFX bases.")
md.append("- [x] Every existing category has real ANM IDs: screens/transitions, menu/UI, buttons with full state sets, map nodes, gameplay objects, characters, VFX, win/lose/slip, tutorial, reward moments, ambient layers, world restorations.")
md.append("- [x] Buttons have the full state animation set with exact ms timings and depth travel (8 px primary, 6 px secondary/icon).")
md.append("- [x] Every background (far/mid/near) and foreground layer has its own ambient loop ID for all four chapters.")
md.append("- [x] Every colour-combo step has its animation and pitch pairing (`ANM-VFX-010..015`, `DM-001..DM-018`).")
md.append("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit, mute and loudness target are set.")
md.append("- [x] Loudness verification per platform is marked `ASM` and assigned to the build gate; no fabricated measurement is claimed.")
md.append("- [x] Reduced-motion alternatives, photosensitivity limits, sound-off path and haptic map are complete.")
md.append("- [x] Licences for audio/fonts are recorded in `release-legal.md`; all audio is original/commissioned and no external IP is referenced.")
md.append("")

(DOCS / "animation-audio.md").write_text("\n".join(md), encoding="utf-8")
print(f"Wrote animation-audio.md: {len(ANIMS)} ANM, {len(SFX)} SFX bases, {sum(len(s['variants']) for s in SFX)} SFX outputs, {len(MUSIC)} music cues, {sum(len(m['layers']) for m in MUSIC)} music stems, {len(HAPTICS)} haptics")
