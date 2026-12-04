# Shared source notes (coordinator-maintained; agents append discoveries under "Agent discoveries")

Network test from this container, 2026-12-04:
| Site | Status | Notes |
|---|---|---|
| incompetech.com | OK | Kevin MacLeod. Track MP3s: https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Title>.mp3 . Licence CC BY 4.0 (attribution required, commercial OK). |
| freesound.org / cdn.freesound.org | OK | Original downloads need login: DO NOT log in. Public HQ MP3 previews at cdn.freesound.org/previews/... are what Openverse links to. Check each sound's licence (CC0 / CC BY / CC BY-NC). BY-NC = NOT commercial. |
| api.openverse.org | OK | JSON API indexing Freesound, ccMixter, Jamendo, Wikimedia. `https://api.openverse.org/v1/audio/?q=...&license_type=commercial&page_size=20` . Rate limited, keep calls modest. Helper: audio-tools-installer/openverse-audio/openverse_sfx.py |
| mixkit.co / assets.mixkit.co | OK | Mixkit Free License (SFX) / Mixkit Stock Music Free License: commercial OK, no attribution. Verify per item. |
| freemusicarchive.org | OK | Check per-track licence; many are BY-NC (not commercial). |
| archive.org | OK | Only public-domain or CC items whose licence is stated on the item page. Never fan uploads of commercial songs. |
| www.bensound.com | OK | Free tier requires attribution and has conditions; record exact terms. |
| ccmixter.org | allowed | check per track |
| upload.wikimedia.org | rate limited (429) | retry slowly; one request at a time |
| pixabay.com, zapsplat.com, musopen.org | 403 bot protection | SKIP (treated like CAPTCHA) |
| jamendo, uppbeat, youtube audio library | blocked | SKIP |

## Agent discoveries
- mixkit.co: Stock Music licence text is at https://mixkit.co/license/modal/musicFree/ (commercial OK, no attribution; NOT for TV/radio, video games, CDs/DVDs; no remixing into music-only tracks). Track metadata is in JSON-LD on tag pages e.g. /free-stock-music/tag/christmas/ (Agent 08)
- api.openverse.org returned a Cloudflare "Just a moment" challenge at ~17:40 on 2026-12-04 (Agent 08) - treat as blocked if it persists
- [Agent 03] incompetech.com/music/royalty-free/pieces.json = full catalogue metadata (instruments, bpm, feel, description) - great for mood-matching alternatives. Openverse API returned non-JSON at ~17:35 (rate limit?).
- incompetech full catalogue JSON: https://incompetech.com/music/royalty-free/pieces.json (title, filename, isrc, bpm, feel, instruments); track page = index.html?isrc=<ISRC>. Scheming Weasel exists only as "Scheming Weasel faster.mp3"/"slower.mp3". (Agent 02)
- (Agent 05) Mixkit Stock Music Free License full text: https://mixkit.co/license/modal/musicFree/ (social media/YouTube/ads OK, no attribution; NOT allowed: CD/DVD, TV/radio broadcast, video games, remix into music-only track). Genre pages embed JSON-LD with name/artist/mp3 url (e.g. /free-stock-music/tag/indie/). incompetech full catalogue JSON: https://incompetech.com/music/royalty-free/pieces.json
- [Agent 06] incompetech gentle/calm picks that exist at mp3-royaltyfree/: Touching Moments Two - Higher, Inspired, Gymnopedie No 1, Wallpaper, Dreamer, Chill Wave, Laid Back Guitars, Easy Lemon, Lobby Time, Healing, Night Vigil, Somewhere Sunny (Memories/Reflections/Pensive = 404)
- Agent 07: mixkit.co listing pages embed JSON-LD MusicRecording entries (name, byArtist, duration, assets.mixkit.co mp3 url, license musicFree), easy to parse with regex; e.g. /free-stock-music/tag/trap/, /mood/dreamy/, /tag/summer/
- (Agent 04) Mixkit genre pages (e.g. mixkit.co/free-stock-music/funk/) embed JSON-LD ItemList with track name, artist, duration and direct assets.mixkit.co/music/<id>/<id>.mp3 URLs. Licence modal text is JS-rendered (not readable via curl).
