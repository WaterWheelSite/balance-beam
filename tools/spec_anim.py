"""Animation specification data for Balance Beam: The Weight of Memories."""

DEFAULT_REDUCED = "Instant state swap or 120 ms cross-fade; retain colour, outline, icon and text change; no translation, scale, bounce, shake, parallax or particles."


def A(id, category, target, trigger, desc, duration_ms, easing, loop, layers, interrupt, reduced, sound, haptic, priority, frame_w, frame_h, frames, cols, used_in):
    return {
        "id": id, "category": category, "target": target, "trigger": trigger, "desc": desc,
        "duration_ms": duration_ms, "easing": easing, "loop": loop, "layers": layers,
        "interrupt": interrupt, "reduced": reduced, "sound": sound, "haptic": haptic,
        "priority": priority, "frame_w": frame_w, "frame_h": frame_h, "frames": frames,
        "cols": cols, "used_in": used_in,
    }


ANIMS = []


def add(*rows):
    ANIMS.extend(rows)


# ---------------------------------------------------------------- characters
def char_rows(prefix, target, fw, fh, frames, cols, used_in, specs):
    for suffix, trigger, desc, dur, loop, sound, haptic, reduced in specs:
        add(A(f"{prefix}-{suffix}", "character", target, trigger, desc, dur, "ease-in-out sine", loop,
              "sprite", "Cancel on state change; blend from current frame to idle within 120 ms.",
              reduced, sound, haptic, "P1", fw, fh, frames, cols, used_in))


char_rows("ANM-CH-001", "Balan", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01", [
    ("idle", "Idle in Explore or story", "Balan breathes with a gentle 4 px bob; level-bubble eyes blink once; scarf tail sways.", 1600, True, "SFX-CHAR-001-idle", "None", "Static pose with eye-blink frame; no bob or scarf sway."),
    ("walk", "Moving left or right", "Balan walks with quick brass steps, key-wind back turning, scarf trailing opposite direction.", 640, True, "SFX-MOVE-001", "None", "Static walking pose sliding with no bob or limb swing."),
    ("interact", "Interact with post, bell or choice", "Balan extends magnetic fingertips, taps once, and nods.", 900, False, "SFX-UI-001", "HAP-001", "Static extended-hand pose for 150 ms; no nod."),
    ("listen", "Resonate shard / story listening", "Balan tilts head exactly like a spirit level, eyes soften, chest lamp warms.", 1200, True, "SFX-CHAR-001-listen", "None", "Static listening pose with chest-lamp glow; no head tilt."),
    ("celebrate", "Level Solved or Attuned", "Balan lifts both arms in a small hop, key-wind spins once, eyes curve into happy arcs.", 1000, False, "SFX-CHAR-001-happy", "HAP-002", "Static happy pose with happy-eye icon; no hop."),
    ("softsad", "Soft story moment", "Balan lowers head 6 degrees, hands fold, eyes soften.", 800, False, "SFX-CHAR-001-softsad", "None", "Static downcast pose; no head motion."),
    ("surprised", "Reveal twist", "Balan hops 4 px and eyes widen; quick spring rebound.", 500, False, "SFX-CHAR-001-surprised", "None", "Static wide-eye pose; no hop."),
    ("point", "Hint or tutorial target", "Balan extends one arm toward the target and leans 3 degrees.", 700, False, "SFX-UI-008", "None", "Static pointing pose and static highlight ring."),
])

char_rows("ANM-CH-002", "Wren", 320, 400, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Wren present at village or vault", "Wren polishes a small locket, indigo coat moving slightly in wind.", 1800, True, "SFX-CHAR-004-idle", "None", "Static Wren pose with locket in hand."),
    ("turn", "Story beat starts", "Wren turns from profile to three-quarter view, lanterns swaying.", 700, False, "SFX-CHAR-004-speak", "None", "Instant turn to three-quarter pose."),
    ("point", "Explaining the First Balance", "Wren raises one hand toward the central beam, lanterns swinging.", 800, False, "SFX-CHAR-004-speak", "None", "Static pointing pose."),
    ("speak", "Speaking a story line", "Wren speaks with gentle hand gestures; lantern glass glints.", 1000, True, "SFX-CHAR-004-speak", "None", "Static speaking pose; text carries content."),
    ("softsad", "Chapter 4 reconciliation", "Wren's shoulders lower and eyes soften; locket closes gently.", 900, False, "SFX-CHAR-004-idle", "None", "Static soft expression."),
    ("listen", "Listening to Balan or Pip", "Wren tilts head slightly and taps one lantern once.", 1400, True, "SFX-CHAR-004-lantern", "None", "Static listening pose."),
])

