# 03 — Dependency and Installation Specification

Legend: **R** = required for the core pipeline, **O** = optional / workflow-specific.
Windows commands are for PowerShell as a normal user (not admin) unless stated. winget installs per-machine by
default and may raise a UAC prompt. That is the only privileged step.

## 1. System tools

### 1.1 ffmpeg + ffprobe (R)
- **Version:** source 6.1.1. Any 6.x/7.x **full** build with libx264, libx265, libvpx-vp9, libmp3lame, libopus, libass, freetype, fontconfig, zimg, rubberband.
- **Windows:** `winget install --id Gyan.FFmpeg -e` (the gyan.dev "full" build; the "essentials" build lacks some filters). Source: https://www.gyan.dev/ffmpeg/builds/
- **macOS:** `brew install ffmpeg` · **Linux:** `sudo apt install ffmpeg`
- **Verify:** `ffmpeg -version`; `python validation/scripts/check_environment.py` (checks encoders + 13 filters)
- **Problems:** "not recognized" right after winget → open a NEW terminal / restart Claude Code (PATH is read at start). Essentials build → `subtitles`/`zscale` missing.

### 1.2 Node.js (R)
- **Version:** ≥ 22 (source v22.23.5). HyperFrames declares `engines: node >=22`.
- **Windows:** `winget install --id OpenJS.NodeJS.LTS -e` (or `OpenJS.NodeJS.22`). Source: https://nodejs.org
- **macOS:** `brew install node@22` · **Linux:** NodeSource / `nvm install 22` (apt's nodejs is often too old)
- **Verify:** `node -v` → v22+; `npm -v`
- **Problems:** an old Node earlier on PATH (nvm-windows): `nvm use 22`.

### 1.3 Python (R)
- **Version:** 3.10–3.13 (source 3.13.18). Use **3.12** on Windows, the best-supported for faster-whisper/torch wheels.
- **Windows:** `winget install --id Python.Python.3.12 -e` (on ARM64 laptops add `--architecture x64`: faster-whisper has no Windows-ARM wheels)
- **Verify:** `py -3.12 -V` or `python --version`. `python` resolving to `...\WindowsApps\python.exe` is the Store stub, not a real interpreter.
- **Problems:** the Store stub; use `py -3.12`.

### 1.4 Git (R)
- **Windows:** `winget install --id Git.Git -e` (also gives Claude Code its Git Bash shell) · **Verify:** `git --version`

### 1.5 Chromium for rendering (R, installed by the tools)
- Remotion: `npx remotion browser ensure` downloads Chrome Headless Shell into `node_modules`. No system Chrome needed.
- HyperFrames: uses system Chrome if found, else `npx hyperframes@0.8.34 browser ensure` (see `hyperframes browser --help`).
- Linux sandboxes only: point Remotion at an existing binary with `--browser-executable=<path>`.

### 1.6 Claude Code (R)
- Windows: Claude desktop app → Code tab, or the CLI (`claude`). `claude --version` should work in PowerShell for MCP registration.

## 2. Node packages

| Package | Version | Install | Verify |
|---|---|---|---|
| remotion, @remotion/cli, @remotion/transitions, @remotion/motion-blur, @remotion/google-fonts, @remotion/captions | **4.0.548** (keep all @remotion/* identical, mismatches break) | per project: `npm install remotion@4.0.548 @remotion/cli@4.0.548 @remotion/transitions@4.0.548 @remotion/motion-blur@4.0.548 @remotion/google-fonts@4.0.548 @remotion/captions@4.0.548 react@19.3.1 react-dom@19.3.1` | `npx remotion versions` |
| hyperframes | **0.8.34** (video-edit pin; do not upgrade casually) | none needed: `npx --yes hyperframes@0.8.34 <cmd>`. To pre-cache: `npm install -g hyperframes@0.8.34` | `npx --yes hyperframes@0.8.34 doctor` |
| (dep) onnxruntime-node | 1.21.1 | automatic | `doctor`; on **Linux x64** install with `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` (the CUDA tarball 404s) |
| @remotion/install-whisper-cpp | 4.0.548 | O, only if using whisper.cpp captions in Remotion | — |

## 3. Python packages (each in its own venv)

| Package | Version | Venv | Install | Purpose |
|---|---|---|---|---|
| faster-whisper | **1.2.1** | `~/.claude/skills/video-edit/.venv` (made by video-edit `setup.py`) | `setup.py` does it; manual: `python -m pip install "faster-whisper==1.2.1" "av>=11,<19" pillow` | word timestamps; models download on first use (small.en ~0.5 GB, medium.en ~1.5 GB) from Hugging Face |
| av (PyAV) | `>=11,<19` | same | same | PyAV 19 crashes faster-whisper on fresh installs (pin from upstream) |
| pillow | latest | same | same | head tracking, contact sheets |
| edge-tts | **7.4.2** | `~/video-tools/.venv` (this spec) | `python -m pip install edge-tts==7.4.2` | vox-animation narration (needs internet) |
| kokoro-onnx, soundfile | 0.6.1, 0.14.0 | same venv, must be on PATH when `hyperframes tts` runs | `python -m pip install kokoro-onnx==0.6.1 soundfile==0.14.0` | local TTS for brag / fallback |
| yt-dlp | 2026.11.23 or newer | same | `python -m pip install -U yt-dlp` | watch-video, clipper |
| earshot (+ mcp, listen) | 1.0.0 @ `7a7f7c5c` | `~/ai-audio-tools/earshot/.venv` | via `audio-tools-installer/install.ps1` (torch CPU from `https://download.pytorch.org/whl/cpu`, then `pip install -e .[mcp,listen]`) | SFX synthesis + listening; ~2 GB torch + ~1.1 GB models (skip with `-SkipModels`) |

## 4. Upstream toolkits (git clones at pinned commits)

| Toolkit | Clone to | Commit | Command |
|---|---|---|---|
| video-edit | `~/.claude/skills/video-edit` | `3f01f2ebad12e1c6916eb66e32d6b816a3c7b41d` | `git clone https://github.com/tenfoldmarc/video-edit-skill "$HOME/.claude/skills/video-edit"` then `git -C ... checkout 3f01f2eb...` then `python "$HOME/.claude/skills/video-edit/scripts/setup.py"` → must end `READY` |
| claude-video | `~/.cache/watch-video/claude-video` | `03ceb42f7fa2c4439aca01752118044baabffb8f` | as in the watch-video skill |
| earshot | `~/ai-audio-tools/earshot` | `7a7f7c5c…` (installer pulls latest; check out this commit for an exact match) | `audio-tools-installer/install.ps1` |
| Clipwing skills (Real SFX) | `~/ai-audio-tools/clipwing-skills` → copied to `~/.claude/skills/real-sfx` | `edbefcbc…` | `audio-tools-installer/install.ps1` |

**Conflict to handle:** if the user's synced `video-edit` skill (from claude.ai) and the cloned toolkit's own
`SKILL.md` both exist, Claude Code sees two skills named `video-edit`. Keep the cloned folder (it holds the
scripts), and treat its upstream `SKILL.md` (cross-platform, `.py` commands) as authoritative for commands.

## 5. Repository assets
`git clone -b ccr-577f2d7f-ysj13d https://github.com/Stephenmalii/Stephenmalii.git "$HOME\video-studio-kit"`
gives `audio-tools-installer/` (installer, 99-file CC0 library) and `VIDEO_EDITING_REPLICATION/` (this spec, the
validation project and scripts). Run `& "$HOME\video-studio-kit\audio-tools-installer\install.ps1"`
(`Set-ExecutionPolicy -Scope Process Bypass -Force` first). Re-runnable.

## 6. Fonts
- Remotion test uses **Inter** (a system font on the source; not shipped with Windows). Without it, Chromium
  falls back to another sans-serif, which renders but looks different. Preferred fix, no system install:
  `import {loadFont} from '@remotion/google-fonts/Inter'; loadFont();` in `src/theme.ts`
  (downloads from Google Fonts at render time). Alternative: install Inter from https://rsms.me/inter/ (OFL) per-user.
- video-edit ships its own woff2 fonts (Inter Tight, Montserrat, DM Serif Display, Instrument Serif, Caveat,
  JetBrains Mono) under `assets/template/assets/fonts` (OFL). Nothing to install.
- libass captions use system fonts. `Arial` exists on Windows.

## 7. Credentials (all optional; never committed, never echoed)
`OPENVERSE_TOKEN` (user env var), `GEMINI_API_KEY` (in `~/.config/watch/.env`), Apify token, Groq/OpenAI
keys for whisper fallback. Create placeholders only when the user asks for that feature.

## 8. Disk and time budget (Windows laptop)
Node packages ~400 MB per Remotion project · HyperFrames cache ~350 MB + cutout model 170 MB · faster-whisper
models 0.5–1.5 GB · earshot torch + models ~3.3 GB · total about 6–8 GB with everything.
