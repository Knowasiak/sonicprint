# SonicPrint

**Decode an artist's sonic fingerprint, then brief an AI music tool to make something original in the same lane.**

SonicPrint measures a folder of tracks (tempo, key, loudness, spectrum, energy shape), checks what relates to view counts, and turns the result into a Suno prompt, lyrics structure and release checklist. It ships as a command-line script and as a Claude skill.

> **Honest result from the first run:** across 51 tracks, almost nothing in the audio predicted views (only "louder masters had fewer views" was meaningful). SonicPrint gives you a measured *style fingerprint* and a clean *brief*. It does not make a song go viral. Read [docs/LEARNINGS.md](docs/LEARNINGS.md).

## Quick start
```bash
git clone https://github.com/Knowasiak/sonicprint && cd sonicprint
pip install -r requirements.txt      # needs ffmpeg installed too
python scripts/sonicprint.py ./audio --views views.csv
```
`views.csv`:
```csv
file,views
track-one.mp3,1200000
track-two.mp3,310000
```
Outputs `sonicprint-out/features.csv`, `summary.json` and `report.md`.

## What's inside
| Path | What |
|---|---|
| `scripts/sonicprint.py` | the analyzer |
| `skills/sonicprint/SKILL.md` | Claude skill (copy the folder to `~/.claude/skills/`) |
| `docs/WORKFLOW.md` | the 10-step process |
| `docs/LEARNINGS.md` | findings, measurement gotchas, Suno tips, rights and platform notes |
| `prompts/wave-vocal-v7.md` | recipe built from stem-level measurements (target table, Stage A/B, one-pass option) |
| `scripts/stemlab.py` | stem-level analysis after Demucs separation |
| `scripts/comments.py` | listener comment mining (themes, quoted timestamps, regions) |
| `docs/REFERENCE-wave-hardwave.md` | genre reference with sources (verify genre first) |
| `scripts/check_song.py` | compares a generated song with the template |
| `scripts/make_seed_hook.py` | renders seed hooks, with `--beat` a trap groove, to upload to Suno |

## Rules this project follows
- No artist names in prompts. Describe the sound.
- Never publish the analysed audio; share numbers and methods only.
- Disclose AI use, use a paid Suno plan, and add human work for copyright.
- No promises about virality or income.

## Credit
Created by **[SkuixStudios](https://www.youtube.com/@skuixstudios)**. MIT licensed: keep the copyright notice, and if you build on SonicPrint please credit "SonicPrint by SkuixStudios" with a link to this repo. See [CITATION.cff](CITATION.cff).

Not legal advice. Platform and AI-music rules change quickly; check current terms.
