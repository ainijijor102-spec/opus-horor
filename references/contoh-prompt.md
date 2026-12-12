# Prompt Examples — Image, Video, Storyboard

Contents:
1. Core style block (paste into every prompt)
2. Negative prompt
3. Image prompt template
4. Video prompt template (image-to-video)
5. Full example: "Ronda Malam Jumat" (8 shots)
6. Single prompts per creature
7. Per-platform tips

Prompts are in English (AI models follow it better); explanations to the user are in Indonesian. Always state **9:16 / vertical**.

---

## 1. Core style block

Paste this block into every image prompt so all shots stay consistent:

```
layered paper-cut shadow box lightbox, 8 parallel sheets of hand-cut cardstock stacked in a shallow vertical wooden box, warm dim backlight glowing through translucent paper, visible paper fibre texture and pulp mottling where light passes through, soft cast shadows from each paper layer onto the layer behind, thin warm rim light on the top edges of every cut, darker cut edges on the bottom, back layers pale and translucent, front layers almost black and opaque, clear depth ladder, crisp hand-cut edges with tiny imperfections, macro lens inside the box, shallow depth of field, gentle bloom on lit windows, heavy oval vignette, dim low-key lighting, Indonesian folk horror atmosphere, quiet and eerie, vertical 9:16
```

Short version (for token-limited models):

```
layered paper-cut lightbox diorama, backlit translucent cardstock layers, soft inter-layer shadows, paper fibre texture, dim low-key light, heavy vignette, Indonesian folk horror, vertical 9:16
```

### 1b. Human figure detail block (add whenever a person is in the shot)

```
the person is an intricately hand-cut jointed paper puppet in side profile, distinct face profile with brow, nose, lips and chin cut into the outline, a tiny almond eye slit glowing warm from a lighter lining paper behind, hair cut as separate locks with thin light gaps, clothing detail as fine cut slits and pierced patterns (batik parang holes, checkered sarong holes), small overlay paper pieces for cap and cloth folds casting tiny shadows, visible paper rivets at shoulder elbow and knee joints, readable age and emotion from posture alone, warm rim light on head and shoulders
```

### 1c. Ghost dread block (add whenever a supernatural being is in the shot)

```
the creature is an unsettling hand-cut paper silhouette with subtly wrong anatomy — limbs too long, neck too long, fingers elongated with pointed nails, a joint bent the wrong way — frayed torn edges and hundreds of fine cut strands, partly translucent paper so cold light leaks through it, its face is a black void hole with two tiny asymmetric glowing pinpoint eyes, it casts no shadow, cold pale rim light while everything else is warm, perfectly still, eerie uncanny folk horror, unsettling not gory
```

Use only the parts that fit the creature (e.g. genderuwo: no translucency, red eyes; tuyul: big black void eyes, no glow). See `figur-karakter.md` §4–5 for each creature's wrongness.

## 2. Negative prompt

```
photorealistic, 3D render, CGI plastic, clay, glossy, gore, blood splatter, open wounds, realistic ghost face, realistic skin, jump-scare distortion, motion blur smear, cartoon outlines, flat vector illustration, anime, chibi, cute, friendly ghost, round cartoon eyes, smiling mascot, generic stick figure, blob silhouette, smooth mannequin head, featureless human outline, watercolor, text watermark, logo, extra limbs, bent paper, curved sheets, bright daylight, oversaturated colors, neon, purple gradient, lens flare over faces, cluttered, low contrast mush, pitch black frame
```

## 3. Image prompt template

```
[CORE STYLE BLOCK],
scene: [place + time + region],
layers from back to front: [L0 sky…], [L1 moon/clouds…], [L2 far silhouette…], [L3 mid…], [L4 story layer: figure + action…], [L5 near…], [L6 front frame…], thin drifting fog strip between layers,
light: [source + hex color/name], only warm light is [teplok amber], accent color [accent],
palette: [ladder from palet-warna.md],
camera: [box framing / full-bleed], [distance & angle], focus on the story layer,
mood: [emotion keywords], --ar 9:16
```

## 4. Video prompt template (image-to-video)

Use the shot image as the start frame, then describe **only motion that paper can do**:

