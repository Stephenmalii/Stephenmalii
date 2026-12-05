# 01 — Source Environment Audit

Audit date: 2026-12-05. Source system: a Claude Code cloud session (claude.ai/code) with repository
`Stephenmalii/Stephenmalii` checked out. Every fact below is marked with how it was established:

- **VERIFIED-RAN**: executed in the source environment during this audit and the output was checked.
- **VERIFIED-READ**: read from the file or package metadata; not executed.
- **NOT RUN (blocked)**: the source environment's permission policy blocked running it; behaviour comes from its source code only.
- **UNKNOWN**: could not be established.

## 1. The single most important finding

The video-editing system is **not one installed application and not one project**. It has three layers:

| Layer | What it is | Where it lives on the source |
|---|---|---|
| **A. Skills (the workflows)** | Markdown instruction files (`SKILL.md`) that tell Claude Code which tools to run, in what order, with which rules. They are the "editing software": Remotion motion graphics, reel editing, Vox explainers, logo animation, B-roll editing, clipping, video watching. | `~/.claude/skills/synced/<org>_<user>/<skill>/SKILL.md`: synced from the user's claude.ai account, not from the repo |
| **B. Toolkits fetched on demand** | Upstream Git repos and npm/pip packages that the skills install the first time they run: Remotion, HyperFrames, the `video-edit` toolkit scripts, earshot, Real SFX, claude-video, faster-whisper, edge-tts, Kokoro, yt-dlp | npm cache / project `node_modules`, `~/.claude/skills/video-edit`, `~/ai-audio-tools`, `~/.cache/...` |
| **C. System tools** | ffmpeg/ffprobe, Node.js 22, Python 3.10+, Git, Chromium | OS image |

Plus **one repository-owned component**: `audio-tools-installer/`, an installer for the sound-design layer
(earshot MCP server, Real SFX, Openverse audio) and a 99-file CC0 SFX starter library.

The cloud container is **ephemeral**. Layer B is *not* present in a fresh source container (VERIFIED-RAN:
`command -v remotion hyperframes earshot edge-tts` all absent at session start). It is re-created by the skills
every session. A faithful replica therefore reproduces **layers A and C, plus the ability to install layer B
with pinned versions**, then proves the workflows work.

## 2. Machine (VERIFIED-RAN)

| Item | Value |
|---|---|
| OS | Ubuntu 24.04.5 LTS, Linux 6.18 kernel, x86_64 |
| CPU / RAM / disk | 4 vCPU (Intel Xeon 2.1 GHz), 15.7 GB RAM, ~60 GB free |
| GPU | none (all rendering and ML on CPU) |
| Shell | bash |
| Claude Code | 2.1.337 |
| Network | egress through an allowlisting proxy. github.com, npm, PyPI, Hugging Face and download.pytorch.org were reachable. **`speech.platform.bing.com` (edge-tts) blocked** |

## 3. System software (layer C)

