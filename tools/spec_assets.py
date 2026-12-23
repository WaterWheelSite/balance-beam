"""Base asset and store asset specifications for Balance Beam: The Weight of Memories."""

UI_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
BG_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps on, sRGB on, max size 2048 (source 2560x1440)"
GP_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
VFX_IMPORT = "Sprite sheet, PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 1024"
STORE_IMPORT = "N/A (store upload asset, sRGB PNG, no Unity import)"


def AST(id, name, category, purpose, representation, format, size, pivot, import_settings, variants,
        licence, source, acceptance, used_in, desc, palette, composition, atlas="Standalone texture",
        negative="No text, lettering, watermark, signature, existing IP characters, duplicate objects, off-palette colors, blur or JPEG artifacts."):
    return {
        "id": id, "name": name, "category": category, "purpose": purpose, "representation": representation,
        "format": format, "size": size, "pivot": pivot, "import_settings": import_settings,
        "variants": variants, "licence": licence, "source": source, "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition,
        "atlas": atlas, "negative": negative,
    }


ASSETS = []

BRASS = "warm brass #C9984A / highlight #F1CE7A / deep #17263A / cream #F2E8D5 / teal #3F6C73 / ink #1A1C22"
BRAND_PAL = "brass #C9984A, highlight #F1CE7A, cream #F2E8D5, twilight #17263A, teal #3F6C73, ink #1A1C22"
ORIGINAL = "Original - project-owned"

# ------------------------------------------------------------------ brand
ASSETS += [
    AST("AST-LOGO-001", "Balance Beam logo and wordmark", "Brand", "Splash, main menu, store header and credits logo.", "ui", "PNG with alpha", "1040x360 px", "center", UI_IMPORT,
        ["main"], ORIGINAL, "AST logo", "Emblem reads clearly at 520x180 and 240x83; exact spelling 'BALANCE BEAM' and subtitle 'The Weight of Memories'; transparent corners; light direction top-left.",
        "SCR-SPLASH-01, SCR-MENU-01, STORE-001..005",
        "A brass balance-scale emblem whose two pans are linked by a gentle beam arc and a small keyhole sun; beside it the exact wordmark 'BALANCE BEAM' in warm cream Fraunces-style serif and subtitle 'The Weight of Memories' in smaller cream sans; hand-worn enamel and brass with soft shadow.",
        BRAND_PAL, "Horizontal lockup, emblem left occupying 36% width, wordmark and subtitle centered-right, generous 24 px clear margin; text allowed only for this logo."),
    AST("AST-ICON-001", "App icon master", "Brand", "Launcher/shortcut/store icon.", "sprite", "PNG", "512x512 px", "center", UI_IMPORT,
        ["master"], ORIGINAL, "AST icon", "Readable at 64x64 and 256x256: beam, one glowing memory box and gear silhouette identifiable; no text; rounded-square safe area 48 px.",
        "Store/launcher, STORE-001..005",
        "A rounded-square app icon: a giant golden balance beam across a twilight-teal sky with one small glowing walnut music box as counterweight and a tiny brass caretaker silhouette; concentric brass rings frame the scene.",
        "twilight #17263A, brass #C9984A, gold #FFD36A, cream #F2E8D5, teal #3F6C73", "Centered emblem within 76% safe circle; strong silhouette; no text."),
    AST("AST-SPLASH-001", "Splash key art", "Brand", "Boot splash background behind logo.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
        ["master"], ORIGINAL, "AST splash", "Logo remains readable over centre; no text baked in; full-bleed 16:9 with safe crop for 21:9.",
        "SCR-SPLASH-01",
        "A small brass caretaker automaton with a teal scarf standing on an enormous golden balance beam above a cream cloud sea at dawn; floating islands and turning rings in the distance; warm top-left light; calm and inviting.",
        BRAND_PAL + ", rose dawn #E8A87C", "Side-view wide vista, caretaker at lower-left third, beam leading right, open sky centre for logo overlay; full bleed."),
]

# ------------------------------------------------------------------ backgrounds
BG_DESCS = {
    "C1": {
        "FAR": ("Cogspire Yard far background plate: overcast teal-to-cream late-afternoon sky, distant floating silhouette islands in atmospheric haze, three soft cream cloud bands, faint golden gear tower on the horizon.", "teal #2C4A57 to cream #F2E8D5, haze #A8B5BF, brass accent #C9984A, cloud #F7EFE2"),
        "MID": ("Cogspire Yard mid background plate: layered workshop dock roofs, hanging wind-chimes and brass scales, soft chimney smoke, a distant clockwork tower, warm dim windows.", "teal #3F6C73, slate #26384B, cream #F2E8D5, brass #C9984A, walnut #6B4A36"),
        "NEAR": ("Cogspire Yard playable-architecture plate: weathered brass-and-walnut workshop terraces, keyhole windows, hanging scales, riveted beams, warm dim amber lamps, edge ledges for sprites; background only, no characters or interactive objects.", "brass #C9984A, walnut #6B4A36, teal #3F6C73, cream #F2E8D5, glow #F1CE7A"),
        "FG": ("Cogspire Yard foreground overlay: blurred brass chains and drifting cream petals framing upper corners; transparent centre and edges safe for HUD; translucent silhouette depth.", "brass #9E7432, cream #F2E8D5, dark edge #17263A, alpha 70% edges"),
    },
    "C2": {
        "FAR": ("Bramblewick Isles far background plate: bright cool turquoise sky, puffy cream cloud sea below, tiny floating garden island silhouettes, far kites and soft white haze.", "turquoise #2F7C86 to cream #F2E8D5, cloud #F7EFE2, haze #A8D5D5, accent mustard #D9A441"),
        "MID": ("Bramblewick Isles mid background plate: crooked cream-plaster houses with teal shutters, floating garden plots, distant laundry lines and wind-chimes, soft sea-mist depth.", "cream #F2E8D5, teal #3F6C73, mustard #D9A441, slate #26384B, rose #E8A87C"),
        "NEAR": ("Bramblewick Isles playable-architecture plate: crooked village lane with wooden boardwalks, flower boxes, lantern strings, leaning flag pole, round doors and warm windows; background only, no characters or interactive objects.", "cream #F2E8D5, teal #3F6C73, mustard #D9A441, walnut #6B4A36, lantern #FFD36A"),
        "FG": ("Bramblewick Isles foreground overlay: blurred flower sprigs and drifting petals at bottom corners, transparent centre; light airy framing.", "rose #E8A87C, leaf #6B9B7A, cream #F2E8D5, alpha 70% edges"),
    },
    "C3": {
        "FAR": ("Vault of Echoes far background plate: deep indigo stone arches fading into soft shadow, rows of distant shelf lights, pale dust haze and vaulted ceiling depth; calm not scary.", "indigo #1D2942 to slate #2C3E5C, faint brass #7C6A4A, glow #F1CE7A at 20%"),
        "MID": ("Vault of Echoes mid background plate: tall shelves of small glass memory jars glowing amber and mint, stone columns, dim braziers, a thin golden line running along the floor into the distance.", "indigo #24345A, stone #4A5A78, amber #E8B45C, mint #7ED6C2, gold #FFD36A"),
        "NEAR": ("Vault of Echoes playable-architecture plate: carved stone rail, brass aisle gears, caged music-box alcove, ledger tables, warm amber braziers dim, clean ledges for characters; background only, no characters or interactive objects.", "indigo #2C3E5C, stone #55627A, brass #C9984A, amber #E8B45C, ink #141B2C"),
        "FG": ("Vault of Echoes foreground overlay: blurred stone arch fragments and slow dust motes framing left and right edges, transparent centre; subdued depth.", "stone #3A4660, dust #C7D0D6, indigo #141B2C, alpha 65% edges"),
    },
    "C4": {
        "FAR": ("First Balance far background plate: pre-dawn cloud sea in lavender and rose, a pale golden horizon, four floating island silhouettes in a gentle arc, a few faint morning stars.", "pre-dawn #3A4B7A to rose #E8A87C, cream #F2E8D5, gold #F1CE7A, indigo #17263A"),
        "MID": ("First Balance mid background plate: colossal golden balance rings turning in the sky, ivory memory threads draped between them, thin cloud ribbons, distant observatory dome and warm halo.", "gold #C9984A, bright gold #F1CE7A, ivory #F7EFE2, rose #E8A87C, teal #3F6C73"),
        "NEAR": ("First Balance playable-architecture plate: observatory floor of brass and cream stone, map table at right, brass rail, dawn braziers, floating ivory petals, open sky behind; background only, no characters or interactive objects.", "brass #C9984A, cream #F2E8D5, gold #FFD36A, dawn rose #E8A87C, slate #31485C"),
        "FG": ("First Balance foreground overlay: blurred ivory petals and thin golden thread arcs at upper and lower corners, transparent centre; airy depth.", "ivory #F7EFE2, gold #F1CE7A, rose #E8A87C, alpha 60% edges"),
    },
}
CHAPTER_NAMES = {"C1": "Cogspire Yard", "C2": "Bramblewick Isles", "C3": "Vault of Echoes", "C4": "The First Balance"}
for c, layers in BG_DESCS.items():
    for layer, (desc, pal) in layers.items():
        is_fg = layer == "FG"
        fmt = "PNG with alpha (transparent centre)" if is_fg else "PNG (full bleed)"
        pivot = "center" if not is_fg else "center"
        purpose = f"Chapter {c[-1]} ({CHAPTER_NAMES[c]}) {layer} environment layer."
        if is_fg:
            acceptance = "Full-bleed 2560x1440, transparent centre, foreground covers <10% of screen edges, no opaque central occlusion; 4 px ink outline and 45-degree top-left light on silhouettes; no text."
        else:
            acceptance = "Full-bleed 2560x1440; horizon at 58-62% height; readable 16:9 and 21:9 safe crop; architecture follows top-left 45-degree light, 4 px ink outline, 2-3 stop gradients; no characters, Beam slots, UI or text."
        ASSETS.append(AST(f"AST-BG-{c}-{layer}", f"{CHAPTER_NAMES[c]} {layer} layer", "Background", purpose,
                          "background", fmt, "2560x1440 px", pivot, BG_IMPORT, ["base"], ORIGINAL,
                          "AST background art", acceptance, f"CHAP-{c[-1]}, SCR-MAP-01, SCR-GAME-01",
                          desc, pal, f"Orthographic side-view 16:9 full-bleed plate; clear mid-band for characters/beam at lower third; {layer} depth in four-layer stack; no text, UI or characters."))

