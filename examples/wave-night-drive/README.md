# Example: wave night-drive, female vocal (confirmed working)

Reference: the 6 most-viewed tracks of one wave producer (2.3M-37M views each) and the 2 original songs behind his two biggest vocal remixes. In December 2026 the one-pass prompt below produced a song the channel owner rated good, after five earlier prompt versions failed.

## Verified genre
The artist's own upload tags: hardwave 16, wave 12, eurobass 5 (trap only 6). Encyclopedia: wave is atmospheric, melodic bass music; hardwave adds trance and hardstyle elements.

## Measured targets (from `stemlab.py`, medians across the 6 hits)
| Element | Target | Evidence |
|---|---|---|
| Intro | vocal over pad, no drums, no bass | vocal enters 0-16 s; drums 14-32 s (the biggest track: 30 s) |
| Bass | clean, deep, sine-like sub, long notes | harmonics ratio 0.005-0.015 on the vocal hits (sine 0.00, reese about 0.30); glides 1-5% |
| Drums | sparse, no four-on-the-floor | kick 0.3-0.6 per beat; drums silent 25-45% of the song |
| Hi-hats | soft, about eighth notes, no rolls | roll share 0-12% |
| Vocal | far behind the music, with reverb | 13-22 dB under the instruments in drops (the originals: about 5 dB) |
| Atmosphere | pads/leads never stop | active 87-99% of the time |
| Harmony | short loop, minor/major tonic flip | seen on several hits (e.g. C#m to C#) |
| Key / tempo | C# minor, 130 BPM | the two biggest tracks are in C# minor; tempo kept from the source song |
| Loudness / length | about -10 LUFS; 2:12-3:52 | |

## Listener evidence (3,200+ top comments)
About 30% of comment likes go to sad or emotional comments and about 28% to driving alone at night. The most-liked comments quote the chorus or thank the sampled artist. Quoted timestamps fall on switches (vocal-alone moment before a drop, the vocal leaving for an instrumental drop).

## The prompt that worked
Style of Music:
```
atmospheric wave, emotional night drive, 130 BPM, sparse slow groove, deep clean sub bass, soft hi-hats, lush ambient pads throughout, distant reverb-soaked airy female vocal low in the mix, C# minor, bittersweet minor-to-major chords, melancholic, cinematic
```
Exclude styles:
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
Settings: Weirdness 20-25%, Style influence about 80%, enhance style OFF.

`make_prompt.py` regenerates this Style and Exclude from the measurements:
`python scripts/make_prompt.py stemlab.json --genre "atmospheric wave" --mood "emotional night drive, melancholic, cinematic" --vocal "airy female vocal" --anchor <most-viewed id>`
