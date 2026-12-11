# Musiclysis blueprint

The exact procedure that produced a working one-pass Suno prompt in the style of a favourite artist's hits. Ten steps, each with the tool to run and what to keep.

## 1. Pick the reference tracks
- Choose ONE artist and their 6-10 most-viewed tracks. Write down each track's ID and view count.
- Get audio you are allowed to analyse (purchases, the artist's own download store, files you already own). Never publish the audio.
- If a hit is a remix, also get the original song it remixes. The difference between the two is the artist's method.

## 2. Verify the genre (do not guess)
- Read the artist's own tags and genre fields: `yt-dlp --skip-download --dump-json URL` (fields `tags`, `genre`, `description`), plus their Bandcamp/SoundCloud genre.
- Read one encyclopedia entry and one press piece about the genre.
- Write the genre words down with their sources. These become `--genre` in step 8.

## 3. Whole-track fingerprint
`python scripts/fingerprint.py ./audio --views views.csv`
- Medians of tempo, key, loudness, spectrum, intro length and energy share, plus which of them relate to views.
- Expect most features NOT to predict views. Use this step for the fingerprint, not for "hit formulas".

## 4. Separate the stems
`python -m demucs -n htdemucs -o stems ./audio/*`
- Vocals, drums, bass and other (pads, leads) for every track.

## 5. Measure every stem
`python scripts/stemlab.py stems/htdemucs ./audio/*`  → `stemlab.json`
Read, per track: when the vocal, drums and bass enter; how much of the song each plays; vocal level against the instruments; vocal pitch range; bass harmonics (sine sub vs reese) and glides; kick density and hi-hat roll share; chord loop; loudness; length.

## 6. Original vs remix (when the hits are remixes)
Run step 5 on the originals too and compare: tempo kept or changed, key shift, vocal level, intro, bass, chords. Write the transformation as a list.

## 7. Listen to the listeners
`yt-dlp --skip-download --write-info-json --write-comments --extractor-args "youtube:max_comments=400,all,0,0;comment_sort=top" -o "%(id)s" URL...`
`python scripts/comments.py *.info.json`
- Mood words that collect the most likes become `--mood` in step 8.
- Quoted timestamps show which moments people love (usually switches: the vocal-alone moment before a drop, the drop where the vocal leaves).
- Note what the top comments quote (lyrics, samples): it tells you how the chorus must work.

## 8. Generate the prompt
`python scripts/make_prompt.py stemlab.json --genre "<step 2>" --mood "<step 7>" --vocal "<voice you want>" --anchor <most-viewed track id> --out prompt`
- Writes `prompt/prompt.md` (Style, Exclude, directed lyric panel, settings, measured target table) and `prompt/targets.json`.
- Every style word maps to a measured row. The lyric panel tags say what the vocal, bass, drums and pads do in each section.
- Fill the lyric panel with ORIGINAL lines. Chorus rule: 4 lines, one rhyme sound, first person, plain words people can quote, first and last line the same.

## 9. Generate and check
- Suno: paste Style, Exclude and the lyric panel. Weirdness 20-25%, Style influence about 80%, any "enhance style" option OFF. Generate 10.
- Open the song page and confirm the stored style text is what you pasted.
- Listen to the first 45 s of each take: discard anything that drifts into a genre you excluded.
- Download your best takes from your own account and run `python scripts/check_song.py take.mp3 --targets prompt/targets.json`.
- Timing is set by the number of lyric lines before the first drum tag (about 16 s per line in our run). Add or remove intro lines to move the drums.

## 10. Release the way the reference does
If the artist premieres unreleased tracks inside long mixes and asks fans which to release, do the same with your originals, then release the most requested as singles.

## Rules that decided success
- Genre words decide the genre. EDM section words (build-up, riser, snare roll, crash, drop) turn any song into EDM; describe what the instruments do instead.
- Describe measured traits positively in Style; put the drift genres and the opposite traits in Exclude.
- Never put brakes like "restrained", "sparse intro", "8 bars" or a length in minutes in the Style box; Suno obeys them literally. Bar counts did not control timing; line counts did.
- Never name the artist, use their lyrics or imitate their voice. Copy the measured method, not the songs.
- Generic genre definitions can be wrong for one artist's hits (ours said "reese bass"; the measured hits used a clean sine sub). Trust the stems.
- Report what could not be measured (kick vs snare placement, hook repeat counts) instead of guessing.
- Disclose AI use where platforms ask; add your own human work if you need copyright protection.
