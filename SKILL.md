---
name: paper-cut-lightbox-horor
description: Paper-cut Lightbox style (纸雕灯影 / shadow box lamp, adapted from Lemo-Opuscar styles/paper-lantern) for vertical 9:16 INDONESIAN HORROR stories — stacked backlit cut-paper layers, inter-layer shadows, paper fibre texture, dim light + heavy vignette, mystical gamelan/SFX. Use when the user asks for a horror video/animation/short/reels/TikTok (video horor, cerita seram, kisah mistis, urban legend, hantu kuntilanak, pocong, genderuwo, tuyul, wewe gombel, sundel bolong, banaspati, leak, malam Jumat Kliwon), for paper-cut / kertas potong / lightbox / shadow box / layered paper / silhouette visuals, for AI image/video/music prompts in this style (Midjourney, Flux, Veo, Kling, Sora, Runway, Hailuo, Suno, Udio, ElevenLabs), or for a code-rendered three.js film in this style at 9:16.
---

# Paper-cut Lightbox — Indonesian Horror (9:16)

User-facing replies, narration, and subtitles are in **Indonesian**. AI generator prompts are in English.

One physical object in every shot: **a shallow upright paper lightbox (shadow box)** holding 7–9 parallel sheets of cut cardstock, lit by a warm lamp from behind. Light passes through the paper, windows/eyes/torches "burn" through cut holes, and every layer casts a soft shadow onto the layer behind it. Horror version: **the lamp is dim, almost dying**, fog drifts between layers, heavy vignette, and the only saturated colors are the amber oil-lamp (teplok) light plus one accent (dried-blood red / pale supernatural green).

Not flat paper animation (here there is depth, backlight, cast shadows), not wayang kulit (no single screen, no visible rods/gapit), not a 3D diorama (every element is a flat sheet parallel to the box front).

## Three laws that must never be broken

1. **Value ladder = depth.** Back layers are the brightest and translucent; front layers are almost black and opaque. A pale front layer instantly flattens the box.
2. **Inter-layer shadows are always on.** This is what makes viewers believe "this is real paper in a real box".
3. **Motion = paper on a stick.** Slide, rotate at a joint, enter from one edge, or light up. No squash-stretch, no morphing, no bending bodies. Horror comes from *pauses*, *light*, and *what appears on the wrong layer* — not from gore.

## Workflow