# ------------------------------------------------------------------ chapter maps
MAP_DESC = {
    "001": ("Cogspire Yard chapter map: isometric-lite illustrated brass workshop island floating above a cream cloud sea, 6 medallion nodes along a curved golden rail, bridge span on the east, tilted central beam in the distance.", "teal #2C4A57, brass #C9984A, cream #F2E8D5, sunset rose #E8A87C"),
    "002": ("Bramblewick Isles chapter map: floating village archipelago with crooked cream houses, teal shutters, laundry lines, market lanterns, 6 medallion nodes along a winding boardwalk rail, wind-chimes.", "turquoise #2F7C86, cream #F2E8D5, mustard #D9A441, teal #3F6C73"),
    "003": ("Vault of Echoes chapter map: cut-away illustrated vault interior with indigo arches, shelves of glowing memory jars, amber braziers, 6 medallion nodes along a descending golden floor line.", "indigo #24345A, stone #55627A, amber #E8B45C, gold #FFD36A"),
    "004": ("First Balance chapter map: observatory above a dawn cloud sea, colossal golden balance rings, four island silhouettes gathered around, map table with 12 small echo lights, 6 medallion nodes on a curved brass rail.", "pre-dawn #3A4B7A, rose #E8A87C, gold #C9984A, cream #F2E8D5"),
}
for i, (k, (desc, pal)) in enumerate(MAP_DESC.items(), start=1):
    ASSETS.append(AST(f"AST-MAP-{k}", f"Chapter {i} map backdrop", "Map", f"Illustrated chapter-select backdrop for CHAP-0{i}.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
                      ["base"], ORIGINAL, "AST map art", "Node rail readable and unobstructed through top-left safe path; 6 node positions align to map nodes with 96 px medallions; no baked UI text or numbers; top-left 45-degree light; 4 px ink outlines on architecture.",
                      f"SCR-MAP-01, CHAP-0{i}", desc, pal, "Side-on scenic overview, nodes arranged left-to-right along the golden rail with clear space above each node for medallions and labels; no baked UI, text or characters."))

# ------------------------------------------------------------------ world restoration overlays
WORLD_DESC = [
    ("AST-WORLD-001A", "RESTORE-01A lamp overlay", "Single warm lit lamp overlay for Cogspire Yard near layer.", "Cogspire lamp-overlay", "One small warm amber wall lamp glowing on transparent background, matching Cogspire brass terrace; light halo soft.", "brass #C9984A, amber #FFD36A, deep #17263A"),
    ("AST-WORLD-001B", "RESTORE-01 workshop lit overlay", "Open workshop window and row of amber lamps for Cogspire Yard.", "Cogspire workshop-lit overlay", "A workshop window swung open with warm light spilling out and a neat row of five lit amber lamps along a brass terrace edge; transparent background.", "amber #FFD36A, brass #C9984A, cream #F2E8D5"),
    ("AST-WORLD-002", "RESTORE-02 bridge, fountains, sunrise overlay", "East bridge lock, spinning gear fountains and sunrise streak for Cogspire Yard.", "Cogspire east-bridge restoration overlay", "Level golden bridge span, two small brass gear fountains with sparkling arcs, and a thin rose-gold sunrise streak across the upper sky; transparent background.", "gold #FFD36A, brass #C9984A, rose #E8A87C, cream #F2E8D5"),
    ("AST-WORLD-003", "RESTORE-03 lifted house overlay", "Levelled listening house, warm windows, blooming flower boxes for Bramblewick.", "Bramblewick lifted-house overlay", "The crooked cream listening house now upright, teal shutters open, windows glowing amber, flower boxes overflowing with coral and cream blooms, few drifting petals; transparent background.", "cream #F2E8D5, teal #3F6C73, amber #FFD36A, coral #E8A87C"),
    ("AST-WORLD-004", "RESTORE-04 market lit overlay", "Market lanterns, straight laundry lines, raised village flag for Bramblewick.", "Bramblewick market-lit overlay", "Strings of warm market lanterns lit across a village lane, tidy laundry lines, a mustard-and-teal village flag at full height, transparent background.", "amber #FFD36A, mustard #D9A441, teal #3F6C73, cream #F2E8D5"),
    ("AST-WORLD-005", "RESTORE-05 amber braziers overlay", "Vault braziers turned amber and upright shelves.", "Vault amber-brazier overlay", "Three stone braziers with warm amber flames, upright aligned shelves of softly glowing memory jars behind them, transparent background.", "indigo #24345A, amber #E8B45C, stone #55627A, gold #FFD36A"),
    ("AST-WORLD-006", "RESTORE-06 synced gears overlay", "Synced aisle gears, settled ledger pages, gold floor line for Vault.", "Vault synced-gears overlay", "A row of brass aisle gears turning in rhythm, ledger pages settled in neat columns on a stone table, and a thin glowing gold line along the floor; transparent background.", "indigo #2C3E5C, brass #C9984A, gold #FFD36A, parchment #F2E8D5"),
    ("AST-WORLD-007", "RESTORE-07 gold ring and map table overlay", "First Balance outer ring bloom and observatory map table with twelve echo lights.", "First Balance ring-gold overlay", "A colossal outer gold ring glowing warmly with concentric halo, and a brass observatory map table lit by twelve tiny echo markers; transparent background.", "gold #FFD36A, brass #C9984A, cream #F2E8D5, dawn rose #E8A87C"),
    ("AST-WORLD-008", "RESTORE-08 islands gather and full dawn overlay", "Four islands gathered around the First Balance at full dawn.", "First Balance full-dawn overlay", "Four floating island silhouettes gently gathered around the giant golden balance, full rose-gold dawn sky behind them, drifting ivory petals and soft cloud glow; transparent upper overlay.", "rose #E8A87C, gold #FFD36A, cream #F2E8D5, lavender #7B6FA8"),
]
for id, name, purpose, short, desc, pal in WORLD_DESC:
    ASSETS.append(AST(id, name, "Restoration", purpose, "rendered_sprite", "PNG with alpha", "2560x1440 px", "center", BG_IMPORT,
                      ["restored-overlay"], ORIGINAL, "AST restoration art", "Overlay aligns to matching chapter plate at 2560x1440; transparent outside changed area; light direction top-left; no text/characters; before/after swap readable at 1080p.",
                      "SCR-MAP-01, SCR-GAME-01", desc, pal, "Full-frame transparent overlay registered to the same camera and horizon as the matching AST-BG chapter layer; only the changed landmark/sky elements visible."))

