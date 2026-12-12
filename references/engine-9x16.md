# Code Mode — Paper-cut Lightbox Engine for 9:16

The original engine lives in the Lemo-Opuscar repo (`styles/paper-lantern/demo/`): three.js 0.170, Canvas2D for paper layers, VSM soft shadows, DoF + bloom, frames rendered with headless Chrome, muxed with ffmpeg.

**The original renders at 1920×1080 (16:9 landscape), 30 fps** (`demo/index.html` canvas, `renderer.setSize(1920, 1080)` in `demo/src/main.js`, `DEMO.md`). The 9:16 changes below are a guide and have not been test-rendered yet — render a still first to verify.

## 1. Get the engine

```sh
git clone --depth=1 https://github.com/lemomo-ai/lemo-opuscar ~/lemo-opuscar
cd ~/lemo-opuscar && npm install          # three.js + puppeteer for rendering
LIB=~/lemo-opuscar
```

Read `$LIB/AGENTS.md`, `$LIB/TECHNIQUE.md`, `$LIB/styles/paper-lantern/STYLE.md` and `DEMO.md`. New project = its own folder (e.g. `~/films/ronda-malam/`) with `index.html`, `src/` (copy `paper.js`, `stage.js`, `post.js`, `lib.js` from the demo — do **not** copy the train-story `world.js`/`shots.js`; write your own shots), `tools/timeline.py`, `mix.py`, `build.sh`. Rendering runs from `$LIB`: `cd "$LIB" && node core/render/still.mjs "<project>" 1.5 3` (still) or `core/render/video.mjs` (video). See the Build section of `DEMO.md`.

## 2. Convert to 1080 × 1920

`index.html`:
```css
#c { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
#sub { bottom: 420px; }                       /* above TikTok/Reels UI */
#sub .id { font-family: NotoSerif; font-weight: 500; font-size: 46px; line-height: 1.35; white-space: nowrap; }
```

`src/main.js`:
```js
const W = 1080, H = 1920;
renderer.setSize(W, H, false);
const pipe = new Pipe(renderer, W, H, SSAA);
```

Camera in `stage.js` / `aim()`: aspect = W/H = 0.5625. Vertical FOV ~40° (original ~26° horizontal at 16:9). Cavity & sheets: width 0.33, height 0.56 — swap `w`/`h` in every `sheet()` & `skyPanel()`.

Vignette in `post.js` (final shader) — the original is tuned for landscape:
```glsl
// original: vec2 d = vUv - .5; d.x *= 1.25;
vec2 d = vUv - .5; d.y *= 1.25;                     // vertical oval for 9:16
a *= 1. - vig * smoothstep(.22, .82, length(d));
```

## 3. Horror grade & lamp

```js
// post.js → GRADE0 for horror
export const GRADE0 = { expo: .72, fade: 1, vig: .62, sat: .78, contrast: .16, time: 0,
                        lift: [0, .004, .012], gain: [1.02, .98, .92] };

// dying lamp (call in update(t) for each shot)
// dips = shot-local times (s) when the lamp dies, taken from timeline.py HITs.
// NEVER random per frame: isolated dark frames read as a broken/cut video, not a lamp.
function dyingLamp(t, dips = [], seed = 0) {
  let f = 1 + .08 * Math.sin(7.3 * t + seed) * Math.sin(3.1 * t);   // gentle flame flicker
  for (const p of dips) {
    const d = t - p;
    if (d > -.15 && d < .45) {
      // fade down 0.15 s → hold 0.15 s → fade up 0.3 s (smooth, no hard on/off)
      const k = d < 0 ? -d / .15 : d < .15 ? 0 : (d - .15) / .3;
      f *= .3 + .7 * Math.min(1, k) ** 2;                          // floor 30 %, never pitch black
    }
  }
  return f;
}
// S.U.uLight.value.w (or the per-stage backlight intensity) *= dyingLamp(t, [2.4])
```

Lamp rules (read before using `dyingLamp`):
- Max **1–2 dips per shot**, placed on purpose (ghost reveal, a word in the narration) — not on every line.
- Never place a dip during a camera move or in the middle of a subtitle line; put it in a pause.
- Nothing in the scene teleports during a dip unless that dip is a deliberate reveal (see `figur-karakter.md` §5). Positions and the camera continue smoothly through the dip, otherwise the return of light looks like a jump cut.
- Subtitles live in the DOM and are not lit by the lamp: fade the subtitle opacity with the same curve (`sub.style.opacity = Math.min(1, f)`) or keep the dip in a gap between lines.
- No hard 1-frame cuts to black anywhere. Every darkening uses a fade of at least 4 frames (0.13 s at 30 fps).

```js
// jump-scare shudder: shake the BOX (all sheets together), not the camera.
// hit = shot-local time (s) of the SFX hit. ~2–3 px at 1080 px wide ≈ .0008 m in box units.
function boxShudder(t, hit, amp = .0008) {
  const d = t - hit;
  if (d < 0 || d > .2) return [0, 0];                 // 6 frames at 30 fps
  const e = (1 - d / .2) ** 2;                        // ease-out decay, settles smoothly
  return [amp * e * Math.sin(d * 95), amp * .6 * e * Math.sin(d * 71 + 1.3)];
}
// in update(t): const [sx, sy] = boxShudder(t, 3.1); S.box.position.x = sx; S.box.position.y = sy;
// (S.box = the group holding the cavity + every sheet; keep the camera and the lamp still)
```

Never use camera shake, snap zoom, or RGB split for the scare — they read as a digital glitch and break the "real paper box" illusion.

Rendering must be deterministic: no `Math.random()` in `update(t)`; all randomness derives from `t`/seed.

## 4. Vertical shot skeleton (example: pocong in a graveyard)