```
Paper-cut lightbox animation, every element is a flat paper sheet moving like a puppet on a stick: [specific motion: layer slides left slowly / figure's head rotates at the neck joint / window lights up / fog strip drifts], camera [slow dolly in / slow tilt up / locked], backlight flickers softly like a dying oil lamp, soft shadows shift with the flicker, no morphing, no bending paper, no new objects appearing except [object], dim, vignette, vertical 9:16, 5 seconds
```

Key phrases that help the model keep the paper language: *"stop-motion paper puppet"*, *"rigid flat cut-out pieces rotating at pinned joints"*, *"parallax between paper layers"*, *"no squash and stretch"*.

## 5. Full example: "Ronda Malam Jumat" (~45 s, 8 shots)

Treatment: A young night-watchman alone at the village watch post on a mountain slope, malam Jumat Kliwon 1989. The kentongan sounds, but he isn't the one striking it. Color ladders: #1 (deep blue village) → #2 (supernatural green graveyard) → back to #1.

**S1 — Hook (0–5 s) · box framing, slow dolly in**
```
[CORE STYLE BLOCK], scene: a small Javanese village on a mountain slope at midnight, 1989, layers back to front: deep navy night sky with sparse stars, pale full moon behind thin torn paper clouds, distant volcano silhouette and coconut palms, rows of tiled village roofs with only two small windows lit amber, a bamboo night-watch hut (pos ronda) on stilts with a hanging kentongan wooden slit drum and an oil lamp, banana tree leaves torn into strips in the foreground, dark carved teak frame edge visible around the box, palette #0b1228 #3b4d7a #2a3860 #18223f #05080f, warm light #ffb04a only from the lamp and windows, camera frontal box framing, slow push in, mood: lonely, cold, waiting --ar 9:16
```
Video: `camera slowly dollies in toward the hut, the oil lamp flickers, the two village windows go dark one after another, fog strip drifts right`

**S2 — Hero (5–11 s) · full-bleed, locked frame**
```
[CORE STYLE BLOCK], [HUMAN FIGURE DETAIL BLOCK], full-bleed inside the box, a lean young man of about twenty sits in the bamboo pos ronda in side profile, straight nose and defined jaw with a few pierced stubble dots, black peci cap as an overlay piece, checkered sarong slung diagonally over one shoulder with its knotted end hanging, stretched T-shirt neckline, sandals with thin toe slits, a kretek cigarette with a tiny glowing tip in one hand and a flashlight in the other, head tilted toward a sound, shoulders slightly raised, a small oil lamp beside him throws his large shadow onto the woven bamboo wall behind, cut-paper bamboo slats with thin light gaps, misty rice field layers behind, palette #18223f #2a3860 #0e1429, warm lamp #ffb04a, focus on the man, mood: drowsy, uneasy --ar 9:16
```
Video: `the man's head slowly nods, then snaps upright rotating at the neck joint, his shadow on the wall moves a moment later than he does`

**S3 — The sound (11–16 s) · rack focus**
```
[CORE STYLE BLOCK], close on the hanging kentongan slit drum in the foreground layer, sharp, behind it far and blurred a road leading to a village graveyard with wooden grave markers and a frangipani tree, palette #0e1429 #2f4a40 #4a6a5c, mood: something is wrong --ar 9:16
```
Video: `the kentongan swings by itself on its rope, no hand touches it, focus racks from the kentongan to the distant graveyard`

**S4 — The walk (16–23 s) · lateral parallax, ladder #2**
```
[CORE STYLE BLOCK], the young man walks with a flashlight along a narrow dirt path past a dense bamboo grove, flashlight cone lights the paper layers it crosses, foreground bamboo stalks rush past, mid layer graveyard with white-cloth wrapped grave markers, far layer moss-green fog, palette #0d1a17 #4a6a5c #2f4a40 #1c2f29 #050b09, warm light only the flashlight #ffe0a0 --ar 9:16
```
Video: `lateral camera travel left with parallax, near layers move fast, far layers slow, the man's legs swing at the knee joints, fog drifts`