# ------------------------------------------------------------------ endings
EPI_DESC = [
    ("AST-EPI-001", "Ending 1 — Keep Every Weight", "Aetheria settles lower, anchors touch soil for the first time, people gather in a warm square to remember together; floating islands connected by grounded bridges; full dawn.", "rose #E8A87C, gold #FFD36A, cream #F2E8D5, teal #3F6C73, earth #6B4A36"),
    ("AST-EPI-002", "Ending 2 — Let the Pain Go", "Aetheria lifts bright and light above the clouds; violet sparks drift down like gentle rain; Wren leaves a small ledger in a quiet glass museum; clear morning sky.", "sky #8EC5FF, cream #F2E8D5, violet #9A7BD0, gold #F1CE7A, teal #3F6C73"),
    ("AST-EPI-003", "Ending 3 — Perfect Balance", "People and caretakers stand around balanced beams carrying shared memory lanterns; Aetheria floats at dawn with no burden carried alone; warm community tableau of Balan, Wren, Pip and keepers.", "gold #FFD36A, cream #F2E8D5, teal #3F6C73, dawn rose #E8A87C, violet #7B5EA7"),
]
for id, name, desc, pal in EPI_DESC:
    ASSETS.append(AST(id, name, "Epilogue", f"Final illustration for {name}.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
                      ["master"], ORIGINAL, "AST epilogue art", "Readable at 1920x1080; lower-third left clear for 2-line title/text panel; no baked text; all three endings share dawn palette and visual dignity; no 'best ending' visual ranking.",
                      "SCR-EPILOGUE-01, SCR-ECHO-LOG-01", desc, pal, "Wide cinematic side-view tableau, horizon upper third, main figures mid-frame, open lower-third-left for the epilogue text panel; warm top-left light."))

# ------------------------------------------------------------------ characters and portraits
CHAR_DESC = {
    "001": ("Balan", "A small hand-worn brass-and-porcelain caretaker automaton, 0.9 m tall, rounded brass pot-belly with a glowing chest lamp, porcelain face mask with two level-bubble eyes, hinged key-wind back, short magnetic fingertip arms, teal patched scarf, one mismatched copper foot.", "brass #C9984A, porcelain #F2E8D5, teal #3F6C73, copper #B87333, glow #FFD36A, ink #1A1C22"),
    "002": ("Wren", "A tall warm human memory gatherer in an indigo field coat with brass buttons, short silver-streaked hair, amber eyes, ink-stained gloves, satchel of small glass memory lanterns, polishing a locket.", "indigo #3A3F78, brass #C9984A, amber #FFD36A, warm skin #D9A077, cream #F2E8D5, ink #1A1C22"),
    "003": ("Pip", "A small child in an oversized mustard raincoat, patched float-boots, copper goggles pushed up, holding Gran's brass lantern with a golden sun-teardrop glow.", "mustard #D9A441, teal #3F6C73, copper #B87333, warm skin #C98E6A, glow #FFD36A, ink #1A1C22"),
    "004": ("The First Keeper", "A 2.6 m weathered brass caretaker automaton with circular clock-hand eyes, ivory memory threads wrapped around its shoulders, a slowly turning golden gear in its open chest cavity, moss and tiny wind-chimes at the shoulders.", "weathered brass #A8874F, ivory #F7EFE2, gold #FFD36A, moss #6B9B7A, deep #17263A, ink #1A1C22"),
}
for k, (name, desc, pal) in CHAR_DESC.items():
    ASSETS.append(AST(f"AST-CHAR-{k}", f"{name} character render sheet", "Character", f"Master 3D-rendered 2.5D character sprite sheet for {name}; animation frames derive from this identity.", "rendered_sprite", "PNG with alpha", "1024x1024 px", "bottom-centre", GP_IMPORT,
                      ["base-pose"], ORIGINAL, "AST character art", f"{name} identity matches all ANM-CH-{k} rows (silhouette, palette, props); 4 px ink outline, top-left highlight, soft contact shadow; transparent corners; no text; readable at 150 px height.",
                      f"SCR-GAME-01, SCR-STORY-01, ANM-CH-{k}-*", f"Full-body 3/4 side-view character render of {desc} Standing neutral pose, facing slightly right, centered with 48 px clear margin.", pal,
                      "Single character centered, full body visible, feet at bottom-centre pivot, 3/4 side view facing right, transparent background; 4 px ink outline; soft contact shadow."))
    ASSETS.append(AST(f"AST-PORTRAIT-{k}", f"{name} story portrait", "Portrait", f"Story overlay and Echo Theatre portrait for {name}.", "portrait", "PNG with alpha", "600x720 px", "bottom-centre", UI_IMPORT,
                      ["neutral"], ORIGINAL, "AST portrait art", f"{name} matches AST-CHAR-{k}; head and shoulders readable inside 300x360 display; transparent background; 4 px ink outline; no text; 45-degree top-left light.",
                      "SCR-STORY-01, SCR-ECHO-LOG-01", f"Head-and-shoulders story portrait of {desc} with a gentle, approachable expression, three-quarter view, warm rim light.", pal,
                      "Upper-body portrait centered, shoulders cropped at bottom edge, eyes on upper-third, transparent background."))

