# Remaining requirements and open items

## Needs you (cannot be done from the cloud session)

| # | Item | Why | What to do |
|---|---|---|---|
| 1 | **Run the toolkit on your own computer** (optional but recommended for real projects) | Your logged-in browser, Instagram cookies, Claude in Chrome, local GPU/Apple Silicon, and the cooked. browser UI only exist there. No computer was attached to this session. | `git clone` this repo, check out this branch, run `bash video-editing-claude-research/install.sh`, then open Claude Code in the repo and trust the folder |
| 2 | **cooked. first-run Set up** | Downloads ~1.5 GB and opens a browser UI | On your computer: in Claude Code say `edit my video` → Open the home page → Set up |
| 3 | **Approve the cloud environment setup script** | The new environment "Stephenmalii video research" has **no setup script**, so a fresh cloud session starts without the Python venv, video-use and Remotion deps. Your old Default environment's audio-kit script doesn't run there either. | Claude proposed one at the end of this session (approval prompt). If you declined or it failed, run `bash video-editing-claude-research/install.sh` at the start of a session (~1-2 min with cached packages) |
| 4 | Reference videos for **your** brand sheet | Style capture needs 3-6 videos in the format you want | Send links (or files); prompt in VIDEO_EDITING_COMMANDS.md |
| 5 | A real raw clip | All tests used synthetic footage | Film 30-90 s vertical at 1080p/4K |
| 6 | Music you have rights to | Ola's workflow leaves music out on purpose | Add your own licensed track |
| 7 | Final viewing and approval | Claude samples frames and cannot fully judge motion, lip-sync or taste | Watch every final export in full before posting |

## Optional API keys / paid services (not configured, none required)

| Service | Used by | Benefit | Free alternative in place |
|---|---|---|---|
| ElevenLabs (API key) | video-use `transcribe.py`, cooked. | Speaker diarization, audio events, better filler/retake tags | `tools/transcribe_local.py` (faster-whisper) |
| Google Gemini (API key) | cooked. style analysis | Visual analysis of fonts/colours/graphics | Claude fallback inside cooked. |
| HeyGen token / HyperFrames Studio Pro ($25/mo) | HyperFrames `media-use` | AI voices, music library, avatars, generated video | CC0 SFX library, your own music |
| AWS Lambda | cooked./Remotion cloud render | Faster renders | Local render (free) |
| Remotion Company License | Remotion | **Required only if your for-profit company has more than 3 employees** | Free for individuals / ≤ 3 employees |

Keys belong in each tool's settings or `.env` (never in chat or in this repo). In cloud sessions, ask Claude to use
the environment's network-secret form for a key.

## Inaccessible resources (recorded, not guessed)

| Resource | What was missing | Reason |
|---|---|---|
| R1 @millee.md | The exact **install prompt** (said to be shown, not legible on screen); the "MOTION" personal skill | Not on screen / DM-gated |
| R3 Ola | The video on X (https://x.com/thegreatola/status/2116882388638982300) | x.com is not on the network allowlist (the article itself was fully read) |
| R5 @moresaraev | 8 of the 15 repos (full list in @woodxbt's X post) | x.com blocked. "papercraft" mapped to xikhar/papercraft is **unverified** |
| R4 @paytkaleiwahea | "Media Assembly Agents" / "mam-style-capture" setup | Private, not published |
| R2 NextWork | Quiz and secret-mission details | Need a NextWork login |
| Comments on all reels | Comment threads | Not fetched (Instagram requires login for comments; no cookies available) |

To fill the X gaps: add `x.com` to the environment allowlist (x.com usually needs login for full threads), or paste
the post text into a session.

## Known technical caveats

- Hugging Face Xet: set `HF_HUB_DISABLE_XET=1` unless `cas-server.xethub.hf.co` is allowed.
- Instagram downloads: anonymous rate limits. CDN hostnames vary by region (`scontent-<pop>-<n>.cdninstagram.com`),
  so in the cloud each new one must be allowlisted. Use `--cookies-from-browser` on your own computer.
- video-use loudnorm undershot on a 10 s clip (-15.9 vs -14 LUFS). Always finish with `platform_export.py` (verified -14.1).
- minterpolate is slow on CPU (~4 min per 5 s here). Render previews at source fps.
- creator-teardown is held at 2.7.28 by ai-editor's dependency range (marketplace has 2.7.67).
- The cooked. plugin and HyperFrames update very often. Re-run `claude plugin update ai-editor@nextwork --scope project` and
  `npx skills update -p -y` monthly, and re-run `tools/selftest.sh` afterwards.
