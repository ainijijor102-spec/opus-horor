# Sound & Music — Indonesian Mystical / Horror

Contents:
1. Instrument palette
2. Foley (sound effects)
3. Score structure for a 30–60 s short
4. Mix
5. Music prompts (Suno / Udio / Stable Audio)
6. SFX prompts (ElevenLabs / AudioGen)
7. Narration
8. Procedural bed (`scripts/horror_bed.py`)

---

## 1. Instrument palette

Like light behind paper — soft, sparse, lots of empty space.

- **Gamelan in pelog tuning** (most mystical): saron/demung struck sparsely, bonang repeating 2–3 notes, low slenthem. Pelog notes (approx., cents from the root): 0 · 120 · 270 · 540 · 670 · 785 · 950. Use degrees 1-2-3-5-6 with the narrow 1→2 interval for a subtle "wrong" feel.
- **Slendro tuning** for sad/past moods: 5 nearly equal steps (~240 cents).
- **Gong ageng**: one stroke every 8–16 s, with *ombak* (beating hum at 2–4 Hz). This is the heart of the score.
- **Kempul & kenong**: accents at phrase ends or at a reveal.
- **Distant bamboo suling** with long reverb, notes bent downward.
- **Rebab** — single bowed line, slow vibrato, ideal for weeping/moaning.
- **Faint sinden** / wordless distant female humming. (Avoid lyrics of tembang believed to literally "summon" unless the user asks; a "hmm–aa" hum is enough.)
- **Kendang**: only a soft single "dhung" stroke, no drum rhythm.
- Drone: low harmonium/organ or very quiet sul ponticello strings, pelog note cluster.
- Forbidden: drum kit, EDM riser, full Hollywood orchestra, repeated piano jumpscare stingers.

## 2. Foley (sound effects)

- **Paper & lamp** (from the original style): switch click + rising shimmer when the lamp lights; paper rustle when layers slide; card tap; box lid "thunk".
- **Nusantara night**: crickets, rice-field frogs, **tokek gecko** (a time marker — "tokek… tokek…"), **kedasih / emprit gantil** birds (believed to be omens), owl, crow, distant howling dog, bats.
- **Village**: kentongan (titir pattern = danger), creaking bamboo, wind in a bamboo clump (pitched whistle), rubbing banana leaves, ticking wall clock, creaking rocking chair, well bucket & echoing drips.
- **Supernatural**: shrill distant female laugh (kuntilanak), hopping "thud" on dirt (pocong), heavy low breathing (genderuwo), small running steps & jingling coins (tuyul), hissing fire (banaspati), the smell of flowers rendered as soft wind + a small bell.
- **Silence**: when the box lamp dies, *all* sound drops except a thin room tone (−50 dB), 0.2–0.6 s. Silence is the most elegant jumpscare.

## 3. Score structure for a 30–60 s short

| Section | Time | Content |
|---|---|---|
| Hook | 0–5 s | crickets + wind, one gong ageng stroke on the title / when a window goes dark |
| Build | 5–20 s | pelog drone fades in, saron one note every 2 s, tokek between narration lines |
| Tension | 20–30 s | 2-note bonang repeating, getting denser, rebab enters, crickets stop suddenly |
| Climax | 30–35 s | **0.3 s silence** → kenong + gong together / distant laugh |
| Ending | 35–45 s | faint sinden hum, last gong left to ring out, lamp clicks off |

Place loud actions (kentongan, lamp dying, reveal) **exactly on the narrator's word** (use word timings from whisper).

## 4. Mix

- Narration up front and compressed, RMS ~−18 dB. Music under with 5–6 dB ducking during speech (dip 300 Hz–4 kHz). Foley −24…−34 dB. Ambience (crickets/wind) constant −30 dB.
- Reverb: large dark room (empty pendopo hall), 30 ms pre-delay, 3–5 s decay for gamelan & suling; narration nearly dry.
- Final −14 LUFS, true peak ≤ −1 dBTP (TikTok/Shorts/Reels standard).

## 5. Music prompts (Suno / Udio / Stable Audio)

**Gamelan horror bed (instrumental)**
```
Instrumental Javanese folk horror ambient, sparse pelog gamelan, slow saron notes with long decay, deep gong ageng every 12 seconds with beating hum, low drone, distant bamboo flute bending down, crickets and night wind, no drums, no vocals, very slow 50 bpm, dark, mystical, eerie, cinematic, minimal
```