char_rows("ANM-CH-003", "Pip", 256, 256, 8, 4, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "Pip standing in Explore or story", "Pip bounces lightly on float-boots, holding Gran's lantern.", 1500, True, "SFX-CHAR-006-idle", "None", "Static Pip pose with lantern glow."),
    ("walk", "Pip moving to an anchor", "Pip walks with exaggerated raincoat swing; lantern trails.", 620, True, "SFX-MOVE-001", "None", "Static walking pose sliding."),
    ("sit", "Pip invited onto a beam anchor", "Pip sits with heels kicking; lantern rests beside them; coat settles.", 1800, True, "SFX-LIVE-003", "None", "Static seated pose with lantern glow."),
    ("cheer", "Pip happy / celebration", "Pip hops once and lifts lantern high; raincoat flares.", 900, False, "SFX-CHAR-006-cheer", "HAP-002", "Static raised-lantern pose."),
    ("softsad", "Pip shares a sad thought", "Pip holds lantern close with both arms; eyes downcast.", 1000, False, "SFX-CHAR-006-softsad", "None", "Static closed pose."),
    ("surprised", "Pip surprised", "Pip's goggles glint, shoulders jump 4 px, lantern swings.", 600, False, "SFX-LIVE-003", "None", "Static wide-eye pose."),
    ("thankyou", "Pip thanks Balan", "Pip bows slightly and raises lantern in a small salute.", 900, False, "SFX-CHAR-006-cheer", "None", "Static salute pose."),
    ("point", "Pip points out a memory", "Pip points at a house or beam, lantern swinging forward.", 700, False, "SFX-LIVE-001", "None", "Static pointing pose."),
    ("listen", "Pip listening", "Pip tilts head, kicks one heel, hums silently.", 1300, True, "SFX-CHAR-006-idle", "None", "Static listening pose."),
])

char_rows("ANM-CH-004", "The First Keeper", 384, 512, 6, 3, "SCR-GAME-01, SCR-STORY-01, SCR-CHOICE-01", [
    ("idle", "First Keeper in chamber", "Clock-hand eyes tick once; ivory memory threads drift slowly; chest gear turns.", 2400, True, "SFX-CHAR-008-idle", "None", "Static First Keeper pose with chest gear glow."),
    ("awake", "First Keeper awakens / notices Balan", "Rings around the shoulders turn a quarter-step; eyes brighten; threads lift.", 1800, False, "SFX-CHAR-008-sigh", "None", "Static bright-eye pose."),
    ("speak", "Speaking a story line", "Chest gear turns once; a slow bell-tone pulse travels through the threads.", 1600, True, "SFX-CHAR-008-speak", "None", "Static speaking pose; text carries content."),
    ("point", "Presenting the final choice", "One long brass arm opens toward the three choice cards.", 1200, False, "SFX-CHAR-008-speak", "None", "Static open-hand pose."),
    ("rest", "After choice is made", "Shoulders lower; threads settle; gear slows to a gentle idle.", 2200, True, "SFX-CHAR-008-sigh", "None", "Static rest pose."),
    ("listen", "Listening to Wren or Balan", "Clock-hand eyes slow to a pause; threads still.", 2000, True, "SFX-CHAR-008-idle", "None", "Static listening pose."),
])

# ---------------------------------------------------------------- camera
add(
    A("ANM-CAM-001-focus-in", "camera", "Focus Beam view overlay", "Enter Focus Beam view", "Soft edge vignette tightens with four corner brass brackets as camera zooms 6% toward the focused beam.", 320, "ease-out cubic", False, "UI/overlay", "Reverse with ANM-CAM-002-focus-out; end state always full Focus frame.", "Instant cut to Focus frame; vignette appears static.", "SFX-UI-003", "None", "P0", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-002-focus-out", "camera", "Focus Beam view overlay", "Close Focus Beam view", "Vignette opens and brass brackets retract as camera returns to Explore framing.", 260, "ease-in-out cubic", False, "UI/overlay", "Instant end to Explore frame on new input.", "Instant cut to Explore frame.", "SFX-UI-002", "None", "P0", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-003-parallax-drift", "camera", "World ambient light dust overlay", "Always during Explore/Focus (motion enabled)", "Sparse dust motes drift diagonally up-right at 8 px/s across the screen; loops seamlessly.", 12000, "linear", True, "overlay/particles", "Pause with Pause/story/modal; resume from same phase.", "Hidden or static; no drifting motes.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-GAME-01, SCR-MAP-01"),
    A("ANM-CAM-004-slow-pan", "camera", "Distant cloud layer overlay", "Chapter map or chapter intro slow camera drift", "Thin cloud band drifts left 24 px over the loop; soft alpha; loops seamlessly.", 18000, "linear", True, "overlay/background", "Freeze on Pause/popups; restart cleanly on screen enter.", "Static cloud band; no drift.", "None", "None", "P2", 1024, 576, 4, 2, "SCR-MAP-01, SCR-LEVEL-INTRO-01"),
)

