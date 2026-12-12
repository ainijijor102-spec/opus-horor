#!/usr/bin/env python3
"""Procedural Indonesian folk-horror ambience bed: pelog drone, gong ageng with ombak,
saron/bonang, faint sinden, crickets, tokek and bamboo wind. Stereo 48 kHz WAV, no samples.

Every video should get its own bed. Without --seed a new seed is drawn and printed, and the
seed drives everything that is not set explicitly: mood, base pitch, drone chord, gong spacing,
tokek/cricket timing and the busy section. Re-run with the printed seed to reproduce a bed.

Usage:
  python3 horror_bed.py --dur 45 --out bed.wav                      # new random bed, prints its recipe
  python3 horror_bed.py --dur 45 --out bed.wav --seed 23 --mood ritual --scare 31.5
  python3 horror_bed.py --dur 45 --out bed.wav --seed 23 --base 98 --gong 9 --silence 12

Moods:
  sepi    — drone + wind + crickets, very sparse metal, long gong spacing (lonely road, empty house)
  gamelan — fuller saron/bonang figures, regular gong (village, ronda, hajatan gone wrong)
  ritual  — close gongs, low drone cluster, faint wordless sinden (sesajen, dukun, keramat, makam)
"""
import argparse
import json
import os
import wave

import numpy as np

SR = 48000
PELOG_CENTS = [0, 120, 270, 540, 670, 785, 950]
MOODS = ("sepi", "gamelan", "ritual")
BASES = [87.3, 92.5, 98.0, 103.8, 110.0, 116.5, 123.5, 130.8]
DRONE_SETS = [(0, 1, 4), (0, 2, 4), (0, 1, 3), (0, 3, 5), (1, 2, 5), (0, 4, 6)]
MOOD_CFG = {
    #           gong range (s)  saron density  bonang  sinden  drone gain  wind gain
    "sepi":    dict(gong=(14, 20), saron=0.45, bonang=False, sinden=False, drone=0.18, wind=0.085),
    "gamelan": dict(gong=(8, 12), saron=1.0, bonang=True, sinden=False, drone=0.15, wind=0.05),
    "ritual":  dict(gong=(5, 8), saron=0.6, bonang=False, sinden=True, drone=0.22, wind=0.04),
}


def pelog(base, degree, octave=0):
    return base * 2 ** octave * 2 ** (PELOG_CENTS[degree % 7] / 1200)


def fft_band(x, lo, hi):
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    spec[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(spec, len(x))


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


def metal(freq, dur, partials, decay, beat=0.0):
    """Inharmonic struck metal (gong / saron / bonang)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for ratio, amp, dk in partials:
        f = freq * ratio
        tone = np.sin(2 * np.pi * f * t)
        if beat:
            tone = tone * 0.5 + 0.5 * np.sin(2 * np.pi * (f + beat) * t)
        out += amp * tone * np.exp(-t / (decay * dk))
    return out * np.minimum(1, t / 0.004)


def sinden(f0, f1, dur, rng):
    """Faint wordless female voice: glide f0→f1 with vibrato, shaped by 'aa' formants."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    glide = f0 * (f1 / f0) ** np.clip((t - dur * 0.35) / (dur * 0.4), 0, 1)
    vib = 1 + 0.012 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / 1.2, 0, 1)
    phase = 2 * np.pi * np.cumsum(glide * vib) / SR
    src = sum(np.sin(k * phase) / k for k in range(1, 18))
    voice = fft_band(src, 600, 1300) * 1.0 + fft_band(src, 2300, 3000) * 0.35 + fft_band(src, 150, 600) * 0.5
    breath = fft_band(rng.standard_normal(n), 2000, 7000) * 0.04
    shape = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (voice + breath) * shape