| Component | Version | Install method / location | Status | Role |
|---|---|---|---|---|
| ffmpeg / ffprobe | 6.1.1-3ubuntu5 | apt, `/usr/bin` | VERIFIED-RAN | every cut, trim, mix, encode, probe, frame extraction |
| ffmpeg encoders used | libx264, libx265, libvpx-vp9, aac, libmp3lame, libopus, prores_ks | built in | VERIFIED-RAN | H.264 masters, VP9+alpha inserts, MP3/Opus, ProRes |
| ffmpeg filters used | subtitles, ass, drawtext, loudnorm, ebur128, sidechaincompress, silencedetect, afftdn, zscale, amix, adelay, atempo, alphamerge, xfade | libass, freetype, fontconfig, zimg, rubberband | VERIFIED-RAN (17 capability tests) | captions, loudness, ducking, dead-air detection, HDR tonemap, SFX placement |
| Node.js | v22.23.5 | `/opt/node22` | VERIFIED-RAN | runtime for Remotion and HyperFrames (HyperFrames `engines: node >=22`) |
| npm / npx | 10.9.9 | with Node | VERIFIED-RAN | package install, `npx hyperframes@0.8.34` |
| pnpm, bun | present | `/opt/node22/bin`, `~/.bun` | VERIFIED-READ | not used by any video skill |
| Python | 3.13.18 (`/usr/local/bin/python3`); numpy 2.5.3, pillow 13.0.0 | image | VERIFIED-RAN | skill scripts, venvs |
| Git | 2.43.0 | apt | VERIFIED-RAN | clones upstream toolkits |
| Chrome for Testing | 158.0.8127.88 (`/usr/bin/google-chrome`) | image | VERIFIED-RAN (HyperFrames doctor found it) | HyperFrames renderer |
| Chromium headless shell | Playwright build 1243 (`/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`) | Playwright pre-install | VERIFIED-RAN (Remotion render) | Remotion renderer (`--browser-executable`) |
| ImageMagick | 6.9.12-98 | apt | VERIFIED-READ | not referenced by any video skill |
| Fonts | 119 fontconfig faces incl. **Inter, Inter Display (all weights)**, JetBrains Mono, DejaVu, Free*, Caladea, Carlito, IPAGothic | image | VERIFIED-RAN (`fc-list`) | Inter is the hero face in the Remotion test; skills load others as web fonts |
| Docker | 29.9.3 (daemon not running) | image | VERIFIED-RAN | optional HyperFrames deterministic render; not used |

## 4. Packages fetched on demand (layer B)

| Component | Pinned version | Source | Status in this audit | Used by |
|---|---|---|---|---|
| remotion, @remotion/cli, @remotion/transitions, @remotion/motion-blur, @remotion/google-fonts, @remotion/captions | **4.0.548** (all identical) | npm | VERIFIED-RAN: installed, rendered the 426-frame validation video | `remotion-motion-graphics`, `logo-animation` (MP4) |
| react, react-dom | 19.3.1 | npm | VERIFIED-RAN | Remotion |
| hyperframes | **0.8.34** (pinned by `video-edit`; latest is 0.10.15) | npm, run via `npx --yes hyperframes@0.8.34` | VERIFIED-RAN: `doctor`, `tts`, `init --non-interactive`, `check` (0 errors), `render` (10.0 s 1920×1080; GSAP served locally because headless Chrome here does not trust the sandbox proxy CA). Install needs `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` on Linux (see §8) | `video-edit` (build/lint/snapshot/render/remove-background), `brag`, inserts |
| onnxruntime-node | 1.21.1 (dependency of hyperframes) | npm | VERIFIED-RAN | HyperFrames background cutout |
| kokoro-onnx + soundfile | 0.6.1 / 0.14.0 (onnxruntime 1.32.0) | PyPI | VERIFIED-RAN: `hyperframes tts --voice af_heart` produced speech; first use downloads ~27 MB of voice data | `brag --voice`, local narration fallback |
| edge-tts | 7.4.2 | PyPI | installed; **network-blocked here** (DNS refused for speech.platform.bing.com) | `vox-animation` narration (voices `en-US-ChristopherNeural`, `en-GB-RyanNeural`, `en-US-JennyNeural`) |
| yt-dlp | 2026.11.23 | PyPI | installed (not exercised) | `watch-video`, `shortform-video-clipper` |
| faster-whisper | **1.2.1** + `av>=11,<19` + pillow (exact pins from video-edit `setup.py`) | PyPI | VERIFIED-READ (not installed: blocked with the toolkit run) | word timestamps: `video-edit`, `broll-auto-editor`, `shortform-video-clipper` |
| video-edit toolkit | commit `3f01f2ebad12e1c6916eb66e32d6b816a3c7b41d` (2026-10-15) | github.com/tenfoldmarc/video-edit-skill | VERIFIED-READ; **NOT RUN (blocked)** | `video-edit` |
| earshot | 1.0.0, commit `7a7f7c5c70d4a763a1eca4b3666af7c77e313f97` | github.com/Leonxlnx/earshot | VERIFIED-READ; **NOT RUN (blocked)** | sound design (MCP server + CLI) |
| Real SFX (Clipwing skills) | commit `edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e` | github.com/Clipwing/skills | VERIFIED-READ; **NOT RUN (blocked)** | SFX placement and mixing |
| claude-video | commit `03ceb42f7fa2c4439aca01752118044baabffb8f` (pinned by the skill) | github.com/bradautomates/claude-video | VERIFIED-READ | `watch-video` |
| torch (CPU) | `torch>=2.6` from download.pytorch.org/whl/cpu | PyPI index | VERIFIED-READ | earshot `[listen]` extra (~2 GB) |