# ------------------------------------------------------------------ gameplay objects
GP_LIST = [
    ("AST-GP-001", "Balance beam master", "Beam", "Main balance beam segment and mechanism art used to assemble 13-slot beams.", "rendered_sprite", "PNG", "1024x256 px", "center pivot at mid-beam", GP_IMPORT, ["base"], "Brass-and-walnut riveted beam, 13 subtle slot notches, central pivot hole and two extra pivot notches, hanging brackets at ends, warm top-left highlight; transparent background; no text/numbers.",
     "SCR-GAME-01, ANM-GP-007-beam-tilt", "A long hand-worn brass-and-walnut balance beam seen from the side, 13 evenly spaced notches, pivot mounting at centre, filigree arcs and small gear trim, soft contact shadow.", BRASS),
    ("AST-GP-002", "Pivot pin and rail", "Mechanism", "Pivot pin, rail notches and active notch marker.", "rendered_sprite", "PNG", "128x128 px", "bottom-centre", GP_IMPORT, ["base"], "Round brass pivot pin with keyhole slot, small gear teeth, polished top-left highlight; transparent background; no text.",
     "SCR-GAME-01, ANM-GP-003-pivot", "A circular brass pivot pin with a keyhole centre and three small notch teeth, polished and hand-worn, sitting on a short walnut rail stub.", BRASS),
    ("AST-GP-003", "Brass counterweight block", "Movable weight", "Standard movable brass counterweight with visible mass chip anchor.", "rendered_sprite", "PNG", "256x256 px", "bottom-centre", GP_IMPORT, ["base"], "Hand-worn brass block with beveled edges, top-left highlight, stamped weight emblem, soft shadow; transparent background; no numbers/text.",
     "SCR-GAME-01, LVL-01-01, ANM-GP-001-lift", "A chunky rounded-rectangle brass counterweight block with a recessed brass-scale emblem and leather grip straps, sitting level.", BRASS),
    ("AST-GP-004", "Stone counterweight block", "Movable weight", "Heavier stone counterweight block variant.", "rendered_sprite", "PNG", "256x256 px", "bottom-centre", GP_IMPORT, ["base"], "Different silhouette from brass block (octagonal stone with brass band); top-left highlight; transparent background; no text.",
     "SCR-GAME-01, LVL-01-04", "A rounded octagonal grey-blue stone block bound with a single brass band and a small keyhole anchor, hand-worn and grounded.", "stone #7C8794, brass #C9984A, shadow #17263A, highlight #C7D0D6"),
    ("AST-GP-005", "Music box memory vessel", "Memory vessel", "Small light-looking music box that carries a heavy Burden shard.", "rendered_sprite", "PNG", "256x256 px", "bottom-centre", GP_IMPORT, ["base"], "Readable at 64 px: walnut box, brass crank and tiny open lid; no text; transparent background; soft shadow; 4 px ink outline.",
     "SCR-GAME-01, LVL-01-02, ANM-GP-009-vessel-resonate", "A small walnut music box with brass corner caps, a tiny crank on the side, an open lid showing a glinting comb and a faint violet memory thread rising from it.", "walnut #6B4A36, brass #C9984A, cream #F2E8D5, violet #9A7BD0, ink #1A1C22"),
    ("AST-GP-006", "Listening house memory vessel", "Memory vessel", "Pinned abandoned house vessel with two Burden shards (windows) representing family memories.", "rendered_sprite", "PNG", "512x512 px", "bottom-centre", GP_IMPORT, ["base"], "Crooked-cream house silhouette unique among vessels; two distinct shard anchor windows (one optional) visible; no text; transparent background.",
     "SCR-GAME-01, LVL-02-02, ANM-GP-009-vessel-resonate", "A small crooked cream-plaster house with teal shutters, a round door, a flower box and two softly glowing windows holding faint thread-like memories; one window has a small optional-echo glint.", "cream #F2E8D5, teal #3F6C73, walnut #6B4A36, amber #FFD36A, violet #9A7BD0"),
    ("AST-GP-007", "Forgotten stone memory vessel", "Memory vessel", "Large-looking stone vessel that becomes weightless after its Release shard is heard.", "rendered_sprite", "PNG", "256x256 px", "bottom-centre", GP_IMPORT, ["base"], "Rounded mossy stone with a soft mint open-ring seam; distinct silhouette; no text; transparent background.",
     "SCR-GAME-01, LVL-04-01, ANM-GP-009-vessel-resonate", "A large rounded grey-blue stone with a mossy top, a carved mint open-ring seam running around its middle and faint wind-worn markings, appearing heavy but softly lit.", "stone #7C8794, moss #6B9B7A, mint #7ED6C2, cream #F2E8D5, ink #1A1C22"),
    ("AST-GP-008", "Gran's lantern memory vessel", "Memory vessel", "Radiant lantern held by Pip or sitting on the orchard beam.", "rendered_sprite", "PNG", "192x256 px", "bottom-centre", GP_IMPORT, ["base"], "Warm golden lantern with sun-teardrop motif, distinct silhouette, transparent background, soft glow, 4 px ink outline.",
     "SCR-GAME-01, LVL-01-06, LVL-02-03", "A rounded brass hand lantern with cream glass and a golden sun-teardrop symbol inside, a small ring handle and a warm upward glow.", "brass #C9984A, cream #F2E8D5, gold #FFD36A, ink #1A1C22"),
    ("AST-GP-009", "Ledger memory vessel", "Memory vessel", "Vault ledger book that grows heavier as debt memories are revealed.", "rendered_sprite", "PNG", "192x256 px", "bottom-centre", GP_IMPORT, ["base"], "Thick indigo ledger with brass corners and a paper page edge; distinct silhouette; no readable text; transparent background.",
     "SCR-GAME-01, LVL-03-01", "A thick indigo-bound ledger with brass corner caps, cream page edges and a small brass balance emblem on the cover, slightly open with a violet ribbon bookmark.", "indigo #2E3C63, brass #C9984A, cream #F2E8D5, violet #9A7BD0"),
    ("AST-GP-010", "Locket memory vessel", "Memory vessel", "Small optional memory locket vignette prop.", "rendered_sprite", "PNG", "192x192 px", "bottom-centre", GP_IMPORT, ["base"], "Brass oval locket with delicate chain and tiny sun/teardrop engraving; no text; transparent background.",
     "SCR-GAME-01, Echo Log vignettes", "A small oval brass locket on a fine chain with a sun-teardrop engraving and a soft pearl sheen, slightly open showing warm light.", "brass #C9984A, gold #FFD36A, cream #F2E8D5, ink #1A1C22"),
    ("AST-GP-011", "Trust Bell", "Interaction", "Invitation bell for living weights.", "rendered_sprite", "PNG", "192x192 px", "bottom-centre", GP_IMPORT, ["base"], "Wall-mounted brass hand bell with pull rope and friendly rounded silhouette; transparent background; no text.",
     "SCR-GAME-01, LVL-01-03", "A small polished brass invitation bell mounted on a walnut bracket with a cream pull cord and a scalloped rim, tilted slightly.", "brass #C9984A, walnut #6B4A36, cream #F2E8D5, ink #1A1C22"),
    ("AST-GP-012", "Lens Post", "Interaction", "Focus Beam view interaction stand.", "rendered_sprite", "PNG", "192x320 px", "bottom-centre", GP_IMPORT, ["base"], "Tall refined post with lens ring and warm beacon, distinct silhouette, transparent background, 4 px outline.",
     "SCR-GAME-01, LVL-01-01", "A slender brass and teal lens post with a round glass lens at chest height, a small golden beacon on top and a stable three-foot base with filigree.", "brass #C9984A, teal #3F6C73, glass #8EC5FF, gold #FFD36A, ink #1A1C22"),
    ("AST-GP-013", "Link gear", "Mechanism", "Coupling gear showing multi-beam link state.", "rendered_sprite", "PNG", "320x320 px", "bottom-centre", GP_IMPORT, ["base"], "Intricate brass gear cluster with three coupling arms; distinct from UI icons; transparent background; no text.",
     "SCR-GAME-01, LVL-02-01", "A large brass link gear with three smaller coupling gears around it, filigree spokes and a soft golden centre glow.", "brass #C9984A, gold #F1CE7A, deep #243447, ink #1A1C22"),
    ("AST-GP-014", "Bridge and lift platform", "Mechanism", "Driven bridge/lift platform that aligns when link group balances.", "rendered_sprite", "PNG", "1024x256 px", "bottom-centre", GP_IMPORT, ["base"], "Wide brass-and-walnut bridge segment with chain posts and landing plates, 1024 px width; transparent background; no text.",
     "SCR-GAME-01, LVL-01-01, ANM-GP-011-platform-align", "A wide friendly brass-and-walnut bridge platform with rounded edges, chain posts at both ends, rivet rows and a central balance emblem, ready to align horizontally.", BRASS),
    ("AST-GP-015", "Memory Cage", "Obstacle", "Cage/seal locking memory shards until a controlling beam group balances.", "rendered_sprite", "PNG", "320x320 px", "bottom-centre", GP_IMPORT, ["base"], "Rounded lantern-like brass cage with keyhole latch, not scary; transparent background; no text.",
     "SCR-GAME-01, LVL-03-01, ANM-GP-012-cage-open", "A rounded lantern-shaped brass cage with four curved bars, an ornate keyhole latch and a faint indigo seal ring, holding a soft memory glow inside.", "brass #C9984A, indigo #3A3F78, glow #FFD36A, ink #1A1C22"),
    ("AST-GP-016", "Hanging counterweight frame", "Mechanism", "Visual representation of fixedTorque hanging load on a beam side.", "rendered_sprite", "PNG", "512x256 px", "top-centre", GP_IMPORT, ["base"], "Hanging stone/brass weight block suspended by two chains from a beam end bracket, no text, transparent background.",
     "SCR-GAME-01, LVL-01-01", "An ornate hanging counterweight frame: a rounded stone-and-brass block suspended by two short chains from a brass beam bracket, showing the pull of a fixed load on one side.", "brass #C9984A, stone #7C8794, cream #F2E8D5, ink #1A1C22"),
]
for (id, name, cat, purpose, rep, fmt, size, piv, imp, variants, acc, used, desc, pal) in GP_LIST:
    ASSETS.append(AST(id, name, cat, purpose, rep, fmt, size, piv, imp, variants, ORIGINAL, "AST object art", acc, used, desc, pal,
                      "Single object centered, full silhouette visible, bottom-centre pivot (except hanging frame top-centre), transparent background, 4 px ink outline, soft contact shadow for grounded objects."))

# ------------------------------------------------------------------ VFX
VFX_LIST = [
    ("AST-VFX-001", "Colour step 1 ring burst", "256x256 px", "4 tiny gold rings (#F2C96B / #FFE8A3) in a soft radial burst, single-ring shape cue, transparent background.", "gold #F2C96B, glow #FFE8A3", "SCR-GAME-01, DM-001"),
    ("AST-VFX-002", "Colour step 2 double ring", "256x256 px", "Double concentric gold ring with small check-notch shape cue (#F6B95E / #FFD98A), 8 tiny sparks, transparent background.", "gold #F6B95E, glow #FFD98A", "SCR-GAME-01, DM-002"),
    ("AST-VFX-003", "Colour step 3 spiral petals", "256x256 px", "Twelve amber petal sparks in a soft spiral (#F7A65A / #FFCC7A), transparent background.", "amber #F7A65A, glow #FFCC7A", "SCR-GAME-01, DM-003..005, DM-008, DM-016"),
    ("AST-VFX-004", "Colour step 4 gear ring", "256x256 px", "Copper gear ring outline with 16 peach petals (#F48C5E / #FFB36B), transparent background.", "copper #F48C5E, glow #FFB36B", "SCR-GAME-01, DM-006, DM-007"),
    ("AST-VFX-005", "Colour step 5 full ring burst", "512x512 px", "Rose-copper full ring burst with 24 petals (#E85D75 / #FFE2B5) and check-medallion halo, no white flash, transparent background.", "rose-copper #E85D75, glow #FFE2B5", "SCR-SOLVED-01, DM-009"),
    ("AST-VFX-006", "Colour step 6 motes and halo", "512x512 px", "Warm gold concentric halo with 32 drifting motes (#FFD36A / #FFF4D6), transparent background.", "gold #FFD36A, glow #FFF4D6", "SCR-GAME-01, SCR-MAP-01, SCR-EPILOGUE-01, DM-011, DM-012, DM-017"),
    ("AST-VFX-007", "Optional echo marker", "128x128 px", "Small golden open-circle marker with two orbiting petals and a faint optional-echo glint, transparent background.", "gold #FFD36A, cream #F7EFE2", "SCR-GAME-01, DM-016"),
]
for id, name, size, desc, pal, used in VFX_LIST:
    ASSETS.append(AST(id, name, "VFX", f"Reward/feedback particle sprite for {used}.", "vfx", "PNG with alpha", size, "center", VFX_IMPORT,
                      ["base"], ORIGINAL, "AST VFX art", "Transparent background; palette hex matches the named step; <3 luminance pulses and no full-screen flash; readable at 128 px; shape backup included; no text.",
                      used, desc, pal, "Centered symmetrical burst or marker, 16 px clear margin, designed to overlay UI/medallion (multiply/normal blend) without covering text."))

