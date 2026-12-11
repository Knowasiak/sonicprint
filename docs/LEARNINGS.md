# Learnings: making music "in an artist's style" with data and Suno

Written 10 Dec 2026 by SkuixStudios after measuring 51 tracks by one wave producer and building a Suno brief from the result. Policies and tool behaviour change quickly; items marked (verify) came from press or secondary sources.

## 1. The honest headline
- **Audio features did not predict views.** Across 51 tracks, 18 measurements (tempo, key, brightness, spectrum, intro length, vocal presence and more) were tested against views. Only one had a real signal: **louder masters had fewer views** (rho about -0.35, p about 0.01). The rest were noise.
- **Views follow exposure, not just sound.** The producer's biggest hits were remixes of existing vocal songs. A new original song can copy the fingerprint but has to win on its own hook and its own distribution.
- **Nobody can promise "viral".** What the data gives you is a *style fingerprint* (where successful tracks sit) and a *brief*. The hook, release timing and promotion decide the rest.

## 2. What the fingerprint looked like (one wave producer, n = 51)
| Measure | Top 10 by views | Note |
|---|---|---|
| Tempo | median about 129 BPM (136 and 129 most common in the top 20) | tempo is rough; whether the feel is half-time was not measured |
| Key | C# minor most common at the top | 70% of all tracks were minor, so minor alone says nothing |
| Length | about 3 min 20 s | |
| Time to full energy | about 17 s | the #1 track took about 31 s |
| Share of track at full energy | about 50% (the #1 track about a third) | restraint leaves room for the vocal |
| Loudness | median about -9.7 LUFS | louder masters had fewer views |
| Brightness | spectral centroid about 2.0 kHz | |
| Spectrum | bass-heavy | |

## 3. Measurement gotchas (save yourself a day)
- `librosa.beat.beat_track` is coarse. It returns values like 117.5, 129.2, 136.0, 143.6 and often lands on half or double time. Report a folded value (120-180) and the raw one, and treat both as rough.
- `librosa.pyin` for a vocal-register estimate hit its minimum-frequency floor (130 Hz) on many tracks. Do not trust pitch numbers from it on full mixes.
- Key by Krumhansl-Schmuckler on harmonic chroma is decent; keep the confidence score and ignore low-confidence keys.
- Use ffmpeg `ebur128` for LUFS and LRA, not an RMS guess.
- A band-power share over the whole spectrum is dominated by bass. Compare tracks to each other, not to a reference.
- With n = 51 and 18 features, about one feature looks "significant" by chance. Say so in every report.
- Small bug that cost a rerun: `librosa.feature.rms(S=...)` expects a frame length matching the spectrogram. Compute the band envelope directly instead.

## 4. How a Suno brief works
- **Style box:** genre, tempo, key, vocal character, mix character, structure hint. Roughly 600-900 characters. Tempo and key are *soft* hints; Suno follows them loosely.
- **Lyrics box:** write structure tags in square brackets (`[Intro: ...]`, `[Chorus: ...]`) with plain-language arrangement notes. This is how you control energy and vocal closeness.
- **Exclude styles:** name what you do not want (`dubstep, wobble bass, vocal chops`). It matters as much as the style box.
- **Sliders:** Weirdness about 30% and Style influence about 75% kept results on genre.
- **Never name artists.** It risks the prompt being blocked, and imitation of a real artist's voice or tracks is a legal and ethical problem. Describe the *sound* instead.
- Generate 8-10 versions. Pick the one whose hook you can hum after hearing it twice.

## 5. Designing for repeat listening
- Research on replayed songs points to melody, beat and **bittersweet mixed emotions** as the drivers ([University of Michigan](https://src.isr.umich.edu/news/listening-to-the-same-songs-on-a-loop/)). Earworms need some repetition, plus familiarity and recency.
- Practical rules used: a hook of two short lines repeated, simple words, the chorus returns four times, the outro returns to the intro so the track loops without a seam, and the drums thin out in verse 2 so the chorus feels bigger.

## 6. Rights, platforms and money (verify before relying)
- **Suno:** paid plan needed for commercial use; free-plan songs are personal use only. Commercial rights reportedly depend on downloading each song through Suno within the plan allowance (since Sept 2026) (verify). Commercial rights are not copyright ([Suno help](https://help.suno.com/en/articles/2416769)).
- **Copyright:** purely prompted output generally has no human author, so it may not be protectable. Add human work (your own melody, arrangement, mixing, mastering) and keep project files and prompts.
- **Content ID:** needs exclusive rights to everything in the file. Some distributors refuse AI tracks (verify).
- **Distribution:** distributors such as DistroKid accept AI-assisted music with disclosure and full rights; Spotify shows AI disclosures in credits and filters spam ([Spotify](https://newsroom.spotify.com/2025-09-25/spotify-strengthens-ai-protections/)).
- **YouTube:** channels with many near-identical template videos can lose monetization under the inauthentic-content policy. Press reports in Dec 2026 say fully AI-made tracks are being excluded from music subscription revenue (verify).
- Disclose AI use honestly everywhere it is asked.

## 7. Checking whether a channel is AI-made (what you can and cannot prove)
Read-only signs: no artist credits, invented-sounding track titles, no footage credit, very regular output, no AI label. These are **hints, not proof**. You cannot confirm from metadata alone; say "looks like", not "is". Do not accuse people.

## 8. Process lessons
- Look at your own audio before theorising. Local source files plus a catalogue of views were enough for a real analysis in about two minutes of compute.
- Test one track end to end before running the batch; a bug failed all 51 tracks on the first run.
- Report what the data did not show. It is the most useful finding.

## 9. Why the first Suno prompt produced a 5/10 song (and the fix)
- **Full energy arrived at 1:17, not 0:16.** The lyrics had an 8-bar instrumental intro, a 4-line verse and a pre-chorus before the first chorus. Suno follows lyric order literally and a two-bar line takes about 7 s, so the drop landed at about 75 s. **Count lines before the first [Chorus].** Aim for the first drop at 0:15-0:30.
- **Form is a shared template, not the differentiator.** Across 51 tracks, hits and misses had the same form: bass in at about 0:16, 2-3 drops of about 48 s, 2 breaks of about 18 s, first break at about 1:05-1:20. The three biggest tracks began with the vocal at second 0 and no bass for 14-30 s, and kept the vocal in the drops. Copy the template; win on the hook, the vocal and the emotion.
- **Too many tags average out.** A 30-descriptor style box with conflicting words ("restrained drums" and "hard drop") gives a generic mix. Use about 12 priority tags, genre first.
- **Bare tags leave the arrangement undirected; very long ones get sung.** Use directed tags of about 8-14 words: `[Chorus | beat and sub bass hit, crash splash, lead plays the hook, layered vocal]`. Say section | instruments | vocal | energy. If Suno sings a tag, cut it to 4-5 words.
- **Generic lyrics sound like slop.** Use concrete images and one short, repeatable hook line with an open vowel, not "streetlights and rain".
- **Audio fidelity is partly the model.** Expect to regenerate 10 times, extract stems, keep the vocal and rebuild weak drums and bass by hand.
- **Measure outputs.** `scripts/check_song.py` compares a generated track with the template (when bass arrives, drop and break lengths, loudness). It cannot judge whether a hook is good; a human listen decides that.

## 10. Reading a Suno result (what we learned from a real v1 song)
- **The song page shows the style text Suno actually used.** For our first song it was a long rewritten paragraph that repeated our own limiting words ("eight-bar drumless loop intro", "sparse snappy snare and restrained drums") and added things we never asked for ("half-spoken talk-sing", "doubled hooks"). If the stored style text differs from what you pasted, an enhance or auto-expand feature is on. Turn it off.
- **Never put your own brakes in the style box.** Words like "restrained", "sparse", "drumless intro" and "3 minute 20 second" are obeyed literally and make the song timid. Say what you want, not what to hold back.
- **Check the duration.** We asked for 3:20 and got 3:07.6. Length tags do not control length; lyric length does.
- **You cannot analyse a logged-out stream.** Suno's public player muffles the audio after about 10 seconds (`muffleAfter=10` in the segment request) and the CDN file returns 403 without your session. Do not try to get around that. Download your own song from your Suno account (song menu, Download, MP3 or WAV), put it in a folder, then run `python scripts/check_song.py`.

## 11. The lyric panel is where the arrangement lives
- Put the arrangement in the lyric panel, not the style box: where the beat starts, build-up, splash (crash cymbal on the first beat of the drop), build-down, break, an **instrumental hook pass** (the lead plays the chorus melody alone), and a counter-melody in the longest chorus.
- Timing is controlled by counting lines: about 7 s per lyric line, about 4 s for a tag with no lyric. First chorus at about 0:18 means: one intro line, one verse line, one build-up tag.
- Suno treats tags as hints. Obedience is partial. Always check the result with `check_song.py` and by ear.
- Full worked panel: `prompts/wave-vocal-v7.md`.

## 12. Suno cannot read a timing table: write bars into the tags
- (Corrected in section 13: bar counts did not control timing.) Suno only sees the pasted text. Clock times ("0:15") and a table of timings do nothing. What it can use: section order, words in the tag, **bar counts** (`[Intro | 2 bars, ...]`), and the number of lyric lines in a section.
- **Calibration from our first song:** 8 bars intro + 4 verse lines + 2 pre-chorus lines (about 20 bars) put full energy at 1:17, so about 3.85 s per bar, about 7.7 s per two-bar lyric line (a half-time feel). One data point: verify on every result.
- To start the beat at about 15 s, put only about 4 bars before the first chorus and write "beat and bass hit on beat one" in the chorus tag. Put the build-up cue inside the last bar of the verse tag.
- **Segmented build (most reliable):** generate the first section as its own clip, then Extend with the next lyrics. Each segment's length is under your control. Full panel and steps: `prompts/wave-vocal-v7.md`.

## 13. v4 failed twice: EDM vocabulary and wrong timing (reported after listening)
- **Genre words decide the genre.** A prompt full of "build-up, riser, snare roll, reverse cymbal swell, crash splash, drop" with a 136 BPM tempo and no trap words produced house/dubstep/EDM background music. For wave or dark melodic trap use trap words: `trap drums`, `heavy 808 with slides`, `rolling hi-hats`, `ambient pads`, `glassy pluck melody`, `dark melodic trap`. Avoid EDM section words in the lyric panel (use Verse, Chorus, Break, Pre-Chorus, Bridge, Outro and say what the 808, hats and vocal do).
- **Name the offenders in Exclude** (`EDM, house, dubstep, four on the floor, festival drop`), and make sure the positive prompt does not accidentally ask for them. Keep the list short.
- **Timing:** bar counts in tags did nothing. With two lyric lines before the beat the beat arrived at 32 s, so a line is about 16 s in that run. Put one line before the beat for about 15 s, or build in segments with Extend. Treat any line-length figure as one data point and check every result.
- **Drum measurement was inconclusive:** clap/snare about once per 2 beats at the raw tempo, hats about one per beat, but the kick cannot be separated from 808 bass notes by band filtering, so we cannot say half-time vs backbeat. The earlier claim that wave is "felt in half-time" was an assumption, not a measurement.
- **Let audio define the genre:** upload a seed beat (`scripts/make_seed_hook.py outdir 140 --beat`) as the audio reference, so the groove is not left to words.
- Sources for tag vocabulary: community guides recommend 4-15 priority tags, genre first, and pairing an exclusion with a positive replacement; a dark melodic trap example is `Dark melodic trap, reflective late-night mood, gritty lead vocal, ambient pads, strong chorus lift` with `acoustic guitar, EDM drop, comedy vocals` excluded. These are secondary sources written for various Suno versions; test them.

## 14. The genre was wrong, and the soul is in the source vocal
- **Verify the genre first.** The artist's own metadata called the music hardwave / wave / eurobass; we had assumed trap. See `docs/REFERENCE-wave-hardwave.md`. Never write a style box before reading the artist's tags and one reference.
- **Soul comes from the source.** The most famous tracks of the producer we studied were remixes of existing, emotionally loved vocal songs, produced into wave. Asking Suno to invent the emotion and the genre in one pass gives generic results.
- **Two stages:** (A) get a soulful vocal song from Suno in a genre it handles well (intimate dark pop ballad), export the vocal; (B) produce it into wave yourself (reese bass, trap hats, trance-style arp, atmosphere), where you control timing and genre. Full recipe: `prompts/wave-vocal-v7.md`.
- Choral and requiem textures are part of the sound; do not exclude "choir".
- Do not sample other artists' copyrighted vocals; use your own Stage A vocal.

## 15. Stem-level deep dive: what the hits are made of (supersedes earlier guesses)
Method: Demucs stems (vocals, drums, bass, other) of 6 top tracks plus the 2 original songs that were remixed; Essentia tempo/key; pitch tracking on isolated vocal and bass; chord templates; EBU R128 loudness; 3,200+ top comments. Tools: `scripts/stemlab.py`, `scripts/comments.py`.
- **The remix method (2 original/remix pairs):** tempo kept from the source; key moved up about 2 semitones on the biggest hit; original beat removed and the vocal left alone over a pad for about 30 s; vocal pushed 7-9 dB further back (13 dB under the instruments in drops, vs about 5 dB in the originals); bass replaced by a clean sine sub; re-harmonised to a short loop.
- **Bass:** clean, deep sine-like sub on the vocal hits (harmonic ratio 0.005-0.015, about 35-41 Hz), few glides. Not reese, not 808 slides. (Earlier sections guessed reese and 808 slides; both were wrong for the vocal hits.)
- **Drums:** kick about 0.3-0.6 per beat (no four-on-the-floor), eighth-note hats, hi-hat rolls almost absent (0-12%), drums silent 25-45% of the song. (Earlier "rolling hi-hats" was wrong.)
- **Vocal:** low-mid register (median about A3-B3), narrow range, soft, far back in the mix.
- **Atmosphere:** pads/leads active 87-99% of the time. **Harmony:** short loops, often a minor/major tonic flip.
- **Listeners:** comment likes go to sad/emotional (about 30%) and night-driving (about 28%) comments; the most-liked comments quote the chorus or thank the sampled artist; quoted timestamps fall on switches (vocal-alone moment before a drop, vocal leaving for an instrumental drop, bass-only breaks).
- **Why it spread:** familiar source songs (one original had 44.9M views on its own), tracks premiered as unreleased "ID"s inside long night-drive mixes with fans asked which to release, and a consistent series with night-drive visuals.
- **Not measurable reliably:** kick vs snare placement on the drum stem; hook repeat counts over short chord loops. Do not claim these.
- Recipe: `prompts/wave-vocal-v7.md`.
