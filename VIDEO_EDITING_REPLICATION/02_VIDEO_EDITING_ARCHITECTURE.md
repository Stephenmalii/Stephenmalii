# 02 — Video-Editing Architecture

## 1. Component map

```mermaid
flowchart TB
  U[User request in Claude Code] --> CC[Claude Code agent]
  CC -->|loads| SK[Skills layer<br/>~/.claude/skills or claude.ai account]

  subgraph Skills["Layer A: skills (workflow logic)"]
    RM[remotion-motion-graphics]
    VE[video-edit]
    VX[vox-animation]
    BR[brag]
    LA[logo-animation]
    BA[broll-auto-editor]
    SC[shortform-video-clipper]
    WV[watch-video]
    SFXS[real-sfx / earshot / real-sound / openverse-audio]
  end
  SK --- Skills

  subgraph Engines["Layer B: engines fetched on demand"]
    REM[Remotion 4.0.548<br/>React to frames]
    HF[HyperFrames 0.8.34<br/>HTML+GSAP to frames,<br/>remove-background, tts, beats]
    FW[faster-whisper 1.2.1<br/>word timestamps]
    TTS1[edge-tts 7.4.2<br/>online neural voices]
    TTS2[Kokoro via hyperframes tts<br/>local voices]
    EAR[earshot 1.0.0<br/>MCP + CLI: synth + listen]
    RSFX[Real SFX scripts<br/>cue finding + mix]
    OV[openverse_sfx.py<br/>CC0 downloads]
    YT[yt-dlp + claude-video]
    VET[video-edit toolkit<br/>ingest/assemble/cutout/headpos/check_cuts]
  end

  subgraph System["Layer C: system tools"]
    FF[ffmpeg 6.x / ffprobe]
    CH[Chromium / Chrome headless]
    ND[Node 22+]
    PY[Python 3.10+ venvs]
  end

  RM --> REM
  LA --> REM
  VE --> VET --> FW
  VET --> HF
  BR --> HF
  VX --> TTS1
  BR --> TTS2
  BA --> FW
  SC --> FW
  WV --> YT
  SFXS --> EAR & RSFX & OV
  REM --> CH & ND
  HF --> CH & ND
  REM --> FF
  HF --> FF
  VET --> FF
  VX -->|assemble.sh| FF
  RSFX --> FF
  FW --> PY
  EAR --> PY

  LIB[(~/sfx-library<br/>starter: 99 CC0 mp3<br/>openverse/ downloads)] --> RSFX & REM & HF
  FF --> OUT[(renders/*.mp4<br/>phone copy, cover, QA frames)]
```

Plain-text version:

```
User ─► Claude Code ─► SKILL.md (rules + commands)
                         │
   ┌─────────────────────┼──────────────────────────────────────────┐
   │ composition engines │ speech/audio engines     │ helpers         │
   │  Remotion (React)   │  faster-whisper (STT)    │  yt-dlp          │
   │  HyperFrames (HTML) │  edge-tts / Kokoro (TTS) │  claude-video    │
   │                     │  earshot / Real SFX      │  Openverse API   │
   └─────────┬───────────┴───────────┬──────────────┴──────┬──────────┘
             ▼                       ▼                     ▼
       Headless Chromium ──frames──► ffmpeg ◄── audio files / SFX library
                                     │
                                     ▼
                          MP4 (H.264/AAC) + QA frames
```

## 2. How the pieces talk

| From → To | Interface | Data passed |
|---|---|---|
| Claude Code → skill | skill loader reads `SKILL.md` | instructions, commands, rules |
| Claude Code → tools | Bash / PowerShell processes | CLI args, file paths |
| Remotion → Chromium | Puppeteer protocol, one tab per concurrency slot | renders each frame of `src/index.ts` compositions |
| Remotion → ffmpeg | bundled compositor (Remotion ships its own ffmpeg binaries in `@remotion/compositor-*`) | frames + `<Audio>` tracks → mp4 |
| HyperFrames → Chromium | headless Chrome capture | HTML (`data-composition-id`, GSAP timeline `window.__timelines["main"]`) |
| HyperFrames → onnxruntime | `remove-background` model (~170 MB on first use) | VP9 + alpha `subject.webm` |
| HyperFrames → Kokoro (Python) | `hyperframes tts` shells out to Python `kokoro-onnx` | wav |
| video-edit scripts → faster-whisper | Python venv inside the skill (`SK/.venv`) | `transcript.txt`, word times, `segments.json` |
| video-edit scripts → HyperFrames | `npx --yes hyperframes@0.8.34` (from `.platform.json`) | lint/snapshot/render |
| earshot → Claude Code | MCP stdio server (`claude mcp add earshot --scope user`) | tool calls: make, describe, match, rank, critique |
| Real SFX → library | `build_index.py` indexes `~/sfx-library` | role-tagged index; `mix.py` → MP4 + SFX WAV + cue report |
| vox-animation → ffmpeg | `scripts/assemble.sh` (embedded in skill) | `clips/blockNN.mp4` + `voice/blockNN.*` → `final.mp4` |

