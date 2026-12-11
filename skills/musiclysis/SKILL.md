---
name: musiclysis
description: Analyse a favourite artist's best songs (stems, structure, sound, listener comments) and turn the measurements into a one-pass Suno prompt with original lyrics. Use when the user wants music "like" an artist, a Suno prompt grounded in data, or to know what makes an artist's hits work.
---

# Musiclysis

Follow `BLUEPRINT.md` in order. Summary:
1. Pick 6-10 most-viewed tracks of ONE artist (IDs, views), plus the originals of any remixes. Use audio the user may analyse; never publish it.
2. Verify the genre from the artist's own tags, an encyclopedia entry and a press piece. Never assume it from the sound.
3. `scripts/fingerprint.py` for whole-track medians (expect little to predict views).
4. `python -m demucs -n htdemucs -o stems <files>`.
5. `scripts/stemlab.py stems/htdemucs <files>` and read every row.
6. Compare remixes with their originals; write the transformation.
7. `scripts/comments.py` on top comments: mood words by likes, quoted moments, what gets quoted.
8. `scripts/make_prompt.py stemlab.json --genre ... --mood ... --vocal ... --anchor <top id>`; write ORIGINAL lyrics into the panel (4-line chorus, one rhyme sound, first and last line the same).
9. Suno: Weirdness 20-25%, Style influence about 80%, enhance OFF, 10 takes; confirm the stored style text; discard takes that drift; `scripts/check_song.py take.mp3 --targets prompt/targets.json`.
10. Optional: premiere originals inside mixes, release the most requested.

## Hard rules
- No EDM section words (build-up, riser, snare roll, crash, drop); describe what instruments do.
- No brakes or lengths in the Style box; timing comes from the number of lyric lines before the first drum tag.
- Never name the artist, reuse their lyrics or imitate their voice.
- Never bypass a site's access controls to fetch audio; ask for the user's own download.
- Say what could not be measured. Never promise views or virality.
- Worked example: `examples/wave-night-drive/README.md`.
