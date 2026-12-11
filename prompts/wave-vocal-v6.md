# Prompt v6: two stages (soulful vocal source, then wave production)

Why v1-v5 failed: they asked Suno to invent the emotion AND the wave genre in one pass, with the wrong genre words (EDM words in v1-v4, plain "dark melodic trap" in v5). Wave and hardwave are defined as: atmospheric melodies, heavy reese bass, trap-style drums with fast hi-hats, arpeggiators, reverb-and-delay vocals; hardwave adds trance and hardstyle elements. The best-known tracks of the producer we studied were remixes of existing, emotionally loved vocal songs. So we copy the method: make the soulful song first, then produce it into wave.

## STAGE A: soulful vocal source (Suno is strong at this)
Style of Music:
```
intimate dark pop ballad, breathy airy female vocal, close-mic, melancholic minor key, soft piano, ambient pad, sparse soft drums, cinematic, emotional, slow, 70 BPM
```
Exclude styles:
```
EDM, house, dubstep, rap, autotune, heavy drums, festival
```
Lyrics:
```
[Verse 1 | whispered vocal, soft piano, pad]
Your jacket still smells like July
Four red lights and I look right

[Chorus | vocal lifts, pad swells, soft drums enter]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)
Past your street, I don't slow
(driving you home)

[Verse 2 | close vocal, piano]
Your song came on at the bridge
I let it play till it was done
Fine, I say, I'm doing fine

[Chorus | vocal lifts, strings and pad swell]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(oh-oh, oh-oh)

[Bridge | whispered vocal alone, pad]
If the road ever ends at your door
I'll leave the engine running

[Final Chorus | full voice, harmonies, strings and pad]
I'm still driving you home
Empty seat, radio low
I'm still driving you home
(home, home)

[Outro | piano and pad, vocal echo]
```
Generate 10. Keep the one where the vocal makes you feel something in the first 20 s. That vocal is the "soul". Export stems (vocal and instrumental) from your Suno account.

## STAGE B: produce it into wave (you control timing and genre)
Option 1, in a DAW or with our Python tools:
1. Import the vocal stem. Detect its tempo and key. Set the project to about 140 BPM (or half of the vocal tempo) and time-stretch lightly if needed.
2. Vocal first: the vocal plays from second 0 over a pad with no bass. Bring the full bass and drums in at 0:14-0:30.
3. Drums: punchy kick, trap-style snare or clap, fast hi-hat rolls (wave's signature). No four-on-the-floor.
4. Bass: heavy sub with a filtered reese layer, sidechained to the kick.
5. Melody: a trance-style arpeggio and one euphoric melodic lead that doubles the vocal hook; ambient pads; an ethereal choir texture in breaks.
6. Vocal treatment: reverb and delay throws on phrase ends. Chop a few phrases in the drop (wave tradition) but keep the main hook intact.
7. Form: 2-3 drops of about 45 s, 2 short breaks of about 18 s, 3-4 minutes total. Master near -9.5 LUFS.
8. Run `python scripts/check_song.py`.

Option 2, Suno instrumental bed (to build on, not the final song). Instrumental ON:
```
wave, hardwave, atmospheric melodic bass music, reese bass, heavy sub bass, punchy kick, trap hi-hats, trance-style arpeggio, euphoric melodic lead, ambient pads, ethereal choir, minor key, 140 BPM, instrumental
```
Exclude:
```
dubstep, wobble bass, house, big room, festival drop, vocals
```
Lyrics box (tags only):
```
[Intro | pad, arpeggio, no drums, no bass]
[Main Theme | reese bass, punchy kick, trap hi-hats, arpeggio and lead play the melody]
[Break | drums and bass drop out, pad and choir]
[Main Theme | full bass and drums, lead plus counter-melody]
[Outro | drums and bass fade, pad and arpeggio loop]
```
Weirdness 20-25%, Style influence about 80%, enhance style OFF. Mix the Stage A vocal over the best bed in your DAW.

## Never
Sample or upload other artists' copyrighted vocals or tracks as references. Use only your own Stage A vocal and licensed material.
