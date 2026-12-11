#!/usr/bin/env python3
"""Render short 'seed hook' WAVs (lead melody + pad) to upload to Suno as an audio reference.
Why: prompts alone give Suno an average melody. A distinctive human-written hook is the fix.
Edit the HOOKS dict (note, beats) to write your own. Needs numpy and scipy only.
Usage: python scripts/make_seed_hook.py outdir [bpm] [--beat]
  --beat adds a trap groove (kick, snare on beat 3, rolling hats, 808 with slides) so the audio also defines the genre. Use bpm 140 with --beat.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile

SR = 44100
SEMI = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
def hz(name):  # 'G#4' -> Hz
    n, o = name[:-1], int(name[-1]); return 440.0 * 2 ** ((SEMI[n] + 12 * (o + 1) - 69) / 12)

# 8 bars, 4 beats each, one chord per bar: i - VI - III - VII in C# minor (C#m, A, E, B), played twice.
CHORDS = [["C#3", "G#3", "E4"], ["A2", "E3", "C#4"], ["E3", "B3", "G#4"], ["B2", "F#3", "D#4"]]
R = None  # rest
HOOKS = {
    # 'sigh': leap up then step down, pickup rhythm, climbs in the second half
    "seed1-sigh": [
        (R, .5), ("G#4", .5), ("C#5", 1), ("E5", 1), ("D#5", .5), ("C#5", .5),
        (R, .5), ("A4", .5), ("C#5", 1), ("E5", 1), ("C#5", .5), ("B4", .5),
        (R, .5), ("G#4", .5), ("B4", 1), ("E5", 1), ("D#5", .5), ("B4", .5),
        (R, .5), ("F#4", .5), ("B4", 1), ("D#5", 1), ("C#5", .5), ("B4", .5),
        (R, .5), ("G#4", .5), ("C#5", 1), ("E5", 1), ("G#5", 1),
        (R, .5), ("A4", .5), ("C#5", 1), ("E5", 1), ("A5", 1),
        (R, .5), ("G#4", .5), ("B4", 1), ("E5", 1), ("G#5", .5), ("F#5", .5),
        ("F#5", 1), ("D#5", 1), ("B4", 2)],
    # 'call-response': a phrase, a gap, an answer
    "seed2-callresponse": [
        ("E5", 1.5), ("D#5", .5), ("C#5", 1), (R, 1),
        ("C#5", 1.5), ("B4", .5), ("A4", 1), (R, 1),
        ("B4", 1.5), ("G#4", .5), ("B4", 1), ("E5", 1),
        ("D#5", 1.5), ("F#5", .5), ("E5", 1), ("D#5", 1)] * 2,
    # 'lift': long high notes, sparse and open, room for a vocal
    "seed3-lift": [
        ("G#5", 2), ("F#5", 1), ("E5", 1),
        ("E5", 2), ("C#5", 1), ("E5", 1),
        ("G#5", 2), ("B5", 1), ("G#5", 1),
        ("F#5", 2), ("D#5", 1), ("F#5", 1)] * 2,
}

def beat_layer(n, bpm, bars):
    """Trap-style groove: kick on 1 and the 'and' of 3, snare on beat 3, 8th hats with rolls, 808 on the chord root with slides."""
    rng = np.random.default_rng(7); out = np.zeros(n); beat = 60.0 / bpm; step = beat / 4
    def put(sig, t):
        i = int(t * SR)
        if i < n: out[i:i + len(sig)] += sig[: n - i]
    t = np.arange(int(0.45 * SR)) / SR
    kick = np.sin(2 * np.pi * (45 + 90 * np.exp(-t / 0.035)) * t) * np.exp(-t / 0.16) * 0.9
    t2 = np.arange(int(0.35 * SR)) / SR
    noise = rng.standard_normal(len(t2)); snare = (np.convolve(noise, np.ones(3) / 3, "same") * np.exp(-t2 / 0.07) * 0.5 + np.sin(2 * np.pi * 190 * t2) * np.exp(-t2 / 0.05) * 0.4)
    t3 = np.arange(int(0.05 * SR)) / SR
    hat = np.diff(rng.standard_normal(len(t3) + 1)) * np.exp(-t3 / 0.012) * 0.25
    roots = ["C#2", "A1", "E2", "B1"]
    for bar in range(bars):
        b0 = bar * 4 * beat
        for st in (0, 10): put(kick, b0 + st * step)
        if bar % 2 == 1: put(kick * 0.8, b0 + 7 * step)
        put(snare, b0 + 8 * step)
        for st in range(0, 16, 2): put(hat * (1.0 if st % 4 == 0 else 0.7), b0 + st * step)
        if bar % 2 == 1:
            for st in (14, 15): put(hat * 0.8, b0 + st * step + step / 2 * (st - 14))
        f0, f1 = hz(roots[bar % 4]), hz(roots[(bar + 1) % 4])
        d = 4 * beat; tt = np.arange(int(d * SR)) / SR
        glide = np.where(tt > d * 0.8, f0 + (f1 - f0) * (tt - d * 0.8) / (d * 0.2), f0)
        bass = np.sin(2 * np.pi * np.cumsum(glide) / SR) * np.exp(-tt / 1.6) * np.minimum(1, tt / 0.01) * 0.85
        put(bass, b0)
    return out


def render(notes, bpm, beat=False):
    beat = 60.0 / bpm
    total = sum(b for _, b in notes) * beat + 2.5
    n = int(total * SR); lead = np.zeros(n); pad = np.zeros(n)
    t0 = 0.0
    for name, beats in notes:
        d = beats * beat
        if name:
            t = np.arange(int((d + 0.9) * SR)) / SR; f = hz(name)
            wave = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.1 for k in range(1, 7))
            env = np.exp(-t / (0.22 + 0.25 * d)) * np.minimum(1, t / 0.006) * np.where(t < d, 1, np.exp(-(t - d) / 0.15))
            i = int(t0 * SR); lead[i:i + len(t)] += (wave * env)[: n - i]
        t0 += d
    for bar in range(8):
        for rep_i, chord in enumerate([CHORDS[bar % 4]]):
            d = 4 * beat; t = np.arange(int((d + 0.6) * SR)) / SR
            env = np.minimum(1, t / 0.5) * np.where(t < d, 1, np.exp(-(t - d) / 0.25))
            for nm in chord:
                for det in (-0.4, 0.4):
                    sig = np.sin(2 * np.pi * (hz(nm) * 2 ** (det / 1200)) * t) * env * 0.12
                    for rep in range(max(1, int(round(sum(b for _, b in notes) / 32)))):
                        i = int((bar * 4 * beat + rep * 32 * beat) * SR)
                        if i + len(t) <= n: pad[i:i + len(t)] += sig
    # dotted-eighth feedback delay on the lead for a glassy tail
    dl = int(0.75 * beat * SR); out = lead.copy()
    for k in range(1, 5): out[k * dl:] += lead[: n - k * dl] * (0.38 ** k)
    mix = out * 0.5 + pad
    if beat: mix = mix + beat_layer(n, bpm, int(round(sum(b for _, b in notes) / 4)))
    mix = mix / np.max(np.abs(mix)) * 0.7
    return (np.stack([mix, np.roll(mix, 220)], 1) * 32767).astype(np.int16)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; beat = "--beat" in sys.argv
    out = Path(args[0]); out.mkdir(parents=True, exist_ok=True); bpm = float(args[1]) if len(args) > 1 else (140 if beat else 136)
    for name, notes in HOOKS.items():
        notes = notes * 2 if beat else notes  # two passes (16 bars) when a beat is added
        wavfile.write(out / f"{name}{'-beat' if beat else ''}.wav", SR, render(notes, bpm, beat)); print("wrote", name)