# ---------------------------------------------------------------- background ambient loops
BG_META = {
    "C1": {
        "FAR": ("Cogspire Yard far sky: overcast teal gradients, distant floating silhouettes in haze, thin cream cloud bands.", "cloud bands drift right at 4 px/s; distant islands bob 2 px.", 16000),
        "MID": ("Cogspire Yard mid distance: layered dock roofs, hanging wind-chimes, soft workshop smoke, distant gear tower.", "smoke curls and wind-chimes sway 3 degrees; roof petals drift.", 14000),
        "NEAR": ("Cogspire Yard near: weathered brass workshop terraces, hanging scales, keyhole windows, warm dim lamps.", "lamps flicker softly and hanging scales sway 2 degrees.", 10000),
        "FG": ("Cogspire Yard foreground edge: blurred brass chains and drifting cream petals at upper corners, transparent centre.", "petals drift slowly and chains sway 1 degree; covers under 10% of screen edges.", 12000),
    },
    "C2": {
        "FAR": ("Bramblewick Isles far sky: bright turquoise gradient, puffy cream cloud sea, tiny floating garden silhouettes.", "cloud sea drifts right at 5 px/s; distant kites bob.", 14000),
        "MID": ("Bramblewick mid distance: crooked cream houses with teal shutters, distant laundry lines, floating garden plots.", "laundry lines ripple, kite tails sway, petals drift.", 12000),
        "NEAR": ("Bramblewick near: market lantern strings, flower boxes, wooden boardwalks, leaning village flag pole.", "lanterns swing gently; flowers nod; flag ripples.", 10000),
        "FG": ("Bramblewick foreground edge: blurred flower sprigs and drifting petals at bottom corners, transparent centre.", "petals drift up-left and sprigs sway 2 degrees; covers under 10% of screen edges.", 11000),
    },
    "C3": {
        "FAR": ("Vault of Echoes far: deep indigo stone arches fading into shadow, distant shelf lights, pale dust haze.", "dust haze drifts slowly; distant lights breathe subtly.", 18000),
        "MID": ("Vault of Echoes mid: tall shelves of glass memory jars, stone columns, amber braziers dim, gold floor line.", "jar glows pulse slowly; brazier flame flickers; dust motes drift.", 14000),
        "NEAR": ("Vault of Echoes near: carved stone rail, brass gears at aisle edge, caged music-box alcove in shadowed architecture.", "gears turn slowly; brazier light wavers; motes float.", 12000),
        "FG": ("Vault of Echoes foreground edge: blurred stone arch fragments and drifting dust at left/right edges, transparent centre.", "dust drifts down-left; arch stays static; covers under 10% of screen edges.", 16000),
    },
    "C4": {
        "FAR": ("First Balance far: pre-dawn cloud sea, rose horizon band, four floating island silhouettes, pale stars.", "cloud sea drifts right 4 px/s; stars twinkle gently; islands bob 1 px.", 18000),
        "MID": ("First Balance mid: colossal golden balance rings and ivory memory threads, thin cloud ribbons, distant halo.", "rings turn very slowly; threads sway; cloud ribbons drift.", 16000),
        "NEAR": ("First Balance near: observatory map table, brass rail, dawn braziers, floating ivory petals.", "map markers glow softly; petals drift upward; braziers flicker.", 12000),
        "FG": ("First Balance foreground edge: blurred ivory petals and golden thread arcs at corners, transparent centre.", "petals drift upward slowly; thread arcs sway 1 degree; covers under 10% of screen edges.", 13000),
    },
}
for chapter, layers in BG_META.items():
    for layer, (desc, motion, dur) in layers.items():
        add(A(f"ANM-BG-{chapter}-{layer}-LOOP", "background", f"{chapter} {layer} ambient overlay", "Chapter active (motion enabled)",
              f"Ambient overlay for {layer} layer: {desc} Motion: {motion}", dur, "linear", True, "parallax",
              "Pause on Pause/popups; resume from same phase; unload when leaving chapter.",
              "Hide motion overlay; base plate remains static.", "None", "None", "P2", 1024, 576, 4, 2, f"SCR-MAP-01, CHAP-{chapter[-2:]} levels"))

# ---------------------------------------------------------------- world restorations
WORLD_SPECS = [
    ("ANM-WORLD-001A", "RESTORE-01A small lamp lights", "A single small lamp above the first bridge flickers from dim grey to warm amber with a soft 2 px rise; other lamps stay dim.", 900, "SFX-WORLD-001"),
    ("ANM-WORLD-001B", "RESTORE-01 workshop window opens and lamps light", "A workshop window swings open; a row of amber lamps lights left to right with gentle glow and drifting dust; light spills onto the terrace.", 1500, "SFX-WORLD-001"),
    ("ANM-WORLD-002", "RESTORE-02 east bridge, gear fountains, sunrise streak", "East bridge locks level; two gear fountains spin up; a thin rose-gold sunrise streak enters the far sky.", 2600, "SFX-WORLD-002"),
    ("ANM-WORLD-003", "RESTORE-03 house lifts, windows glow, flowers bloom", "A crooked cream house rises level; shutters open; windows warm; flower boxes bloom along the sill; petals float.", 2400, "SFX-WORLD-003"),
    ("ANM-WORLD-004", "RESTORE-04 market lights, laundry, flag", "Strings of market lanterns light in sequence; laundry lines straighten; the village flag rises to full height.", 2400, "SFX-WORLD-004"),
    ("ANM-WORLD-005", "RESTORE-05 vault braziers amber, shelves align", "Vault braziers shift from indigo flame to warm amber; tilted shelves slide upright; dust motes slow.", 2200, "SFX-WORLD-005"),
    ("ANM-WORLD-006", "RESTORE-06 gears sync, ledger columns, gold floor line", "Aisle gears turn into sync; ledger pages settle into columns; a thin gold floor line runs toward the exit.", 2600, "SFX-WORLD-006"),
    ("ANM-WORLD-007", "RESTORE-07 outer ring blooms gold, map table", "The colossal outer ring blooms from pale gold to warm bright gold; an observatory map table rises with twelve faint echo markers.", 3000, "SFX-WORLD-007"),
    ("ANM-WORLD-008", "RESTORE-08 islands gather, full dawn", "Four island silhouettes drift gently inward around the First Balance; sky shifts to full rose-gold dawn; ivory petals drift upward.", 3200, "SFX-WORLD-008"),
]
for id, name, desc, dur, sound in WORLD_SPECS:
    add(A(id, "world", name, "Milestone triggered after the mapped level closes", desc, dur, "ease-in-out sine", False,
          "background/overlay + particles + UI", "If skipped, snap to final restored overlay; milestone state is saved before animation.",
          "Static before/after overlay swap with caption 'Restored'; no petals or sweep.", sound, "HAP-003" if id.endswith("01B") or id in ("ANM-WORLD-002", "ANM-WORLD-008") else "None",
          "P1", 960, 540, 6, 3, "SCR-MAP-01, SCR-GAME-01, SCR-EPILOGUE-01"))

