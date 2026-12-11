# Suno prompt v4: timing written INTO the lyric panel (bars), not in a table

Suno never sees a timeline table or clock times. It sees the pasted text: the order of sections, the tag words, bar counts, and how many lyric lines each section has.
So every tag below carries a bar count, and the line counts match.

## Calibration (from our own first song)
The v1 song had 8 bars of intro + 4 verse lines + 2 pre-chorus lines (about 20 bars) and full energy arrived at 1:17. That is about 3.85 s per bar (a half-time feel around 62-68 BPM). One lyric line is about 2 bars, about 7.7 s.
At that rate: 4 bars = about 15 s, so the beat starts after 4 bars. This is one data point, so verify it on your first result with `scripts/check_song.py` and adjust the bar counts.

## Style of Music (short; no structure words here)
```
melodic wave, night drive, airy intimate female vocals, close-mic breathy lead vocal, bittersweet minor key, 136 BPM, deep sub bass, glassy pluck lead, soft pads, vocal-led, clean modern mix
```

## Exclude styles
```
dubstep, vocal chops, rap, autotune, EDM festival, distortion, acoustic guitar, choir, lo-fi hiss
```

## Lyric panel (paste everything; about 3:25 if each bar is about 3.85 s)
```
[Intro | 2 bars, vocal alone, soft pad, no drums, no bass]
I'm still driving you home

[Verse 1 | 2 bars, whispered vocal, pluck arpeggio, no bass, last bar snare roll riser]
Your jacket still smells like July

[Chorus | 12 bars, beat and bass hit on beat one, crash splash, lead plays hook]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Instrumental Hook | 2 bars, lead plays chorus melody, beat and bass continue, no vocal]

[Build-Down | 1 bar, filter closes, drums and bass fade out]

[Break | 4 bars, intimate close vocal, pad, soft pluck, light kick, no bass]
Your song came on at the bridge
I let it play till it was done

[Build-Up | 2 bars, reverse cymbal swell, snare roll, bass returns on last beat]
Fine, I say, I'm doing fine

[Chorus | 12 bars, full beat and bass, crash splash, lead hook plus counter-melody, harmonies]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Build-Down | 1 bar, drums stop, bass drops out, pad and reverb tail]

[Bridge | 4 bars, whispered vocal alone, pad, no drums]
If the road ever ends at your door
I'll leave the engine running

[Build-Up | 1 bar, kick pulse, riser, snare roll, silence on last beat]
(home... home...)

[Final Chorus | 8 bars, full power, crash splash, lead hook, wide harmonies]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(home, home)

[Outro | 2 bars, beat and bass fade, pad and pluck loop, vocal echo]
I'm still driving you home

[End]
```
Bars: intro 2, verse 2, **beat starts after 4 bars (about 0:15)**, chorus 12, hook 2, build-down 1, break 4, build-up 2, chorus 12, build-down 1, bridge 4, build-up 1, final chorus 8, outro 2 = 53 bars = about 3:24 at 3.85 s per bar.

## Method 2: build it in segments (the reliable way to control timing)
Suno cannot be told "start the beat at 0:15", but it will honor where a clip ends. Build the song in pieces so each piece's length is yours:
1. **Segment 1:** paste the panel only from `[Intro` through `[Build-Down | 1 bar...]` after the Instrumental Hook (about 1:13). Generate 10, keep the one with the best hook and the beat starting about 0:15.
2. **Extend** that song from its end with the lyrics from `[Break` through the second `[Build-Down`. Keep the style box identical.
3. **Extend** again with `[Bridge` through `[End]`.
If your plan has Extend or Replace Section, you can also redo just one weak section without touching the rest.

## Settings
Weirdness 20-25%, Style influence about 80%. Turn any "enhance style" feature off.

## After generating
1. Check the song page: the stored style text should match what you pasted.
2. `python scripts/check_song.py song.mp3`. If the first bass hit is later than about 0:20, remove a bar (or a line) before the first [Chorus]. If it is earlier than 0:12, add one.
3. If Suno sings a tag's words, cut that tag to 4-5 words.
4. Hum test the hook after two listens.
