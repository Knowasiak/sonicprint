# Musiclysis

**One stop to analyse your favourite artist's best songs and turn them into a prompt.**

Musiclysis separates an artist's hit songs into vocals, drums, bass and instruments, measures every part (when each enters, how the bass is built, how far back the vocal sits, how sparse the drums are, the chord loop, loudness), mines what listeners say in the comments, and writes a one-pass Suno prompt where every word maps to a measurement. It ships as command-line scripts and as a Claude skill.

## Pipeline
```
hits + originals ─▶ fingerprint.py ─▶ demucs (stems) ─▶ stemlab.py ─┐
top comments ───────────────────────────────▶ comments.py ──────────┼─▶ make_prompt.py ─▶ Suno ─▶ check_song.py
verified genre (artist tags + references) ──────────────────────────┘
```

## Quick start
```bash
git clone https://github.com/Knowasiak/musiclysis && cd musiclysis
pip install -r requirements.txt            # also needs ffmpeg
python -m demucs -n htdemucs -o stems ./audio/*
python scripts/stemlab.py stems/htdemucs ./audio/*
python scripts/comments.py ./comments/*.info.json
python scripts/make_prompt.py stemlab.json --genre "atmospheric wave" \
    --mood "emotional night drive, melancholic, cinematic" --vocal "airy female vocal" \
    --anchor <most-viewed-track-id> --out prompt
python scripts/check_song.py my_take.mp3 --targets prompt/targets.json
```

## What's inside
| Path | What |
|---|---|
| `BLUEPRINT.md` | the 10-step procedure and the rules that decided success |
| `scripts/fingerprint.py` | whole-track medians (tempo, key, loudness, spectrum, energy) and what relates to views |
| `scripts/stemlab.py` | stem-level measurements after Demucs separation |
| `scripts/comments.py` | listener themes by likes, quoted timestamps, regions |
| `scripts/make_prompt.py` | turns the measurements into Style, Exclude, a directed lyric panel and a target table |
| `scripts/check_song.py` | checks a generated song against the targets |
| `skills/musiclysis/SKILL.md` | Claude skill (copy the folder to `~/.claude/skills/`) |
| `examples/wave-night-drive/` | a worked example whose prompt was confirmed to work |

## Honest limits
- Measurements give you the artist's sound and structure. They do not guarantee views; in our run almost no audio feature predicted view counts. Hooks, release and audience still decide.
- Kick vs snare placement and hook repeat counts are not measured reliably, so they are not reported.
- Use audio you may analyse, never publish it, never name the artist in prompts, and write original lyrics. Disclose AI use where platforms ask.

## Credit
Created by **[SkuixStudios](https://www.youtube.com/@skuixstudios)**. MIT licensed: keep the copyright notice, and please credit "Musiclysis by SkuixStudios" with a link to this repo. See `CITATION.cff`.