# ---------------------------------------------------------------- gameplay object animations
GP_SPECS = [
    ("ANM-GP-001-lift", "Beam object", "Object selected/lifted", "Object lifts 8 px, squashes 4%, selection ring appears, shadow shrinks slightly.", 160, "ease-out quad", False, "sprite/shadow", "Release cancels and returns object to origin in 120 ms.", "Instant highlight outline; no lift translation.", "SFX-GP-001", "HAP-001", "P1", 192, 192, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-002-place", "Beam object", "Object placed in slot", "Object drops into slot with 4 px squash, shadow settles, small dust ring at contact.", 180, "ease-out back", False, "sprite/shadow/particles", "New placement input queues after 150 ms; final slot is authoritative.", "Instant slot highlight and mass chip update; no squash/dust.", "SFX-GP-002", "HAP-001", "P1", 192, 192, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-003-pivot", "Pivot pin", "Pivot shifted to next notch", "Pivot pin slides to the next notch with a small ratchet tick and 3 px bounce; arm brackets blink.", 200, "ease-in-out cubic", False, "sprite/UI", "Interrupt by next notch; pivot notch always follows domain state.", "Instant notch highlight and arm labels update.", "SFX-GP-004", "HAP-001", "P1", 192, 128, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-004-invite", "Living weight / Trust Bell", "Trust Bell rung or living token invited", "Bell swings 12 degrees; living character turns, walks to anchor and sits with lantern settle.", 420, "ease-in-out sine", False, "sprite/particles", "If anchor changes mid-move, finish to old anchor then move to new in 200 ms; domain state is atomic.", "Instant token relocation with anchor tag and person icon; no walk cycle.", "SFX-LIVE-001", "HAP-002", "P1", 256, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-005-undo", "Undo", "Undo last spatial move", "Object slides back to previous slot along a soft arc; selection ring flashes once.", 180, "ease-in-out quad", False, "sprite/UI", "Rapid undo queues one move per 180 ms; final state matches history.", "Instant object relocation and mass/torque text update.", "SFX-GP-005", "None", "P1", 192, 192, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-006-reset", "Level objects", "Reset or Restart level", "Objects and living tokens ease back to level-start positions in stagger order by slot; slot outlines flash once.", 240, "ease-in-out cubic", False, "sprite/UI", "Input accepted after 240 ms; domain reset is immediate.", "Instant level-start positions; slot outlines static.", "SFX-GP-006", "None", "P0", 256, 256, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-007-beam-tilt", "Balance beam", "Beam torque result changes", "Beam rotates to the domain tilt angle with slight overshoot and settle; chains/gears follow; dirt/brass dust falls from the low end.", 250, "ease-out cubic", False, "sprite/mechanism/particles", "New torque result retargets from current angle; final angle always equals domain angle.", "Snap to domain angle; no overshoot, dust or chain swing.", "SFX-GP-007", "None", "P0", 1024, 256, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-008-beam-lock", "Balance beam / link", "Beam enters balanced state", "Beam settles level with a ratchet click; gold lock pin engages; balanced check badge pops 4 px.", 220, "ease-out back", False, "sprite/UI/particles", "Immediate retarget if torque changes; balanced badge follows domain state.", "Instant check badge and 'Balanced' label; no pin bounce.", "SFX-GP-008", "HAP-001", "P0", 1024, 256, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-009-vessel-resonate", "Memory vessel", "Resonate shard selected", "Vessel shimmers; a violet/gold/mint thread rises from the shard anchor; memory vignette bloom opens; mass chip pulses.", 480, "ease-in-out sine", False, "sprite/VFX/UI", "Skip/advance does not interrupt weight change; VFX can fade in 120 ms while card remains.", "Static Memory Card and mass chip update; thread VFX hidden.", "SFX-MEM-001", "HAP-002", "P0", 320, 320, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-010-link-gear", "Link gear", "Link group becomes active", "Linked gear rotates 90 degrees in four ratchet steps; brass teeth glow at contact; small check badge appears.", 500, "ease-out cubic", False, "sprite/VFX", "If link breaks, gear reverses 90 degrees in 200 ms; final state from domain.", "Instant aligned gear pose + 'Link balanced' badge; no rotation.", "SFX-GP-009", "HAP-002", "P1", 320, 320, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-011-platform-align", "Bridge / lift platform", "Linked mechanism aligns or rises", "Platform eases into aligned pose over 700 ms; chain pulls taut; dust puffs at edges; path marker lights.", 700, "ease-in-out cubic", False, "sprite/mechanism/particles", "Domain walkability follows active flag; if link breaks, platform retracts 450 ms.", "Instant platform swap to aligned state + 'Aligned' label; no chain/dust.", "SFX-GP-010", "HAP-002", "P0", 1024, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-012-cage-open", "Memory Cage", "Cage unlocked by link group", "Lock clicks, cage hinges swing open 70 degrees, outer seal ring fades; caged shard icons brighten.", 520, "ease-out back", False, "sprite/VFX", "Cage open state persists for attempt; reverse only on Reset/Restart.", "Instant open-cage pose + open-lock icon and 'Cage open' text.", "SFX-GP-011", "HAP-002", "P1", 320, 320, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-013-lens-idle", "Lens Post", "Always while level active", "Lens Post beacon pulses softly with a slow 6 px halo breathing; brass ring catches light.", 2000, "ease-in-out sine", True, "sprite/glow", "Pauses in overlays; highlight target ring overrides pulse.", "Static beacon with steady glow and prompt label.", "None", "None", "P2", 192, 320, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-014-slot-validate", "Beam slot marker", "Hover/drag target validity", "Valid slot shows inner ring; invalid slot shows cross and shake 2 px; locked slot shows lock and no shake.", 180, "ease-out quad", False, "UI overlay", "Retarget immediately on hover; invalid cancellation restores origin.", "Static icon/outline change (check, cross, lock); no shake.", "SFX-GP-003", "None", "P1", 128, 128, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-015-echo-marker-idle", "Optional Echo Marker", "Optional shard not yet found", "Small golden open circle drifts around the optional shard anchor with two tiny orbiting petals; soft alpha 70%.", 2400, "ease-in-out sine", True, "VFX/sprite", "Hides immediately when shard revealed; no effect on input.", "Static optional-echo icon beside anchor; no drift.", "None", "None", "P2", 128, 128, 4, 2, "SCR-GAME-01"),
]
for row in GP_SPECS:
    add(A(row[0], "gameplay", row[1], row[2], row[3], row[4], "ease-in-out sine" if "idle" in row[0] else row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12], row[13], row[14], row[15], row[16], row[17]))