## 3. Execution order and dependencies

```
System tools (ffmpeg, Node 22, Python, Git, Chromium)
   └─► npm packages (Remotion / HyperFrames)          needs Node, Chromium
   └─► Python venvs (faster-whisper, earshot, TTS)     needs Python; earshot needs torch CPU
   └─► upstream toolkits (git clone at pinned commits) needs Git
         └─► skills reference them by path (SK=~/.claude/skills/video-edit, ~/ai-audio-tools/...)
               └─► project folders (per video) ─► renders ─► QA ─► delivery
```

## 4. Shared resources and paths

| Path (POSIX / Windows) | Owner | Content |
|---|---|---|
| `~/.claude/skills/` / `%USERPROFILE%\.claude\skills\` | Claude Code | skills (`video-edit` also holds its toolkit, `.venv`, `config.json`, `.platform.json`) |
| `~/.claude/CLAUDE.md` | user | global instructions (the audio installer appends the sound-design section) |
| `~/.claude.json` | Claude Code | MCP registration for `earshot` |
| `~/ai-audio-tools/{earshot,clipwing-skills,openverse-audio}` | audio installer | tool clones and venv |
| `~/sfx-library/{starter,openverse,test}` | audio installer | sound library (Real SFX main library) |
| `~/reel-edits/<slug>/` | video-edit | per-reel project: `edl.json`, `aroll.mp4`, `segments.json`, `assets/subject.webm`, `renders/` |
| `projects/<slug>/` (cwd) | vox-animation | `pack.md`, `clips/`, `voice/`, `final.mp4` |
| `<project>/public/` | Remotion | assets loaded by `staticFile()` |
| `~/.cache/hyperframes` | HyperFrames | models, voices (338 MB after one TTS run) |
| `~/.cache/watch-video/claude-video` | watch-video | pinned clone |
| `~/.config/watch/.env` | watch-video | `GEMINI_API_KEY=` (secret, never printed) |

## 5. Environment variables

| Variable | Effect | Set by |
|---|---|---|
| `EARSHOT_THREADS=3` | earshot CPU threads | MCP registration |
| `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` | avoid the dead CUDA download (Linux) | installer (this spec) |
| `PYTHONUTF8=1` | Real SFX with non-Latin paths on Windows | user/installer (Windows) |
| `OPENVERSE_TOKEN`, `GEMINI_API_KEY`, Apify token | optional services | user, never committed |

## 6. Rendering configuration (source defaults)

| Setting | Value | Where |
|---|---|---|
| Canvas | 1080×1920 (Reels/Shorts) or 1920×1080 | remotion skill, video-edit |
| fps | 30 (60 only for heavy fast motion) | all skills |
| Master | `--codec h264 --crf 16` (remotion: 16–17), add `--image-format png` for heavy alpha | remotion skill |
| Colour | `--color-space=bt709` (added by this audit; default output is full-range yuvj420p) | spec |
| Phone copy | 720p, crf 26–28 (video-edit), or ~1500k/96k (broll) | skills |
| Inserts | VP9 WebM with alpha (`alpha_mode=1`) | video-edit |
| Loudness | master to about -14 LUFS, true peak -1.5 dBFS; SFX gain 0.75, never above voice; music 0.2–0.3, 0.12–0.15 under VO | skills + this spec |
| Vox blocks | 10 s per scene, voice starts 0.25 s in, ambient 0.22, x264 crf 19 | vox assemble.sh |