```js
import { sheet, skyPanel, moon } from './paper.js';
import { stage, aim } from './stage.js';
import { tint, PAPER, cut } from './motifs.js';   // your own motifs: gravestones, bamboo, frangipani
import { raggedPath, voidFace, pinEyes, stepOnDips, wrongJoint } from './figures.js'; // kit from figur-karakter.md §8 (export the motion helpers too)

export function kuburan(E) {
  const S = stage({ light: [0, .12, -.1], lightR: .09, lightCol: '#8fa89a', key: .8, amb: .12, floor: .2 });
  const { U } = S;
  S.add(skyPanel({ w: .5, h: .8, z: -.142, stops: [[0, '#050b09'], [.6, '#0d1a17'], [1, '#1c2f29']], stars: 60 }));
  S.add(moon({ r: .028, x: .06, y: .19, z: -.13, col: '#e8e2c8' }));
  const far  = S.add(sheet({ U, w: .33, h: .56, z: -.115, trans: .6,  draw: x => { /* distant bamboo tops */ } }));
  const mid  = S.add(sheet({ U, w: .33, h: .56, z: -.098, trans: .4,  draw: x => { /* gravestones & fence */ } }));
  const poc  = S.add(sheet({ U, w: .045, h: .11, z: -.080, trans: .22, ay: -.055,
                             draw: x => { /* raggedPath shroud + spiral fold slits + dirt patch + voidFace (figur-karakter.md §8) */ },
                             glowDraw: x => { /* pinEyes(..., { tilt: 1.2 }) — uneven eyes */ }, glow: 0 }));
  const near = S.add(sheet({ U, w: .33, h: .56, z: -.058, trans: .12, draw: x => { /* frangipani & mound */ } }));
  const front= S.add(sheet({ U, w: .33, h: .56, z: -.038, trans: .05, draw: x => { /* black banana leaves */ } }));
  tint(far, '#4a6a5c'); tint(mid, '#2f4a40'); tint(poc, '#d6d0c0'); tint(near, '#1c2f29'); tint(front, '#050b09');
  return {
    S,
    update(t) {
      // scarier than hopping: frozen, no breathing, one layer closer after each planned lamp dip
      const dips = [3.0, 6.5];
      poc.position.z = -.080 + stepOnDips(t, dips, .011);        // L3 → L4 → L4b
      poc.position.x = .04 - stepOnDips(t, dips, .02);
      poc.rotation.z = .26 + wrongJoint(t, 7.5, 3, .18);         // head lolls further, slowly
      poc.material.uniforms && (poc.material.uniforms.uGlowLit.value = t > 3 ? 1 : 0);
      aim(S.cam, [0, -.01, .5, 0, -.02, -.08], t, { hand: 1 });
    },
    post()  { return { focus: .58, aper: 10, maxCoc: 10, bloom: { strength: .35, radius: .5, threshold: 1.12 } }; },
    grade() { return { expo: .7, vig: .65 }; },
  };
}
```

## 5. Audio in Code Mode

- Use `demo/mix.py` as the pattern (ducking, limiter) and swap the instruments: bed from this skill's `scripts/horror_bed.py`, or freely licensed gamelan samples (check licenses; list in CREDITS).
- `timeline.py` = single source of timing: narration starts, subtitle cues, HITs (lamp dies, reveal, gong). Picture and mix read the same file so actions land exactly on words.
- Master: `core/render/mux.sh` → −14 LUFS, TP ≤ −1 dBTP.

## 6. Shot assembly (avoid the "chopped video" look)

- Render each shot with **handles**: 0.5 s extra before its start and after its end (keep `update(t)` valid for negative t and t > duration — motion continues, it doesn't freeze or reset).
- Join shots with a dissolve over the handles, not by concatenating hard-trimmed clips:
  ```sh
  # A.mp4 is 6.0 s incl. handle; dissolve 0.8 s into B
  ffmpeg -i A.mp4 -i B.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.8:offset=5.2[v]" -map "[v]" -an AB.mp4
  ```
  Use `transition=fadeblack` only for the 1–2 act-change lamp transitions.
- **Picture is assembled silent (`-an`).** Audio is mixed once over the full timeline by `mix.py` (bed + ambience + narration + foley) and muxed at the end. Never `concat` per-shot audio — every join becomes a click/gap and reverb tails get chopped.
- Do not place `dyingLamp` dips or a grade fade in the first/last 0.5 s of a shot; that is what makes every scene change look dark.

## 7. Verify before delivering

```sh
ffmpeg -i final.mp4 -vf "blackdetect=d=0.05:pix_th=0.08" -an -f null - 2>&1 | grep black_start
ffmpeg -i final.mp4 -af "silencedetect=noise=-45dB:d=0.15" -vn -f null - 2>&1 | grep silence_start
```
Any black/silence hit that is not a planned act change or scare → fix the timeline. Also scrub ±10 frames around every shot boundary.

## 8. 9:16-specific traps

- The sky panel must be taller than the cavity for tilts; move it with the camera so its edges never show.
- The demo's wide 16:9 sheets will stick out of the frame — rebuild them at 0.33 × 0.56.
- Subtitles at 420 px from the bottom may land on the story layer: design a dark band (L5/L6) tall enough, or use a thin dark strip.
- Subtitle centre = x 540 (canvas centre), not the centre of the "safe" area. Measure each line with measureText and wrap/shrink if wider than 800 px.
- Same for the title and other text cards: draw at x 540 with `textAlign = 'center'`. If the title sits on a cut-paper plate or inside the 3D box, centre the plate/mesh on the canvas too (check the camera's x offset — a panned camera shifts the title; render titles in screen space or compensate the pan).
- Headless Chrome needs GPU flags; SwiftShader is ~6× slower.