# ------------------------------------------------------------------ UI components
UI_COMPONENTS = [
    ("AST-UI-001", "Primary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "pressed", "disabled", "success"], "Brass primary button plate with bevel 8 px (ELEV-2), dark outline 4 px, top-left cream highlight, bottom lip, subtle enamel grain; shape is a rounded rectangle with 16 px corner radius.",
     "brass #C9984A, highlight #F1CE7A, deep #17263A, cream #F7EFE2, ink #1A1C22", "Wide rounded button plate centered, 48 px 9-slice border, generous centre tile for text overlay (text itself is not baked in).", "Default plate with `#17263A` text overlay contrast verified at 5.87:1; pressed variant shifts highlight/lip down 8 px; focus variant adds double ring `#8EC5FF` + `#F7EFE2`; disabled desaturated with lock glyph clear space; success has check icon badge space and no text."),
    ("AST-UI-002", "Secondary button", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "pressed", "disabled", "success"], "Teal secondary button plate with bevel 6 px (ELEV-1), dark outline 4 px, top-left cream highlight, rounded 14 px corners, subtle cloth-grain texture.",
     "teal #3F6C73, lighter #55858C, cream #F7EFE2, ink #1A1C22", "Wide rounded button plate, 48 px border, centre tile left empty for cream text overlay.", "Cream text overlay contrast ≥4.79:1; pressed shifts down 6 px; focus double ring; disabled desaturated with lock glyph space; success check badge space; no text baked in."),
    ("AST-UI-003", "Icon button", "9-slice UI sprite", "256x256 px PNG with alpha, 9-slice border 40 px", "center", ["default", "hover", "focus", "pressed", "disabled"], "Circular brass medallion button with bevel 6 px (ELEV-1), 4 px ink outline, inner cream ring, top-left highlight and soft shadow.",
     "brass #C9984A, highlight #F1CE7A, cream #F7EFE2, deep #17263A, ink #1A1C22", "Circular medallion centered with 20 px clear margin; centre left open for 32 px icon overlay.", "64 px display readable; focus double ring; pressed shifts down 6 px; disabled desaturated with lock glyph; no icon or text baked in."),
    ("AST-UI-004", "Card / list row", "9-slice UI sprite", "768x192 px PNG with alpha, 9-slice border 40 px", "center", ["default", "hover", "focus", "selected", "disabled", "completed"], "Cream-and-slate card plate with bevel 6 px (ELEV-1), brass edge trim, 20 px rounded corners, subtle paper texture, left icon recess.",
     "slate #26384B, cream #F2E8D5, brass #C9984A, teal #3F6C73, ink #1A1C22", "Horizontal card centred, icon recess on left 80 px, content area centre/right, 40 px 9-slice border.", "Text area dark surface contrast ≥10.5:1 with cream text; selected variant has brass underline + raised 3 px face; completed has check badge recess; disabled desaturated; no text baked in."),
    ("AST-UI-005", "Modal / panel frame", "9-slice UI sprite", "1024x1024 px PNG with alpha, 9-slice border 64 px", "center", ["panel", "modal", "toast", "slip-accent", "solved-accent"], "Ornate brass-rimmed dark slate panel frame with bevel 12 px (ELEV-3), 5 px ink outline, inner cream border line, corner filigree arcs, soft thick shadow; variant accents add warm rust border (slip) or rose-gold border (solved).",
     "slate #26384B, brass #C9984A, highlight #F1CE7A, cream #F2E8D5, ink #1A1C22, rust #C85A4A, rose #E85D75", "Large rectangular panel centered, 64 px ornate border, clear centre tile and safe padding, corner filigree within border only.", "Interior supports 10.5:1 cream text; 9-slice borders keep corners intact at all sizes; panel (L2, bevel 8 px) vs modal (L3, bevel 12 px) distinct; slip/solved accents paired with icons/labels not colour alone; no text baked in."),
    ("AST-UI-006", "Tab and story frame", "9-slice UI sprite", "512x192 px PNG with alpha, 9-slice border 40 px", "center", ["tab-default", "tab-hover", "tab-focus", "tab-selected", "tab-disabled", "story-frame"], "Brass-trimmed slate tab with bevel 6 px, rounded top corners, plus a wider story letterbox frame variant with warm cream inner border and soft shadow; top-left highlight and ink outline.",
     "slate #26384B, brass #C9984A, cream #F2E8D5, teal #3F6C73, ink #1A1C22", "Tab variants: 4:1 tab plate with bottom-edge conceal; story-frame variant: wide 6:1 panel with 40 px border and generous clear interior.", "Selected tab raised 4 px with gold underline; focus double ring; story-frame interior contrast ≥10.5:1 for cream text and 2-line layout; no text baked in."),
    ("AST-UI-007", "Toggle switch", "2-layer sprite", "176x88 px PNG with alpha", "center", ["off", "on", "hover", "focus", "disabled"], "Rounded pill track with inset knob, brass rim and teal/brass states, bevel 4 px, top-left highlight, ink outline; knob carries raised check (on) or cross (off) glyph.",
     "brass #C9984A, teal #3F6C73, cream #F7EFE2, slate #26384B, ink #1A1C22", "Horizontal pill track centered with 36 px knob at left (off) or right (on), 8 px inner padding.", "On/off differ by knob position, check/cross glyph and track colour; focus double ring; disabled desaturated with lock; no text baked in."),
    ("AST-UI-008", "Slider track and thumb", "2-layer sprite", "720x80 px PNG with alpha", "center", ["track", "thumb-default", "thumb-hover", "thumb-focus", "thumb-dragging", "thumb-disabled"], "Slim brass-and-slate slider track with 5% tick grooves and a round porcelain-and-brass thumb with bevel and top-left highlight.",
     "slate #26384B, brass #C9984A, cream #F7EFE2, teal #3F6C73, ink #1A1C22", "Track horizontal 720x32 px centered; thumb 40x40 px circular, centered on value position; variants supplied as separate sprites.", "Track visible at 3:1 against panel; thumb states distinct by ring/glow and glyph; focus double ring; no text or numbers baked in."),
    ("AST-UI-009", "Progress bar and torque meter", "2D sprite", "480x64 px and 360x20 px PNG", "center", ["progress-empty", "progress-partial", "progress-full", "torque-balanced", "torque-left", "torque-right", "torque-warning", "torque-overload"], "Brass-rimmed progress bar with cream-to-gold fill; torque meter as a centered balance arc with green check centre and left/right tilt wedges; warning/overload variants use triangle/cross icons and dashed pattern, not colour alone.",
     "brass #C9984A, green #6BCB8B, amber #E8B45C, rust #D96B5B, cream #F7EFE2, slate #17263A", "Progress bar horizontal with rounded ends; numeric label sits beside the bar and is not baked in; torque arc centered with needle notch and icon recess.", "Balanced variant shows check icon + centre notch; warning shows triangle + dashed arc; overload shows cross-triangle + rust dashed arc; contrast ≥3:1 essential UI; numeric text added in UI; no text baked in."),
    ("AST-UI-010", "Stress dial", "2D sprite", "240x240 px PNG", "center", ["safe", "warning", "overload"], "Round brass-rimmed dial with three arc segments; safe = solid green arc and small weight icon; warning = dashed amber arc and triangle icon; overload = rust dashed arc and cross-triangle icon.",
     "brass #C9984A, green #6BCB8B, amber #E8B45C, rust #D96B5B, slate #17263A", "Circular dial centered with a clear centre for numeric margin overlay and icon recess at top.", "Readable at 60 px; state distinguished by arc pattern + icon + text label, not colour alone; no text or numbers baked in."),
    ("AST-UI-011", "Signed-mass chip", "9-slice sprite", "240x80 px PNG with alpha, 9-slice border 24 px", "center", ["positive", "zero", "negative", "unrevealed", "released", "living"], "Compact tag plate with left icon recess (up chevron, dot, down chevron, question mark, open ring, person) and pattern band: dots for Burden, solid ring for Radiant, diagonal hatch for Release, scallop for Living; neutral brass for positive/zero, violet/gold/mint/coral accents.",
     "brass #C9984A, burden #6F55A3, radiant #FFD36A, release #7ED6C2, living #F2A6A0, cream #F7EFE2, ink #1A1C22", "Horizontal rounded chip with icon recess left 48 px and value text area right; 24 px 9-slice border.", "Each state has distinct icon + pattern + shape; value text overlay contrast ≥4.5:1 (white on burden 6.11:1; deep on radiant/release/living ≥7.4:1); no text/numbers baked in."),
    ("AST-UI-012", "Memory Card frame", "9-slice sprite", "720x220 px PNG with alpha, 9-slice border 40 px", "center", ["revealed", "optional", "skipped"], "Warm cream-paper card with ornate brass corners, bevel 8 px (ELEV-2), small shard-icon medallion at left, subtle woven texture, soft shadow; optional variant has small gold echo ribbon; skipped variant has muted page fold.",
     "cream #F2E8D5, brass #C9984A, violet #6F55A3, gold #FFD36A, deep #17263A, ink #1A1C22", "Horizontal card 720x220 px with 40 px border, shard medallion left, story text area right; no text baked in.", "Deep text overlay on cream contrast 12.6:1; shard medallion + icon and delta text separate; optional/skip states differ by icon/ribbon/text not colour alone; no text baked in."),
    ("AST-UI-013", "Hint panel frame", "9-slice sprite", "560x600 px PNG with alpha, 9-slice border 48 px", "center", ["tier1", "tier2", "tier3", "unavailable"], "Slate hint panel with brass rim, bevel 8 px (ELEV-2), top header medallion with hint star/keyhole icon, three small tier pills at top-right, generous clear body area, soft shadow.",
     "slate #26384B, brass #C9984A, cream #F2E8D5, teal #3F6C73, ink #1A1C22", "Vertical panel 560x600 px with ornate 48 px border; header strip top, body clear, two button areas bottom; no text baked in.", "Cream body text on slate 10.5:1; tier pills differ by count and icon; unavailable state shows crossed hint icon + text; no text baked in."),
    ("AST-UI-014", "Choice card frame", "9-slice sprite", "520x640 px PNG with alpha, 9-slice border 48 px", "center", ["default", "hover", "focus", "selected", "locked", "confirming"], "Tall slate-and-cream card with ornate brass border, bevel 10 px (ELEV-3), top icon medallion recess, central clear illustration/text area, bottom button recess; selected adds gold border and check corner; locked adds lock ribbon and dimmed overlay.",
     "slate #26384B, cream #F2E8D5, brass #C9984A, gold #FFD36A, ink #1A1C22", "Vertical card 520x640 px, medallion top-center, clear text/illustration area, bottom selection ledge; no text baked in.", "Selected vs locked vs confirming differ by check/lock/stamp icons and text, not colour alone; focus double ring; text overlay contrast ≥7.6:1; no text baked in."),
    ("AST-UI-015", "Level node medallion", "2D sprite", "192x192 px PNG", "center", ["locked", "available", "current", "completed", "attuned"], "Squash-perspective brass medallion with a ring outer edge; locked shows closed lock icon, available shows open book/beam icon, current shows glowing beacon, completed shows check, attuned shows check with rose-gold ring; ink outline and top-left highlight.",
     "brass #C9984A, gold #FFD36A, rose #E85D75, cream #F7EFE2, slate #17263A, ink #1A1C22", "Circular-squash medallion centered on transparent 192x192 canvas, 96 px display; each state distinct by icon and ring pattern.", "Readable at 64 px; states differ by lock/check/beacon icons + ring pattern, not colour alone; no text or numbers baked in."),
]
for (id, name, rep, size, pivot, variants, desc, pal, comp, acc) in UI_COMPONENTS:
    ASSETS.append(AST(id, name, "UI", f"{name} component states used across screens.", rep, "PNG with alpha" + (" (9-slice)" if "9-slice" in rep else ""), size, pivot, UI_IMPORT, variants,
                      ORIGINAL, "AST UI art", acc, "SCR-MENU-01, SCR-GAME-01, SCR-SETTINGS-01, SCR-ECHO-LOG-01, SCR-SOLVED-01, modals", desc, pal, comp, atlas="ATL_UI_01 (4096x4096, 8 px padding)"))

