# Suno prompt v2: intimate female-vocal wave night drive

Built from the measured form of one producer's top tracks, with the lyric order timed so full energy lands at about 0:20, not 1:15.
Lyric lines run about 7 seconds each (two bars). Count lines before the first [Chorus] to place the drop.

## Target timeline (about 3:25)
| Time | Section | Lines | Energy |
|---|---|---|---|
| 0:00 | Hook tease | 1 | vocal and pad only, no bass |
| 0:07 | Verse 1 | 2 | vocal and pad, no bass |
| **0:21** | **Chorus (drop 1)** | 4 + 2 chant | full bass, vocal stays in the drop |
| 1:05 | Break | 3 | bass and drums pulled back, vocal close |
| 1:26 | Chorus (drop 2, longest) | 4 + chant + 4 | full |
| 2:36 | Bridge (mini break) | 2 | whisper, drums out |
| 2:50 | Final chorus | 4 | full, harmonies |
| 3:18 | Outro | 1 | fade to pad |

## Style of Music (paste, keep it short)
```
melodic wave, night drive, airy intimate female vocals, close-mic breathy lead vocal, bittersweet minor key, 136 BPM, deep sub bass, glassy pluck lead, soft pads, vocal-led, clean modern mix
```

## Exclude styles
```
dubstep, vocal chops, rap, autotune, EDM festival, distortion, acoustic guitar, choir, lo-fi hiss
```

## Lyrics (original; short tags only)
```
[Intro]
I'm still driving you home

[Verse 1]
Your jacket's on the dashboard
It still smells like July

[Chorus]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Break]
Your song came on at the bridge
I let it play till it was done
Some nights I tell you how I'm doing

[Chorus]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)
Fine, I say, I'm doing fine
Red light, I look right
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)

[Bridge - whisper]
If the road ever ends at your door
I'll leave the engine running

[Final Chorus]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(home, home)

[Outro]
I'm still driving you home
```
Why this hook: six syllables, ends on an open vowel ("home"), concrete image (an empty passenger seat), and mixed emotions (tender and sad), which is what drives replaying.

## Variant B: tender and shorter (about 2:30)
Modelled on the quietest, shortest top track (99 BPM, major key, about -13.6 LUFS, vocal first, one long drop).
```
tender wave, dreamy night drive, intimate female vocal, close-mic and breathy, 99 BPM, warm major key, soft sub bass, shimmering pads, gentle pluck lead, clean airy mix
```
Use the same lyrics, but cut to: [Intro], [Verse 1], [Chorus], [Break], [Chorus], [Outro].

## Settings
Weirdness 20-25%, Style influence about 80% (less randomness, cleaner result).

## Protocol (do not stop at one generation)
1. Generate 10 versions. Score each 1-5 on: hook memorable within 20 s, vocal intimacy, mix clarity, whether you want to finish it. Delete anything under 4.
2. Run `python scripts/check_song.py song.mp3`. Fix anything marked FIX: if bass arrives after 32 s, delete lyric lines before the first [Chorus].
3. Hook first: if the hook is weak, generate short versions of only [Intro] + [Chorus] until the melody is memorable, then extend from the best one (use Suno's Extend or Replace Section if your plan has them).
4. Seed melody: upload one of `scripts/make_seed_hook.py`'s hooks, or hum your own, as the audio reference. A human-written melody is more distinct than an average AI one and strengthens your copyright position.
5. Fix quality by hand: export stems, keep the vocal, tighten the bass, replace weak drums, high-pass the vocal at about 120 Hz, add a short plate reverb, master near -9.5 LUFS.
6. Hum test: if you cannot hum the hook after two listens, regenerate.
