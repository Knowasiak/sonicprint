---
name: sonicprint
description: Measure an artist's sonic fingerprint from a folder of audio and view counts, then write an original Suno (AI music) brief, lyrics structure and release checklist in the same lane without naming artists. Use when the user wants to make music in a style, wants a Suno prompt from audio data, asks what makes a track repeatable, or asks how to release AI-assisted music.
---

# SonicPrint

Turn "make something like this artist" into measured facts plus an original brief. Be honest that no analysis guarantees views.

## Steps
1. **Get inputs.** Ask for (or find) a folder of audio for ONE artist's tracks you may analyse, and a `file,views` CSV. 30+ tracks is a useful minimum.
2. **Check tools.** `ffmpeg` on PATH and `pip install -r requirements.txt` (numpy, scipy, librosa).
3. **Test on one file first,** then run `python scripts/sonicprint.py <folder> --views views.csv --out sonicprint-out`.
4. **Read `report.md`.** Note medians for tempo (raw and 120-180 fold), key counts, LUFS, length, time to full energy, high-energy share, centroid, band shares. Tempo is rough and often half or double time. Key has a confidence score.
5. **Be honest about statistics.** Many features, small n: expect about 5% of them to look significant by chance. Say which findings are weak. In the reference run, only louder masters correlating with fewer views was meaningful; the rest was noise.
6. **Write the fingerprint in words,** keeping only traits shared by most top tracks.
7. **Write the Suno brief** (see `prompts/wave-vocal-v5.md`). Time the lyrics: a two-bar line is about 7 s, and the first [Chorus] must arrive by 0:15-0:30. Put the arrangement in the lyric panel with directed tags of 8-15 words (section | instruments | vocal | energy). Use genre vocabulary for the lane (for wave: trap drums, 808 with slides, rolling hi-hats, ambient pads) and NEVER EDM section words (build-up, riser, snare roll, crash splash, drop). Suno cannot read clock times; put one lyric line before the first beat for about 15 s and verify, and keep the style box to about 12 tags:
   - Style of Music: genre, tempo as a soft hint, key as a soft hint, vocal character, mix character, structure hint.
   - Lyrics: original words with bracketed structure tags for energy and vocal closeness.
   - Exclude styles: what to avoid.
   - Settings: Weirdness about 30%, Style influence about 75%, generate 8-10 versions.
8. **Read the result page, then check the file.** Compare the style text Suno stored with what you pasted (an auto-expand feature rewrites it), and confirm the duration. Logged-out playback is muffled and the CDN blocks direct download, so use the user's own download (song menu, Download) and then: `python scripts/check_song.py song.mp3`. Fix anything marked FIX (usually the drop arriving late). Only a human listen judges the hook.
9. **Hook design:** two short lines, repeated; bittersweet tone; chorus returns four times; outro returns to the intro so it loops.
10. **Release checklist:** paid Suno plan, download through Suno, add human work for copyright, master to about -9 to -10 LUFS, disclose AI use to the distributor and YouTube, upload private first.

## Hard rules
- Genre words decide the genre: EDM vocabulary in a prompt (build-up, riser, snare roll, crash splash, drop) turns a wave/trap song into EDM. Use the lane's own vocabulary and name the genres to avoid in Exclude.
- When words drift, give Suno audio: upload a seed beat (`scripts/make_seed_hook.py outdir 140 --beat`) as the reference.
- Never bypass a site's access controls (403s, muffled previews, spoofed headers) to fetch audio. Ask the user to download their own file.
- Never put limiting words in the style box ("restrained", "sparse", "drumless intro", a length in minutes). Suno obeys them literally.
- Never put artist names, lyrics, or voice imitation in the prompt. Describe the sound instead.
- Never share or publish the analysed audio. Share only numbers and methods.
- Never promise viral results or income. Say what the data did and did not show.
- Policies on AI music (Suno terms, YouTube, Spotify, Content ID) change; verify current terms and say when a claim came from press rather than primary text.
- Do not claim a track or channel "is AI" from metadata alone; say "looks like" and list the signs.

## References in this repo
`docs/WORKFLOW.md` (steps), `docs/LEARNINGS.md` (findings, gotchas, rights), `prompts/wave-vocal-v5.md` (worked example), `scripts/check_song.py`, `scripts/make_seed_hook.py`.