# ------------------------------------------------------------------ icons + tutorial + slot + reticle
ICONS = [
    ("020", "Hint icon", "A small golden keyhole/star hint spark inside a brass ring with rounded edges."),
    ("021", "Undo icon", "A curved brass arrow turning back over a small gear, rounded and friendly."),
    ("022", "Reset icon", "A circular brass arrow around a tiny level-beam mark, rounded."),
    ("023", "Pause icon", "Two rounded brass pause bars inside a soft teal ring."),
    ("024", "Settings icon", "A single rounded brass gear with a keyhole centre."),
    ("025", "Echo Log icon", "An open small book with a glowing glass memory lantern rising from its pages."),
    ("026", "Story Log icon", "A speech-scroll ribbon with a single celesta note and a small lamp."),
    ("027", "Close icon", "A rounded cream-and-brass cross inside a small dark teal circle."),
    ("028", "Lock icon", "A rounded brass padlock with a keyhole and soft highlight."),
    ("029", "Check icon", "A thick rounded green-and-cream check mark with a subtle brass outline."),
    ("030", "Burden shard icon", "A violet rounded knot with an upward double chevron and dotted band."),
    ("031", "Radiant shard icon", "A golden sun-teardrop with a solid ring and small ray notches."),
    ("032", "Release shard icon", "A mint open ring with a horizontal bar and diagonal hatch accent."),
    ("033", "Pivot icon", "A brass pivot pin on a small rail with a curved rotation arrow."),
    ("034", "Living weight icon", "A friendly simple person silhouette in a scalloped coral badge."),
    ("035", "Optional echo icon", "A small golden open circle with two orbiting petals and a tiny sparkle."),
    ("036", "Warning icon", "A rounded amber triangle with an exclamation mark integrated as a gear tooth."),
    ("037", "Attuned icon", "A rose-gold ring with a small check and three tiny petals; decorative not text."),
    ("038", "Focus Beam icon", "A stylised eye/lens over a tiny balance beam with brass frame."),
    ("039", "Trust Bell icon", "A small brass hand bell with a cream pull cord and scalloped rim."),
    ("043", "Privacy shield icon", "A rounded teal shield with a small brass keyhole and cream rim, friendly not imposing."),
    ("044", "Balance scale icon", "A simple gold balance scale with two round pans and a sun-teardrop fulcrum."),
]
for num, name, desc in ICONS:
    ASSETS.append(AST(f"AST-UI-{num}", name, "Icon", f"{name} used in HUD, menus and accessibility labels.", "ui", "PNG with alpha", "64x64 px", "center", UI_IMPORT,
                      ["base"], ORIGINAL, "AST icon art", "Readable at 32 px and 64 px; shape differs from every other icon; 4 px ink outline on 64 px canvas; no text; top-left highlight; transparent background.",
                      "SCR-GAME-01, SCR-MENU-01, SCR-SETTINGS-01, SCR-ECHO-LOG-01, SCR-SOLVED-01",
                      desc + " 2D illustrated icon with soft 3D-like depth, 4 px ink outline, warm top-left highlight and small contact shadow.",
                      BRASS, "Centered icon with 6 px safe margin on 64x64 canvas, transparent background, single readable silhouette."))
ASSETS.append(AST("AST-UI-040", "Input prompt glyph sheet", "UI", "Keyboard and gamepad prompt glyphs used on HUD, tutorials and menus.", "ui", "PNG with alpha", "768x192 px", "center", UI_IMPORT,
                  ["sheet"], ORIGINAL, "AST prompt glyphs", "Grid of 21 glyphs in 24 cells (8x3 of 96x64 px), each readable at 28 px inside 56 px keycap; allowed glyphs only A, D, E, R, F, T, H, Z, X, Q, S, I, Tab, Esc, Space, Enter, A, B, X, Y, LB, RB, D-pad, Start, View (keyboard and gamepad variants distinguished by keycap shape); no other text; glyphs are symbols, not localized prose.",
                  "Tutorials, HUD prompts, Settings controls, SCR-STORY-01",
                  "A clean sheet of rounded brass-and-cream keycap glyphs and small gamepad button symbols: keyboard A, D, E, R, F, T, H, Z, X, Q, S, I, Tab, Esc, Space, Enter and gamepad A, B, X, Y, LB, RB, Start, View with one D-pad cross glyph; remaining cells empty transparent.",
                  BRASS, "8 columns x 3 rows of 96x64 px cells on 768x192 px sheet, each glyph centered with 8 px margin; allowed key letters and ABXY/LB/RB/D-pad/Start/View symbols only; no other text.",
                  atlas="ATL_UI_01"))
