#!/usr/bin/env python3
"""Check a generated song against a measured fingerprint: when does the bass drop, how long are drops and breaks, how loud.
Usage: python scripts/check_song.py song.mp3 [--targets targets.json]   (targets.json comes from make_prompt.py)
Targets are the ranges seen in one producer's top 12 tracks (n=12). Landing inside them means 'same template', not 'will be a hit'.
"""
import json, re, subprocess, sys, warnings
import numpy as np, librosa
warnings.filterwarnings("ignore")
T = {"bass_on_s": (10, 32), "first_break_s": (44, 134), "n_drops": (2, 4), "lufs": (-11.0, -8.0), "duration_s": (140, 230)}

def lufs(p):
    e = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"I:\s+(-?[\d.]+) LUFS", e[e.rfind("Summary:"):]); return float(m.group(1)) if m else None

def main(path):
    y, sr = librosa.load(path, sr=22050, mono=True)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)) ** 2; fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
    W = int(2 * sr / 512); e = np.sqrt(S[(fr >= 30) & (fr < 150)].sum(0)); n = len(e) // W
    low = e[: n * W].reshape(n, W).mean(1); low = low / np.percentile(low, 95); on = low >= 0.45
    first = int(np.argmax(on)) * 2 if on.any() else None
    runs, cur, st = [], on[0], 0
    for k in range(1, len(on) + 1):
        if k == len(on) or on[k] != cur:
            runs.append((bool(cur), st * 2, (k - st) * 2))
            if k < len(on): cur, st = on[k], k
    drops = [r for r in runs if r[0] and r[2] >= 8]
    breaks = [r for r in runs if not r[0] and r[2] >= 8 and first is not None and r[1] > first]
    got = {"bass_on_s": first, "first_break_s": breaks[0][1] if breaks else None, "n_drops": len(drops), "lufs": lufs(path), "duration_s": round(len(y) / sr)}
    print(f"{path}\n")
    for k, (lo, hi) in T.items():
        v = got[k]; ok = v is not None and lo <= v <= hi
        print(f"{'OK  ' if ok else 'FIX '} {k:<14} {v}   (target {lo} to {hi})")
    print("\ndrops (start s, length s):", [(r[1], r[2]) for r in drops]); print("breaks (start s, length s):", [(r[1], r[2]) for r in breaks])
    if got["bass_on_s"] and got["bass_on_s"] > 32:
        print(f"\nFull bass arrives at {got['bass_on_s']} s. Cut lyric lines before the first [Chorus] (about 7 s per two-bar line).")

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--targets" in args:
        i = args.index("--targets"); T.update({k: tuple(v) for k, v in json.load(open(args[i + 1])).items()}); del args[i:i + 2]
    main(args[0])
