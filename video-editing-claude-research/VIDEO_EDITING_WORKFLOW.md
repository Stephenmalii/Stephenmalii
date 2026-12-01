# Unified video-editing workflow with Claude Code

This combines the five resources into one workflow. Each stage says **who does it**:

- 🤖 **Claude Code does it** (runs tools in this toolkit)
- 🧰 **external tool** (runs locally, free)
- 🔑 **needs an API or paid service** (optional)
- 👤 **human review or decision** (cannot be delegated)

The operating procedure Claude follows is the project skill `.claude/skills/talking-head-editor/SKILL.md`.

## Why this design (comparing the resources)

| Question | R1 millee | R2 cooked. | R3 Ola | R4 Payton | Chosen |
|---|---|---|---|---|---|
| Transcription | whisper.cpp | local Whisper or ElevenLabs | Whisper, word level | faster-whisper | **faster-whisper, local, word level** (free, fast on CPU, the same JSON video-use expects) |
| Cutting | "every pause > 0.1 s" | transcript edit (Filler/Retake/False start/Pause) | ffmpeg, pauses + retakes | ffmpeg | **video-use EDL** (word-boundary cuts, 30 ms fades, retake choice, editable JSON). The 0.1 s threshold is too aggressive, so use ~0.25-0.4 s |
| Style capture | brand sheet from 3 reference links | measured style from 6 refs (cut/zoom/caption/card/sound numbers) | creator → skill prompt | "duplicate this reel's style" | **Brand sheet with measured numbers** (cooked.'s metrics in R1's reviewable sheet) |
| Motion graphics | Remotion + HyperFrames | Remotion (+ HyperFrames CLI) | Remotion, plan JSON | HyperFrames + Puppeteer | **Remotion with a plan JSON** as default; **HyperFrames** for registry blocks/remakes |
| Review | storyboard Keep/Change/Drop | stills sheet + timestamped notes | stills first, editor notes | voice notes | **Stills/storyboard before render, timestamped notes after** |
| Output | 1080x1920 | per style | 1080x1920@60, CRF ≤ 16, AAC 320k, -14 LUFS | n/a | **1080x1920 master, -14 LUFS / -1 dBTP, per-platform exports + QC** |
| Persistence | "follow it every time" | saved style + rules | every technique → skill | "turn this into a skill" | **Brand sheet + skills in `.claude/skills` + `edit/project.md`** |