ASSETS.append(AST("AST-UI-041", "Tutorial hand pointer", "UI", "Tutorial pointing hand/animated arrow prompt.", "ui", "PNG with alpha", "192x192 px", "top-left", UI_IMPORT,
                  ["idle", "tap", "drag"], ORIGINAL, "AST tutorial art", "Stylised brass-and-cream hand/arrow distinct from mouse cursor; idle/tap/drag states differ by finger/arrow pose; readable at 64 px; transparent background; no text.",
                  "SCR-GAME-01 tutorial overlays, LVL-01-01..LVL-02-04",
                  "A friendly stylised cream-gloved hand with a brass cuff and a small golden arrow tip, rounded shapes and soft shadow; tap/drag pose variants.",
                  "cream #F2E8D5, brass #C9984A, gold #FFD36A, ink #1A1C22", "Hand and arrow centered on 192x192 transparent canvas, pointing up-left toward target; 24 px clear margin."))
ASSETS.append(AST("AST-UI-042", "Tutorial highlight ring", "UI", "Tutorial target highlight ring and wrong-input cross nudge.", "ui", "PNG with alpha", "192x192 px", "center", UI_IMPORT,
                  ["ring", "cross"], ORIGINAL, "AST tutorial art", "Ring uses double outline + dashed golden band, not colour alone; cross variant has a small rounded badge; readable over any background; no text.",
                  "SCR-GAME-01 tutorial overlays, SCR-HINT-01",
                  "A double outlined circular ring with a dashed golden band and small corner ticks; cross variant adds a small cream badge with a rounded cross.",
                  "gold #FFD36A, cream #F7EFE2, deep #17263A, ink #1A1C22", "Circular ring centered with 128 px diameter on 192x192 transparent canvas; cross badge at lower-right."))
ASSETS.append(AST("AST-UI-045", "Slot marker", "UI", "Beam slot hover/validity/lock marker.", "ui", "PNG with alpha", "128x128 px", "center", UI_IMPORT,
                  ["empty", "valid", "invalid", "locked"], ORIGINAL, "AST slot art", "Empty = dashed ring; valid = solid ring + check; invalid = ring + cross; locked = ring + lock glyph; all distinguishable without colour; 4 px ink outline; transparent background.",
                  "SCR-GAME-01 Focus view, ANM-GP-014-slot-validate",
                  "A small brass slot plate seen from above with a dashed empty ring, plus valid check, invalid cross and locked padlock variants.",
                  "brass #C9984A, green #6BCB8B, rust #D96B5B, cream #F7EFE2, ink #1A1C22", "Circular slot marker centered on 128x128 transparent canvas; 12 px inner margin."))
ASSETS.append(AST("AST-UI-046", "Focus reticle and cursor", "UI", "Gamepad/keyboard focus reticle and mouse cursor ring.", "ui", "PNG with alpha", "128x128 px", "top-left", UI_IMPORT,
                  ["default", "valid", "invalid"], ORIGINAL, "AST reticle art", "Pointer tip at top-left pivot; reticle ring 64 px; valid adds small check, invalid adds small cross; high contrast over world; no text.",
                  "SCR-GAME-01 Focus view",
                  "A slim cream-and-brass focus reticle ring with four outward ticks and a small pointer tip at upper-left; valid/invalid badge variants.",
                  "cream #F7EFE2, brass #C9984A, green #6BCB8B, rust #D96B5B, ink #1A1C22", "Reticle ring centered, pointer tip at top-left 8 px margin on 128x128 transparent canvas."))

# ------------------------------------------------------------------ Echo Log illustrations
ECHO_DATA = [
    ("AST-ECHO-001", "Echo 1 — The Long Afternoon", "LVL-01-06 optional lantern memory", "A sunlit windowsill in Cogspire Yard with Gran's brass lantern beside a cup of tea and a folded cream shawl; long amber afternoon light and gentle dust motes.", "amber #FFD36A, cream #F2E8D5, brass #C9984A, teal #3F6C73"),
    ("AST-ECHO-002", "Echo 2 — The Listening House", "LVL-02-02 optional second house burden", "A family dinner table in the listening house, four empty chairs pulled close, a warm lamp and a half-packed suitcase by the round door; tender, not sad-sensational.", "cream #F2E8D5, teal #3F6C73, walnut #6B4A36, amber #FFD36A"),
    ("AST-ECHO-003", "Echo 3 — Wind on the Wires", "LVL-02-04 optional house echo", "Bramblewick rooftops with wind-bells and a bright kite caught in warm updraft between laundry lines; rooftops slightly lifted.", "turquoise #2F7C86, cream #F2E8D5, mustard #D9A441, rose #E8A87C"),
    ("AST-ECHO-004", "Echo 4 — Orchard Seat", "LVL-02-05 optional orchard burden", "A quiet wooden bench under a floating orchard tree, one small forgotten scarf folded on the seat, petals drifting upward.", "leaf #6B9B7A, cream #F2E8D5, amber #FFD36A, wood #6B4A36"),
    ("AST-ECHO-005", "Echo 5 — Village Flag", "LVL-02-06 optional village burden", "The Bramblewick village flag halfway risen on a crooked pole, sewn patches visible, warm market lamps and children's chalk marks on the flagpole base.", "mustard #D9A441, teal #3F6C73, cream #F2E8D5, rose #E8A87C"),
    ("AST-ECHO-006", "Echo 6 — Ledger Margin", "LVL-03-01 optional ledger margin", "Close view of an open indigo ledger with a hand-drawn balance scale in the margin and a pressed cream flower between pages; no readable text, only dots and lines.", "indigo #2E3C63, cream #F2E8D5, brass #C9984A, violet #9A7BD0"),
    ("AST-ECHO-007", "Echo 7 — Caged Music", "LVL-03-03 optional caged music box", "The small music box seen through a newly opened brass cage, its violet thread curling gently into a warm beam of light; safe and quiet.", "brass #C9984A, walnut #6B4A36, violet #9A7BD0, glow #FFD36A"),
    ("AST-ECHO-008", "Echo 8 — Quiet Vault", "LVL-03-05 optional Release stone", "A mossy stone resting in a silent vault alcove, mint open-ring seam glowing softly, a single shelf of glass memory jars behind.", "indigo #24345A, stone #7C8794, moss #6B9B7A, mint #7ED6C2"),
    ("AST-ECHO-009", "Echo 9 — Truth in the Beam", "LVL-03-06 optional truth-house echo", "A tall archive window with golden beam-light falling across a tidy stack of letters tied with violet ribbon; dust motes and a tiny brass scale.", "indigo #2E3C63, gold #FFD36A, cream #F2E8D5, violet #9A7BD0"),
    ("AST-ECHO-010", "Echo 10 — Shared Load", "LVL-04-02 optional shared-load echo", "Two small figures carrying a single long golden beam together across a cloud bridge, one end burdened with a tiny house, the other lifted by a lantern; balanced and warm.", "dawn rose #E8A87C, gold #FFD36A, cream #F2E8D5, teal #3F6C73"),
    ("AST-ECHO-011", "Echo 11 — Still Orchard", "LVL-04-04 optional still orchard echo", "The cloud-top orchard at dawn, petals suspended mid-air, a mossy stone with mint open-ring seam on a quiet terrace.", "sky #8EC5FF, rose #E8A87C, leaf #6B9B7A, mint #7ED6C2"),
    ("AST-ECHO-012", "Echo 12 — Cartographer's Gift", "LVL-04-05 optional cartographer echo", "An observatory map table seen from above, four island outlines linked by golden threads, twelve tiny glowing markers around them, a brass compass resting on the corner.", "indigo #2E3C63, gold #FFD36A, brass #C9984A, cream #F2E8D5"),
]
for id, name, purpose, desc, pal in ECHO_DATA:
    ASSETS.append(AST(id, name, "Echo Log", purpose, "background", "PNG", "480x270 px", "center", UI_IMPORT,
                      ["master"], ORIGINAL, "AST echo vignette", "Readable at 240x135; warm memory vignette with no readable text; calm and age-appropriate; top-left light; 4 px ink outline on main objects; fits 16:9 card.",
                      "SCR-ECHO-LOG-01", desc, pal, "16:9 illustrative vignette, single focal moment, soft edges and warm rim light; no characters needing new identity beyond established cast; no text."))

