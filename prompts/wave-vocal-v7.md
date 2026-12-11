# Recipe v7: built from stem-level measurements of the reference hits

Evidence: Demucs stems of 6 top tracks by the studied wave producer plus the 2 original songs he remixed, and 3,200+ listener comments (see docs/LEARNINGS.md section 15). Small sample: strong hints, not laws.

## The measured target (what the song must have)
| Element | Target | Avoid |
|---|---|---|
| Intro | vocal floats over a pad, no drums, no bass, for about 16-30 s | instrumental build-up before the vocal |
| Drums arrive | 14-32 s (the biggest track: 30 s) | a beat in the first seconds |
| Bass | clean, deep, sine-like sub (about 35-41 Hz, C#1-E1), long notes, almost no glides | reese, distorted bass, 808 slides |
| Drums | sparse: kick about every other beat, eighth-note hats, silent for 25-45% of the song | four-on-the-floor, hi-hat rolls, risers, snare rolls |
| Vocal | low-mid register (median about A3-B3), narrow range (about 10-14 semitones), soft, never belted; pitched slightly up for an airy tone; **sits far behind the music (13-22 dB under the instruments in drops)** with reverb | upfront pop vocal, belting, chopped vocals |
| Atmosphere | pads and leads present 90%+ of the song; the bed never stops | silence, dry gaps |
| Harmony | a 2-4 chord minor loop, ideally flipping the tonic between minor and major (e.g. C#m to C#): bittersweet | busy progressions, bright major pop |
| Instrumental drops | in the second half, the vocal leaves and a soft lead carries the hook over sub and drums | vocal on every bar |
| Key / tempo | C# minor; 130 BPM (or about 100 BPM for the tender lane) | |
| Length / loudness | 2:30-3:50; about -10 LUFS | hot masters (-7 and louder had fewer views) |
| Lyrics | a 4-line chorus with one rhyme sound, first person, night, loneliness, losing control or escaping; plain words people can quote | clichés, long verses |

## STAGE A (recommended): make the soul first, in Suno
Style:
```
intimate melancholic ballad, airy breathy female vocal, soft low register, close-mic, C# minor, soft piano and warm pad, very sparse, slow, 65 BPM
```
Exclude:
```
EDM, house, dubstep, rap, autotune, heavy drums, belting
```
Lyrics (original):
```
[Verse | soft low vocal, piano and pad]
Two a.m. and the city's low
Your jacket's still where you let it go

[Chorus | vocal lifts gently, pad swells]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey

[Verse | close whisper, piano]
Radio's playing what we used to play
I turn it up so the quiet stays away

[Chorus | vocal doubled softly]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey

[Bridge | whisper, pad only]
If you call, I won't know what to say
So I just drive, I just drive away

[Final Chorus | soft harmonies]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey
```
Keep the take whose voice moves you in the first 20 s. Export the vocal stem. (65 BPM sits exactly on a 130 BPM grid.)

## STAGE B: the transformation (the producer's measured method, applied to OUR vocal)
1. Keep the vocal's tempo (set the project to 130 BPM). Do not time-stretch.
2. Pitch the vocal up about 1-2 semitones for an airy, brighter tone (he moved one hit from B minor to C# minor).
3. Vocal over pad only for 16-30 s. No drums, no bass.
4. Drums and sub enter together at 14-32 s. Sub: clean sine, about C#1, long notes, sidechained lightly to the kick. Drums: kick about every other beat, snare or clap, eighth-note hats, no rolls.
5. Push the vocal back 7-9 dB from where a pop mix would put it, with a long reverb and slow delay. It should sit 13-22 dB under the instruments in drops.
6. Re-harmonise to a short loop: C#m to F#m (i to iv), with C#m flipping to C# major at phrase ends.
7. Breaks: drums out, vocal plus sub and pad. Later: an instrumental drop where the vocal leaves and a soft lead plays the chorus melody.
8. Keep pads running the whole song. Master about -10 LUFS. Run `python scripts/check_song.py`.

## ONE-PASS Suno alternative (faster, less control)
Style:
```
atmospheric wave, emotional night drive, 130 BPM, sparse slow groove, deep clean sub bass, soft hi-hats, lush ambient pads throughout, distant reverb-soaked airy female vocal low in the mix, C# minor, bittersweet minor-to-major chords, melancholic, cinematic
```
Exclude:
```
EDM, house, dubstep, hi-hat rolls, 808 slides, distorted bass, four on the floor, riser
```
Lyrics:
```
[Intro | distant airy vocal over soft pad, no drums, no bass]
Two a.m. and the city's low
Your jacket's still where you let it go

[Chorus | deep clean sub bass and sparse drums enter, vocal stays far back in reverb]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey

[Instrumental | vocal out, soft lead plays the chorus melody over sub and drums]

[Verse | drums drop out, vocal with sub bass and pad only]
Radio's playing what we used to play
I turn it up so the quiet stays away

[Chorus | sub and sparse drums return, vocal distant, pads swell]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey

[Instrumental | vocal out, lead melody carries, sub and drums continue]

[Break | sub bass and pad only, no drums, whispered vocal]
If you call, I won't know what to say
So I just drive, I just drive away

[Final Chorus | full groove, soft doubled vocal, wide pads]
I keep driving till the sky turns grey
Every exit says you used to stay
I don't call you, but I know the way
I keep driving till the sky turns grey

[Outro | drums and sub fade, pad and vocal echo]
```
Two intro lines put the drums at about 30 s (our measured run: two lines = 32 s), matching the biggest reference. For about 15 s, keep only one intro line.
Settings: Weirdness 20-25%, Style influence about 80%, enhance style OFF. Generate 10 and keep only takes that pass the table above by ear, then `check_song.py`.

## Release like the reference does (the demand loop)
Premiere new originals as unreleased "ID"s inside a longer night-drive mix, ask viewers which ones to finish, and release the most requested as singles with night-drive car footage.
