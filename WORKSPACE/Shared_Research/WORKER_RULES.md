# Rules every worker follows

Root: /home/user/Stephenmalii/WORKSPACE . Your dir: WORKSPACE/<your Agent_XX dir>. Save audio ONLY to <your dir>/downloads/. Never write into "SOCIAL MEDIA MUSIC AND SOUND LIBRARY" (coordinator only). Never delete or overwrite other files.

Read Shared_Research/SOURCES.md first: it lists which sites work from this container. Append useful discoveries (one line each) under "Agent discoveries" with `>>`-style appends only.

## Legal rules (hard)
- Only download files a site offers for free download under a licence you have read for THAT file (CC0, CC BY, CC BY-SA, Mixkit licence, Kevin MacLeod CC BY 4.0, public domain).
- NO piracy sites, stream rippers, YouTube downloads, fan uploads of commercial songs on archive.org, login, paywall or CAPTCHA bypass. No purchases. If a site blocks you (403/CAPTCHA), leave it.
- Commercial major-label songs (e.g. Billie Jean, Another Love) are NOT legally free: record status E and move on quickly. Don't waste time searching for them.
- CC BY-NC / NC-ND = class C (personal/non-commercial). Do not download those for this business library unless nothing else exists, and if so mark class C clearly. Prefer not to.
- "Free to stream" is not permission to download.

## Licence classes
A free commercial no attribution | B free commercial with attribution | C free download, personal/non-commercial only | D paid licence required | E copyrighted recording, no free authorised download | F alternative recording found (legal substitute) | G licence unverified

For E items: look for a legal *alternative* with a similar mood/tempo (incompetech, Mixkit stock music, Freesound/Openverse CC0/CC BY, FMA CC BY). Download 1 (max 2) alternative per E track and mark it class F with its own licence (A or B) in `licence_detail`.

## Files
- Prefer MP3; keep WAV/OGG/FLAC if that is all there is. Don't transcode.
- Filename: `Song Title - Artist.mp3`  (alternatives: `Song Title - Artist (alt for Original Title).mp3`). SFX: `Sound Effect - Description.mp3` e.g. `Bonk - Cartoon Head Hit (Freesound user).mp3`. Remove characters / \ : * ? " < > |
- After each download verify: `ffprobe -v error -show_entries format=duration,format_name -of csv=p=0 FILE` gives a real duration, and size > 10 KB. Delete only your own corrupt downloads.
- Download as soon as a file qualifies: research and downloading overlap.
- Use curl with `-L -A "Mozilla/5.0" --retry 3 -m 120`. Be gentle with rate limits (sleep 1-2 s between API calls; upload.wikimedia.org returns 429 easily).

## Output (required)
1. `<your dir>/results.json`: a JSON array, one object per requested item AND per downloaded file:
   {"requested_item": "...", "title": "...", "artist": "...", "category": "<library folder name, e.g. '02 - Funny Moments' or '13 - Sound Effects'>",
    "file": "<filename in downloads/ or empty>", "format": "mp3", "duration_s": 12.3,
    "source_url": "<page url>", "download_url": "...", "licence": "CC BY 4.0", "licence_url": "...",
    "class": "A|B|C|D|E|F|G", "commercial_use": "Yes|No|Unverified", "attribution_required": "Yes|No",
    "attribution_text": "exact credit line or empty", "status": "Downloaded|Unavailable (copyrighted)|Not found|Skipped", "notes": "version verification, why"}
2. `<your dir>/REPORT.md`: short human summary (assigned, found, downloaded, unavailable, errors, sites used).
3. Update your own section in WORKSPACE/MASTER_PROGRESS.md (edit only the lines under your heading) when you start, mid-way, and when done.

Final reply to coordinator: under 150 words: counts + any problems.
