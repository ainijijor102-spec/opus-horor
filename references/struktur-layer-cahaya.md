# Layer Structure, Shadows, Backlight, Paper Texture, Vignette

Contents:
1. 9:16 box anatomy
2. Standard layer stack (8 layers)
3. Per-sheet finishing
4. Inter-layer shadows
5. Backlight
6. Emissive light (windows, eyes, torches)
7. Paper texture
8. Dim lighting & vignette (horror grade)
9. Lens & focus

---

## 1. 9:16 box anatomy

- Cavity: **0.33 m (wide) × 0.56 m (tall) × 0.16 m (deep)**. Units in meters, y up, z toward camera (back layer z ≈ −0.142, front layer z ≈ −0.02).
- Old teak / dark wood frame with black inner lining. Two valid framings:
  - **Box framing** — frame edge fully visible (for openings/endings, "this is an object").
  - **Full-bleed** — lens inside the box, the paper scene fills the screen (for the story).
  - The frame edge is always **fully outside** or **fully inside** the frame, never half.
- Camera: z 0.25–0.60, vertical FOV ~40° (equivalent to ~26° horizontal FOV in the original 16:9). Sheets are never larger than the cavity in box framing.

## 2. Standard layer stack (8 layers)

Back to front. `trans` = how much backlight passes through (0–1).

| # | Name | z (m) | trans | Typical horror content | Shadow |
|---|---|---|---|---|---|
| L0 | Sky | −0.142 | 0.90 | night gradient, sparse stars, thin clouds | receive |
| L1 | Moon & far clouds | −0.130 | 0.80 | pale moon / red moon, jagged cut clouds | cast + receive |
| L2 | Far silhouette | −0.115 | 0.60 | mountain, coconut palm tops, distant minaret, power poles | cast + receive |
| L3 | Mid-far | −0.098 | 0.40 | village roofs, village graveyard, bamboo grove | cast + receive |
| L4 | **Story layer** | −0.080 | 0.22 | hero, main house, well, banyan tree — camera focus here | cast + receive |
| L5 | Near | −0.060 | 0.12 | banana clumps, bamboo fence, near gravestones, roots | cast + receive |
| L6 | Front frame | −0.040 | 0.05 | carved ornament / dark leaves / hanging branches, almost black | cast |
| L7 | Fog / curtain | −0.025 | — | semi-transparent fog strip, act curtain | **no** cast & **no** receive |

Optional extras: L4b (−0.072) for a second figure / ghost "on the wrong layer"; L3b for mid fog. Max 9 paper layers + 1–2 fog.

Spacing rule: 14–20 mm gap between layers. Wider gap → shadows farther & softer → "deeper". Put the largest gap behind the story layer (L3–L4) so figures feel separated from the background.

## 3. Per-sheet finishing

Each sheet = **one flat color** (from the palette ladder) + the following finishing, offset by a few pixels:

- **Top-edge rim light**: warm 1–2 px line (`#ffcf8a` at 25–40 % opacity) on every upward-facing cut edge — the key light comes from top-front. For horror drop to 15–25 % to stay dim.
- **Bottom-edge dark band**: 2–4 px, layer color × 0.6, on downward-facing edges (visible card thickness).
- **Imperfect cut edges**: random 0.2–0.5 mm deviation along the cut; sharp corners slightly rounded (0.3 mm radius) like a craft knife.
- **Fold/emboss lines** (optional): thin darker/lighter lines inside shapes (mountain ridges, shroud creases, banana leaf veins) — like the mountain in the original styleframe.
- **Cut holes** (`destination-out`): fill the shape opaque first, then cut; otherwise holes come out half-done.

## 4. Inter-layer shadows

- Source: **one top-front key light** slightly left or right, plus backlight. Shadows fall **down and slightly sideways** onto the layer behind.
- Shadow offset ≈ z gap × 0.35 → 16 mm gap ≈ 5–6 mm in world ≈ 12–18 px at 1080 wide (full-bleed).
- Softness (blur) grows with distance: small gap 4–6 px, large gap 10–16 px. Opacity 35–55 %; horror may go 55–70 % because ambient is low.
- Shadow color is not pure black: receiving layer color × 0.35, slightly cooler (hue +10° toward blue).
- Elements excluded from shadows: fog, curtain text, emissive light, subtitles. Disable **both** (cast & receive) or halos appear.
- Horror moment: when the backlight flickers, shadows jitter 1–2 px — very effective. A ghost's shadow may fall on the hero's layer **before** the figure is visible.

