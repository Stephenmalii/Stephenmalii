# Environment audit (2026-12-01)

**Important context:** this work ran in a **Claude Code cloud session** (an ephemeral Linux container), not on your
own computer. No computer of yours was attached to the session (`list_computer_folders` returned none), so your
browser sessions and logged-in Instagram/GitHub accounts **were not available**. Everything installed in the container
disappears when the session ends, except what is committed to this repo. That is why `install.sh` exists and why the
cloud environment needs a setup script (see [REMAINING_REQUIREMENTS.md](REMAINING_REQUIREMENTS.md)).

## System

| Item | Found |
|---|---|
| OS | Ubuntu 24.04.5 LTS, kernel 6.18, x86_64 |
| CPU / RAM / GPU | 4 vCPU · 15 GB · **no GPU** (CPU-only Whisper and rendering) |
| Disk | 252 GB volume, ~53 GB free at the end (per-session allowance applies) |
| Claude Code | 2.1.333 |
| Python | 3.13.18 (`/usr/local/bin/python3`), `uv` and `pip` available |
| Node / npm | v22.23.5 / 10.9.9 (`/opt/node22`), `bun` available |
| git / gh | present; gh API scoped to `stephenmalii/stephenmalii` |
| FFmpeg | **6.1.1 already installed** with libx264, libx265, libvpx-vp9, aac and the filters minterpolate, loudnorm, ebur128, subtitles, ass, drawtext, eq, unsharp, lut3d, scdet, silencedetect, zoompan |
| ImageMagick | `convert` present |
| Browser automation | Playwright + Chromium 1243 preinstalled (`/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`) |
| Video apps | none (no Blender, GIMP, Inkscape, DaVinci, Premiere: headless container) |
| TTS | none at start; `espeak-ng` installed for synthetic test narration |

## Claude Code configuration (read-only inspection, no secrets copied)

- `~/.claude/settings.json`: not present. Nothing was changed at user level apart from adding the `video-use` symlink in `~/.claude/skills/`.
- User skills before: `session-start-hook`, plus synced account skills (including `video-edit`, `broll-auto-editor`,
  `shortform-video-clipper`, `remotion-motion-graphics`, `watch-video`, `reel-to-skill`, `brag`, `motion-design`,
  `paper-animation`, `claymation`, `vox-animation`, `logo-animation`).
- Plugins before: synced `apollo`, `vpai`, `linkedin-skills`, `facebook-skills`. The `apollo` MCP fails to connect (proxy), which is unrelated.
- MCP connectors available to the session: Canva, Figma, Metricool, Make, Whimsical, WordPress.com, Claude Docs, Vibe Prospecting.
- Repo before: `audio-tools-installer/` (earshot, Real SFX, Openverse audio, 99-file CC0 SFX starter library). Reused for SFX.
  `~/ai-audio-tools/earshot` existed, but the earshot MCP is **not registered** in this container (`claude mcp list`).

## Network

- The session started on your **Default** environment, whose allowlist blocked all five resources
  (`instagram.com`, `nextwork.ai`, `thegreatola.com` → proxy 403).
- With your approval, a new personal environment **"Stephenmalii video research"** was created and this session moved
  to it. It allows: instagram.com (+www, i.), scontent.cdninstagram.com, scontent-ord5-1/-2.cdninstagram.com,
  static.cdninstagram.com, nextwork.ai (+www), thegreatola.com (+www), github.com, raw.githubusercontent.com,
  codeload.github.com, objects.githubusercontent.com, code.claude.com, docs.anthropic.com, huggingface.co + HF CDNs,
  download.pytorch.org, api.openverse.org, plus package registries.
- Still blocked: x.com (Ola's X video, @woodxbt's list), `cas-server.xethub.hf.co` (worked around with
  `HF_HUB_DISABLE_XET=1`), and other Instagram CDN regions (`scontent-xxx-n.cdninstagram.com` vary by region/time).

## Gaps found → resolved

| Missing | Resolution |
|---|---|
| Python video libs | `~/video-tools/.venv`: faster-whisper 1.2.1, librosa 1.0.1, PySceneDetect 0.7.3, OpenCV 5.1 (headless), yt-dlp 2026.11.23, matplotlib, pillow, numpy, requests, pytest |
| Whisper model | faster-whisper `small` (int8) and `base` cached in `~/.cache/huggingface` |
| Remotion | `remotion-starter/` with Remotion 4.0.548 + React 19.2 |
| HyperFrames CLI | `npx hyperframes@0.10.6` (cached) |
| Video skills | see [CLAUDE_CODE_SKILLS.md](CLAUDE_CODE_SKILLS.md) |
| ElevenLabs key (video-use) | Not needed: local Scribe-compatible transcriber |
