#!/usr/bin/env python3
"""Turn stem measurements (stemlab.json) into a one-pass Suno prompt: Style, Exclude, a directed lyric
panel skeleton, settings, a measured target table and targets.json for check_song.py.

Usage:
  python scripts/make_prompt.py stemlab.json --genre "atmospheric wave" \
      --mood "emotional night drive, melancholic, cinematic" --vocal "airy female vocal" \
      [--anchor TRACK_ID] [--avoid "EDM, house, dubstep"] [--out prompt]

--genre must come from the artist's own tags and a reference (verify it; do not guess).
--mood should come from listener comments (scripts/comments.py).
--anchor takes tempo and key from one track (e.g. the most-viewed); otherwise medians are used.
"""
import argparse, json, re
from collections import Counter
from pathlib import Path
import numpy as np

def med(rows, f):
    v = [f(r) for r in rows]; v = [x for x in v if x is not None]
    return float(np.median(v)) if v else None

def rng(rows, f):
    v = [f(r) for r in rows]; v = [x for x in v if x is not None]
    return (min(v), max(v)) if v else (None, None)

def has_flip(loops):
    for loop, _ in loops:
        ch = [c.strip() for c in loop.split('-')]
        roots = {c.rstrip('m') for c in ch}
        for r in roots:
            if r in ch and r + 'm' in ch: return True
    return False

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('stemlab'); ap.add_argument('--genre', required=True); ap.add_argument('--mood', default='')
    ap.add_argument('--vocal', default='vocal'); ap.add_argument('--anchor'); ap.add_argument('--avoid', default='EDM, house, dubstep')
    ap.add_argument('--out', default='prompt')
    a = ap.parse_args()
    data = json.load(open(a.stemlab)); rows = list(data.values())
    anchor = data.get(a.anchor) if a.anchor else None
    style, exclude, table = [], [s.strip() for s in a.avoid.split(',') if s.strip()], []

    bpm = anchor['bpm_essentia'] if anchor else med(rows, lambda r: r['bpm_essentia'])
    bpm = int(round(bpm / 5) * 5) if anchor is None else int(round(bpm))
    key = anchor['key'] if anchor else Counter(r['key'] for r in rows).most_common(1)[0][0]
    key = key.replace('minor', 'minor').replace('major', 'major')
    drums_in = med(rows, lambda r: r['enter_s'].get('drums')); d_lo, d_hi = rng(rows, lambda r: r['enter_s'].get('drums'))
    vocal_in = med(rows, lambda r: r['enter_s'].get('vocals'))
    vocal_lvl = med(rows, lambda r: r.get('vocal_to_inst_db_in_drops'))
    bass_h = med(rows, lambda r: r.get('bass_harmonics_ratio')); glide = med(rows, lambda r: r.get('bass_glide_frames_pct'))
    kick = med(rows, lambda r: r.get('kicks_per_beat')); roll = med(rows, lambda r: r.get('hat_roll_share'))
    drums_share = med(rows, lambda r: r['active_share'].get('drums')); pads = med(rows, lambda r: r['active_share'].get('other'))
    vocal_share = med(rows, lambda r: r['active_share'].get('vocals'))
    lufs = med(rows, lambda r: r.get('lufs')); l_lo, l_hi = rng(rows, lambda r: r.get('lufs'))
    dur = med(rows, lambda r: r['duration_s']); du_lo, du_hi = rng(rows, lambda r: r['duration_s'])
    flip = sum(has_flip(r.get('chord_loop_top', [])) for r in rows)
    bass_breaks = sum(' ..B ' in ' ' + r['timeline'] for r in rows)

    style.append(a.genre)
    if a.mood: style.append(a.mood.split(',')[0].strip())
    style.append(f'{bpm} BPM')
    if kick is not None and kick < 0.75:
        style.append('sparse slow groove'); exclude.append('four on the floor')
        table.append(('Drums', 'sparse: kick about every other beat, no four-on-the-floor', f'kick {kick:.2f} per beat (median)'))
    elif kick is not None:
        style.append('steady kick'); table.append(('Drums', 'steady kick', f'kick {kick:.2f} per beat'))
    if bass_h is not None:
        if bass_h < 0.03:
            style.append('deep clean sub bass'); exclude += ['distorted bass']
            table.append(('Bass', 'clean, deep, sine-like sub, long notes', f'harmonics ratio {bass_h:.3f} (pure sine 0.00, detuned-saw reese about 0.30)'))
        elif bass_h < 0.15:
            style.append('warm sub bass'); table.append(('Bass', 'warm sub with a little grit', f'harmonics ratio {bass_h:.3f}'))
        else:
            style.append('gritty reese bass'); table.append(('Bass', 'gritty reese-style bass', f'harmonics ratio {bass_h:.3f}'))
    if glide is not None:
        if glide < 5: exclude.append('808 slides')
        else: style.append('sliding 808 bass')
    if roll is not None:
        if roll < 0.15:
            style.append('soft hi-hats'); exclude.append('hi-hat rolls')
            table.append(('Hi-hats', 'soft, about eighth notes, almost no rolls', f'roll share {roll * 100:.0f}% (median)'))
        elif roll > 0.3:
            style.append('rolling hi-hats'); table.append(('Hi-hats', 'fast rolls', f'roll share {roll * 100:.0f}%'))
    if pads is not None and pads > 0.85:
        style.append('lush ambient pads throughout')
        table.append(('Atmosphere', 'pads/leads never stop', f'active {pads * 100:.0f}% of the time (median)'))
    if vocal_lvl is not None:
        if vocal_lvl < -10:
            style.append(f'distant reverb-soaked {a.vocal} low in the mix')
            table.append(('Vocal', 'far behind the music, with reverb', f'{vocal_lvl:.1f} dB under the instruments in drops (median)'))
        elif vocal_lvl > -8:
            style.append(f'upfront {a.vocal}'); table.append(('Vocal', 'upfront', f'{vocal_lvl:.1f} dB vs instruments'))
        else:
            style.append(a.vocal); table.append(('Vocal', 'balanced', f'{vocal_lvl:.1f} dB vs instruments'))
    style.append(key)
    if flip >= max(2, len(rows) // 3):
        style.append('bittersweet minor-to-major chords')
        table.append(('Harmony', 'short loop with a minor/major tonic flip', f'{flip} of {len(rows)} tracks'))
    for m in [x.strip() for x in a.mood.split(',')[1:] if x.strip()]: style.append(m)
    exclude.append('riser')
    exclude = list(dict.fromkeys(exclude))[:9]

    intro_drums = anchor['enter_s'].get('drums') if anchor and anchor['enter_s'].get('drums') is not None else drums_in
    intro_lines = int(min(3, max(1, round((intro_drums or 16) / 16))))
    vocal_first = vocal_in is not None and drums_in is not None and vocal_in < drums_in
    table.insert(0, ('Intro', ('vocal over pad, no drums, no bass' if vocal_first else 'instrumental intro'),
                     f'vocal enters {vocal_in:.0f} s, drums enter {drums_in:.0f} s (median; range {d_lo:.0f}-{d_hi:.0f} s)'))
    table.append(('Loudness', f'about {lufs:.0f} LUFS', f'range {l_lo:.1f} to {l_hi:.1f}'))
    table.append(('Length', f'about {int(dur // 60)}:{int(dur % 60):02d}', f'range {int(du_lo // 60)}:{int(du_lo % 60):02d}-{int(du_hi // 60)}:{int(du_hi % 60):02d}'))

    drums_words = 'sparse drums' if (kick or 1) < 0.75 else 'drums'
    bass_words = 'deep clean sub bass' if (bass_h or 1) < 0.03 else 'bass'
    vocal_place = 'vocal stays far back in reverb' if (vocal_lvl or 0) < -10 else 'vocal leads'
    L = []
    L.append(f'[Intro | {"distant " if (vocal_lvl or 0) < -10 else ""}{a.vocal} over soft pad, no drums, no bass]' if vocal_first else '[Intro | pad and lead, no vocal]')
    L += ['<intro line>'] * intro_lines + ['']
    L += [f'[Chorus | {bass_words} and {drums_words} enter, {vocal_place}]', '<hook line A>', '<hook line B>', '<hook line C>', '<hook line A again>', '']
    if vocal_share is not None and vocal_share < 0.85:
        L += ['[Instrumental | vocal out, soft lead plays the chorus melody over the groove]', '']
    if drums_share is not None and drums_share < 0.8:
        L += [f'[Verse | drums drop out, vocal with {"sub bass" if (bass_h or 1) < 0.03 else "bass"} and pad only]', '<verse line>', '<verse line>', '']
    L += [f'[Chorus | {bass_words} and {drums_words} return, {"vocal distant, " if (vocal_lvl or 0) < -10 else ""}pads swell]', '<hook line A>', '<hook line B>', '<hook line C>', '<hook line A again>', '']
    if vocal_share is not None and vocal_share < 0.85:
        L += ['[Instrumental | vocal out, lead melody carries, groove continues]', '']
    if bass_breaks >= 2:
        L += ['[Break | bass and pad only, no drums, whispered vocal]', '<bridge line>', '<bridge line>', '']
    L += ['[Final Chorus | full groove, soft doubled vocal, wide pads]', '<hook line A>', '<hook line B>', '<hook line C>', '<hook line A again>', '', '[Outro | drums and bass fade, pad and vocal echo]']

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    md = ['# Generated Suno prompt', '', f'Source: {len(rows)} measured tracks ({a.stemlab}). Every style word maps to a row in the target table.', '',
          '## Style of Music', '```', ', '.join(style), '```', '', '## Exclude styles', '```', ', '.join(exclude), '```', '',
          '## Lyric panel (replace <...> with original lines; keep the tags)', '```', *L, '```', '',
          f'Intro lines: {intro_lines}. In our calibration run one lyric line took about 16 s, so this puts the drums near {intro_lines * 16} s (target {intro_drums:.0f} s; median of all tracks {drums_in:.0f} s). Check and adjust.',
          'Hook rule: a 4-line chorus with one rhyme sound, first person, plain words listeners can quote; first and last line the same.', '',
          '## Settings', 'Weirdness 20-25%, Style influence about 80%, enhance style OFF. Generate 10, keep takes that pass the table, then run check_song.py.', '',
          '## Measured target table', '| Element | Target | Evidence |', '|---|---|---|', *[f'| {e} | {t} | {ev} |' for e, t, ev in table]]
    (out / 'prompt.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    targets = {'bass_on_s': [max(0, (d_lo or 10) - 4), (d_hi or 32) + 4], 'lufs': [round((l_lo or -12) - 0.5, 1), round((l_hi or -8) + 0.5, 1)],
               'duration_s': [int((du_lo or 140) - 10), int((du_hi or 230) + 10)], 'n_drops': [2, 4], 'first_break_s': [40, 140]}
    (out / 'targets.json').write_text(json.dumps(targets, indent=1), encoding='utf-8')
    print('\n'.join(md)); print(f'\nwrote {out}/prompt.md and {out}/targets.json')

if __name__ == '__main__':
    main()
