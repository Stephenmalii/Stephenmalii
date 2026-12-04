# Agent 10 - SFX Transitions/Cinematic ("13 - Sound Effects")

Assigned 7 SFX types. 2-3 variations requested each. All 7 found. 24 files downloaded into `downloads/`, all verified with ffprobe and larger than 10 KB.

| Item | Files (duration) | Class |
|---|---|---|
| Camera shutter | Mixkit Shutter Click (0.35 s), Nikon DSLR Shutter (0.4 s), Digital Shutter (1.5 s) | A |
| Violin screech | Creepy Psycho Violin, amir2mi CC0 (5.2 s); Frantic Violin Screech, devilfish101 (8.2 s); Short Scary Violins Stab, Victor_Natas (4.5 s) | A, B, B |
| Deep whoosh | Mixkit Cinematic Deep Impact (4.1 s); Kinoton Deep Whoosh 1 (3.2 s); moogy73 Low Woosh 04 (3.8 s) | A |
| Glitch | Mixkit Intro Text Glitch (4.6 s), Digital Glitch Break (1.1 s), Short Glitch (0.8 s) | A |
| Pop / click | Mixkit Hard Pop Click (1.2 s), Long Pop (0.5 s), Classic Click (0.3 s) | A |
| Typing, short | ristooooo1 (3.7 s, two ~0.4 s gaps), Psykophobia tapping (4.2 s, soft), Mixkit continuous (3.9 s, no gaps) | A |
| Typing, medium | Mixkit laptop (10.5 s, steady), Mixkit laptop (19.6 s, continuous; best pick), bwarpus99 (19.2 s, continuous) | A |
| Riser | Mixkit Cinematic Synth Riser (9.3 s), Short Cinematic Trailer Riser (2.6 s), xkeril Bright Riser (12.2 s) | A |

Typing pauses were measured with ffmpeg silencedetect (-30/-40 dB). None of the titles mention a bell, but nobody listened to the files by ear. Audition the clips before final use.

## Attribution needed (class B, CC BY 4.0)
- "Frantic violin screech" by devilfish101 (https://freesound.org/people/devilfish101/sounds/237282/), licensed under CC BY 4.0
- "Short scary violins.wav" by Victor_Natas (https://freesound.org/people/Victor_Natas/sounds/554754/), licensed under CC BY 4.0

## Notes
- Mixkit files use the Mixkit Sound Effects Free License (commercial use OK, no attribution needed). The official download links are WAV, except item 1143, which is MP3. They were kept as WAV and not transcoded.
- Six CC0 files were reused from `audio-tools-installer/sfx-library-starter`. Their licences were checked again on the Freesound pages today.
- Freesound files are the public HQ MP3 previews. Freesound needs a login to download the originals, so the originals were not used.
- Errors: Mixkit 1143 `.wav` returned 403; the modal URL (`.mp3`) was used instead. The Openverse API returned a Cloudflare challenge with a browser user agent, and 429 with the helper's user agent, so it was skipped. Searching freesound.org directly worked.
- Sites used: mixkit.co / assets.mixkit.co, freesound.org (search pages, licence pages, cdn previews), and the local starter library.