## 5. Backlight

Original shader formula:

```
emissive += albedo × lightCol × trans × lit × falloff × (base + cloud)
falloff  = exp(-dist² / (2·lightR²))   // Gaussian around the per-shot light point
```

- Per-shot light point: behind the moon, behind a house window, or behind graveyard fog. Radius `lightR` 0.08–0.14 m. Horror: small radius (0.07–0.10) → only one area alive, the rest sinks.
- `cloud` = paper pulp mottle texture — transmitted light is cloudy, not even.
- Backlight color: cool for night (`#9fb0d8`, `#8fa89a` supernatural), warm for interiors (`#ffb45e`). Only **one temperature per stack**.
- Light cue order: source → each layer staggered ~0.4 s back to front → windows/oil lamp → flicker. For horror, reverse when going out: windows → front → back, source last.

## 6. Emissive light (windows, eyes, torches, oil lamps)

- A second canvas (white = light) gated by a "switch" uniform 0→1; bloom makes it "burn".
- Colors: teplok/sentir oil lamp `#ffb04a`, petromax `#ffd27a`, torch `#ff8a30`, supernatural eyes red `#ff3b1f` or pale green `#b8ff9a` (pick one per film), banaspati `#ff6a10` core `#fff0b0`.
- Bloom: strength 0.3–0.45, threshold 1.1–1.15, radius 0.5. Ghost eyes: holes of only 1–2 mm, small bloom — the smaller, the scarier.
- Never place a light point over text or a figure's face.

## 7. Paper texture

- **Fibre grain**: fine anisotropic noise + random long fibres 3–12 mm, opacity 6–10 %, applied `source-atop` so it only lands on paper.
- **Pulp mottle**: cloudy noise at 8–20 mm scale, only visible where light passes through (back layers). This is what makes the sky look like paper, not a digital gradient.
- Paper type per layer: L0–L2 thin tracing / heavy bond paper (translucent, fibrous); L3–L5 manila card (denser fibre); L6 black card / duplex (barely translucent, slight sheen on the rim).
- **Film grain** 2–3 % at the end (monochrome, changes per frame) — old-footage feel without hurting the paper.
- Horror bonus: faint water stains/foxing (brown spots 3–5 %) on the sky layer, slightly yellowed paper edges.

## 8. Dim lighting & vignette (horror grade)

Original default grade: `{ expo: 1, vig: .35, sat: 1, contrast: .1, lift: [0,.005,.018], gain: [1.03,1,.95] }`.

Suggested horror grade:

```js
{ expo: .72, vig: .62, sat: .78, contrast: .16,
  lift: [0, .004, .012],          // shadows slightly blue-green, not crushed black
  gain: [1.02, .98, .92] }        // warm highlights like an oil lamp
```

- **Exposure 0.65–0.8**: dim but silhouettes still readable. Measure: back layers must stay at 15–35 % luminance.
- **Vignette 0.55–0.7**, shaped as a **vertical oval** for 9:16. The original shader uses `d.x *= 1.25` (for 16:9); for 9:16 use `d.y *= 1.25` or `d.x *= .8`, smoothstep(.22, .82). Darkest at the top corners → eyes are pulled to the lower middle where the story is.
- Saturation 0.7–0.85; the only saturated colors: warm light + one accent.
- Supernatural moment: shift `gain` to pale green `[.92, 1.0, .9]` or red `[1.08, .9, .88]` for 1–2 s, then back.
- Every grade key a shot doesn't set must reset to default each frame (otherwise renders "jump" between workers).

## 9. Lens & focus

- Shallow depth of field: focus on L4, L0–L1 and L6 soft. Aperture equivalent to f/2.8 macro.
- Hand-held micro-drift ±0.6 mm so locked frames stay alive; for tension raise to ±1 mm (the camera "holds its breath").
- 2× supersampling so cut edges stay sharp.