# ---------------------------------------------------------------- VFX
VFX_SPECS = [
    ("ANM-VFX-001-select", "Selection tick VFX", "Selection, hint highlight, hover", "Single gold ring expands from 40 to 96 px and fades; small 4 px centre dot.", 180, False, "SFX-UI-004", "HAP-001", "P1", 256, 256, 6, 3),
    ("ANM-VFX-002-balance-lock", "Beam balanced VFX", "Beam enters balanced state", "Double gold ring and four-point check pulse around the beam lock; 8 radial sparks.", 220, False, "SFX-GP-008", "HAP-001", "P0", 256, 256, 8, 4),
    ("ANM-VFX-003-resonance", "Memory resonance VFX", "Shard revealed", "Spiralling ribbon of light (violet for Burden, gold for Radiant, mint for Release) rises from object and blossoms into 12 petals.", 480, False, "SFX-MEM-001", "HAP-002", "P0", 512, 512, 10, 5),
    ("ANM-VFX-004-burden", "Burden weight pulse", "Burden applied", "Violet upward double-chevron rings pulse down the object; small dust ring at base.", 300, False, "SFX-MEM-003", "HAP-002", "P1", 512, 512, 8, 4),
    ("ANM-VFX-005-radiant", "Radiant lift pulse", "Radiant applied", "Gold sun-teardrop ring opens under object; 8 petals drift upward; soft glow.", 320, False, "SFX-MEM-004", "HAP-002", "P1", 512, 512, 8, 4),
    ("ANM-VFX-006-release", "Release pulse", "Release applied", "Mint open ring expands from object; object briefly brightens; horizontal bar dissolves into motes.", 420, False, "SFX-MEM-005", "HAP-002", "P1", 512, 512, 10, 5),
    ("ANM-VFX-007-marker", "Optional echo VFX", "Optional shard found", "Small spiral of 12 golden petals around optional badge; counter increments.", 260, False, "SFX-MEM-006", "HAP-002", "P1", 256, 256, 6, 3),
    ("ANM-VFX-010-step1", "Colour-combo step 1 VFX", "Valid placement tick", "4 tiny gold rings (#F2C96B / #FFE8A3) burst from the slot in a 40 px radius.", 120, False, "SFX-GP-002", "HAP-001", "P1", 256, 256, 6, 3),
    ("ANM-VFX-011-step2", "Colour-combo step 2 VFX", "Beam enters balance", "8 gold spark rings (#F6B95E / #FFD98A) in a double ring around the torque arc.", 180, False, "SFX-GP-008", "HAP-001", "P1", 256, 256, 8, 4),
    ("ANM-VFX-012-step3", "Colour-combo step 3 VFX", "Shard reveal / optional / cage", "12 amber petal sparks (#F7A65A / #FFCC7A) spiral outward from the Memory Card origin.", 240, False, "SFX-MEM-001", "HAP-002", "P1", 256, 256, 10, 5),
    ("ANM-VFX-013-step4", "Colour-combo step 4 VFX", "Link group active / Release strong", "16 peach petals plus a copper gear ring (#F48C5E / #FFB36B) around the link gear.", 320, False, "SFX-GP-009", "HAP-002", "P1", 256, 256, 10, 5),
    ("ANM-VFX-014-step5", "Colour-combo step 5 VFX", "Level Solved payoff", "24 copper-rose petals and a full ring burst (#E85D75 / #FFE2B5) behind the Solved medallion; no full-screen flash.", 900, False, "SFX-WIN-001", "HAP-003", "P0", 512, 512, 12, 4),
    ("ANM-VFX-015-step6", "Colour-combo step 6 VFX", "Chapter restoration / ending", "32 drifting gold motes (#FFD36A / #FFF4D6) and a concentric halo around the restored landmark or ending card.", 1400, False, "SFX-WORLD-001", "HAP-003", "P1", 512, 512, 12, 4),
]
for id, target, trigger, desc, dur, loop, sound, haptic, prio, fw, fh, frames, cols in VFX_SPECS:
    add(A(id, "vfx", target, trigger, desc, dur, "ease-out cubic", loop, "VFX/particles",
          "Retarget or fade out in 120 ms; never blocks input; particle pool caps at 200.", "Static icon/outline and text feedback; hide particle burst and scale pulse.",
          sound, haptic, prio, fw, fh, frames, cols, "SCR-GAME-01, SCR-SOLVED-01, SCR-MAP-01"))