**S5 — The apparition (23–29 s) · locked frame, dying lamp**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a figure slightly too tall stands perfectly still between grave markers on the middle layer, wrapped in a dull white shroud spiraling around the body with curved fold slits, tied at the head and feet with ribbon cuts, its head tilted to one side as if the knot has loosened, leaning slightly forward on bound feet, the bottom of the shroud stained with ragged dark grave soil and loose threads, face a torn oval opening onto pure black with two tiny glowing points not level with each other, partly translucent paper, it casts no shadow on the gravestones, frangipani tree above, flashlight beam stops short of it, palette #1c2f29 #2f4a40 #050b09, accent shroud #d6d0c0, mood: frozen dread --ar 9:16
```
Video: `the flashlight flickers off for a moment, when it comes back the shrouded figure is closer, standing on the nearer paper layer, nothing else moves`

**S6 — Looking back (29–34 s)**
Video only: `the man's head turns slowly backward at the neck joint, the backlight slowly fades down to a dim glow and back up, smooth, no hard cut`

**S7 — Escape & curtain (34–40 s) · occluder wipe**
```
[CORE STYLE BLOCK], dark torn banana leaf layers sweeping across the frame as a curtain, behind them the village roofs again with windows lit amber, palette #0b1228 #3b4d7a #18223f --ar 9:16
```

**S8 — Ending (40–45 s) · pull out of the box**
```
the paper-cut shadow box lamp standing on an old teak table in a dark Javanese room, its own warm spill light on a small offering tray with flowers and a burning incense stick, kebaya cloth on the chair, heavy vignette, dim, and inside the lamp, behind the last paper layer, one small shrouded silhouette that was not there before --ar 9:16
```
Video: `slow pull out from the lamp, incense smoke curls up, the lamp flickers and goes dark by itself`

## 6. Single prompts per creature

**Kuntilanak in a banyan**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], an enormous banyan tree cut from dark cardstock with dozens of thin hanging aerial roots as separate paper strips, on a high branch an unnaturally tall thin woman figure floating a few millimetres above the bark, arms hanging down past her knees ending in long fingers with pointed nails, a long pale greenish dress with a deeply torn jagged hem hiding her feet and a small dried dark stain at the waist, extremely long straight black hair cut as forty separate thin paper strands with split ends, hanging over her face past her knees, two small white jasmine flowers caught in the hair, her head tilted sharply to one side, through a gap in the strands a single tiny pale glowing eye, her dress translucent with cold backlight passing through, she casts no shadow on the trunk, palette #0b1228 #3b4d7a #18223f #05080f, accent dress #c8d2c0, camera tilts up the trunk --ar 9:16
```

**Pocong one gravestone too many**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a row of village grave markers wrapped in white cloth on the middle layer, counted left to right, and between the last two stands a shrouded figure the same height as the markers but leaning forward, head knot loose so the head lolls sideways, dirt-stained hem with loose threads, void face with two uneven pinpoint eyes, frangipani petals as tiny star holes on the ground, moss-green graveyard palette #0d1a17 #4a6a5c #2f4a40 #1c2f29 #050b09, shroud #d6d0c0 --ar 9:16
```

**Genderuwo becoming the tree**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a huge tamarind tree trunk on the middle layer, halfway up the bark pattern turns into dense ragged fur cut as hundreds of fine spikes in three sizes, a massive hunched silhouette with enormous shoulders and a far too small bowed head sunk between them, arms hanging to its knees with thick long nails, moss and leaves on one shoulder, its outline continues into the tree so you cannot find where it ends, two small red glowing eyes #ff3b1f set close together deep under the brow, faint curl of clove smoke, olive-dark palette #151a10 #3b452a #232b18 #070905 --ar 9:16
```

**Tuyul and the big shadow**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], interior of a wooden village house at night, a small bald creature like a child crouching on the front layer beside an oil lamp, perfectly round oversized head with a bright rim and one tuft, pointed ears, stick-thin limbs with knees bent backward, ribs as thin curved slits, a cord with a tiny bell tied at its ankle, holding a glowing coin, grin slit too wide, its shadow thrown huge onto the plaster wall behind and the shadow's head is turned toward the camera while the creature looks away, warm teak palette #3a2416 #7a4a2a #3a2010 #0c0603, oil lamp #ffb45e --ar 9:16
```