## 5. Skills (layer A): VERIFIED-READ

Location on source: `~/.claude/skills/synced/<org-id>_<user-id>/`. These are synced from the claude.ai account,
so they are **not files in the repository**. Checksums let the destination confirm it has the same versions.

| Skill | Bytes | sha256 (first 16) | Type | Local tools it drives |
|---|---|---|---|---|
| remotion-motion-graphics | 13878 | a97727464d0b0f44 | executable workflow | npm Remotion, Chromium, ffmpeg |
| video-edit | 11346 | dd5f9c450342963d | executable workflow | toolkit scripts, faster-whisper, HyperFrames 0.8.34, ffmpeg |
| vox-animation | 28329 | 03eb914d8ac32fcf | executable workflow (+ prompts) | edge-tts, ffmpeg, embedded `assemble.sh` |
| brag | 20411 | 8ce09178a44f8bcc | executable workflow | HyperFrames CLI (`check/snapshot/render/tts/beats`), ffmpeg |
| logo-animation | 3212 | e647f86a286d567b | executable workflow | SVG/CSS/GSAP, Playwright frame capture, optional Remotion |
| broll-auto-editor | 7756 | a1f1b30a041ee3b1 | executable workflow | faster-whisper, ffmpeg |
| shortform-video-clipper | 7500 | 65a9f5b3819d8745 | executable workflow | ffmpeg, faster-whisper |
| watch-video | 5422 | cd85fc465881d3b0 | executable workflow | claude-video scripts, yt-dlp, ffmpeg, optional Gemini key |
| logo-design | 2674 | f8ffa8bf7771de7b | design | SVG |
| motion-design, claymation, paper-animation, ad-director, ad-generator | 9596 / 13918 / 16563 / 105527 / 55810 | 429fb53a… / b73b91df… / 95aabb0b… / 85f83d4a… / 83261660… | **prompt-writing only** (output is prompts for external image/video generators) | none locally |
| reel-to-skill, youtube-to-agent | 3125 / 7312 | 4e364d96… / d9019aef… | meta (make new skills from videos) | watch-video toolchain |

Also on the source: `/mnt/skills/examples/video-making/SKILL.md` (built-in Anthropic guidance: one encoded file
per scene, concat with `-c copy`, temp-name-then-rename) and `slack-gif-creator` (Python GIF builder).

**Discrepancy found:** the synced `video-edit` skill still says the toolkit scripts are zsh (`zsh $SK/scripts/setup.sh`,
`zsh cutout.sh`). Upstream at the pinned commit has replaced them with cross-platform Python (`setup.py`,
`cutout.py`). The `.sh` files are now thin wrappers that call the Python. On Windows, always call the `.py` files.

## 6. Repository component: `audio-tools-installer/` (VERIFIED-READ)

| File | Purpose |
|---|---|
| `install.sh` / `install.ps1` | 5-phase installer: prerequisites (git, ffmpeg, Python 3.10+) → earshot clone + venv + CPU torch + `pip install -e .[mcp,listen]` + `earshot doctor --fetch` (~1.1 GB models) + skills `earshot`, `real-sound` + commands `/earshot:make`, `/earshot:make-set` + MCP server `earshot` (user scope, `EARSHOT_THREADS=3`) → Real SFX skill + `setup.py add-library sfx-library ~/sfx-library --index` → Openverse skill → appends "Sound Design & Audio Workflow" to `~/.claude/CLAUDE.md` once, then test renders. Idempotent. `-SkipModels` / `SKIP_MODELS=1` |
| `openverse-audio/openverse_sfx.py` | stdlib-only Openverse audio search/download with license log (`ATTRIBUTION.md`, `metadata.json`); optional `OPENVERSE_TOKEN` |
| `skills/openverse-audio/SKILL.md` | skill for the above |
| `claude-md-section.md` | text appended to global CLAUDE.md |
| `build_starter_library.py`, `screen_library.py` | rebuild and screen (with `earshot rank`) the starter library |
| `sfx-library-starter/` | **99 MP3s, all CC0**: ambience 4, camera 6, click 4, coin 6, foley 6, glitch 7, hit 13, paper 2, riser 9, sub_drop 11, typing 7, water 10, whoosh 14. `metadata.json` has 96 entries; `Riser_Hit_sfx_045` exists in both `hit/` and `riser/`. Recorded as found, not altered |

