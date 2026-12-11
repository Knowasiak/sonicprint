#!/usr/bin/env python3
"""Musiclysis fingerprint: measure the sonic fingerprint of an artist from a folder of audio files.

Usage:
  python scripts/fingerprint.py ./audio                       # fingerprint only
  python scripts/fingerprint.py ./audio --views views.csv     # also test what relates to views

views.csv has two columns: file,views   (file = file name with or without extension)
Outputs (in --out, default ./fingerprint-out): features.csv, summary.json, report.md
Needs: ffmpeg on PATH, and `pip install -r requirements.txt`.
"""
import argparse, csv, json, re, subprocess, warnings
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import librosa

warnings.filterwarnings("ignore")
AUDIO = {".wav", ".flac", ".mp3", ".m4a", ".webm", ".ogg", ".opus", ".aac"}
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
BANDS = {"sub": (20, 60), "bass": (60, 150), "lowmid": (150, 500), "mid": (500, 2000), "presence": (2000, 6000), "air": (6000, 11000)}


def loudness(path):
    """Integrated LUFS, loudness range (LU) and true peak (dBTP) via ffmpeg ebur128."""
    try:
        err = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
    except FileNotFoundError:
        return None, None, None
    s = err[err.rfind("Summary:"):]
    def pick(label):
        m = re.search(label + r":\s+(-?[\d.]+)", s)
        return float(m.group(1)) if m else None
    return pick("I"), pick("LRA"), pick("Peak")


def analyze(path):
    try:
        lufs, lra, peak = loudness(path)
        y, sr = librosa.load(str(path), sr=22050, mono=True)
        dur = len(y) / sr
        harm, perc = librosa.effects.hpss(y)
        # Tempo. beat_track is coarse and often lands on half or double time, so we also report a 120-180 fold.
        env = librosa.onset.onset_strength(y=perc, sr=sr)
        tempo = float(np.atleast_1d(librosa.beat.beat_track(onset_envelope=env, sr=sr)[0])[0])
        fold = tempo
        while fold < 120: fold *= 2
        while fold > 180: fold /= 2
        # Key: Krumhansl-Schmuckler on harmonic chroma.
        chroma = librosa.feature.chroma_cqt(y=harm, sr=sr).mean(1)
        scores = []
        for k in range(12):
            scores.append((np.corrcoef(np.roll(MAJ, k), chroma)[0, 1], k, "major"))
            scores.append((np.corrcoef(np.roll(MIN, k), chroma)[0, 1], k, "minor"))
        conf, k, mode = max(scores)
        # Spectrum: share of power per band, plus centroid.
        S = np.abs(librosa.stft(y, n_fft=4096, hop_length=1024)) ** 2
        fr = librosa.fft_frequencies(sr=sr, n_fft=4096)
        total = S.sum()
        bands = {n: float(S[(fr >= lo) & (fr < hi)].sum() / total) for n, (lo, hi) in BANDS.items()}
        centroid = float(librosa.feature.spectral_centroid(S=np.sqrt(S), sr=sr).mean())
        # Energy shape: time to reach 80% of the loud level, and share of the track at that level.
        rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=sr // 2)[0]  # one value per 0.5 s
        sm = np.convolve(rms, np.ones(4) / 4, "same")
        hi = sm >= 0.8 * np.percentile(sm, 90)
        intro = float(np.argmax(hi) * 0.5) if hi.any() else None
        return dict(file=path.name, duration_s=round(dur, 1), lufs=lufs, lra=lra, true_peak=peak,
                    tempo_raw=round(tempo, 1), tempo_fold=round(fold, 1), key=f"{NOTES[k]} {mode}", key_conf=round(float(conf), 2),
                    centroid_hz=round(centroid), **{f"band_{n}": round(v, 4) for n, v in bands.items()},
                    intro_s=intro, high_energy_share=round(float(hi.mean()), 2),
                    onsets_per_s=round(len(librosa.onset.onset_detect(onset_envelope=env, sr=sr)) / dur, 2),
                    percussive_share=round(float((perc ** 2).sum() / ((harm ** 2).sum() + (perc ** 2).sum())), 3))
    except Exception as e:  # keep going on a bad file
        return dict(file=path.name, error=str(e))


def read_views(path):
    out = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = Path(row["file"]).stem.lower()
            out[key] = float(str(row["views"]).replace(",", ""))
    return out


def med(rows, k):
    v = [r[k] for r in rows if r.get(k) is not None]
    return float(np.median(v)) if v else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder"); ap.add_argument("--views"); ap.add_argument("--out", default="fingerprint-out")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    files = sorted(p for p in Path(a.folder).rglob("*") if p.suffix.lower() in AUDIO)
    if not files: raise SystemExit("no audio files found")
    with Pool(a.jobs) as pool: rows = pool.map(analyze, files, chunksize=1)
    bad = [r for r in rows if "error" in r]; rows = [r for r in rows if "error" not in r]
    views = read_views(a.views) if a.views else {}
    for r in rows: r["views"] = views.get(Path(r["file"]).stem.lower())
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cols = list(rows[0].keys())
    with open(out / "features.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

    nums = [c for c in cols if c not in ("file", "key", "views")]
    summary = {"n_tracks": len(rows), "n_failed": len(bad),
               "median": {c: med(rows, c) for c in nums},
               "key_counts": Counter(r["key"] for r in rows).most_common(5),
               "tempo_counts": Counter(round(r["tempo_fold"]) for r in rows).most_common(5),
               "minor_share": round(float(np.mean([r["key"].endswith("minor") for r in rows])), 2)}
    lines = [f"# Musiclysis fingerprint report\n", f"{len(rows)} tracks analysed ({len(bad)} failed).\n", "## Fingerprint (medians)\n"]
    lines += [f"- {c}: {summary['median'][c]:.2f}" if summary['median'][c] is not None else f"- {c}: n/a" for c in nums]
    lines += [f"- most common keys: {summary['key_counts']}", f"- most common tempos (120-180 fold): {summary['tempo_counts']}", f"- minor share: {summary['minor_share']}\n"]
    ranked = [r for r in rows if r["views"] is not None]
    if len(ranked) >= 12:
        from scipy.stats import spearmanr
        lv = np.log10([r["views"] for r in ranked])
        corr = []
        for c in nums:
            xs = [r[c] for r in ranked]
            if None in xs or len(set(xs)) < 3: continue
            rho, p = spearmanr(xs, lv); corr.append((c, float(rho), float(p)))
        corr.sort(key=lambda t: t[2])
        summary["views_correlation"] = corr
        q = max(3, len(ranked) // 4); ranked.sort(key=lambda r: -r["views"])
        lines += [f"## What relates to views (Spearman vs log10 views, n={len(ranked)})\n",
                  f"Small samples and confounds (platform exposure, release date, remixes of known songs) mean a low p-value is a hint, not proof. {len(corr)} features were tested, so expect about {len(corr) * 0.05:.1f} to look significant by chance alone.\n"]
        lines += [f"- {c}: rho={rho:+.2f}, p={p:.3f}" for c, rho, p in corr]
        lines += ["", f"## Top {q} vs bottom {q} by views (medians)\n"]
        for c in nums:
            lines.append(f"- {c}: top={med(ranked[:q], c)}  bottom={med(ranked[-q:], c)}")
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    print("\n".join(lines)); print(f"\nwrote {out}/features.csv, summary.json, report.md")


if __name__ == "__main__":
    main()
