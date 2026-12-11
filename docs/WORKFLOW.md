# SonicPrint workflow (about an hour)

1. **Collect.** 30-60 tracks by one artist as audio files, plus a CSV of public view counts (`file,views`). Use only what you may analyse; never publish the audio.
2. **Measure.** `python scripts/sonicprint.py ./audio --views views.csv`
   - Read `report.md`: fingerprint medians, correlations, top vs bottom tracks.
   - Open `features.csv` for per-track values.
3. **Sanity-check the numbers.** Tempo is rough and may be half or double time. Key has a confidence score. Ignore any single "significant" correlation unless it is strong and repeats.
4. **Write the fingerprint in words.** Tempo band, key leaning, length, time to full energy, loudness, brightness, bass weight, vocal style. Keep only traits that are shared by most top tracks.
5. **Brief Suno.** Fill the three boxes (see `prompts/wave-vocal-v5.md`): short Style (about 12 tags), a directed lyric panel (tags of 8-15 words: section | instruments | vocal | energy) in genre vocabulary, with an Exclude list that names the genres to avoid, Exclude. No artist names. **Time the lyrics:** about 7 s per two-bar line, first [Chorus] by 0:15-0:30.
6. **Design the hook.** Two short lines, repeated. Bittersweet tone. Chorus returns four times. Outro returns to the intro so it loops.
7. **Generate 10 versions.** Score each, delete anything under 4/5, then run `python scripts/check_song.py` on the keepers. Test the top two on a few listeners.
8. **Add human work.** Replace or rewrite the lead, arrange and master. Target about -9 to -10 LUFS (Suno exports run hotter).
9. **Release with care.** Paid Suno plan and download through Suno. Disclose AI use to your distributor and YouTube. Upload private first and check claims.
10. **Learn.** Compare views and retention against your fingerprint, and rerun SonicPrint on your own tracks.