# ---------------------------------------------------------------- UI
def ui_rows(prefix, target, fw, fh, frames, cols, specs, used_in="All screens"):
    for suffix, trigger, desc, dur, sound, reduced in specs:
        loop = suffix in {"idle", "node-idle", "focus-ring-loop", "credits-roll", "loading-spinner", "splash-breathe"}
        add(A(f"{prefix}-{suffix}", "ui", target, trigger, desc, dur, "ease-out cubic", loop, "UI sprite sheet",
              "Retarget from current state; final state always matches actual UI state.", reduced, sound, "None", "P1", fw, fh, frames, cols, used_in))

ui_rows("ANM-UI-001", "Primary button", 256, 128, 6, 3, [
    ("idle", "Button resting", "Subtle 2 px highlight drift on the brass top-left bevel; shadow static.", 2400, "SFX-UI-001", "No drift; static raised button."),
    ("hover", "Mouse hover (PC)", "Button lifts 2 px and highlight brightens 8%; soft shadow grows 1 px.", 160, "SFX-UI-001", "Static hover fill/border change only."),
    ("focus", "Keyboard/gamepad focus", "4 px focus outer ring + 2 px cream inner ring fade in; button lifts 2 px.", 160, "SFX-UI-001", "Static focus ring; no lift."),
    ("pressed", "Press down", "Face translates down 8 px, highlight dims 10%, shadow shrinks 50%.", 70, "SFX-UI-001", "Static pressed fill and 4 px down offset."),
    ("disabled", "Unavailable action", "Desaturated brass with lock glyph; no motion; raised but clearly inactive.", 1, "SFX-UI-014", "Static disabled state."),
    ("success", "Action succeeded", "Top bevel flashes cream once and small check badge pops 2 px.", 240, "SFX-UI-004", "Static check badge, no pop/flash."),
    ("released", "Release / spring back", "Face returns up 8 px with 2 px overshoot and settles.", 180, "SFX-UI-001", "Instant return to idle/hover pose."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")
ui_rows("ANM-UI-002", "Secondary button", 256, 128, 6, 3, [
    ("idle", "Button resting", "Teal face with gentle inner highlight; raised 6 px.", 2600, "SFX-UI-002", "Static raised button."),
    ("hover", "Mouse hover", "Lifts 2 px; highlight brightens 8%.", 160, "SFX-UI-002", "Static hover border/fill change."),
    ("focus", "Focus", "4 px focus ring + 2 px cream inner ring; lifts 2 px.", 160, "SFX-UI-002", "Static focus ring."),
    ("pressed", "Press down", "Face moves down 6 px; shadow shrinks; highlight dims.", 70, "SFX-UI-002", "Static pressed fill/offset."),
    ("disabled", "Disabled", "Desaturated teal with lock glyph.", 1, "SFX-UI-014", "Static disabled state."),
    ("success", "Success", "Brief cream rim and check badge.", 220, "SFX-UI-004", "Static check badge."),
], "SCR-MENU-01, SCR-SETTINGS-01, modals")
ui_rows("ANM-UI-003", "Icon button", 128, 128, 6, 3, [
    ("idle", "Resting", "64 px brass icon button with subtle highlight; tooltip on long hover.", 2600, "SFX-UI-001", "Static raised icon."),
    ("hover", "Hover", "Lifts 2 px and brightens highlight; tooltip fades in 120 ms.", 150, "SFX-UI-001", "Static hover fill + tooltip."),
    ("focus", "Focus", "Double focus ring appears; tooltip shown.", 150, "SFX-UI-001", "Static focus ring."),
    ("pressed", "Pressed", "Moves down 6 px; shadow shrinks.", 70, "SFX-UI-001", "Static pressed offset."),
    ("disabled", "Disabled", "Desaturated with lock glyph.", 1, "SFX-UI-014", "Static disabled state."),
], "SCR-GAME-01 HUD, SCR-MENU-01")
ui_rows("ANM-UI-004", "Card / list row", 384, 192, 6, 3, [
    ("card-in", "Card appears", "Card rises 12 px and fades in with shadow settling.", 160, "SFX-UI-004", "Fade in 120 ms; no rise."),
    ("card-out", "Card closes", "Card fades and lowers 8 px over 140 ms.", 140, "SFX-UI-002", "Fade out 100 ms."),
    ("card-select", "Row/card selected", "Card lifts 3 px, gets focus border and check badge; content does not move.", 160, "SFX-UI-001", "Static border + check badge."),
], "SCR-ECHO-LOG-01, SCR-LEVEL-INTRO-01, SCR-GAME-01")
ui_rows("ANM-UI-005", "Hint panel", 512, 512, 6, 3, [
    ("hint-in", "Hint opens", "Panel slides in 24 px from right and fades; target ring starts simultaneously.", 180, "SFX-UI-005", "Fade/instant appear; no slide."),
    ("hint-out", "Hint closes", "Panel slides out 18 px and fades; target ring fades.", 140, "SFX-UI-002", "Instant close."),
], "SCR-HINT-01")
ui_rows("ANM-UI-006", "Story overlay", 512, 192, 6, 3, [
    ("story-in", "Story beat starts", "Letterbox bars close 180 ms; text panel rises 16 px; portrait fades in.", 280, "SFX-UI-006", "Instant letterbox + fade; no rise."),
    ("story-out", "Story beat closes", "Bars open and text fades over 180 ms.", 180, "SFX-UI-002", "Instant close."),
    ("story-advance", "Advance line", "Current line fades 60 ms and next line fades in 90 ms; small page-turn icon appears.", 150, "SFX-UI-006", "Instant text swap."),
], "SCR-STORY-01")
ui_rows("ANM-UI-007", "Choice card", 512, 640, 6, 3, [
    ("choice-in", "Choice screen opens", "Three cards rise staggered 60 ms apart and settle.", 320, "SFX-UI-007", "Fade in; no stagger/rise."),
    ("choice-select", "Card selected", "Selected card lifts 6 px, check badge pops 2 px, border glows.", 180, "SFX-UI-007", "Static selected border + check; no lift."),
    ("choice-confirm", "Choice confirmed", "Selected card settles 2 px and a wax-seal-like gold check stamp appears.", 360, "SFX-UI-017", "Static stamp; no scale."),
], "SCR-CHOICE-01")
ui_rows("ANM-UI-008", "Stress Dial / torque arc", 256, 256, 6, 3, [
    ("stress-warning", "Stress enters warning (>12 st·sp)", "Arc switches to dashed amber pattern; triangle icon appears; 2 gentle opacity pulses (no rapid flash).", 160, "SFX-UI-009", "Static dashed arc + triangle icon + text."),
    ("stress-overload", "Stress enters overload (>18 st·sp)", "Arc switches to cross-triangle icon and rust dashed pattern; beam base dust rumble; no screen flash.", 220, "SFX-UI-009", "Static overload icon + text margin."),
], "SCR-GAME-01")
ui_rows("ANM-UI-009", "Panel / popup", 512, 512, 6, 3, [
    ("panel-in", "Side panel opens", "Panel slides in 24 px/fades with shadow settling.", 200, "SFX-UI-002", "Fade in; no slide."),
    ("panel-out", "Side panel closes", "Panel fades out 140 ms.", 140, "SFX-UI-002", "Instant close."),
    ("popup-in", "Modal opens", "Modal scales 0.97→1.0 (no bounce) and fades over 220 ms; background dims to 60% over 180 ms.", 220, "SFX-UI-002", "Fade + dim; no scale."),
    ("popup-out", "Modal closes", "Modal fades 140 ms and dim lifts.", 140, "SFX-UI-002", "Instant close."),
], "SCR-LEVEL-INTRO-01, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-SYSTEM-01, SCR-SLIP-01")
ui_rows("ANM-UI-010", "Toggle / slider / tab", 256, 128, 6, 3, [
    ("toggle-on", "Toggle switched on", "Knob slides right 44 px over 120 ms; check glyph fades in; On label appears.", 120, "SFX-UI-010", "Instant on state."),
    ("toggle-off", "Toggle switched off", "Knob slides left 44 px; cross glyph fades in; Off label appears.", 120, "SFX-UI-010", "Instant off state."),
    ("slider-track", "Slider value changes", "Thumb moves to 5% increment; track fills; tick mark snaps.", 80, "SFX-UI-011", "Instant value redraw."),
    ("tab-switch", "Tab selected", "Selected underline slides to new tab over 160 ms; content cross-fades 120 ms.", 160, "SFX-UI-012", "Instant tab select + content swap."),
], "SCR-SETTINGS-01, SCR-ECHO-LOG-01")
ui_rows("ANM-UI-011", "Map nodes / path / avatar", 192, 192, 6, 3, [
    ("node-idle", "Available node resting", "Medallion highlight drifts gently; unlock condition text static.", 2600, "SFX-UI-001", "Static node."),
    ("node-locked", "Node locked", "Lock glyph shown; one gentle horizontal nudge when selected (2 px, twice), no colour-only state.", 300, "SFX-UI-014", "Static lock glyph + text; no nudge."),
    ("node-unlock", "Node becomes available", "Medallion flips/rises 6 px and check/lock glyph swaps; 8 gold sparks.", 420, "SFX-UI-004", "Instant state swap + check glyph."),
    ("path-draw", "Chapter path connects", "Gold rail path draws from prior node to next over 600 ms.", 600, "SFX-UI-012", "Path appears fully drawn instantly."),
    ("avatar-move", "Focus moves to node", "Small Balan head medallion hops node to node along the rail.", 420, "SFX-UI-001", "Avatar appears at focused node instantly."),
], "SCR-MAP-01")
ui_rows("ANM-UI-012", "Splash / screen transitions", 512, 288, 6, 3, [
    ("title-logo-in", "Splash logo appears", "Logo rises 10 px and fades in over 400 ms with a soft glow sweep.", 400, "MUS-013", "Static logo fade-in."),
    ("screen-fade-in", "Screen becomes active", "Screen fades from 0→100% opacity over 300 ms.", 300, "SFX-UI-013", "Instant fade 100 ms."),
    ("screen-fade-out", "Screen leaves", "Screen fades to background over 220 ms.", 220, "SFX-UI-013", "Instant cut/fade 80 ms."),
    ("loading-spinner", "Loading", "Small brass gear spinner rotates 360° over 1200 ms; caption static.", 1200, "SFX-UI-013", "Static gear icon + loading text."),
    ("splash-breathe", "Splash idle", "Subtle cloud glow breathes in opacity 80→100% over 2400 ms loop.", 2400, "MUS-013", "Static splash background."),
], "SCR-SPLASH-01, screen transitions")
ui_rows("ANM-014" if False else "ANM-UI-014", "Echo Log / counters", 384, 96, 6, 3, [
    ("echo-list-row", "Echo Log row appears/selected", "Row fades in 120 ms; selected row highlights with 2 px brass underline and icon.", 160, "SFX-UI-015", "Instant row state."),
    ("reward-count", "Counter or optional echo count increments", "Numeric label counts up visibly over 300 ms (not flashing); progress bar fills smoothly.", 300, "SFX-UI-015", "Numeric label jumps to final value; static bar."),
], "SCR-ECHO-LOG-01, SCR-SOLVED-01, SCR-MAP-01")
ui_rows("ANM-UI-015", "Solved card", 512, 512, 8, 4, [
    ("solved-in", "Level Solved", "Card rises 24 px and fades in; medallion check draws; stats count up; confetti VFX runs separately.", 420, "SFX-WIN-001", "Static card appears with final numbers and check medallion; no rise/confetti."),
], "SCR-SOLVED-01")
ui_rows("ANM-UI-016", "Slip modal", 512, 512, 6, 3, [
    ("slip-in", "Soft slip", "Modal fades in 260 ms; beam icon eases upright 8 degrees; no screen shake or red flash.", 260, "SFX-GP-014", "Instant modal + static upright icon."),
    ("slip-out", "Slip dismissed", "Modal fades out 180 ms.", 180, "SFX-UI-002", "Instant close."),
], "SCR-SLIP-01")
ui_rows("ANM-UI-017", "Toast", 384, 96, 4, 2, [
    ("toast-in", "Toast appears", "Toast slides down 12 px and fades in 200 ms at top-right; does not block input.", 200, "SFX-UI-004", "Static toast appears for 4 s; no slide."),
    ("toast-out", "Toast dismisses", "Toast fades out 160 ms.", 160, "SFX-UI-004", "Instant hide."),
], "SCR-MAP-01, SCR-GAME-01, SCR-SOLVED-01")
ui_rows("ANM-UI-018", "Tutorial / focus", 192, 192, 4, 2, [
    ("focus-ring-loop", "Tutorial highlight target", "Ring pulses between 92% and 100% scale over 900 ms loop; label beside it.", 900, "SFX-UI-005", "Static ring + label; no pulse."),
    ("tutorial-nudge", "Wrong tutorial input", "Hand/arrow nudges 6 px toward correct control and returns; one soft hint tick.", 360, "SFX-UI-005", "Static arrow + text hint."),
], "Tutorial overlays, SCR-GAME-01")
ui_rows("ANM-UI-019", "Epilogue / credits", 960, 540, 6, 3, [
    ("epilogue-card-in", "Epilogue screen opens", "Final illustration fades in with a gentle 8 px rise; text panel settles.", 700, "SFX-UI-017", "Static illustration and text fade-in; no rise."),
    ("credits-roll", "Credits scroll", "Credits column loops slowly; content fully readable with manual scroll always available.", 18000, "MUS-012", "No auto-scroll; manual scroll only."),
], "SCR-EPILOGUE-01, SCR-CREDITS-01")
ui_rows("ANM-UI-020", "Pause panel", 512, 512, 6, 3, [
    ("pause-in", "Pause opens", "Side panel slides in 24 px and fades; background dims to 55%; focus moves to Resume.", 200, "SFX-UI-019", "Fade/instant panel; no slide."),
    ("pause-out", "Pause closes", "Panel fades 160 ms; dim lifts; focus returns to prior HUD/gameplay.", 160, "SFX-UI-002", "Instant close."),
], "SCR-PAUSE-01")

if __name__ == "__main__":
    print(len(ANIMS), "animations")