**60 fps:** Ola always exports 60 fps (with minterpolate). It costs time (measured here at ~47 s of CPU per
second of 1080x1920 footage on 4 vCPU; ~30 min for 52 s on Ola's MacBook) and can warp hands and edges. Default to
the source frame rate (30 fps is standard for Reels/TikTok/Shorts) and use 60 only for screen-recording-heavy or fast-motion
content, checking stills for warping [RECOMMENDATION].

## Stage 1: Pre-production

| Step | Who | How |
|---|---|---|
| Understand the brief (topic, audience, goal, platform, length, CTA) | 🤖 + 👤 | Claude asks only for missing items (Ola's "Turn X pages into skills" questions) |
| Concepts and hooks | 🤖 | 3 distinct concepts, each with a different hook, plus a recommendation |
| Script / on-screen text | 🤖 + 👤 | Natural script. Never invent experiences or results (Ola's rule) |
| Storyboard and shot list | 🤖 | Timed storyboard. Existing skills: `storytelling-script-coach`, `topic-to-story-script` |
| Style / brand sheet | 🤖 + 👤 | `brand/brand-sheet.md`. Reference videos → `yt-dlp` (Instagram needs cookies on your machine) → `scenedetect` cut rate, transcript words/sec, caption style from frames. Or cooked. "Analyse a format" / `creator-teardown`. You approve it once. |
| Organise footage | 🤖 | One folder per video: raw files untouched, `edit/` for everything Claude makes (video-use convention). Remotion assets go in `remotion-starter/public/` |
| Filming | 👤 | Vertical 1080p or 4K (extra resolution keeps punch-in zooms sharp), clean audio, retakes allowed |

## Stage 2: Analysis

| Step | Who | Tool |
|---|---|---|
| Inspect footage | 🤖 | `ffprobe` (resolution, fps, rotation, audio tracks) |
| Transcribe, word level | 🤖🧰 | `tools/transcribe_local.py` (faster-whisper). 🔑 ElevenLabs Scribe optional (speaker diarization, audio events) |
| Fix misheard words | 🤖 + 👤 | Edit `edit/transcripts/<clip>.json` (names, product terms) |
| Read the material | 🤖 | `takes_packed.md` (video-use `pack_transcripts.py`) |
| Scene/shot detection (multi-shot footage, references) | 🤖🧰 | `scenedetect -i ref.mp4 detect-adaptive list-scenes` |
| Visual drill-down at decision points | 🤖 | `timeline_view.py` filmstrip + waveform. Contact sheets with ffmpeg `tile` |
| Pacing / opportunities | 🤖 | Words per second, pause map, retakes, where concepts are named (illustration slots) |

## Stage 3: Editing

| Step | Who | How |
|---|---|---|
| Cut pauses, fillers, false starts, retakes | 🤖🧰 | `edit/edl.json` → `render.py` (word-boundary snaps, 30-200 ms padding, 30 ms audio fades) |
| Arrange / reorder | 🤖 | EDL `ranges` order (multi-take selection with the editor sub-agent brief in video-use) |
| Transitions | 🤖🧰 | Remotion `@remotion/transitions` (see `remotion-markup/transitions.md`), HyperFrames registry transitions, ffmpeg `xfade` |
| Titles, hook, key phrases, strikethrough | 🤖🧰 | `remotion-starter` plan JSON (`hook`, `captions[].style = accent / strike`) |
| Captions | 🤖🧰 | Fast: video-use burned SRT (`--build-subtitles`). Styled: Remotion captions (one fixed position, hidden while a card explains). `remotion-captions` skill |
| Concept illustrations | 🤖🧰 | Plan `cards`, custom Remotion components, HyperFrames blocks, Manim (video-use), anidoodle/mg-styles-15 for hand-made looks |
| Sound effects | 🤖🧰 | Plan `sfx` at the exact second a motion starts. CC0 library in `audio-tools-installer/sfx-library-starter` (keep ATTRIBUTION.md). earshot for judging |
| Music | 👤 | Only tracks you have rights to. Ola adds his own afterwards (SFX alone sound empty) |
| Sync audio | 🤖 | Cuts on word boundaries. Overlays shifted with `setpts=PTS-STARTPTS+T/TB` (video-use rule 4) |
| Colour and exposure | 🤖🧰 | video-use `grade.py` presets (`subtle`, `neutral_punch`, `warm_cinematic`) or a custom ffmpeg chain (`eq`, `unsharp`, `lut3d`). Ola: even grade, light sharpening, no vignette |
| Reframe 16:9 → 9:16 following the speaker | 🤖🧰 | OpenCV CSRT tracker (`pip install opencv-contrib-python-headless`), or HyperFrames/cooked. |

## Stage 4: Post-production

| Step | Who | How |
|---|---|---|
| Stills before render | 🤖 → 👤 | `npx remotion still ...` at key frames, or the storyboard sheet. **You approve before any full render** |
| Render master | 🤖🧰 | `npx remotion render ... --codec=h264 --crf=16 --audio-bitrate=320k` (keep source resolution until the end) |
| Audio balancing / loudness | 🤖🧰 | `tools/platform_export.py`: 2-pass loudnorm to **-14 LUFS / -1 dBTP**, verified with ebur128 |
| Quality checks | 🤖 | `qc_report.json` (resolution, codec, pix_fmt, duration hint, loudness, peak) + frames at every cut and every non-9:16 crop |
| Full playback review | 👤 | Timestamped notes ("captions too small at 0:18", "fewer zooms after 0:30"). Claude re-renders only what changed |
| Persist learnings | 🤖 | Approved rules → brand sheet / skill. One-off fixes stay in `edit/project.md` |

## Stage 5: Social media preparation

`platform_export.py` defaults [secondary-source specs, verify on official help pages before relying on limits]:

| Platform | Frame | Export | Length guidance | Notes |
|---|---|---|---|---|
| Instagram Reels | 9:16 1080x1920 | H.264 High, CRF 16, ≤ 16 Mb/s, AAC 320k 48 kHz, faststart | ≤ 3 min recommended for reach (longer uploads allowed) | Turn on "Upload at highest quality". Keep text out of the bottom ~20% and the right-side buttons |
| TikTok | 9:16 1080x1920 | same | up to 10 min in-app, longer via upload | Bottom caption/UI area is larger: keep captions in the middle band |
| YouTube Shorts | 9:16 (or 1:1) | same | ≤ 3 min to be classified as a Short | Over 3 min it becomes a normal video |
| Facebook Reels | 9:16 1080x1920 | same | keep it short (≤ 90 s is the safe Reels range) | Shares Meta's Reels UI safe zones |
| LinkedIn | **4:5 1080x1350** (feed) or 1:1 | `linkedin45` / `linkedin11` | ≤ 10 min | 9:16 gets cropped in the feed. Square uses a blurred letterbox so captions survive |

Frame rate: keep the master's rate (30 or 60). All platforms accept both. Captions should be burned in for silent autoplay.
Optionally add a platform SRT for accessibility (`edit/master.srt`).
Posting: 👤 manually, or 🤖 via the connected **Metricool** MCP (`createScheduledPost`) once you confirm.

## What Claude Code cannot do (honest limits)

- It does not "watch" video the way a human does. It reads transcripts and samples frames. Fast motion between sampled
  frames, lip-sync drift and audio artefacts can slip through, so **you must watch the final video in full**.
- Taste calls (which take, which joke lands, music choice) need you.
- It cannot use your logged-in browser or accounts from a cloud session. Run it on your own computer with Claude in Chrome for that.
- Rendering is CPU-bound in the cloud (no GPU): 60 fps interpolation is slow.
- Downloading other creators' videos is for private analysis only. Don't republish their footage, audio, signature lines or visuals.