1. **Pick the output mode** from the request (don't ask if it is already clear):
   - **Prompt Mode** — the user uses AI generators (image/video/music). Output: per-shot storyboard + image prompt + video prompt + music/SFX prompt. See `references/contoh-prompt.md` and `references/audio-horor.md`.
   - **Code Mode** — render the film yourself (three.js + Canvas2D, headless Chrome, ffmpeg). See `references/engine-9x16.md`; the engine comes from the Lemo-Opuscar repo (original is 1920×1080 landscape; the 9:16 changes there are a guide, not yet tested).
2. **Write a short treatment** (5–8 lines): title, legend/setting (region, year, time — e.g. "Desa di lereng Merapi, 1987, malam Jumat Kliwon"), 3-second hook, turn, landing/ending, duration (Shorts 30–60 s), narrator (Indonesian, slow storyteller voice like a grandparent on the porch, not a broadcaster).
3. **Pick a color ladder per act** from `references/palet-warna.md`. Changing ladder = changing place / changing world (real → supernatural).
4. **Build the layers of each shot** following `references/struktur-layer-cahaya.md` (9:16 stack, z positions, translucency, shadow offset, texture, vignette).
5. **Design figures** from `references/figur-karakter.md` — every figure is lining + body + overlay sheets, jointed, with a pose sheet. **Humans:** 7-landmark face profile, era-correct costume cuts, posture that shows emotion, always breathing; pass the 64 px readability test. **Ghosts:** apply ≥3 rules of wrongness (proportion, joint, stillness, timing, light, void face, layer, count), frayed edges vs. clean human edges, and escalate along the fear ladder (hint → glimpse → presence → approach → one reveal). In Prompt Mode add the human detail block / ghost dread block from `references/contoh-prompt.md`; in Code Mode use the Canvas2D figure kit (§8).
6. **Shot list** using the camera grammar below, then **sound** from `references/audio-horor.md`. A procedural music bed can be made with `scripts/horror_bed.py` — **a new bed for every video**: pick `--mood` (`sepi` / `gamelan` / `ritual`) from the story, omit `--seed` so a fresh one is drawn, pass the scare times as `--scare`, and record the printed `recipe` line in the treatment.
7. **Check the mistakes list** at the end before delivering.

## 9:16 format

- Canvas **1080 × 1920**, 30 fps (or 24 fps for an old-film feel). Box cavity is **upright**: 0.33 m wide × 0.56 m tall × 0.16 m deep.
- Vertical composition = **top–bottom stack**: sky/moon in the top third, story in the middle third, dark ground & text in the bottom third. This suits horror: tilt up for "something in the tree", tilt down for "something in the well/graveyard".
- **UI safe zones** (TikTok/Reels/Shorts): no faces or important text in the top 250 px and bottom 380 px; the right 140 px column is covered by buttons.
- Subtitles on the dark band of the front layer, ~420 px from the bottom (above app UI), max ~28 characters per line, 2 lines. **Always horizontally centred on the full canvas: `textAlign = 'center'`, x = 540 (W/2)** — do NOT shift the centre left for the right-side UI column; instead keep each line ≤ 800 px wide (margin ≥ 140 px on both sides) so it stays clear of the buttons.
- **Title (and every on-screen text: chapter cards, "TAMAT", credits) follows the same rule:** `textAlign = 'center'`, x = 540 (W/2), never offset for the UI column. Max line width 800 px; if the title is longer, wrap it to 2 lines or shrink the font — don't move it. Any paper plate/banner behind the title is centred on x = 540 as well. Vertically keep it below the top 250 px safe zone.

## Camera grammar (horror)

| Move | Horror meaning | Example use |
|---|---|---|
| Slow frontal dolly in | being pulled into a place you shouldn't be | an empty house window that suddenly lights up |
| Rack focus between layers | attention shifts depth — "something is behind" | focus on the hero → shifts to a kuntilanak silhouette on a far layer |
| Tilt up the stack | something above | climbing a banyan trunk until hanging hair appears |
| Tilt down the stack | falling, burial, well | from the moon down to the lip of an old well |
| Locked frame, only light changes | waiting, night watch, seconds before midnight | oil lamp flickers, a silhouette appears for one frame |
| Lateral with parallax | the wrong way home | a young man cycling past a bamboo grove |
| Near-layer curtain (occluder wipe) | act change / dream / spirit world | dark banana leaves sweep across the frame |
| Pull out of the box | "it's just a story… or not" | ending: the paper lamp on a table in a dark room, then it goes out |

## Transitions, scare moments & endings

**Shot boundaries — the default is a dissolve, not darkness.**
Most "the video looks chopped" complaints come from darkening the picture *and* dropping the sound at every shot change. Rules:
- **Default between shots in the same act: cross-dissolve 0.6–1.0 s** (both shots rendered with overlapping "handles" and blended), or a straight cut on a pause in a locked/slow moment. Picture never dips below ~60 % brightness on a normal shot change.
- **Audio is ONE continuous mix for the whole video.** Never render/cut/concat audio per shot. The bed, ambience (crickets/wind) and reverb tails run straight through every picture cut; SFX tails ring over the cut (L-cut). The next shot's ambience may start 0.3–0.5 s before its picture (J-cut).
- **Narration and subtitles never straddle a boundary.** Each line ends ≥0.5 s before the shot ends, the next starts ≥0.4 s after it begins. If a line is too long, extend the shot — don't let the cut clip the last word.
- Shot length is driven by `timeline.py` (narration end + tail), not by a fixed 5 s per shot.
- The first and last frames of every shot must be fully lit unless that boundary is a planned lamp transition.

**Transitions (paper language):**
- **Lamp off–on** — **only at act changes (max 1–2 per video)**, never on every shot: fade out ≥0.6 s → hold at ~8–10 % (never pure black) ≤0.25 s → fade in ≥0.6 s. Sound dips to room tone (≈ −30…−45 dB, not 0) with the same slow curve, and narration must have finished ≥0.5 s before the fade starts.
- Fade through (near-)black or dissolve 0.6–1.2 s.
- Iris closing/opening like a cut-out hole (may close down onto the eyes).
- **Paper curtain on the nearest layer** closing then opening — both halves must meet exactly at their front edges.
- A paper fog layer drifting across to cover the frame.
- Hard cut on an SFX hit — **only at a shot boundary**, never in the middle of a shot (mid-shot it reads as a broken/cut video).
- Forbidden: whip pan, digital zoom, snap zoom, camera shake, RGB split / chromatic glitch, per-frame strobing. This style of horror is *cold & slow*; shocks come through light, paper motion, and sound.

**Jump scare (optional, max 1–2 per video):**
1. **Build-up:** silence music and ambience 0.5–1.5 s before the peak (unless the story needs noise). Visually the lamp may begin a slow dip.
2. **Peak frame:** the lamp dips smoothly to ~30 % (`dyingLamp`, never per-frame flicker). A black paper figure **slides into the front-most layer** (or its red eyes light up in the cut holes). The **box itself** shudders 2–3 px for 4–6 frames and settles with ease-out — the inter-layer shadows wobble with it; the camera does not zoom or shake. SFX hit lands here. The figure still moves like paper (slide/rotate at a joint), never morphs.
3. **Release:** slow down, give the viewer room to breathe, then move on to the ending.
- The narrator is in a **pause** during the hit, so no key word gets buried.

**Endings:**
- Rack focus to the front layer until the story dissolves into warm light.
- The lamps go out one by one (windows → front → back, source last), each with a short fade.
- Camera pulls out of the box to reveal the paper lamp on a table in a dark room.

## Signature moves (pick per story)

- **Dying lamp** — light source flickers gently `1 + .08·sin(7.3t)·sin(3.1t)`; at 1–2 **chosen** moments per shot it fades down to ~30 % over 0.15 s, holds 0.15 s, and fades back up over 0.3 s (see `dyingLamp` in `references/engine-9x16.md`). Never random, never a hard 1-frame cut to black, and nothing jumps position during a dip unless that dip is the planned ghost reveal.
- **Eyes in the holes** — two small holes in a dark layer glow red/yellow right after the lamp dies.
- **One window, one occupant** — a silhouette in a lit window; the other village windows go dark one by one.
- **Drifting fog** — semi-transparent fog strips (no shadow cast/receive) slide slowly between layers 3–5.
- **Self-writing paper** — Javanese script / chalk letters appear from an edge on the word the narrator speaks (e.g. "JANGAN NOLEH").
- **Something on the wrong layer** — the ghost appears *in front of* the hero's layer (closer to camera) exactly when the hero looks back.
- **The box as heirloom** — ending: camera pulls out, the paper lamp on a teak table, next to kantil flowers & incense; the lamp goes out by itself.

## Most common mistakes (check before delivering)

- Random single-frame blackouts / hard on–off lamp → the video looks broken or cut ("ngeblink"). Lamp dips must be scheduled, faded, and ≥30 % light; check by scrubbing the render frame by frame.
- Dark dip + sound dropout at every shot change → reads as "video terpotong-potong". Default to dissolves and one continuous audio mix; lamp off–on only at act changes. Verify with `ffmpeg blackdetect` / `silencedetect` (see `references/engine-9x16.md` §7).
- Narration/subtitle line clipped by the next shot → extend the shot; lines end ≥0.5 s before the boundary.
- So dark the silhouettes can't be read → dim ≠ black. Keep back sky/fog at 15–35 % luminance and a rim light on the top edge of every layer.
- Gore, explicit blood, realistic ghost faces → breaks the paper language. Use silhouettes, void faces with pinpoint eyes, and long cut hair instead.
- Generic human figures (smooth oval head, no profile, stick limbs, no costume detail) → the story feels cheap. Build the face profile, add lining + overlay sheets, give each character an era tag and a posture.
- Ghosts that are just "a white shape" → not scary. Check ≥3 wrongness rules, frayed edges, no breathing, and the fear ladder; reveal the full face only once.
- Cute/friendly ghosts (round big eyes, smiling, chibi proportions) → instantly kills the dread.
- Pale front layer, or all layers one value → the box goes flat.
- Light/flare over text or over a figure's face → text & silhouette disappear.
- Subtitles over a lit window or in the app UI zone.
- Title or subtitles drifting left (centred on the "safe area" instead of the canvas) → always centre on x = 540.
- Same music bed in every video (same seed / same mood every time) → the channel sounds repetitive. New seed per video, mood chosen from the story.
- Hollywood orchestra / drum kit / EDM riser → loses the Nusantara feel. Use gamelan, gong, suling, rebab, faint sinden, and silence.
- Copying frames or characters from a specific copyrighted film (e.g. characters from famous Indonesian horror films). Draw from common folklore, not film designs.
- Don't copy the original demo (last night train): its story, shots, or props.

## Sources & license

Adapted from the `paper-lantern` (Paper-cut Lightbox) style in Lemo-Opuscar © SecondFirst Pty Ltd / LemoLab. For Code Mode, clone `git clone --depth=1 https://github.com/lemomo-ai/lemo-opuscar ~/lemo-opuscar` and read `LICENSE`/`REUSE.toml` before using code/assets. An original styleframe is in `assets/styleframe-asli.jpg` (16:9, not horror — reference for paper material & backlight only).
