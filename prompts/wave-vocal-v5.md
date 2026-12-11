# Suno prompt v5: wave / dark melodic trap lane (not EDM)

What went wrong in v1-v4 (both reported by the channel owner after listening):
- v4 sounded like house / dubstep / EDM background music. Cause: **EDM vocabulary in the prompt** ("build-up", "riser", "snare roll", "reverse cymbal swell", "crash splash", "beat and bass hit on beat one", plus a house-range tempo with no trap words). Suno obeyed.
- The beat started at 32 s, not 15 s. Cause: two lyric lines before the beat came out at about 16 s per line. Bar counts in tags did not control timing.
So v5: trap and wave words only, an Exclude list that names the offenders, and **one lyric line before the beat**.

## Style of Music: Option A (dark melodic trap lane, try this first)
```
dark melodic trap, wave, late-night driving mood, airy intimate female vocal, close-mic breathy, heavy 808 with slides, trap drums, rolling hi-hats, ambient pads, glassy pluck melody, minor key, 140 BPM, strong chorus lift
```
## Style of Music: Option B (phonk-leaning lane)
```
slow phonk, wave, dark night drive, airy intimate female vocal, close-mic breathy, heavy 808 with slides, sparse trap drums, ambient pads, glassy pluck melody, minor key, 140 BPM
```
Run 4 generations of each and keep the lane that stays out of EDM.

## Exclude styles (short and specific)
```
EDM, house, dubstep, four on the floor, festival drop, vocal chops
```
(Option B: add `cowbell`.)

## Lyric panel (paste everything)
Rules baked in: no build-up/riser/snare-roll words; the beat enters after **one** lyric line; each tag says what the 808, hats, vocal and melody do.
```
[Intro | one line, vocal alone, soft pad, no drums, no bass]
I'm still driving you home

[Verse 1 | 808 bass and trap drums enter on the first word, whispered vocal, pluck melody]
Your jacket still smells like July
Four red lights and I look right

[Chorus | 808 slides, rolling hi-hats, vocal lifts and layers, pluck doubles the hook]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Instrumental | pluck plays the chorus melody, 808 and hats continue, no vocal]

[Break | drums and 808 drop out, close vocal, pad only]
Your song came on at the bridge
I let it play till it was done

[Pre-Chorus | hi-hats roll in, 808 swells, vocal doubles]
Fine, I say, I'm doing fine

[Chorus | 808 slides, rolling hi-hats, harmonies, pluck hook plus counter-melody]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Bridge | whispered vocal alone, pad, no drums]
If the road ever ends at your door
I'll leave the engine running

[Final Chorus | 808 and trap drums at full level, wide harmonies]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(home, home)

[Outro | drums and 808 fade, pad and pluck loop, vocal echo]
I'm still driving you home

[End]
```
No bar counts: they did not control timing.

## Make the audio define the genre (strongest fix)
Words drifted into EDM, so give Suno a groove to build on:
1. `python scripts/make_seed_hook.py ./seeds 140 --beat` renders three 30-second seed loops (trap kick, snare on beat 3, rolling hats, 808 with slides, pad and a hook melody). They are simple synthesised loops, so judge them by ear. Or upload any wave/trap beat you made or licensed.
2. In Suno, upload the seed as the audio reference (Upload audio / Cover) with the Style, Exclude and lyrics above.
3. The beat enters after the first lyric line if the reference loop starts with the groove. If you want it later, start the reference with the pad.

## If the beat still arrives late or early
Timing is set by how many lines come before the first beat tag. One line was the fix after two lines came out at 32 s. Build in segments if needed: generate through the first chorus, then use Extend for the break and second chorus.

## Settings
Weirdness 20-25%, Style influence about 80%. Turn any "enhance style" feature off.

## After generating
1. The song page's stored style text should match what you pasted.
2. Listen to the first 45 s. Four-on-the-floor kick, a riser, or a snare roll means EDM: discard it.
3. `python scripts/check_song.py song.mp3`.
4. Hum test the hook.