The repo README installs it with `git clone -b ccr-577f2d7f-ysj13d https://github.com/Stephenmalii/Stephenmalii.git`.
The repository is **public**.

## 7. Credentials and external services (names only, no values)

| Variable / service | Used by | Required? | Present on source |
|---|---|---|---|
| `OPENVERSE_TOKEN` | openverse_sfx.py (higher rate limits) | optional | unset |
| `GEMINI_API_KEY` in `~/.config/watch/.env` | watch-video gemini engine | optional | file absent |
| Apify token | video-edit (pull the user's reels) | optional | unset |
| Groq/OpenAI keys | watch-video whisper fallback | optional | unset |
| External generators (Higgsfield, Veo, Kling, Nano Banana, Gemini Omni) | vox/claymation/paper/ad-director prompts | user runs them manually | n/a |
| Claude account connectors (Canva, Figma, Metricool…) | optional publishing/design | optional | connected to the account, not local software |

No secrets are needed for the core pipeline.

## 8. Problems found during the audit

| # | Problem | Evidence | Resolution recorded |
|---|---|---|---|
| 1 | `npx hyperframes@0.8.34` exits 1 with no message | `onnxruntime-node@1.21.1` postinstall: `Failed to download the binaries: 404` for `onnxruntime-linux-x64-gpu-1.21.1.tgz` | set `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` before install (Linux x64 only; Windows/macOS skip the CUDA download) |
| 2 | Remotion default output is `yuvj420p` / full range / bt470bg | ffprobe of render | render with `--color-space=bt709` → `yuv420p, tv, bt709` |
| 3 | edge-tts DNS failure | `ClientConnectorDNSError speech.platform.bing.com` | network policy of the source; Kokoro (`hyperframes tts`) used as fallback; works on a normal home connection |
| 4 | Remotion `--browser-executable` path | Playwright 1243 binary is `chrome-headless-shell-linux64/chrome-headless-shell` | on Windows let Remotion download its own browser (`npx remotion browser ensure`) |
| 5 | First validation render: purple hero words unreadable over bright footage | contact sheet | dim footage to brightness 0.38 + dark scrim band; shows the skill's render-look-fix loop working |

## 9. What was proven end-to-end on the source

`VIDEO_EDITING_REPLICATION/sample_output/replica_final.mp4`: 14.3 s, 1920×1080, H.264 yuv420p bt709, 30 fps,
AAC 48 kHz stereo, -15.3 LUFS integrated, -1.4 dBFS true peak, no silent gaps. It contains a logo-sting intro
(spark mark + staggered wordmark), a slide transition, a footage layer (OffthreadVideo + Ken Burns), kinetic
word-by-word headlines with exits, a lower-third card, a fade transition, an outro with CTA pill, a music bed
with fade-in/out and ducking under narration, four CC0 SFX from the starter library placed 2–3 frames early,
two Kokoro voiceover lines, and a grade/grain/vignette finish. Plus 17/17 ffmpeg capability tests (§ checklist).
Also verified: HyperFrames `init → check → render` (10.0 s draft MP4), and the vox-animation `assemble.sh`
extracted verbatim from the skill (1 block → `final.mp4`, 10.02 s, H.264 + AAC).

Sandbox-only limitation: headless Chrome in this container does not trust the egress proxy's CA, so pages that
fetch from the internet during a render (Google Fonts, jsDelivr) fail here. The validation project bundles its
font, and the HyperFrames test used a local GSAP copy. On a normal Windows connection these load directly.
