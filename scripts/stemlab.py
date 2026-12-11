#!/usr/bin/env python3
"""Stem-level analysis of tracks separated with Demucs (htdemucs: vocals, drums, bass, other).

1. Separate:  python -m demucs -n htdemucs -o stems track1.mp3 track2.mp3   (pip install demucs)
2. Analyse:   python scripts/stemlab.py stems/htdemucs track1.mp3 track2.mp3
Writes stemlab.json: tempo and key (Essentia), loudness, when each stem enters, a 2-second timeline,
vocal pitch range and level vs instruments, drum density and hi-hat roll share, bass harmonics (sine sub vs reese)
and glides, chord loop, arpeggio density. Needs essentia, librosa, numpy, ffmpeg.
Known limits: kick/snare placement on the drum stem is unreliable (both bands catch the same hits);
a chroma-based hook-repeat count saturates over short chord loops, so it is not reported."""
import json, sys, glob, os, re, subprocess, warnings
import numpy as np, librosa
import essentia.standard as es
warnings.filterwarnings('ignore')
SR = 44100
NOTES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']

def load(p, sr=SR): return librosa.load(p, sr=sr, mono=True)[0]

def env2s(y, sr=SR):
    w = 2 * sr; n = len(y) // w
    return np.sqrt((y[:n * w].reshape(n, w) ** 2).mean(1)) if n else np.array([0.0])

def chords(y, sr=22050):
    """Simple triad template matching per bar-ish window (2 s)."""
    ch = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=2048)
    hop_s = 2048 / sr; W = max(1, int(2 / hop_s))
    T = ch.shape[1] // W; ch = ch[:, :T * W].reshape(12, T, W).mean(2)
    temps = []
    for r in range(12):
        for q, ivs in (('', (0, 4, 7)), ('m', (0, 3, 7))):
            v = np.zeros(12); v[[(r + i) % 12 for i in ivs]] = 1; temps.append((NOTES[r] + q, v / np.linalg.norm(v)))
    out = []
    for t in range(T):
        c = ch[:, t]; c = c / (np.linalg.norm(c) + 1e-9)
        out.append(max(temps, key=lambda x: x[1] @ c)[0])
    return out

def loop_of(seq):
    """Most common 4-chord cycle (after collapsing repeats)."""
    col = [c for i, c in enumerate(seq) if i == 0 or c != seq[i - 1]]
    grams = {}
    for i in range(len(col) - 3):
        g = tuple(col[i:i + 4]); grams[g] = grams.get(g, 0) + 1
    return sorted(grams.items(), key=lambda x: -x[1])[:2]

