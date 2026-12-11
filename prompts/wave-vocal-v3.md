# Suno prompt v3: directed lyric panel (intimate female-vocal wave night drive)

The lyric panel carries the arrangement. Each bracket tag says: section | instruments | vocal | energy, in about 8-14 words.
Lyric lines are plain text. Backing vocals and ad-libs go in (parentheses).
Timing: one lyric line is about 7 seconds; a tag with no lyric is about 4 seconds. Control timing by counting lines.

## Target timeline (about 3:25)
| Time | Section | What the listener hears |
|---|---|---|
| 0:00 | Intro | vocal alone with the hook line, soft pad, no drums, no bass |
| 0:07 | Verse 1 | whispered vocal, pluck arpeggio, still no bass |
| 0:14 | Build-Up | snare roll, riser, filter opening |
| **0:18** | **Chorus 1 (beat starts)** | kick and sub bass hit with a crash splash, lead plays the hook, layered vocal |
| 1:00 | Instrumental Hook | lead plays the chorus melody alone over the beat (the earworm pass) |
| 1:07 | Build-Down | filter closes, drums and bass fall away |
| 1:11 | Break | intimate vocal, pad, light kick, no bass |
| 1:25 | Build-Up | reverse cymbal swell, snare roll, bass returns on the last beat |
| 1:32 | Chorus 2 (longest) | full beat, hook lead plus a counter-melody, vocal harmonies |
| 2:28 | Build-Down | drums and bass drop out |
| 2:32 | Bridge | whispered vocal alone, pad, no drums |
| 2:46 | Build-Up | kick pulse, riser, silence on the last beat |
| 2:50 | Final Chorus | full power, wide harmonies |
| 3:18 | Outro | beat fades, pad and pluck loop, vocal echo |

## Style of Music (short; structure lives in the lyric panel, so do not repeat it here)
```
melodic wave, night drive, airy intimate female vocals, close-mic breathy lead vocal, bittersweet minor key, 136 BPM, deep sub bass, glassy pluck lead, soft pads, vocal-led, clean modern mix
```

## Exclude styles
```
dubstep, vocal chops, rap, autotune, EDM festival, distortion, acoustic guitar, choir, lo-fi hiss
```

## Lyric panel (paste everything)
```
[Intro | vocal alone, soft pad, no drums, no bass, intimate]
I'm still driving you home

[Verse 1 | whispered close-mic vocal, pad, pluck arpeggio, no bass]
Your jacket still smells like July

[Build-Up | snare roll, rising riser, filter opening, vocal ooh]
(oh... oh...)

[Chorus | beat and sub bass hit, crash splash, lead plays the hook, layered vocal]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Instrumental Hook | lead plays the chorus melody, beat and bass continue, no vocal]

[Build-Down | filter closes, drums and bass fade out, pad only]

[Break | intimate close vocal, pad, soft pluck, light kick, no bass]
Your song came on at the bridge
I let it play till it was done

[Build-Up | reverse cymbal swell, snare roll, bass returns on last beat]
Fine, I say, I'm doing fine

[Chorus | full beat and bass, crash splash, lead hook plus counter-melody, harmonies]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)
I'm still driving you home
(home, home)

[Build-Down | drums stop, bass drops out, pad and reverb tail]

[Bridge | whispered vocal alone, pad, reverb tail, no drums]
If the road ever ends at your door
I'll leave the engine running

[Build-Up | kick pulse, riser, snare roll, silence on last beat]
(home... home...)

[Final Chorus | full power, crash splash, lead hook, wide harmonies, full bass]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(home, home)

[Outro | beat and bass fade, pad and pluck loop, vocal echo]
I'm still driving you home

[End]
```

## Variant B: bass intro (for taste; the measured hits were vocal-first with no bass for 14-30 s)
Replace the first three sections with:
```
[Intro | filtered sub bass, soft kick from first beat, pad, no vocal, four bars]

[Verse 1 | whispered close vocal enters, pluck arpeggio, filtered bass]
I'm still driving you home
Your jacket still smells like July

[Build-Up | filter opening, snare roll, riser, vocal ooh]
(oh... oh...)
```
The first [Chorus] then arrives at about 0:25 instead of 0:18.

## Settings
Weirdness 20-25%, Style influence about 80%. Turn any "enhance style" feature off.

## How to use it
1. Paste the style, exclude and the whole lyric panel exactly. Check the song page afterwards: the stored style text should match what you pasted.
2. Generate 10 versions. Score each 1-5 (hook within 20 s, vocal intimacy, mix clarity, "I want to finish it"). Delete anything under 4.
3. Run `python scripts/check_song.py song.mp3` on the keepers.
4. If Suno **sings a bracket's words**, cut that tag to 4-5 words. If it **ignores a section**, move the instruction into the style box once, as a short phrase.
5. If the drop is late, delete lyric lines before the first [Chorus]. If it is early, add one.
6. Hum test: if you cannot hum the hook after two listens, regenerate. Seed the melody with one of the hooks from `scripts/make_seed_hook.py`, or hum your own.