**Wewe gombel and the long arm**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a dense bamboo clump at night, a small child figure in side profile walking into it holding a hand, the hand belongs to an arm that keeps going far too long up into the dark leaves, spidery fingers each jointed three times with curved nails, above in the leaves a hunched shape with matted wavy hair tangled with twigs and two small pale green pinpoint eyes #b8ff9a, ragged selendang, palette #0d1a17 #2f4a40 #1c2f29 #050b09 --ar 9:16
```

**Banaspati on a village road**
```
[CORE STYLE BLOCK], an empty village road between dark rice fields, a floating ball of fire made of layered pointed paper flame shapes from orange to yellow whose flames burn downward, no smoke, inside it a stretched hollow face (two eye holes and a screaming open mouth), it is the only warm light and it lights the edges of the nearby paper layers revealing a crouched shape in the rice field, small paper embers falling behind it, palette #070a16 #2a3458 #121830 #030409, fire #ff6a10 core #fff0b0 --ar 9:16
```

**Sundel bolong (light through the back)**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a woman figure standing perfectly straight seen from behind, long black hair cut as separate strands down to her hips, white dress, an irregular frayed hole cut through her back with a thin dark dried ring around its edge and a few hair strands crossing it, the cold backlight shines straight through the hole and throws a bright patch onto the layer in front, her bare feet point toward the camera although she faces away, standing at the edge of a village well, grey cold palette #1a1e24 #5c6470 #262b33 #060708, no gore --ar 9:16
```

**Leak over the temple wall**
```
[CORE STYLE BLOCK], [GHOST DREAD BLOCK], a Balinese temple courtyard wall with carved patra ornament on the front frame, a poleng black and white checkered cloth wrapped on a tree, above the wall a floating head with wild flame-like hair, bulging round eyes, fangs and a long tongue reaching down, beneath it three translucent glowing blue-green ribbons trailing #8fe0c8, respectful temple elements, palette #070a16 #2a3458 #121830 #030409 --ar 9:16
```

**Ghost video prompt phrases** (pick one per clip): `the figure stays perfectly still while everything else sways`, `only the hair strands move, there is no wind`, `the head slowly tilts past ninety degrees at the neck pin`, `the elbow slowly bends the wrong way`, `between flickers the figure is one paper layer closer`, `the shadow turns its head but the figure does not`, `two tiny eyes ignite one after the other`.

## 7. Per-platform tips

- **Midjourney**: add `--style raw --ar 9:16 --s 150`; use `--sref` from the first shot for consistency. `--no` + negative prompt.
- **Flux / SDXL**: put the core style block first; guidance 3–4 (Flux) or CFG 6–7 (SDXL); resolution 1080×1920 or 768×1344 then upscale.
- **Imagen / Ideogram**: write natural sentences, say "vertical 9:16 portrait orientation".
- **Veo / Kling / Hailuo / Runway / Sora (image-to-video)**: always use the shot image as the start frame; one motion per 5 s clip; repeat "flat paper", "pinned joints", "no morphing". Keep "motion amount" low — paper motion must be small.
- Character consistency: make one silhouette character sheet first, then use it as an image reference in every shot.
- **Character sheets must stay inside the box.** A "lineup of characters" prompt makes models drop the lightbox and render a flat illustration with big figures on one backdrop. Always: start with "Vertical 9:16 portrait" + the full core style block, list layers back to front (L0 sky … L7 foreground), put the figures on the story layer L4 (ghosts may sit on L3/L5), say "figures small relative to the frame", and keep near-black framing layers (banana leaves, fence, grass) in front. Template:
```
Vertical 9:16 portrait. [CORE STYLE BLOCK]. [scene]. Layers from back to front: L0 [sky with pierced star holes]; L1 [pale paper moon + torn clouds]; L2 [pale translucent far silhouette]; L3 [mid layer]; L4 story layer: [figures + HUMAN DETAIL / GHOST DREAD details], small relative to the frame; L5 [near prop]; L6 near-black torn banana leaves framing the bottom corners; L7 black foreground grass. Translucent fog strip between L3 and L4. Palette [ladder]. No text
```
- Subtitles & text: add in an editor (CapCut/Premiere); don't ask the AI model to write text.
