# 07 — Replication Validation Checklist

Tick an item only when its **evidence** exists (a command's output, a file, or a frame you looked at).
"Source result" is what the audited source produced. Use it as the expected value.

## A. Machine and system tools

| ID | Check | Command / evidence | Source result | Dest. |
|---|---|---|---|---|
| A-1 | OS, arch, RAM, free disk recorded | Phase 1 of prompt | Ubuntu 24.04 x86_64, 15.7 GB, 60 GB | ☐ |
| A-2 | ffmpeg full build | `ffmpeg -version` | 6.1.1 | ☐ |
| A-3 | 7 encoders present | `check_environment.py` "ffmpeg encoders" | PASS | ☐ |
| A-4 | 13 filters present | `check_environment.py` "ffmpeg filters" | 13/13 | ☐ |
| A-5 | Node ≥ 22 | `node -v` | v22.23.5 | ☐ |
| A-6 | Python 3.10–3.13, real interpreter (not WindowsApps stub), x64 | `py -3.12 -c "import sys,platform;print(sys.executable,platform.machine())"` | 3.13.18 | ☐ |
| A-7 | Git | `git --version` | 2.43.0 | ☐ |
| A-8 | Claude Code CLI | `claude --version` | 2.1.337 | ☐ |
| A-9 | Environment check READY | `python check_environment.py` | READY | ☐ |

## B. Engines

| ID | Check | Command | Source result | Dest. |
|---|---|---|---|---|
| B-1 | Remotion pins installed, all equal | `npx remotion versions` in `remotion-replica` | 4.0.548 ×6 | ☐ |
| B-2 | Remotion browser | `npx remotion browser ensure` | OK (used system headless shell) | ☐ |
| B-3 | HyperFrames doctor | `npx --yes hyperframes@0.8.34 doctor` | Node/FFmpeg/FFprobe/Chrome ✓ | ☐ |
| B-4 | HyperFrames check + render | prompt §7.6-4 | Check passed; 10.0 s 1920×1080 h264 | ☐ |
| B-5 | Kokoro TTS | `npx --yes hyperframes@0.8.34 tts "…" --voice af_heart --output t.wav` | 5.0 s speech | ☐ |
| B-6 | edge-tts | `edge-tts --voice en-US-ChristopherNeural --text "…" --write-media t.mp3` | **not verifiable on source (network)** | ☐ |
| B-7 | video-edit toolkit at pinned commit | `git -C ~/.claude/skills/video-edit rev-parse HEAD` | 3f01f2eb… | ☐ |
| B-8 | video-edit setup | `python …/scripts/setup.py` | **not run on source (blocked)**; must print READY | ☐ |
| B-9 | video-edit platform test | `python …/tests/test_platform.py` | not run on source; must print OK | ☐ |
| B-10 | faster-whisper importable in toolkit venv | `<venv python> -c "import faster_whisper;print(faster_whisper.__version__)"` | expected 1.2.1 | ☐ |
| B-11 | watch-video setup | `python …/claude-video/skills/watch/scripts/setup.py --json` | not run on source; `can_proceed: true` | ☐ |
| B-12 | yt-dlp | `yt-dlp --version` | 2026.11.23 | ☐ |

## C. Sound-design kit (repo installer)

| ID | Check | Command | Expected | Dest. |
|---|---|---|---|---|
| C-1 | earshot MCP connected | `claude mcp list` | `earshot … Connected` | ☐ |
| C-2 | earshot CLI | `earshot --version` | 1.0.0 | ☐ |
| C-3 | earshot synthesis | `earshot make "a soft bright chime" -o chime.wav` | wav created | ☐ |
| C-4 | starter library | count `~/sfx-library/starter/**/*.mp3` | 99 | ☐ |
| C-5 | Real SFX check | `python ~/.claude/skills/real-sfx/scripts/setup.py check` | no errors | ☐ |
| C-6 | Openverse search | `python ~/ai-audio-tools/openverse-audio/openverse_sfx.py --query whoosh --license cc0 --limit 3` | 3 results | ☐ |
| C-7 | CLAUDE.md section added once | search `~/.claude/CLAUDE.md` for "Sound Design & Audio Workflow" | exactly 1 match | ☐ |

## D. Skills

| ID | Check | Expected | Dest. |
|---|---|---|---|
| S-1 | Account-synced skills visible to Claude Code | remotion-motion-graphics, video-edit, vox-animation, brag, logo-animation, broll-auto-editor, shortform-video-clipper, watch-video (+ prompt-only skills) | ☐ |
| S-2 | Checksums compared (sha256 first 16 hex chars) | see 01 §5; differences reported, not "fixed" | ☐ |
| S-3 | No duplicate-name confusion for `video-edit` | toolkit folder holds `scripts/`; commands use `.py` | ☐ |

## E. Functional capability tests (`ffmpeg_capability_tests.py`), expected 17/17

| ID | Capability | Source | Dest. |
|---|---|---|---|
| E-1 | import + probe | PASS 1920x1080 30/1 | ☐ |
| E-2 | frame-exact trim | PASS 90 frames | ☐ |
| E-3 | concat sequencing | PASS 7.03 s | ☐ |
| E-4 | 16:9 → 9:16 | PASS 1080x1920 | ☐ |
| E-5 | resolution/fps change | PASS 720p60 | ☐ |
| E-6 | PiP overlay + fade | PASS | ☐ |
| E-7 | drawtext animation | PASS | ☐ |
| E-8 | ASS karaoke + SRT burn-in | PASS | ☐ |
| E-9 | xfade transition | PASS 6.60 s | ☐ |
| E-10 | music trim/fade/volume | PASS | ☐ |
| E-11 | sidechain ducking | PASS | ☐ |
| E-12 | SFX placement + layering | PASS | ☐ |
| E-13 | VO tempo-fit + mux | PASS | ☐ |
| E-14 | extract/denoise/compress/EQ/loudnorm | PASS | ☐ |
| E-15 | silence detection | PASS | ☐ |
| E-16 | VP9 alpha WebM | PASS alpha_mode=1 | ☐ |
| E-17 | export presets (H.264, phone, ProRes, WebM) | PASS | ☐ |

## F. Sample video (the end-to-end proof)

| ID | Check | Source result | Dest. |
|---|---|---|---|
| F-1 | assets made with a real TTS engine | Kokoro (edge-tts blocked) | ☐ |
| F-2 | IntroOnly render | 90 frames | ☐ |
| F-3 | OutroOnly render | 90 frames | ☐ |
| F-4 | Replica render, 426 frames | 8.2 MB raw | ☐ |
| F-5 | `qa_render.py` 8/8 PASS | 14.30 s, -15.3 LUFS, -1.4 dBFS, yuv420p bt709 | ☐ |
| F-6 | contact sheet inspected: logo sting, wordmark, two headlines readable over footage, lower third, outro pill, no fallback font | checked | ☐ |
| F-7 | narration audible in 2.87–6.9 s and 7.27–10.5 s windows | checked by listening plan + volumedetect | ☐ |
| F-8 | SFX at frames 0, 75, 84, 291–336, 334 | per Video.tsx | ☐ |
| F-9 | music fades in (0–20 f), ducks under VO, fades out (last 30 f) | per Video.tsx | ☐ |
| F-10 | file plays in the default Windows player with sound | user confirms | ☐ |

## G. Workflow smoke tests

| ID | Workflow | Expected | Dest. |
|---|---|---|---|
| G-1 | remotion-motion-graphics: 6 s vertical intro request followed end to end | rendered, frames inspected | ☐ |
| G-2 | vox assemble.sh with 1 block | final.mp4 ≈ 10.0 s (source 10.02 s) | ☐ |
| G-3 | HyperFrames init/check/render | as B-4 | ☐ |
| G-4 | video-edit with a real talking-head clip | only if the user supplies one; else "awaiting clip" | ☐ |
| G-5 | broll / clipper / watch-video | optional; needs user media or a URL | ☐ |

## H. Documentation and safety

| ID | Check | Dest. |
|---|---|---|
| H-1 | `STUDIO/CLAUDE.md` written with real paths/versions of this machine, the do-not-touch list and troubleshooting | ☐ |
| H-2 | backups exist for every pre-existing file that was modified (`*.bak-<timestamp>`) | ☐ |
| H-3 | no secret values in any report, log or CLAUDE.md | ☐ |
| H-4 | `INSTALL_REPORT.md` comparison table filled with evidence and status values | ☐ |
| H-5 | outstanding manual actions listed | ☐ |

**Pass rule:** A, B-1…B-5, B-7…B-10, E, F and H all ticked = **core environment replicated**. C, S and G
complete the full replica. Anything unticked must appear in the report with its reason.
