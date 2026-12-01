# Installation and test log (2026-12-01, cloud session)

Chronological. Every "verified" line has a command whose output was checked.

## Network and access
1. Probed all 5 resources: proxy 403 on the Default environment.
2. Created personal environment "Stephenmalii video research" (you approved it) and moved the session to it. Then added
   `scontent-ord5-1.cdninstagram.com`, `static.cdninstagram.com` and `scontent-ord5-2.cdninstagram.com` (approved) for reel video/audio.
3. yt-dlp (upgraded to 2026.11.23 with pip): first attempts hit Instagram's anonymous rate limit. A background retry loop
   then downloaded all three reels with audio (VP9 1080x1920 + AAC). They are kept in the session scratchpad only, not committed (third-party content).

## Installs

| # | What | Command (abridged) | Verified |
|---|---|---|---|
| 1 | Python venv | `python3 -m venv ~/video-tools/.venv` | ✅ |
| 2 | faster-whisper 1.2.1 | `pip install faster-whisper` | ✅ import. Model download failed via Xet (`cas-server.xethub.hf.co` blocked) → fixed with `HF_HUB_DISABLE_XET=1`. PyAV decode error → decode via ffmpeg. |
| 3 | Remotion skills (14) | `npx skills@1.9.1 add remotion-dev/skills -a claude-code -s '*' -y --copy` (project) | ✅ files in `.claude/skills`, listed by Claude Code |
| 4 | HyperFrames skills (6) | `npx skills@1.9.1 add heygen-com/hyperframes -a claude-code -s hyperframes -s hyperframes-cli -s hyperframes-registry -s media-use -s reverse-any-video -s style-sampling -y --copy` | ✅ listed by Claude Code. Security grep: only env-var token reads and secret-path deny-lists. |
| 5 | video-use | `git clone https://github.com/browser-use/video-use ~/Developer/video-use` · `ln -sfn ... ~/.claude/skills/video-use` | ✅ listed by Claude Code; `pytest tests`: **26 passed** |
| 6 | video-use deps + extras | `pip install requests librosa matplotlib pillow numpy scenedetect opencv-python-headless yt-dlp pytest` | ✅ imports (librosa 1.0.1, scenedetect 0.7.3, cv2 5.1.0) |
| 7 | cooked. plugins | `claude plugin marketplace add nextwork-projects/ai-video-editor-cooked --scope project` · `claude plugin install ai-editor@nextwork --scope project` | ✅ `claude plugin list`: ai-editor 2.7.67 enabled, creator-teardown 2.7.28 enabled |
| 8 | espeak-ng | `apt-get install -y espeak-ng` | ✅ 1.51 (test narration only) |
| 9 | Remotion starter | `npm install` in `remotion-starter/` (remotion 4.0.548, @remotion/cli, react 19.2) | ✅ `tsc` clean |
| 10 | HyperFrames CLI | `npx hyperframes@0.10.6 init hftest --example blank --resolution portrait --non-interactive` | ✅ |
| 11 | `install.sh` (repo) | `bash video-editing-claude-research/install.sh` | ✅ "toolkit ready", self-test all PASS (after fixing 2 bugs, below) |

## Tests

| Test | Result |
|---|---|
| Watch the 3 reels: transcripts (faster-whisper small) + contact sheets + full-res frames of prompts | ✅ (content in RESOURCE_BREAKDOWN.md) |
| Synthetic raw clip (21.9 s, 1080x1920@30, pauses + filler + retake) via `tools/make_sample_clip.sh` | ✅ |
| `tools/transcribe_local.py` → Scribe-format JSON (36 words; filler "Umm, so..." kept; gaps as `spacing`) | ✅ |
| video-use `pack_transcripts.py` on that JSON → `takes_packed.md` with 5 phrases | ✅ |
| Fix misheard words ("Cloudcode" → "Claude Code", "braid" → "grade"), EDL with 3 ranges, `render.py --build-subtitles` | ✅ 10.57 s output, 1080x1920, cuts at the correct source times (frame strip checked), 2-word uppercase captions burned |
| Independent loudness check of the video-use render (ebur128) | ⚠️ **-15.9 LUFS** (target -14): loudnorm undershoots on a ~10 s clip. Fixed downstream by `platform_export.py` (measured -14.1). |
| `timeline_view.py` filmstrip + waveform at the removed gap | ✅ PNG shows the silence band and word labels |
| minterpolate 30→60 fps (mci, aobmc, bidir) on 5 s | ✅ exactly 300 frames @ 60/1. **~3 min 54 s wall time** for 5 s on 4 vCPU |
| Remotion stills (frames 40/100/170/230) | ✅ hook + accent underline, red strike, accent key phrase, fixed caption position |
| Remotion render, 5 s, 1080x1920@60, CRF 16, AAC 320k | ✅ 300 frames, 3.9 Mb/s, 43 s render. Audio -17.9 LUFS before mastering |
| `tools/platform_export.py` → reels, tiktok, shorts, fb (1080x1920), linkedin45 (1080x1350), linkedin11 (1080x1080) | ✅ all **-14.1 LUFS, -1.0 dBFS peak**, H.264 yuv420p, 60 fps, `qc_report.json` |
| Visual check of crops | ❌ → ✅ The 1:1 "top" crop **cut off the lower-third captions**. Fixed: square now defaults to a blurred letterbox (re-checked visually). |
| HyperFrames `render --fps 60` | ✅ 1080x1920@60, 10 s |
| `install.sh` self-test, first run | ❌ two bugs: (1) `grep -q` + `pipefail` made the ffmpeg filter check report false "missing" filters; (2) the test EDL looked up a specific word that the `base` model heard differently. Both fixed. Second run: ✅ all PASS. |

## Files changed outside the repo
- `~/.claude/skills/video-use` → symlink (new). No existing file was overwritten, so no backup was needed.
- `~/Developer/video-use`, `~/video-tools/.venv`, `~/.cache/huggingface`, `~/.cache/hyperframes` (new).
- Repo `.claude/settings.json` (new file; none existed before).
