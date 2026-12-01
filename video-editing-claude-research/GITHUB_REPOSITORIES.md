# GitHub repositories investigated

All stats were checked on **2026-12-01** through the GitHub search API and shallow clones. "Source" names which
resource mentioned the repo (R1-R5, see [RESOURCE_BREAKDOWN.md](RESOURCE_BREAKDOWN.md)). "Status" is what
happened in this environment.

## Tier 1: core of the toolkit (installed and tested)

### browser-use/video-use: https://github.com/browser-use/video-use
- **Source:** R3 (Ola's required skill). **Stars** 31.8k · **MIT** · last push 2026-10-08 · 163 open issues · created 2026-04.
- **What:** a Claude Code skill (`SKILL.md` + Python `helpers/`) for conversation-driven editing. The LLM "reads" the
  video as a packed phrase-level transcript (`takes_packed.md`, ~12 KB) plus on-demand filmstrip/waveform PNGs
  (`timeline_view.py`). It writes an EDL (`edl.json`) and renders with ffmpeg (`render.py`): per-segment extract → lossless
  concat → overlays → subtitles last → 2-pass loudnorm to -14 LUFS. Grade presets in `grade.py`. Includes a vendored
  `manim-video` skill. It has 12 hard production rules (word-boundary cuts, 30 ms audio fades, output-timeline SRT, and more).
- **Install** (from `install.md`): clone to `~/Developer/video-use`, `uv sync` or `pip install -e .`
  (requests, librosa, matplotlib, pillow, numpy), ffmpeg (+ optional yt-dlp), symlink to `~/.claude/skills/video-use`,
  `ELEVENLABS_API_KEY` in `.env`.
- **API key:** **ElevenLabs Scribe is required by its own `transcribe.py`** (paid per minute after the free tier).
  → I wrote `tools/transcribe_local.py`, which writes the *same JSON schema* with local faster-whisper, so every
  other helper works with **no key** [CONFIRMED: pack, timeline_view and render all ran on it]. You lose speaker diarization and
  audio-event tags.
- **OS:** macOS/Linux documented (brew/apt/pacman). Windows works with Python + ffmpeg on PATH [RECOMMENDATION, not tested].
- **Status:** ✅ installed (`~/Developer/video-use`, commit 43cfc56), skill registered, its 26 tests pass, end-to-end render verified.
- **Notes:** maintained, though the last push was ~2 months ago and the issue count is high. The cloud version is waitlisted.

### remotion-dev/remotion + remotion-dev/skills
- https://github.com/remotion-dev/remotion (77k★, last push 2026-12-01) · https://github.com/remotion-dev/skills (8.5k★, pushed 2026-11-30).
- **Source:** R1 (repo card), R3 (`npx skills add remotion-dev/skills`).
- **What:** React → video. The skills cover best practices, captions, create, markup (animations, transitions,
  text highlights, SFX, silence detection, colour correction, light leaks, motion blur ...), render, studio, maps,
  elements, interactivity, multimedia (Mediabunny), upgrade, license, saas, docs.
- **Install:** `npx skills add remotion-dev/skills` (or `npx remotion skills add` inside a project, or `gh skill install remotion-dev/skills`).
- **Licence (important):** Remotion is **free for individuals, for-profit companies with up to 3 employees, and non-profits**.
  Larger for-profits need a paid **Company License** [CONFIRMED in `node_modules/remotion/LICENSE.md`; see https://www.remotion.dev/docs/license].
- **Status:** ✅ 14 skills in `.claude/skills/` (version 4.0.548, locked in `skills-lock.json`). ✅ `remotion-starter/`
  (Remotion 4.0.548) rendered a 300-frame 1080x1920 @ 60 fps demo.
- **Cloud note:** pass `--browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` in Claude Code cloud
  sessions. On your own computer, Remotion downloads its own headless Chrome.

### heygen-com/hyperframes: https://github.com/heygen-com/hyperframes
- **Source:** R1, R4, R5. **94k★ · Apache-2.0** · pushed 2026-12-01 · npm `hyperframes` 0.10.6 · Node ≥ 22.19.
- **What:** HTML/CSS/JS (GSAP, Three.js, Lottie ...) → deterministic MP4/WebM/MOV. A CLI (`init, add, catalog, render,
  check, snapshot, measure, diff, beats, audio, normalize-audio, grade-compare ...`), ~450 registry blocks (titles,
  transitions, kinetic type, captions, charts, maps, 3D) and agent skills (`hyperframes`, `hyperframes-cli`,
  `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `slideshow`, `figma`, `remotion-to-hyperframes`).
- **Install:** `npx skills add heygen-com/hyperframes` or `claude plugin marketplace add heygen-com/hyperframes` +
  `claude plugin install hyperframes@hyperframes`. The CLI runs via `npx hyperframes`.
- **Paid parts:** HyperFrames Studio app Pro ($25/mo), HeyGen voices/avatars/music (HEYGEN token) and cloud render are
  optional. The CLI and skills are free.
- **Status:** ✅ 6 skills in `.claude/skills/` (hyperframes, -cli, -registry, media-use, reverse-any-video, style-sampling).
  ✅ `hyperframes init` + `render --fps 60` produced a valid 1080x1920 @ 60 fps MP4 (with `PUPPETEER_EXECUTABLE_PATH` set to the preinstalled Chromium).
  Not installed: `figma`, `slideshow`, `remotion-to-hyperframes` (not needed for talking-head edits; add later with `-s <name>`).

### nextwork-projects/ai-video-editor-cooked (cooked.): https://github.com/nextwork-projects/ai-video-editor-cooked
- **Source:** R2. **224★ · MIT** · pushed 2026-11-30 (very active, v2.7.67) · 3 open issues · Mac/Windows/Linux.
- **What:** two Claude Code plugins. `ai-editor` (18 skills: setup, start, cut, style-edit, overlays, taste, motion-design,
  motion, product-video, clips, improve, update, post, logo-pack, skill-maker, skill-improver, broll-reel, trial-reels)
  and `creator-teardown`. There is a browser editor UI, Remotion rendering (local or AWS Lambda), local Whisper or ElevenLabs,
  and an optional Gemini for visual analysis.
- **Security review:** setup only suggests official package-manager commands (brew/winget/apt/NodeSource) and npm-installs
  pinned HyperFrames CLI + GSAP. No obfuscated code or pipe-to-shell from unknown hosts found in `setup.py` [CONFIRMED by grep review].
- **Status:** ✅ installed at **project scope** (`.claude/settings.json` → `ai-editor@nextwork` 2.7.67,
  `creator-teardown@nextwork` 2.7.28, pinned by ai-editor's `^2.0.0` dependency). Its first-run **Set up** and browser
  UI were **not run** here: they need a desktop browser and download ~1.5 GB. Run them on your own computer.

### SYSTRAN/faster-whisper: https://github.com/SYSTRAN/faster-whisper
- **Source:** R4. 27k★ · MIT · pushed 2026-11-25. CTranslate2 Whisper, ~4x faster than openai/whisper on CPU with int8.
- **Status:** ✅ 1.2.1 in `~/video-tools/.venv`. Used by `tools/transcribe_local.py`.
- **Gotcha found:** its bundled PyAV decoder failed here (`open() got an unexpected keyword argument 'metadata_errors'`),
  so the tool decodes with system ffmpeg instead. Hugging Face Xet downloads need `cas-server.xethub.hf.co`, so set
  `HF_HUB_DISABLE_XET=1` on restricted networks.

### yt-dlp/yt-dlp: https://github.com/yt-dlp/yt-dlp
- **Source:** R1, R4. 212k★ · Unlicense · daily releases. ✅ 2026.11.23 installed.
- **Gotcha:** Instagram rate-limits anonymous downloads ("redirected to the login page"). Retrying worked here. On your
  own machine use `--cookies-from-browser chrome`. Downloading needs the regional CDN hosts (`scontent-*.cdninstagram.com`).

### FFmpeg/FFmpeg: https://github.com/FFmpeg/FFmpeg
- **Source:** R1, R4, R3. ✅ 6.1.1 was already installed, with libx264/libx265/libvpx-vp9/aac and the filters minterpolate, loudnorm,
  ebur128, subtitles/ass, drawtext, eq, unsharp, lut3d, scdet, silencedetect, zoompan.

## Tier 2: relevant, documented, not installed (optional)

| Repo | Source | What / why not installed |
|---|---|---|
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) (55.7k★, MIT) | R1 | C++ Whisper, very fast on Apple Silicon (Metal). faster-whisper covers the same need with Python bindings, so this would be a duplicate. HyperFrames' `init --video` uses Whisper internally. |
| [openai/whisper](https://github.com/openai/whisper) (114k★, MIT, last push 2026-08) | R4 | Reference implementation, slower. faster-whisper is preferred. |
| [opencv/opencv](https://github.com/opencv/opencv) + [opencv_contrib](https://github.com/opencv/opencv_contrib) | R4 | ✅ headless OpenCV 5.1 is installed (via PySceneDetect). The CSRT tracker for speaker-following crops needs `opencv-contrib-python-headless` (`pip install` it when reframing 16:9 → 9:16). |
| [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer) (96k★) | R4 | Headless Chrome driver. Remotion and HyperFrames already bundle their own browser drivers, and Playwright + Chromium are preinstalled. |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) (5.7k★, BSD-3) | research | ✅ installed (0.7.3). Shot/cut detection for measuring a reference creator's cut rate. |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) (6.3k★) | research | Automatic silence cutting. Overlaps with video-use's transcript-based cutting (which is better: it cuts on word boundaries). Not installed. |
| [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) (4.3k★, MIT) | R5 | 15 motion-design style prompts with sources and a review rubric. Use as a **prompt library**: open `prompts/<style>`, change `Output` to 1080x1920. Clone on demand. |
| [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) (2.5k★, Apache-2.0) | R5 | Hand-drawn/illustrated animation skills (32 styles). Good for "doesn't look like AI" concept illustrations. Install on demand with its own plugin instructions. |
| [xikhar/papercraft](https://github.com/xikhar/papercraft) (2.4k★) | R5 **[UNVERIFIED match]** | Paper-craft scene/animation agent skill. The reel only said "papercraft". |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (36.6k★, GPL-3.0) | R5 | Blender MCP. Needs desktop Blender, so it is not usable in this headless container. Installer: `curl -LsSf https://www.mcp-for-blender.com/install.sh \| sh` (review before running) or `uvx mcp-for-blender setup`. |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) (25.9k★, MIT) | R5 | Background removal (images; video frame-by-frame is slow). The user's existing `video-edit` skill already does background cutouts, and Remotion has a `video-matting` guide. |
| [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (37.8k★, BSD-3) | R5 | Upscaling. **No commits since 2024-08**, and it needs a GPU to be practical. Not recommended. Shoot at 1080p/4K instead (Ola's advice). |
| [heygen-com/hyperframes-community-skills](https://github.com/heygen-com/hyperframes-community-skills) | HyperFrames README | Community skills (camera-3d-captions, vox-explainer, p5-paint-animation ...). Community-maintained, so review before use. |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) (`npx skills`) | R3 | The skills installer CLI used here (v1.9.1). |

## Not found / not accessible
- Resource 5's full list of 15 repos (X post by @woodxbt): x.com is not reachable from this environment.
- Payton's (R4) "Media Assembly Agents" / "mam-style-capture": private, not on GitHub search.
- @millee.md's (R1) "MOTION" personal editing skill: DM-gated.