# ------------------------------------------------------------------ fonts (source-only)
FONTS = [
    ("AST-FONT-001", "Fraunces", "Display serif for titles and headings", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF variable or static weights 600/700; Latin Extended coverage", "Titles, headings, logo typesetting source", "Source only - no prompt"),
    ("AST-FONT-002", "Atkinson Hyperlegible", "Body sans for UI, story and captions", "SIL Open Font License 1.1 (verify licence file from source before download)", "TTF/OTF regular 400 and bold 700; Latin Extended and punctuation", "Body, captions, buttons, numbers, subtitles", "Source only - no prompt"),
]

# ------------------------------------------------------------------ store assets
STORE = []
def ST(id, name, spec, purpose, desc, pal, comp, acc, negative="No text baked in; text/captions are composited from final store copy. No fake gameplay, no extra characters, no watermark."):
    return {"id": id, "name": name, "category": "Store", "spec": spec, "purpose": purpose, "desc": desc, "palette": pal, "composition": comp, "acceptance": acc, "negative": negative, "used_in": "Store/launch assets (release-legal.md §3)"}

STORE += [
    ST("STORE-001", "Header capsule 920x430", "920x430 px PNG, sRGB, no alpha, 16-bit source", "Primary store header image", "A wide hero composition: Balan standing on an enormous golden balance beam above a dawn cloud sea; on the left pan a glowing music box, on the right pan a small house and lantern; floating islands and turning rings behind.", BRAND_PAL + ", dawn rose #E8A87C", "Side-view wide composition, Balan on beam slightly left of centre, title lockup area top-left 38% clear, logo added separately from AST-LOGO-001; core subjects inside safe centre.", "Readable at 460x215; gameplay elements truthful (beam, memory box, caretaker, floating island); logo safe area; no text baked in."),
    ST("STORE-002", "Small capsule 462x174", "462x174 px PNG, sRGB", "Small store capsule/thumbnail", "Tight emblem-like crop of a giant brass balance beam with a tiny glowing music box on one side and Balan silhouette on the other against twilight teal and dawn gold.", BRAND_PAL, "Centered beam emblem, subjects large and simple, no tiny details; readable at 231x87.", "Readable at 231x87 and 462x174; unique silhouette; no text baked in."),
    ST("STORE-003", "Main capsule 1232x706", "1232x706 px PNG, sRGB", "Store main capsule", "Cinematic key art: Balan on the giant beam looking toward a warm floating city, three islands linked by golden beams, Wren and Pip tiny silhouettes in mid-ground, dawn clouds below; space at top-left for logo.", BRAND_PAL + ", dawn rose #E8A87C, sky #8EC5FF", "Wide 16:9-ish cinematic, strong diagonal beam from lower-left to upper-right, city glow at right, logo area top-left; no text.", "Readable at 616x353; matches game palette and 2.5D look; no misleading genre elements (no combat); no text baked in."),
    ST("STORE-004", "Library capsule 600x900", "600x900 px PNG, sRGB", "Vertical store library capsule", "Vertical portrait-orientation key art: Balan on a vertical stack of balance rings, holding a glowing memory thread, floating islands above, a giant golden beam across the lower third, dawn sky.", BRAND_PAL + ", dawn rose #E8A87C", "Vertical 2:3 composition, Balan mid-frame, rings framing top, logo space at bottom or top; no text baked in.", "Readable at 300x450; focal character and beam clear; no text baked in."),
    ST("STORE-005", "Library hero 3840x1240", "3840x1240 px PNG, sRGB", "Store library hero banner", "Ultra-wide dawn panorama of Aetheria: four floating chapters from left to right (Cogspire Yard, Bramblewick Isles, Vault skylight, First Balance), all linked by golden beams and memory threads, Balan and Pip tiny in foreground at centre-right, clouds across the bottom.", BRAND_PAL + ", dawn rose #E8A87C, turquoise #2F7C86, indigo #24345A", "Ultra-wide 3840x1240, central focal cluster within safe crop 16:9, chapter vignettes readable at edges, no logo baked in.", "Smooth at 1920x620 crop; all four chapters recognizable; no text baked in."),
    ST("STORE-006", "Screenshot 1 — A beam remembers", "Background plate 1920x1080 px PNG (composite with real gameplay UI captures)", "Store screenshot 1", "Representative gameplay plate of Cogspire Yard: Balan at the Lens Post facing a tilted beam with a music box on the left slot and a brass block on the right; torque arc area kept clean for real UI overlay.", BRAND_PAL, "1600x900 safe gameplay frame inside 1920x1080 for final UI composite; beam centred, music box and block readable; no invented UI baked in.", "Composite must use actual in-engine gameplay capture/UI; plate only supplies world art; caption added from store copy; no text baked in plate."),
    ST("STORE-007", "Screenshot 2 — The music box gets heavier", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 2", "Close view of the walnut music box on a beam with a violet memory thread rising and the beam dipping under visible effective weight; Memory Card area kept clean for real UI overlay.", "walnut #6B4A36, violet #6B4A36, brass #C9984A, cream #F2E8D5, violet #9A7BD0", "Music box centre-left, violet thread rising right, beam diagonal; clear lower-left for card overlay; no baked text.", "Shows the core mechanic honestly; composite with real Memory Card UI and caption; no text baked in plate."),
    ST("STORE-008", "Screenshot 3 — Pip lifts the west span", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 3", "Bramblewick Isle beam scene: Pip seated on the far right anchor with Gran's golden lantern shining, negative mass glow lifting the right side of the beam, floating houses behind and petals rising.", "mustard #D9A441, gold #FFD36A, turquoise #2F7C86, cream #F2E8D5", "Pip and lantern right third, beam rising toward them, houses in soft focus behind, clear left for UI mass chip overlay; no text.", "Shows living weights and Radiant lift honestly; composite with real UI and caption; no text baked in plate."),
    ST("STORE-009", "Screenshot 4 — The First Balance at dawn", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 4", "Chapter 4 vista: colossal golden balance rings above a rose-gold cloud sea, four island silhouettes gathering, Balan and the First Keeper small at the rail, observatory map table glowing with twelve echoes.", "gold #FFD36A, rose #E8A87C, cream #F2E8D5, slate #31485C", "Wide vista, rings upper-centre, characters lower-left third, open sky right for logo/caption overlay; no text.", "Awe and scale; all details match chapter art; composite caption only; no text baked in plate."),
    ST("STORE-010", "Screenshot 5 — Choose what Aetheria carries", "Background plate 1920x1080 px PNG (composite)", "Store screenshot 5", "Dawn chamber plate for the final choice: three empty ornate card spaces floating above a brass table, golden rings and ivory threads behind, Wren and Balan silhouettes at left and right edges, no text; real choice-card UI composited on top.", "gold #FFD36A, rose #E8A87C, slate #26384B, cream #F2E8D5", "Three evenly spaced card recesses across centre, clear bottom for UI stats, characters at edges; no text.", "Shows three dignified choices with no 'best' indication; composite with real choice cards/copy from build; no text baked in plate."),
    ST("STORE-011", "Preview video storyboard sheet", "1920x1080 px PNG, 6 panels (3x2 grid, each 640x360)", "15-30 second store trailer storyboard and thumbnail source", "Six storyboard panels: (1) tilted city skyline/Balan listens, (2) music box resonates violet thread and grows heavy, (3) Balan places counterweight and beam clicks level, (4) Pip and lantern lift a bridge, (5) memory house restores and island lifts, (6) First Balance dawn with three glowing choice cards.", BRAND_PAL + ", violet #9A7BD0, dawn rose #E8A87C", "3x2 grid of 640x360 panels on 1920x1080, generous 12 px cream gutters, no text; each panel reads as one clear beat.", "All six panels match gameplay truth; no fake combat/action; no text baked in panels; trailer captions/timing in release-legal.md."),
    ST("STORE-012", "Preview video thumbnail", "1280x720 px PNG, sRGB", "Trailer thumbnail", "A single iconic frame: Balan on the giant golden beam touching a glowing music box while a violet memory thread arcs upward into a dawn sky; a small beam click of golden rings at the balance point; composition leaves clear left third for title lockup.", BRAND_PAL + ", violet #9A7BD0, gold #FFD36A", "16:9 frame, Balan right-of-centre, music box mid-right, beam diagonal, clear left third for logo; no text baked in.", "Readable at 320x180; core twist visible (object + memory thread + balance); no text baked in; matches palette.")

]

if __name__ == "__main__":
    print(len(ASSETS), "AST assets;", len(STORE), "store assets;", len(FONTS), "fonts")