def add(buf, sig, start, pan=0.0, gain=1.0):
    i = int(start * SR)
    if i < 0 or i >= buf.shape[1]:
        return
    sig = sig[: buf.shape[1] - i] * gain
    buf[0, i : i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    buf[1, i : i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


def reverb(x, rng, seconds=3.5, wet=0.35):
    n = int(seconds * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR / (seconds / 6.9))
    ir = fft_band(ir, 120, 6000)
    ir /= np.sqrt(np.sum(ir**2))
    size = 1 << int(np.ceil(np.log2(len(x) + n)))
    wet_sig = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[: len(x)]
    return x * (1 - wet) + wet_sig * wet


def ramp_mask(n, segments):
    """segments: (start, end, level, fade_in_s, fade_out_s) — multiply mix toward `level`."""
    mask = np.ones(n)
    for st, en, level, fi, fo in segments:
        i0, i1 = int(st * SR), int(en * SR)
        a0, a1 = max(0, i0 - int(fi * SR)), min(n, i1 + int(fo * SR))
        seg = np.ones(a1 - a0)
        if i0 > a0:
            seg[: i0 - a0] = np.linspace(1, level, i0 - a0)
        seg[max(0, i0 - a0) : max(0, i1 - a0)] = level
        if a1 > i1:
            seg[i1 - a0 :] = np.linspace(level, 1, a1 - i1)
        mask[a0:a1] = np.minimum(mask[a0:a1], seg)
    return mask


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dur", type=float, default=45)
    ap.add_argument("--out", default="bed.wav")
    ap.add_argument("--seed", type=int, default=None, help="omit for a new bed every time (seed is printed)")
    ap.add_argument("--mood", choices=MOODS, default=None, help="default: picked from the seed")
    ap.add_argument("--base", type=float, default=None, help="pelog base frequency (Hz); default: from the seed")
    ap.add_argument("--gong", type=float, default=None, help="seconds between gong strokes; default: from mood + seed")
    ap.add_argument("--scare", type=float, action="append", default=[],
                    help="jump-scare hit time: music fades out ~1 s before, near-silence, then a gong hit. Repeatable")
    ap.add_argument("--silence", type=float, action="append", default=[], help="lamp-off dip at an ACT change only: 0.6 s fade to room tone, 0.25 s hold, 0.6 s back. Not for every shot")
    ap.add_argument("--no-tokek", action="store_true")
    ap.add_argument("--no-crickets", action="store_true")
    a = ap.parse_args()

    seed = a.seed if a.seed is not None else int.from_bytes(os.urandom(3), "little")
    rng = np.random.default_rng(seed)
    mood = a.mood or MOODS[int(rng.integers(len(MOODS)))]
    cfg = MOOD_CFG[mood]
    base = a.base or float(rng.choice(BASES))
    drone_set = DRONE_SETS[int(rng.integers(len(DRONE_SETS)))]
    gong_gap = a.gong or float(rng.uniform(*cfg["gong"]))
    scares = sorted(a.scare)
    first_scare = scares[0] if scares else None

    n = int(a.dur * SR)
    t = np.arange(n) / SR
    bus = np.zeros((2, n))
    fx = np.zeros((2, n))

    # Busy section: before the first scare if there is one, else a seed-dependent window
    if first_scare:
        busy = (max(2.0, first_scare - rng.uniform(10, 16)), first_scare - 1.5)
    else:
        mid = rng.uniform(0.45, 0.65) * a.dur
        busy = (mid - 0.15 * a.dur, mid + 0.15 * a.dur)

    # Pelog drone: seed-picked chord, slow swell with seed-dependent breathing period
    swell_period = rng.uniform(12, 22)
    swell = np.clip(t / rng.uniform(4, 9), 0, 1) * (0.75 + 0.25 * np.sin(2 * np.pi * t / swell_period))
    pans = rng.permutation([-0.35, 0.0, 0.35])
    for (deg, amp), pan in zip(zip(drone_set, (0.5, 0.25, 0.3)), pans):
        oct_ = -2 if (mood == "ritual" and deg == drone_set[0]) else -1
        f = pelog(base, deg, oct_)
        tone = sum(np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.28)) / k**1.6 for k in range(1, 6))
        tone *= 1 + 0.004 * np.sin(2 * np.pi * rng.uniform(0.07, 0.15) * t)
        add(bus, tone * swell, 0, pan, amp * cfg["drone"])

    # Gong ageng with ombak (beating); first stroke offset from the seed
    gong_partials = [(1, 1, 1), (2.01, 0.35, 0.6), (2.76, 0.25, 0.45), (4.1, 0.12, 0.3), (5.4, 0.06, 0.2)]
    gong_beat = rng.uniform(2.2, 3.8)
    g = rng.uniform(0.5, 3.0)
    while g < a.dur:
        if not any(s - 1.5 < g < s + 0.5 for s in scares):
            add(bus, metal(pelog(base, 0, -2), 9, gong_partials, 4.5, beat=gong_beat), g, 0, 0.55)
        g += gong_gap * rng.uniform(0.92, 1.08)

    # Saron / bonang
    saron_partials = [(1, 1, 1), (2.92, 0.3, 0.5), (5.1, 0.12, 0.3)]
    bonang_partials = [(1, 1, 1), (1.52, 0.25, 0.6), (3.2, 0.18, 0.4)]
    degs = rng.permutation([0, 1, 2, 4, 5])
    probs = np.array([0.3, 0.25, 0.2, 0.15, 0.1])
    motif = list(rng.choice([0, 1, 2, 4], size=4))
    s = rng.uniform(3.0, 6.0)
    while s < a.dur - 2:
        in_busy = busy[0] < s < busy[1]
        if rng.random() < cfg["saron"] or in_busy:
            deg = rng.choice(degs, p=probs)
            add(fx, metal(pelog(base, deg, 2), 3, saron_partials, 0.9), s, rng.uniform(-0.6, 0.6), 0.12)
            if cfg["bonang"] and in_busy:
                for k, d2 in enumerate(motif):
                    add(fx, metal(pelog(base, d2, 2), 1.5, bonang_partials, 0.5), s + 0.35 * (k + 1), 0.2, 0.06)
        gap = 2.6 if not in_busy else 1.1
        s += gap / max(cfg["saron"], 0.4) * rng.uniform(0.8, 1.2)

    # Sinden (ritual only): 2–3 faint wordless phrases
    if cfg["sinden"]:
        for _ in range(int(rng.integers(2, 4))):
            st = rng.uniform(4, max(5, a.dur - 8))
            if any(sc - 3 < st < sc + 1 for sc in scares):
                continue
            d0, d1 = rng.choice([0, 1, 2, 4, 5], size=2, replace=False)
            add(fx, sinden(pelog(base, d0, 1), pelog(base, d1, 1), rng.uniform(3.5, 6), rng), st,
                rng.uniform(-0.5, 0.5), 0.05)

    # Bamboo wind: band-passed noise with seed-dependent gusts and a faint whistle
    noise = rng.standard_normal(n)
    gust = rng.uniform(6, 13)
    wind = fft_band(noise, 200, 1400) * (0.5 + 0.5 * np.sin(2 * np.pi * t / gust + rng.uniform(0, 6)) ** 2)
    wf = rng.uniform(700, 950)
    whistle = np.sin(2 * np.pi * (wf + 40 * np.sin(2 * np.pi * t / 5)) * t) * (np.sin(2 * np.pi * t / rng.uniform(10, 16)) ** 8)
    add(bus, wind / np.max(np.abs(wind)), 0, -0.2, cfg["wind"])
    add(bus, whistle, 0, 0.4, 0.008)

    # Crickets: stop abruptly before the first scare (or at a seed-dependent point) — tension cue
    if not a.no_crickets:
        stop = (first_scare - rng.uniform(4, 8)) if first_scare else a.dur * rng.uniform(0.5, 0.7)
        cf = rng.uniform(4000, 4800)
        for voice in range(3):
            f = cf + 300 * voice
            c = rng.uniform(0, 0.4)
            while c < stop:
                chirp_n = int(0.018 * SR)
                ct = np.arange(chirp_n) / SR
                ch = np.sin(2 * np.pi * f * ct) * np.sin(np.pi * ct / 0.018)
                for p in range(3):
                    add(bus, ch, c + p * 0.03, -0.7 + 0.7 * voice, 0.015)
                c += rng.uniform(0.35, 0.6)

    # Tokek: 1–3 appearances at seed-dependent times, never on a scare
    tokek_times = []
    if not a.no_tokek:
        for _ in range(int(rng.integers(1, 4))):
            when = rng.uniform(0.12, 0.9) * a.dur
            if any(abs(when - sc) < 4 for sc in scares):
                continue
            tokek_times.append(round(when, 2))
            f_hi, f_lo = rng.uniform(310, 370), rng.uniform(240, 280)
            for k in range(int(rng.integers(2, 4))):
                for syl, f0 in enumerate([f_hi, f_lo]):
                    dn = int(0.16 * SR)
                    dt = np.arange(dn) / SR
                    body = np.sign(np.sin(2 * np.pi * f0 * (1 - 0.3 * dt / 0.16) * dt))
                    body = fft_band(body, 200, 2500) * env(dn, 0.005, 0.06)
                    add(fx, body, when + k * 1.1 + syl * 0.2, rng.uniform(0.3, 0.7), 0.08)

    rev_rng = np.random.default_rng(seed + 1)
    for ch in range(2):
        fx[ch] = reverb(fx[ch], rev_rng, 4.0, 0.5)
        bus[ch] = reverb(bus[ch], rev_rng, 3.0, 0.25)
    mix = bus + fx

    # Scares: smooth fade-out ~1 s before, near-silence, then the hit rings out on its own
    segs = [(sc - rng.uniform(0.6, 1.2), sc + 1.0, 0.04, 0.4, 2.5) for sc in scares]
    # Lamp-off dips: slow fades into room tone (~-30 dB), never a 10 ms drop to digital zero —
    # that reads as the audio being cut off before the next scene.
    segs += [(st, st + 0.25, 0.03, 0.6, 0.6) for st in a.silence]
    if segs:
        mix *= ramp_mask(n, segs)
    hit = metal(pelog(base, 0, -2), 7, gong_partials, 3.5, beat=gong_beat * 1.6)
    hit += fft_band(np.random.default_rng(seed + 2).standard_normal(len(hit)), 40, 180) * env(len(hit), 0.002, 0.25) * 0.6
    for sc in scares:
        add(mix, hit, sc, 0, 0.9)

    fade_out = int(min(3, a.dur / 4) * SR)
    mix[:, -fade_out:] *= np.linspace(1, 0, fade_out)
    mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.2) * 0.89

    pcm = (mix.T * 32767).astype("<i2")
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

    recipe = dict(seed=seed, mood=mood, base=round(base, 1), drone=list(drone_set), gong=round(gong_gap, 1),
                  busy=[round(busy[0], 1), round(busy[1], 1)], tokek=tokek_times, scare=scares, dur=a.dur)
    print(f"wrote {a.out} ({a.dur:.1f}s)")
    print("recipe " + json.dumps(recipe))


if __name__ == "__main__":
    main()