**With faint sinden**
```
Dark mystical Indonesian ambient, distant female sinden humming wordless melody in pelog scale with heavy reverb, rebab bowed slowly, soft kendang single strokes, gong ageng, haunting village night atmosphere, no modern drums, 45 bpm, melancholic and creepy
```

**Rising tension**
```
Tense Indonesian horror underscore, two-note bonang pattern accelerating, sul ponticello strings cluster, low gong rumble, rising unease then sudden silence, gamelan pelog, no drums, no EDM riser
```

Style tags (Suno): `gamelan, javanese, dark ambient, folk horror, mystical, sinden, pelog, instrumental`.

## 6. SFX prompts (ElevenLabs Sound Effects / AudioGen)

```
Gecko (tokek) calling twice at night in an Indonesian village, crickets, distant dog howl
Wooden kentongan slit drum struck in fast alarm pattern far away, night, reverb
A woman's high-pitched laugh far away in a bamboo forest at night, eerie echo
Soft thud of something hopping on dirt, three times, slow, night silence
Old oil lamp flame flickering and sputtering out, small glass rattle
Paper sheet sliding against cardstock, close, quiet
Wind whistling through a bamboo grove, leaves rustling, low and cold
Village well bucket rope creaking, water drip echoing deep inside
```

## 7. Narration

- In Indonesian (Javanese/Sundanese phrases allowed), slow storyteller tone like a grandparent on the porch: warm, low, long pauses. Not a broadcaster, no shouting.
- Short sentences. One piece of information per sentence. Leave 1–2 s of silence before a reveal.
- TTS: pick a low adult male/female voice, speed 0.9×. Check each line with whisper (ASR) for place-name spelling.
- Subtitles: max 2 lines, ~28 characters/line, shown ≥ max(1.8 s, speech duration + 0.6 s). Words already shown as paper are not subtitled again.

## 8. Procedural bed (`scripts/horror_bed.py`)

A Python script (needs `numpy`) that synthesizes a horror ambience bed: pelog drone, gong ageng with ombak, saron/bonang, faint wordless sinden, crickets, tokek, and wind. No licensed samples.

**Every video gets its own bed.** Never reuse a seed from another video and never copy the seed from the examples below. Omit `--seed` and the script draws a new one; it prints a `recipe {...}` line (seed, mood, base pitch, drone chord, gong spacing, tokek times…). Paste that recipe into the treatment so the bed can be regenerated exactly.

**Pick the mood from the story** (don't leave it to chance when the story is clear):

| Mood | Sound | Fits |
|---|---|---|
| `sepi` | drone + wind + crickets, very sparse metal, long gong gaps | lonely road, empty house, waiting, night watch |
| `gamelan` | fuller saron/bonang figures, regular gong | village, ronda, hajatan/wedding gone wrong, pasar malam |
| `ritual` | close gongs, low drone cluster, faint wordless sinden | sesajen, dukun, keramat tree, makam, pesugihan |

Base pitch, drone chord, gong spacing, busy section, cricket stop and tokek times all vary with the seed, so two videos with the same mood still sound different.

```sh
pip install numpy
# new bed, mood chosen for the story, scare hits taken from timeline.py
python3 scripts/horror_bed.py --dur 45 --out bed.wav --mood ritual --scare 31.5
# reproduce an earlier bed from its printed recipe
python3 scripts/horror_bed.py --dur 45 --out bed.wav --seed 482913 --mood ritual --scare 31.5
# --scare <s>    : jump-scare hit — music fades out ~1 s before, near-silence, gong+thump hit, slow return. Repeatable
#                  (crickets stop 4–8 s before the first scare; the busy gamelan section ends just before it)
# --silence <s>  : lamp-off dip at an ACT change (0.6 s fade → room tone 0.25 s → 0.6 s back). Max 1–2.
#                  Do NOT pass one for every shot boundary — normal cuts keep the bed running.
# --base <Hz>    : override pelog base pitch   --gong <s> : override gong spacing
# --no-tokek, --no-crickets
ffmpeg -i bed.wav -af loudnorm=I=-20:TP=-2 bed_norm.wav   # before mixing with narration
```

Use the same `--scare` times as the `dyingLamp` dips / ghost reveals in `timeline.py`, so the silence, the lamp dip, and the hit land together. Use as the base layer; add narration and foley on top, then master to −14 LUFS.