def analyze(stemdir, mixpath):
    v = load(f'{stemdir}/vocals.wav'); d = load(f'{stemdir}/drums.wav'); b = load(f'{stemdir}/bass.wav'); o = load(f'{stemdir}/other.wav')
    mix = v + d + b + o; dur = len(mix) / SR
    R = {'duration_s': round(dur, 1)}
    # --- tempo and beats from the drum stem (essentia) and key from the harmonic stems
    rh = es.RhythmExtractor2013(method='multifeature')
    bpm, beats, conf, _, _ = rh(d.astype(np.float32))
    R['bpm_essentia'] = round(float(bpm), 1); R['beat_conf'] = round(float(conf), 2)
    key, scale, strength = es.KeyExtractor(profileType='edma')((o + b).astype(np.float32))
    R['key'] = f'{key} {scale}'; R['key_strength'] = round(float(strength), 2)
    # --- loudness
    e = subprocess.run(['ffmpeg', '-nostats', '-i', mixpath, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.search(r'I:\s+(-?[\d.]+) LUFS', e[e.rfind('Summary:'):]); R['lufs'] = float(m.group(1)) if m else None
    # --- timeline: which stems are active every 2 s
    E = {k: env2s(x) for k, x in (('vocals', v), ('drums', d), ('bass', b), ('other', o))}
    n = min(len(x) for x in E.values()); act = {}
    for k, x in E.items():
        x = x[:n]; ref = np.percentile(x, 90) + 1e-9; act[k] = (x / ref) >= 0.25
    first = lambda k: (int(np.argmax(act[k])) * 2 if act[k].any() else None)
    R['enter_s'] = {k: first(k) for k in act}
    R['active_share'] = {k: round(float(act[k].mean()), 2) for k in act}
    R['timeline'] = ''.join(('V' if act['vocals'][i] else '.') + ('D' if act['drums'][i] else '.') + ('B' if act['bass'][i] else '.') + ' ' for i in range(n))
    # vocal level vs instruments in sections where drums play
    dd = act['drums']
    if dd.any():
        R['vocal_to_inst_db_in_drops'] = round(float(20 * np.log10((E['vocals'][:n][dd].mean() + 1e-9) / ((E['other'][:n] + E['bass'][:n])[dd].mean() + 1e-9))), 1)
    # --- vocals: pitch range on the isolated stem
    v16 = librosa.resample(v, orig_sr=SR, target_sr=16000)
    f0, vf, _ = librosa.pyin(v16, fmin=80, fmax=1100, sr=16000, frame_length=2048, hop_length=320)
    f = f0[vf & (np.nan_to_num(f0) > 0)]
    if len(f) > 50:
        mid = librosa.hz_to_midi(f)
        R['vocal_median_note'] = librosa.midi_to_note(int(round(np.median(mid))))
        R['vocal_range_p10_p90'] = [librosa.midi_to_note(int(round(np.percentile(mid, 10)))), librosa.midi_to_note(int(round(np.percentile(mid, 90))))]
        R['vocal_range_semitones'] = round(float(np.percentile(mid, 90) - np.percentile(mid, 10)), 1)
        R['vocal_median_hz'] = round(float(np.median(f)), 1)
    R['vocal_voiced_share'] = round(float(np.mean(vf)), 2)
    # reverb/wetness proxy: vocal energy in unvoiced frames vs voiced frames
    rms = librosa.feature.rms(y=v16, frame_length=2048, hop_length=320)[0][:len(vf)]
    if vf.any() and (~vf).any(): R['vocal_tail_ratio'] = round(float(rms[~vf & (rms > np.percentile(rms, 30))].mean() / (rms[vf].mean() + 1e-9)), 2)
    # --- drums: kick / snare / hats on the isolated drum stem, folded on essentia beats
    def band_onsets(lo, hi, delta):
        mm = librosa.feature.melspectrogram(y=d, sr=SR, n_fft=2048, hop_length=512, n_mels=32, fmin=lo, fmax=hi)
        en = librosa.onset.onset_strength(S=librosa.power_to_db(mm), sr=SR, hop_length=512)
        return librosa.onset.onset_detect(onset_envelope=en, sr=SR, hop_length=512, units='time', delta=delta, wait=2)
    kick = band_onsets(30, 120, 0.35); snare = band_onsets(180, 4000, 0.35); hat = band_onsets(7000, 16000, 0.2)
    beats = np.asarray(beats)
    if len(beats) > 16:
        per = float(np.median(np.diff(beats)))
        def grid(ts):
            # phase within a 4-beat cycle anchored on essentia beats; 16 steps
            idx = np.searchsorted(beats, ts) - 1; ok = (idx >= 0) & (idx < len(beats) - 1)
            ts, idx = ts[ok], idx[ok]
            frac = (ts - beats[idx]) / per
            pos = ((idx % 4) + frac) * 4
            h = np.bincount(np.clip(np.round(pos).astype(int) % 16, 0, 15), minlength=16)
            return (h / max(1, h.sum())).round(2).tolist()
        R['kick_grid16'] = grid(kick); R['snare_grid16'] = grid(snare)
        R['kicks_per_beat'] = round(len(kick) / (dur / per), 2); R['snares_per_beat'] = round(len(snare) / (dur / per), 2); R['hats_per_beat'] = round(len(hat) / (dur / per), 2)
        ioi = np.diff(hat); R['hat_roll_share'] = round(float(np.mean(ioi < per / 4.5)) if len(ioi) else 0.0, 2)  # faster than 16ths = rolls
    # --- bass: 808 vs reese, slides
    S = np.abs(librosa.stft(b, n_fft=8192, hop_length=2048)) ** 2; fr = librosa.fft_frequencies(sr=SR, n_fft=8192)
    on = S[(fr >= 30) & (fr < 150)].sum(0) > np.percentile(S[(fr >= 30) & (fr < 150)].sum(0), 50)
    R['bass_harmonics_ratio'] = round(float(S[(fr >= 150) & (fr < 600)][:, on].sum() / (S[(fr >= 30) & (fr < 150)][:, on].sum() + 1e-9)), 3)
    b8 = librosa.resample(b, orig_sr=SR, target_sr=8000)
    bf0, bvf, _ = librosa.pyin(b8, fmin=30, fmax=250, sr=8000, frame_length=2048, hop_length=200)
    bm = librosa.hz_to_midi(np.where(bvf, bf0, np.nan))
    dm = np.abs(np.diff(bm)); glides = np.nansum((dm > 0.3) & (dm < 2.5)) / max(1, np.sum(~np.isnan(bm))) * 100
    R['bass_glide_frames_pct'] = round(float(glides), 1)
    R['bass_median_note'] = librosa.midi_to_note(int(round(np.nanmedian(bm)))) if np.isfinite(np.nanmedian(bm)) else None
    # --- other (melody / harmony): chords, arp density, brightness
    o22 = librosa.resample(o, orig_sr=SR, target_sr=22050)
    seq = chords(o22); R['chord_loop_top'] = [(' - '.join(g), c) for g, c in loop_of(seq)]
    oo = librosa.onset.onset_detect(y=o22, sr=22050, units='time')
    R['other_onsets_per_beat'] = round(len(oo) / (dur / per), 2) if len(beats) > 16 else None
    R['other_centroid_hz'] = round(float(librosa.feature.spectral_centroid(y=o22, sr=22050).mean()))
    R['vocal_centroid_hz'] = round(float(librosa.feature.spectral_centroid(y=librosa.resample(v, orig_sr=SR, target_sr=22050), sr=22050).mean()))
    return R

if __name__ == '__main__':
    base = sys.argv[1]; inputs = sys.argv[2:]; names = {}
    out = {}
    for p in inputs:
        sid = os.path.splitext(os.path.basename(p))[0]
        out[sid] = dict(name=names.get(sid, sid), **analyze(f'{base}/{sid}', p))
        print('done', sid, flush=True)
    json.dump(out, open('stemlab.json', 'w'), indent=1, ensure_ascii=False)
