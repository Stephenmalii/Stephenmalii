# 06 — DESTINATION CLAUDE CODE MASTER PROMPT

> Copy everything from the line `=== BEGIN PROMPT ===` to the end of this file and paste it into Claude Code on
> the destination computer. Run Claude Code from an empty or new folder (for example `C:\Users\<you>\video-studio`).

=== BEGIN PROMPT ===

# Mission: rebuild a verified video-editing environment on THIS computer

You are Claude Code running on the **destination computer**. Your job is to install, configure and **prove
working** a video-editing environment that was reverse-engineered from a source system (an Ubuntu 24.04 Claude
Code cloud session). Do the work yourself on this machine with your tools. Do not just describe it.
This prompt is self-contained: you do not need the source machine or the conversation that produced it.

## 0. Ground rules (apply throughout)

1. **Inspect before you change.** Detect the OS, architecture, shell and what is already installed. Reuse working
   installations that meet the version floor. Never reinstall something that already passes its check.
2. **Pinned versions** from §3. Official sources only: winget/Homebrew/apt, npmjs.com, pypi.org,
   download.pytorch.org, github.com (the exact repos listed), nodejs.org, gyan.dev, python.org.
3. **Ask the user before** any admin/UAC elevation, registry change, system-wide PATH change, deleting or
   overwriting anything you did not create in this session, or anything that costs money. A normal winget install
   that raises a UAC prompt counts: tell the user what and why first. User-scope PATH edits are fine.
4. **Back up before modifying** existing config: copy `~/.claude/CLAUDE.md`, `~/.claude.json` and any existing
   skill folder you are about to replace to `<file>.bak-<yyyyMMdd-HHmmss>`.
5. **Never print, log or commit secrets.** Report environment variables as set/unset only. Create placeholder
   files (`KEY=`) only for features the user asks for.
6. **Test, don't assume.** A component is "done" only when its verification command passes. A finished
   installation is not success. Success is the sample video in §7 rendering and passing QA, with you having
   **looked at its frames**.
7. **Never silently substitute** an essential component. If something cannot be replicated, stop that item,
   record why in the report, and continue with the rest.
8. After installing a system program on Windows, PATH changes reach only new processes. If a tool is "not found"
   right after install, tell the user to **quit and reopen Claude Code**, then resume from where you stopped.
   Keep progress in `INSTALL_PROGRESS.md` in the working folder so a restart loses nothing.
9. Work in this folder (call it `STUDIO`). Put all reports here.

## 1. What you are rebuilding (architecture in one screen)

The system has three layers. Reproduce all three.

- **Layer A: skills (workflow logic).** `SKILL.md` instruction files that drive the tools. On the source they are
  synced from the user's claude.ai account into `~/.claude/skills/synced/<org>_<user>/`. Video-relevant ones:
  `remotion-motion-graphics`, `video-edit`, `vox-animation`, `brag`, `logo-animation`, `broll-auto-editor`,
  `shortform-video-clipper`, `watch-video`, `logo-design`, and prompt-only ones (`motion-design`, `claymation`,
  `paper-animation`, `ad-director`, `ad-generator`, `reel-to-skill`, `youtube-to-agent`). Sound-design skills
  installed by the repo installer: `earshot`, `real-sound`, `real-sfx`, `openverse-audio`.
- **Layer B: engines fetched on demand:** Remotion 4.0.548 (React → video), HyperFrames 0.8.34 (HTML+GSAP →
  video, background removal, TTS, beat detection), faster-whisper 1.2.1 (word timestamps), edge-tts 7.4.2
  (online neural narration), Kokoro via `hyperframes tts` (local narration), earshot (SFX synthesis +
  "listening" MCP server), Real SFX (cue finding + mixing), Openverse downloader, yt-dlp, claude-video.
- **Layer C: system tools:** ffmpeg/ffprobe (full build), Node ≥ 22, Python 3.10–3.13 (3.12 on Windows),
  Git, a headless Chromium (downloaded by Remotion / HyperFrames).

Data flow: a skill tells you what to build → Remotion or HyperFrames renders frames in headless Chromium →
ffmpeg encodes and mixes video, music, SFX and voice → QA (probe, loudness, frames you look at) → deliver.

## 2. Phase 1: inspect this machine

Run and record in `STUDIO/INSTALL_REPORT.md` §Machine:
- OS name/version/build, architecture (x64 vs ARM64), CPU, RAM, free disk (need ≥ 10 GB; 15 GB with earshot models).
- Which shell your Bash tool uses (Git Bash or PowerShell). Both must end up working.
- Versions present: `ffmpeg -version`, `ffprobe -version`, `node -v`, `npm -v`, `python --version`,
  `py -0p` (Windows), `git --version`, `claude --version`, `winget --version` (Windows) / `brew --version` (macOS).
- `~/.claude/skills`: list every folder containing `SKILL.md` (recursive, including `synced/`).
- Existing paths: `~/ai-audio-tools`, `~/sfx-library`, `~/.claude/skills/video-edit`, `~/.claude/CLAUDE.md`.
- `claude mcp list` (look for `earshot`).

Then write the gap table (component | required | found version | action). After the environment check script
exists (§6), run it too.

## 3. Target specification (pins)

| # | Component | Version | Windows install | macOS | Linux | Verify |
|---|---|---|---|---|---|---|
| C1 | ffmpeg + ffprobe, full build (libx264, libx265, libvpx-vp9, libmp3lame, libopus, libass, zimg, rubberband) | ≥ 6.1 (source 6.1.1) | `winget install --id Gyan.FFmpeg -e` | `brew install ffmpeg` | `sudo apt install ffmpeg` | `ffmpeg -hide_banner -filters` lists subtitles, zscale, loudnorm, sidechaincompress |
| C2 | Node.js | ≥ 22 (source 22.23.5) | `winget install --id OpenJS.NodeJS.LTS -e` | `brew install node@22` | nvm / NodeSource 22 | `node -v` |
| C3 | Python | 3.10–3.13; **3.12 on Windows**, x64 even on ARM laptops | `winget install --id Python.Python.3.12 -e` (ARM64: add `--architecture x64`) | `brew install python@3.12` | apt python3 + python3-venv | `py -3.12 -V` / `python3 -V` (not the WindowsApps stub) |
| C4 | Git | any recent | `winget install --id Git.Git -e` | Xcode CLT / brew | apt | `git --version` |
| C5 | Claude Code CLI on PATH | current | already present | | | `claude --version` |
| N1 | remotion + @remotion/{cli,transitions,motion-blur,google-fonts,captions}, react/react-dom | **4.0.548** (all equal), react **19.3.1** | per project `npm install` (package.json in Appendix) | same | same | `npx remotion versions` |
| N2 | hyperframes | **0.8.34** (do NOT upgrade: the video-edit toolkit pins it) | used via `npx --yes hyperframes@0.8.34 …` | same | same + env `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` | `npx --yes hyperframes@0.8.34 doctor` |
| P1 | faster-whisper, av, pillow | **1.2.1**, `>=11,<19`, latest | created by video-edit `setup.py` inside `~/.claude/skills/video-edit/.venv` | same | same | setup.py prints `READY` |
| P2 | edge-tts | **7.4.2** | `STUDIO/.venv` (§5.3) | same | same | §5.3 test makes an mp3 |
| P3 | kokoro-onnx, soundfile | **0.6.1**, **0.14.0** | `STUDIO/.venv` | same | same | `npx --yes hyperframes@0.8.34 tts "test" --voice af_heart --output t.wav` |
| P4 | yt-dlp | latest | `STUDIO/.venv` | same | same | `yt-dlp --version` |
| G1 | video-edit toolkit | commit `3f01f2ebad12e1c6916eb66e32d6b816a3c7b41d` | clone to `~/.claude/skills/video-edit` | same | same | `python …/scripts/setup.py` → `READY`; `python …/tests/test_platform.py` → `OK` |
| G2 | claude-video (watch-video) | commit `03ceb42f7fa2c4439aca01752118044baabffb8f` | clone to `~/.cache/watch-video/claude-video` | same | same | `python …/skills/watch/scripts/setup.py --json` → `can_proceed: true` |
| G3 | Sound-design kit: earshot 1.0.0, Real SFX, Openverse skill, 99-file CC0 starter library | installer in repo `Stephenmalii/Stephenmalii`, branch `ccr-577f2d7f-ysj13d`, folder `audio-tools-installer/` | `install.ps1` | `install.sh` | `install.sh` | `claude mcp list` shows `earshot … Connected`; `earshot --version`; `~/sfx-library/starter` has 99 mp3 |

Optional credentials (ask the user; never required for validation): `OPENVERSE_TOKEN`, `GEMINI_API_KEY`
(`~/.config/watch/.env`), Apify token for video-edit's reel pull.

## 4. Phase 2: install system tools (C1–C5)

For each of C1–C4 that is missing or below the floor: tell the user what you will install and that Windows may
show a UAC prompt, install it, then verify. Re-check in a fresh shell (`powershell -NoProfile -Command "ffmpeg -version"`)
so you know whether a Claude Code restart is needed. If C5 (`claude` CLI) is missing, MCP registration in G3
falls back to editing `~/.claude.json` (the bash installer does this; on Windows ask the user to make the CLI available).

## 5. Phase 3: install engines and toolkits

### 5.1 Get the kit (repo with installer, validation project, spec)
```
git clone -b ccr-577f2d7f-ysj13d https://github.com/Stephenmalii/Stephenmalii.git "<STUDIO>/kit"
```
If `kit` exists, `git -C kit pull --ff-only`. If the repository is unreachable, recreate the validation files
from the Appendix of this prompt (they are complete) and skip only G3, reporting it as "requires repository access".

### 5.2 Sound-design kit (G3)
Read `kit/audio-tools-installer/install.ps1` (or `install.sh`) **before running it** and tell the user it:
clones earshot and Clipwing skills from GitHub, installs CPU torch (~2 GB) and earshot listening models
(~1.1 GB, skippable with `-SkipModels`), registers the user-scope MCP server `earshot`, copies skills into
`~/.claude/skills`, copies the starter SFX library to `~/sfx-library/starter`, and appends a section to
`~/.claude/CLAUDE.md`. Back up `~/.claude/CLAUDE.md` and `~/.claude.json` first. Ask whether to include the models.
Windows:
```
Set-ExecutionPolicy -Scope Process Bypass -Force; & "<STUDIO>\kit\audio-tools-installer\install.ps1"   # add -SkipModels if the user said so
```
For an exact earshot match afterwards: `git -C ~/ai-audio-tools/earshot checkout 7a7f7c5c70d4a763a1eca4b3666af7c77e313f97`
(only if `earshot --version` differs from 1.0.0 or tests fail). Verify: `claude mcp list`, `earshot --version`,
count `~/sfx-library/starter/**/*.mp3` = 99, `~/sfx-library/test/test_chime.wav` exists.

### 5.3 Studio Python venv (P2–P4)
Windows (PowerShell):
```
py -3.12 -m venv "<STUDIO>\.venv"
& "<STUDIO>\.venv\Scripts\python.exe" -m pip install --upgrade pip
& "<STUDIO>\.venv\Scripts\python.exe" -m pip install edge-tts==7.4.2 kokoro-onnx==0.6.1 soundfile==0.14.0 yt-dlp
```
macOS/Linux: `python3 -m venv STUDIO/.venv && STUDIO/.venv/bin/python -m pip install …` (same packages).
Put `STUDIO/.venv/Scripts` (Windows) or `STUDIO/.venv/bin` first on PATH **for the commands that need it**
(`hyperframes tts` looks for the Kokoro Python package on PATH). Ask before adding it to the persistent user PATH.
Test edge-tts:
```
"<STUDIO>/.venv/Scripts/edge-tts" --voice en-US-ChristopherNeural --text "Narrator test." --write-media vo_edge_test.mp3
```
Voices the vox skill uses: `en-US-ChristopherNeural`, `en-GB-RyanNeural`, `en-US-JennyNeural`.

### 5.4 HyperFrames (N2)
```
npx --yes hyperframes@0.8.34 doctor
npx --yes hyperframes@0.8.34 browser ensure
npx --yes hyperframes@0.8.34 tts "HyperFrames voice test." --voice af_heart --output hf_tts_test.wav
```
Must show Node, FFmpeg, FFprobe and Chrome OK; whisper-cpp, MusicGen and Docker are optional. On Linux x64, if
install exits 1 silently, re-run with `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` (onnxruntime-node 1.21.1's CUDA
tarball returns 404).

### 5.5 video-edit toolkit (G1)
If `~/.claude/skills/video-edit` exists: if it has `scripts/setup.py`, `git fetch` and check out the pinned
commit. If it is a different folder (for example only a SKILL.md), back it up first. Otherwise:
```
git clone https://github.com/tenfoldmarc/video-edit-skill "$HOME/.claude/skills/video-edit"
git -C "$HOME/.claude/skills/video-edit" checkout 3f01f2ebad12e1c6916eb66e32d6b816a3c7b41d
python "$HOME/.claude/skills/video-edit/scripts/setup.py"          # Windows: python or py -3.12; macOS/Linux: python3
python "$HOME/.claude/skills/video-edit/tests/test_platform.py"
```
`setup.py` must end with `READY`. It builds `.venv` (faster-whisper 1.2.1, `av>=11,<19`, pillow), downloads six
template SFX and writes `.platform.json`. Read the toolkit's own `SKILL.md`, `references/*.md` and
`WINDOWS_TEST.md`. **Important:** the account-synced `video-edit` skill text says `zsh setup.sh` / `zsh cutout.sh`.
Those are obsolete wrappers. Always call `setup.py` / `cutout.py` with Python (works on all OSes).
Do not create `config.json` with invented values: it is filled on the first real `/video-edit` run by asking the user.

### 5.6 watch-video toolkit (G2)
```
git clone -q https://github.com/bradautomates/claude-video.git "$HOME/.cache/watch-video/claude-video"
git -C "$HOME/.cache/watch-video/claude-video" checkout -q 03ceb42f7fa2c4439aca01752118044baabffb8f
python "$HOME/.cache/watch-video/claude-video/skills/watch/scripts/setup.py" --json
```
Do not choose the engine for the user: if `first_run` is true, record that the user picks `gemini` or `local` on first use.

### 5.7 Skills (layer A)
1. List the skills Claude Code sees (`~/.claude/skills/**/SKILL.md`, including any `synced/` folder).
2. Compare with the inventory in §1. The source checksums (sha256, first 16 hex chars) let you confirm identical
   versions: remotion-motion-graphics `a97727464d0b0f44`, video-edit `dd5f9c450342963d`, vox-animation
   `03eb914d8ac32fcf`, brag `8ce09178a44f8bcc`, logo-animation `e647f86a286d567b`, broll-auto-editor
   `a1f1b30a041ee3b1`, shortform-video-clipper `65a9f5b3819d8745`, watch-video `cd85fc465881d3b0`.
   A different checksum is not a failure. Report it ("account copy differs from audit").
3. If account-synced skills are **absent**, do not invent replacements. Report "requires the user to sign
   Claude Code into the same claude.ai account (or enable those skills in claude.ai settings)" and continue. The
   toolkits installed above (video-edit's own SKILL.md, earshot, real-sfx, openverse-audio) still work.

## 6. Phase 4: create the validation project and scripts

Use the kit copy if present: `kit/VIDEO_EDITING_REPLICATION/validation/` (project `remotion-replica/`, scripts
`check_environment.py`, `ffmpeg_capability_tests.py`, `make_test_assets.py`, `qa_render.py`). Otherwise create
every file **exactly** as given in the Appendix. Copy the project to `STUDIO/remotion-replica`, then:
```
cd STUDIO/remotion-replica
npm install
npx remotion browser ensure
python ../kit/VIDEO_EDITING_REPLICATION/validation/scripts/check_environment.py
```
`check_environment.py` must print `READY`. Fix every FAIL line before continuing.

## 7. Phase 5: functional validation (all must actually run)

### 7.1 Capability tests (ffmpeg layer used by video-edit, broll, clipper, vox, real-sfx)
```
python <scripts>/ffmpeg_capability_tests.py STUDIO/capability-tests
```
Expected: **17/17 passed**: import/probe, frame-exact trim, concat, 16:9→9:16, resolution/fps change, PiP overlay,
drawtext animation, ASS karaoke + SRT caption burn-in, xfade transition, music trim/fade/volume, sidechain ducking,
SFX placement + layered mix, voiceover tempo-fit + mux, extract/denoise/compress/EQ/loudnorm, silence detection,
VP9 alpha WebM, export presets (H.264 master, 720p phone copy, ProRes, WebM).

### 7.2 Assets for the sample video
```
python <scripts>/make_test_assets.py STUDIO/remotion-replica --sfx-lib "$HOME/sfx-library/starter" --tts auto
```
With `STUDIO/.venv` first on PATH. It creates `footage.mp4` (synthetic 10 s clip, or `--footage <real clip>` if
the user supplies one), `music.wav` (synthesized pad bed: the remotion skill's documented fallback; the source
system has no music library), four SFX copied from the CC0 starter library, and `vo1.wav`/`vo2.wav` (edge-tts, then
Kokoro). It must report a real voiceover engine, not "SILENT PLACEHOLDER".

### 7.3 Intro, outro and full render
```
npx remotion render src/index.ts IntroOnly out/intro.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite
npx remotion render src/index.ts OutroOnly out/outro.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite
npx remotion render src/index.ts Replica   out/replica_raw.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite
python <scripts>/qa_render.py out/replica_raw.mp4 out/replica_final.mp4
```
`--color-space=bt709` is required: without it Remotion writes full-range yuvj420p, which QA rejects.
Expected QA: 8/8 PASS (H.264, 1920×1080, 30 fps, yuv420p, AAC 48 kHz stereo, loudness within 2 LU of -14 LUFS,
no silent gap > 0.5 s, contact sheet). Source result: 14.30 s, -15.3 LUFS, -1.4 dBFS peak.

### 7.4 Look at the frames (mandatory)
Open `out/replica_final.sheet.png` with your file-reading tool and check each of the 8 frames:
spark logo forming → "Studio Replica" wordmark + tagline → "Assembled automatically" over dimmed footage →
"Music. Motion. Sound." + lower-third card → "Replication verified" + "Thanks for watching" pill. Text must be
readable and inside the frame, hero word purple, no fallback font (Inter is bundled). Also extract 2 frames each
from `intro.mp4` and `outro.mp4`. If anything is wrong: fix, re-render with `--overwrite`, re-inspect.

### 7.5 Audio sync checks
- Narration: `ffmpeg -ss 2.6 -t 4.5 -i out/replica_final.mp4 -vn vo_window.wav`, then `-af volumedetect` should show
  speech-level audio. Narration lines start at frames 86 and 218 (2.87 s, 7.27 s).
- SFX timing (from `src/Video.tsx`): hit at frame 0 under the logo pop; whoosh at frame 75 (2.50 s), 3 frames before
  the slide transition starts (frame 78); click at frame 84; riser frames 291→336 into the fade transition that starts
  at frame 336; second whoosh at frame 334 (11.13 s). Total 426 frames = 14.20 s of picture (the file measures
  14.30 s because AAC audio frames pad the end).
- If earshot is installed, also run `earshot describe out/replica_final.mp4` or its MCP `timeline` tool and report
  what it hears (optional).

### 7.6 Skill smoke tests (proves the real workflows, not just the test project)
1. **remotion-motion-graphics**: ask yourself, as a user would: "Make a 6-second 1080×1920 vertical intro that says
   'Studio ready' with a logo sting and a whoosh." Follow that skill fully (theme, five layers, render, frame check).
2. **video-edit**: only if the user provides a short talking-head clip. Otherwise run `setup.py` (READY) and
   `test_platform.py` (OK) and report "functional reel test awaits a user clip".
3. **vox-animation assemble**: create `projects/smoke/clips/block01.mp4` (10 s, from footage.mp4) and
   `voice/block01.wav` (vo1.wav), save the skill's `assemble.sh` (its "Reference C"), run it with Git Bash /
   bash, and confirm `final.mp4` is about 10.0 s (10.02 s on the source: AAC padding) with narration. The script calls `python3`. In Git Bash on Windows that
   may be the Store stub: if it fails, use a copy of the script with `python3` replaced by `python` (keep the
   skill's text unchanged and note the adaptation).
4. **brag / HyperFrames render** (verified on the source with these exact commands):
   ```
   cd STUDIO
   HYPERFRAMES_SKIP_SKILLS=1 npx --yes hyperframes@0.8.34 init hf-smoke --non-interactive --example blank
   cd hf-smoke
   npx --yes hyperframes@0.8.34 check
   npx --yes hyperframes@0.8.34 render --quality draft --output ../hf_smoke.mp4
   ```
   (PowerShell: `$env:HYPERFRAMES_SKIP_SKILLS='1'` first. That variable stops `init` from installing extra skills
   into `~/.claude/skills`.) Expected: `Check passed`, 0 errors; a 10.0 s 1920×1080 H.264 file. If `check` reports
   `sub_timeline_script_failure` for the jsDelivr GSAP URL, Chrome cannot reach or trust the CDN: copy
   `gsap.min.js` from `npm install gsap@3.14.2` (`node_modules/gsap/dist/`) next to `index.html`, point the
   `<script src>` at it, and re-run (that is how the source verified it behind a TLS-intercepting proxy).
5. **Sound kit**: `earshot make "a soft bright chime" -o chime.wav`; `python ~/ai-audio-tools/openverse-audio/openverse_sfx.py --query "whoosh" --license cc0 --limit 3` (search only).

## 8. Phase 6: write `STUDIO/CLAUDE.md`

Create a project CLAUDE.md (do not overwrite an existing one; back it up and merge) containing:
1. Architecture (the three layers, the diagram from §1).
2. Component table with installed versions and paths **as found on this machine**.
3. Which skill to use for which request (motion graphics → remotion-motion-graphics; talking-head reel →
   video-edit; explainer with narration → vox-animation; launch video → brag; logo → logo-animation; B-roll →
   broll-auto-editor; clips → shortform-video-clipper; watch/summarize → watch-video; SFX → real-sfx/earshot/openverse).
4. How to: start a Remotion project (package.json pins), add background music (`<Audio volume={fn}>`, 0.2–0.3,
   duck to ~0.12 under VO, fades), add SFX (`<Sequence from={hit-2}>`, SFX gain ≤ voice, library at
   `~/sfx-library`), motion graphics (five-layer stack, springs, stagger 3–6 frames, exits faster than entrances),
   text animation (word-by-word spring, pixel gaps, one hero word), intros/outros (5 s sting structure),
   voiceover (edge-tts voices / `hyperframes tts --voice af_heart`), render/export (`--codec h264 --crf 16
   --color-space=bt709`, phone copy 720p crf 27, loudnorm -14 LUFS), the mandatory frame-inspection loop.
5. Exact commands for this OS and shell (venv paths, `npx --yes hyperframes@0.8.34`, `python` vs `python3`).
6. Do-not-touch list: hyperframes pinned at 0.8.34; all `@remotion/*` at one identical version; faster-whisper
   1.2.1 with `av<19`; the `earshot` MCP registration; `~/sfx-library/**/ATTRIBUTION.md` and `metadata.json`
   (license logs, never rewrite); never modify users' original footage.
7. Troubleshooting: PATH after winget (restart Claude Code), Store `python` stub, ARM64 needs x64 Python,
   `ONNXRUNTIME_NODE_INSTALL_CUDA=skip` (Linux), `--color-space=bt709`, missing fonts (bundle the font files),
   `subtitles=` needs a relative path on Windows, Defender blocking a freshly downloaded browser, edge-tts needs
   internet (fallback Kokoro), HyperFrames Kokoro needs the venv on PATH.

## 9. Phase 7: final report

Write `STUDIO/INSTALL_REPORT.md` with: machine facts; every command run that failed and how it was fixed; the
gap table before and after; this comparison table filled in with **evidence** (command + result):

| Component | Source (audited) | This machine | Status |
|---|---|---|---|
| Video processing | ffmpeg 6.1.1 full | | |
| Audio processing | ffmpeg filters + loudnorm/sidechain | | |
| Motion graphics | Remotion 4.0.548 + Chromium | | |
| HTML motion / inserts / cutout | HyperFrames 0.8.34 | | |
| Text animation + captions | Remotion springs, libass ASS/SRT, @remotion/captions | | |
| Intro / outro | IntroOnly / OutroOnly compositions | | |
| Music integration | `<Audio>` volume automation + ffmpeg fades/ducking | | |
| Sound effects | starter library (99 CC0) + Real SFX + earshot | | |
| Voiceover | edge-tts 7.4.2 (online) / Kokoro 0.6.1 (local) | | |
| Transcription | faster-whisper 1.2.1 | | |
| Rendering / export | H.264 crf 16 bt709, AAC 48 k, -14 LUFS | | |
| Automation | skills + toolkit scripts | | |
| Skills present | 8 executable + 7 prompt-only (account-synced) | | |

Status values: Fully replicated · Replicated with documented adaptation · Partially replicated · Not replicated ·
Requires credentials · Requires manual intervention · Not applicable. Never mark "Fully replicated" without a
passing test. End with the outstanding manual actions for the user and the path to `out/replica_final.mp4`.

Begin with Phase 1 now.

---

## Appendix: validation files (create exactly as written if the repository copy is unavailable)

Directory layout:
```
validation/
  remotion-replica/
    package.json  .gitignore
    public/fonts/  Inter-Medium.otf Inter-Bold.otf Inter-ExtraBold.otf  (SIL OFL 1.1; download from
                   https://github.com/rsms/inter/releases, file family "Inter", or install Inter and copy)
    src/index.ts  src/Root.tsx  src/Video.tsx  src/theme.ts  src/fonts.ts
    src/components/Layers.tsx  src/scenes/Intro.tsx  src/scenes/Body.tsx  src/scenes/Outro.tsx
  scripts/
    check_environment.py  ffmpeg_capability_tests.py  make_test_assets.py  qa_render.py
```

### `validation/remotion-replica/package.json`

```json
{
  "name": "remotion-replica-validation",
  "private": true,
  "description": "Validation composition for the replicated video-editing environment (intro, footage, kinetic text, transitions, outro, music, SFX, voiceover).",
  "scripts": {
    "studio": "remotion studio src/index.ts",
    "render": "remotion render src/index.ts Replica out/replica_raw.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite",
    "render:intro": "remotion render src/index.ts IntroOnly out/intro.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite",
    "render:outro": "remotion render src/index.ts OutroOnly out/outro.mp4 --codec h264 --crf 16 --color-space=bt709 --overwrite"
  },
  "dependencies": {
    "@remotion/captions": "4.0.548",
    "@remotion/cli": "4.0.548",
    "@remotion/google-fonts": "4.0.548",
    "@remotion/motion-blur": "4.0.548",
    "@remotion/transitions": "4.0.548",
    "react": "19.3.1",
    "react-dom": "19.3.1",
    "remotion": "4.0.548"
  }
}
```

### `validation/remotion-replica/.gitignore`

```text
node_modules/
out/
public/*
!public/.gitkeep
!public/fonts/
```

### `validation/remotion-replica/src/index.ts`

```ts
import {registerRoot} from 'remotion';
import {Root} from './Root';
registerRoot(Root);
```

### `validation/remotion-replica/src/Root.tsx`

```tsx
import React from 'react';
import {Composition} from 'remotion';
import {Video, TOTAL} from './Video';
import {Intro} from './scenes/Intro';
import {Outro} from './scenes/Outro';
export const Root: React.FC = () => <>
  <Composition id="Replica" component={Video} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />
  <Composition id="IntroOnly" component={Intro} durationInFrames={90} fps={30} width={1920} height={1080} />
  <Composition id="OutroOnly" component={Outro} durationInFrames={90} fps={30} width={1920} height={1080} />
</>;
```

### `validation/remotion-replica/src/Video.tsx`

```tsx
import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useVideoConfig} from 'remotion';
import {TransitionSeries, linearTiming, springTiming} from '@remotion/transitions';
import {slide} from '@remotion/transitions/slide';
import {fade} from '@remotion/transitions/fade';
import {Intro} from './scenes/Intro';
import {Body} from './scenes/Body';
import {Outro} from './scenes/Outro';
export const INTRO = 90, BODY = 270, OUTRO = 90, T = 12;
export const TOTAL = INTRO + BODY + OUTRO - 2 * T; // 426
const VO1 = INTRO - T + 8, VO2 = INTRO - T + 140; // narration start frames
export const Video: React.FC = () => {
  const {fps} = useVideoConfig();
  const vo = (f: number) => (f >= VO1 && f < VO1 + 4.0 * fps) || (f >= VO2 && f < VO2 + 3.2 * fps);
  // music: fade in, duck under narration, fade out
  const music = (f: number) => {
    const fadeIn = interpolate(f, [0, 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const fadeOut = interpolate(f, [TOTAL - 30, TOTAL], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return (vo(f) ? 0.12 : 0.3) * fadeIn * fadeOut;
  };
  return <AbsoluteFill>
    <TransitionSeries>
      <TransitionSeries.Sequence durationInFrames={INTRO}><Intro /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={slide({direction: 'from-right'})} timing={springTiming({config: {damping: 200}, durationInFrames: T})} />
      <TransitionSeries.Sequence durationInFrames={BODY}><Body /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={fade()} timing={linearTiming({durationInFrames: T})} />
      <TransitionSeries.Sequence durationInFrames={OUTRO}><Outro /></TransitionSeries.Sequence>
    </TransitionSeries>
    <Audio src={staticFile('music.wav')} volume={music} />
    <Sequence from={VO1}><Audio src={staticFile('vo1.wav')} volume={1} /></Sequence>
    <Sequence from={VO2}><Audio src={staticFile('vo2.wav')} volume={1} /></Sequence>
    {/* SFX land 2-3 frames before their visual hits */}
    <Sequence from={0} durationInFrames={20}><Audio src={staticFile('hit.mp3')} volume={0.5} /></Sequence>
    <Sequence from={INTRO - T - 3} durationInFrames={30}><Audio src={staticFile('whoosh.mp3')} volume={0.6} /></Sequence>
    <Sequence from={INTRO - T + 6} durationInFrames={8}><Audio src={staticFile('click.mp3')} volume={0.35} /></Sequence>
    <Sequence from={INTRO + BODY - 2 * T - 45} durationInFrames={45}><Audio src={staticFile('riser.mp3')} volume={(f) => interpolate(f, [0, 45], [0.05, 0.45], {extrapolateRight: 'clamp'})} /></Sequence>
    <Sequence from={INTRO + BODY - 2 * T - 2} durationInFrames={25}><Audio src={staticFile('whoosh.mp3')} volume={0.6} /></Sequence>
  </AbsoluteFill>;
};
```

### `validation/remotion-replica/src/theme.ts`

```ts
import {Easing} from 'remotion';
import {FONT_FAMILY} from './fonts';
export const theme = {
  color: {base: '#0A0A0F', hero: '#7C3AED', accent: '#22D3EE', text: '#F4F4F5', dim: '#A1A1AA'},
  font: {display: `${FONT_FAMILY}, sans-serif`},
  ease: {out: Easing.out(Easing.cubic), inOut: Easing.inOut(Easing.cubic), in: Easing.in(Easing.cubic)},
  spring: {smooth: {damping: 200}, bouncy: {damping: 12, stiffness: 120}},
  clamp: {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const,
};
```

### `validation/remotion-replica/src/fonts.ts`

```ts
import {continueRender, delayRender, staticFile} from 'remotion';
// Inter (SIL OFL 1.1, see public/fonts/LICENSE-Inter-OFL.txt) is bundled so renders are identical offline and on
// any OS. Windows has no Inter system font; Google Fonts loading also fails behind TLS-intercepting proxies.
export const FONT_FAMILY = 'InterBundled';
const weights: Array<[string, string]> = [['500', 'Inter-Medium.otf'], ['700', 'Inter-Bold.otf'], ['800', 'Inter-ExtraBold.otf']];
if (typeof document !== 'undefined') {
  const handle = delayRender('Loading bundled Inter');
  Promise.all(weights.map(([w, f]) => new FontFace(FONT_FAMILY, `url(${staticFile(`fonts/${f}`)}) format('opentype')`, {weight: w}).load()))
    .then((faces) => { faces.forEach((ff) => document.fonts.add(ff)); continueRender(handle); })
    .catch((err) => { console.error(err); continueRender(handle); });
}
```

### `validation/remotion-replica/src/components/Layers.tsx`

```tsx
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
export const Mesh: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: `radial-gradient(circle at ${40 + Math.sin(f / 55) * 12}% 38%, ${theme.color.hero}99, transparent 55%), radial-gradient(circle at ${62 + Math.cos(f / 70) * 12}% 72%, ${theme.color.accent}55, transparent 50%), ${theme.color.base}`}} />;
};
export const Finish: React.FC = () => {
  const f = useCurrentFrame();
  const grain = `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;
  return <>
    <AbsoluteFill style={{background: theme.color.hero, mixBlendMode: 'soft-light', opacity: 0.2}} />
    <AbsoluteFill style={{backgroundImage: grain, backgroundPosition: `${(f * 7) % 220}px ${(f * 13) % 220}px`, opacity: 0.06, mixBlendMode: 'overlay'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 56%, rgba(0,0,0,0.3) 100%)'}} />
  </>;
};
export const Words: React.FC<{text: string; start: number; size: number; heroIndex?: number; exitAt?: number}> = ({text, start, size, heroIndex = -1, exitAt}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const out = exitAt === undefined ? 0 : interpolate(f, [exitAt, exitAt + 10], [0, 1], {...theme.clamp, easing: theme.ease.in});
  return <div style={{display: 'flex', gap: size * 0.28, flexWrap: 'wrap', justifyContent: 'center', opacity: 1 - out, transform: `translateY(${-30 * out}px)`}}>
    {text.split(' ').map((w, i) => {
      const p = spring({frame: f - start - i * 3, fps, config: theme.spring.smooth});
      return <span key={i} style={{fontFamily: theme.font.display, fontWeight: 800, fontSize: size, letterSpacing: '-0.03em', lineHeight: 1.05, color: i === heroIndex ? theme.color.hero : theme.color.text, opacity: p, transform: `translateY(${interpolate(p, [0, 1], [40, 0], theme.clamp)}px) scale(${interpolate(p, [0, 1], [0.94, 1], theme.clamp)})`, textShadow: '0 10px 40px rgba(0,0,0,.5)'}}>{w}</span>;
    })}
  </div>;
};
```

### `validation/remotion-replica/src/scenes/Intro.tsx`

```tsx
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Mesh, Finish, Words} from '../components/Layers';
// 3s logo sting: mark-in -> wordmark -> tagline -> breathe
export const Intro: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const m = spring({frame: f, fps, config: theme.spring.bouncy});
  const rays = 12;
  return <AbsoluteFill>
    <Mesh />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 40}}>
      <div style={{width: 160, height: 160, position: 'relative', transform: `scale(${m * (1 + Math.sin(f / 22) * 0.015)}) rotate(${interpolate(m, [0, 1], [-120, 0])}deg)`, filter: `drop-shadow(0 0 24px ${theme.color.hero})`}}>
        {Array.from({length: rays}).map((_, i) => {
          const r = spring({frame: f - 4 - i * 1.2, fps, config: theme.spring.smooth});
          return <div key={i} style={{position: 'absolute', left: 74, top: 0, width: 12, height: 80, borderRadius: 6, background: theme.color.hero, transformOrigin: '6px 80px', transform: `rotate(${(360 / rays) * i}deg) scaleY(${r})`}} />;
        })}
      </div>
      <Words text="Studio Replica" start={18} size={130} heroIndex={1} />
      <div style={{fontFamily: theme.font.display, fontWeight: 500, fontSize: 42, color: theme.color.dim, opacity: interpolate(f, [45, 60], [0, 1], {...theme.clamp, easing: theme.ease.out}), transform: `translateY(${interpolate(f, [45, 60], [20, 0], {...theme.clamp, easing: theme.ease.out})}px)`}}>motion graphics pipeline test</div>
    </AbsoluteFill>
    <Finish />
  </AbsoluteFill>;
};
```

### `validation/remotion-replica/src/scenes/Body.tsx`

```tsx
import React from 'react';
import {AbsoluteFill, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Finish, Words} from '../components/Layers';
// footage layer (Ken Burns) + kinetic headline + lower-third caption
export const Body: React.FC = () => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const s = interpolate(f, [0, 270], [1, 1.08], {...theme.clamp, easing: theme.ease.inOut});
  const card = interpolate(f, [130, 150], [0, 1], {...theme.clamp, easing: theme.ease.out});
  return <AbsoluteFill style={{background: theme.color.base}}>
    <AbsoluteFill style={{transform: `scale(${s}) translateX(${interpolate(f, [0, 270], [0, -30], theme.clamp)}px)`, filter: 'brightness(0.38) saturate(0.6)'}}>
      <OffthreadVideo src={staticFile('footage.mp4')} muted />
    </AbsoluteFill>
    <AbsoluteFill style={{background: 'linear-gradient(180deg, transparent 22%, rgba(10,10,15,.72) 40%, rgba(10,10,15,.72) 60%, transparent 78%)'}} />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: 140}}>
      <Words text="Assembled automatically" start={8} size={120} heroIndex={1} exitAt={115} />
    </AbsoluteFill>
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: 140}}>
      <Words text="Music. Motion. Sound." start={135} size={120} heroIndex={1} exitAt={durationInFrames - 12} />
    </AbsoluteFill>
    <div style={{position: 'absolute', left: 120, bottom: 110, padding: '18px 30px', borderRadius: 18, background: 'rgba(10,10,15,.72)', fontFamily: theme.font.display, fontSize: 34, fontWeight: 500, color: theme.color.text, opacity: card, transform: `translateX(${interpolate(card, [0, 1], [-40, 0])}px)`}}>footage layer · OffthreadVideo · Ken Burns</div>
    <Finish />
  </AbsoluteFill>;
};
```

### `validation/remotion-replica/src/scenes/Outro.tsx`

```tsx
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {theme} from '../theme';
import {Mesh, Finish, Words} from '../components/Layers';
export const Outro: React.FC = () => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const pill = spring({frame: f - 20, fps, config: theme.spring.bouncy});
  const out = interpolate(f, [durationInFrames - 12, durationInFrames], [1, 0], {...theme.clamp, easing: theme.ease.in});
  return <AbsoluteFill style={{opacity: out}}>
    <Mesh />
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 48}}>
      <Words text="Replication verified" start={4} size={120} heroIndex={1} />
      <div style={{padding: '20px 44px', borderRadius: 999, background: theme.color.hero, fontFamily: theme.font.display, fontWeight: 700, fontSize: 44, color: theme.color.text, transform: `scale(${pill * (1 + Math.sin(f / 22) * 0.015)})`, boxShadow: `0 0 ${30 + Math.sin(f / 10) * 10}px ${theme.color.hero}`}}>Thanks for watching</div>
    </AbsoluteFill>
    <Finish />
  </AbsoluteFill>;
};
```

### `validation/scripts/check_environment.py`

```python
#!/usr/bin/env python3
"""Inventory this machine against the source video-editing environment specification.

Standard library only. Works on Windows (PowerShell / Git Bash), macOS and Linux.
  python check_environment.py            # table + exit code 0 when every REQUIRED item passes
  python check_environment.py --json     # machine-readable report
Reads nothing secret: environment variables are reported as set/unset only, never by value.
"""
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
IS_WIN = os.name == "nt"

# name -> (required?, why)
FFMPEG_ENCODERS = ["libx264", "libx265", "libvpx-vp9", "aac", "libmp3lame", "libopus", "prores_ks"]
FFMPEG_FILTERS = ["subtitles", "ass", "drawtext", "loudnorm", "sidechaincompress", "silencedetect", "afftdn",
                  "zscale", "amix", "adelay", "atempo", "alphamerge", "ebur128"]


def run(cmd, timeout=60):
    exe = shutil.which(cmd[0])
    if not exe:
        return None
    try:
        r = subprocess.run([exe] + cmd[1:], capture_output=True, text=True, timeout=timeout,
                           stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:  # noqa: BLE001
        return f"ERROR {e}"


def first(pattern, text, default="?"):
    m = re.search(pattern, text or "")
    return m.group(1) if m else default


def ver_tuple(s):
    return tuple(int(x) for x in re.findall(r"\d+", s)[:3]) or (0,)


results = []


def add(component, required, found, version, ok, note=""):
    results.append({"component": component, "required": required, "found": found, "version": version,
                    "status": "PASS" if ok else ("FAIL" if required else "MISSING (optional)"), "note": note})


def main():
    as_json = "--json" in sys.argv
    info = {"os": platform.system(), "release": platform.release(), "version": platform.version(),
            "machine": platform.machine(), "python": sys.version.split()[0], "cpus": os.cpu_count(),
            "home": str(HOME)}
    try:
        total, used, free = shutil.disk_usage(str(HOME))
        info["disk_free_gb"] = round(free / 1e9, 1)
    except OSError:
        info["disk_free_gb"] = None

    # --- core tools
    out = run(["ffmpeg", "-version"])
    v = first(r"ffmpeg version (\S+)", out, "")
    add("ffmpeg", True, bool(out), v, bool(out), "video/audio engine for every skill")
    if out:
        enc = run(["ffmpeg", "-hide_banner", "-encoders"]) or ""
        flt = run(["ffmpeg", "-hide_banner", "-filters"]) or ""
        miss_e = [e for e in FFMPEG_ENCODERS if not re.search(rf"\s{re.escape(e)}\s", enc)]
        miss_f = [f for f in FFMPEG_FILTERS if not re.search(rf"\s{re.escape(f)}\s", flt)]
        add("ffmpeg encoders", True, True, ",".join(sorted(set(FFMPEG_ENCODERS) - set(miss_e))), not miss_e,
            "missing: " + ",".join(miss_e) if miss_e else "")
        add("ffmpeg filters", True, True, f"{len(FFMPEG_FILTERS) - len(miss_f)}/{len(FFMPEG_FILTERS)}", not miss_f,
            "missing: " + ",".join(miss_f) if miss_f else "")
    out = run(["ffprobe", "-version"])
    add("ffprobe", True, bool(out), first(r"ffprobe version (\S+)", out, ""), bool(out))

    out = run(["node", "-v"])
    v = (out or "").strip()
    add("node (>=22)", True, bool(out), v, bool(out) and ver_tuple(v) >= (22,), "Remotion + HyperFrames runtime")
    out = run(["npm", "-v"])  # shutil.which resolves npm.cmd on Windows via PATHEXT
    add("npm", True, bool(out), (out or "").strip(), bool(out))

    pv = sys.version_info
    add("python (>=3.10)", True, True, platform.python_version(), pv >= (3, 10),
        "running interpreter: " + sys.executable)
    if IS_WIN and "WindowsApps" in sys.executable:
        results[-1]["note"] += " (Microsoft Store stub path: install python.org / winget Python instead)"
    if IS_WIN and platform.machine().lower() in ("arm64", "aarch64"):
        results[-1]["note"] += " ARM64: use x64 Python for faster-whisper"

    out = run(["git", "--version"])
    add("git", True, bool(out), first(r"git version (\S+)", out, ""), bool(out), "clones upstream skill toolkits")
    out = run(["claude", "--version"])
    add("claude (Claude Code CLI)", False, bool(out), (out or "").strip().splitlines()[0] if out else "", bool(out),
        "needed for 'claude mcp add earshot'")

    # --- python tools (any interpreter on PATH or common venvs)
    for name, exe, req, why in [
        ("edge-tts", "edge-tts", False, "vox-animation narration (Microsoft neural voices, free, online)"),
        ("yt-dlp", "yt-dlp", False, "watch-video / shortform-video-clipper downloads"),
        ("earshot CLI", "earshot", False, "procedural SFX + listening (audio-tools-installer)"),
    ]:
        out = run([exe, "--version"])
        add(name, req, bool(out), (out or "").strip().splitlines()[-1][:40] if out else "", bool(out), why)

    # --- directories / installed skill payloads
    skills_root = HOME / ".claude" / "skills"
    found_skills = {p.parent.name for p in skills_root.rglob("SKILL.md")} if skills_root.exists() else set()
    for s, req in [("remotion-motion-graphics", True), ("video-edit", True), ("vox-animation", True),
                   ("logo-animation", True), ("brag", False), ("broll-auto-editor", False),
                   ("shortform-video-clipper", False), ("watch-video", False),
                   ("earshot", False), ("real-sound", False), ("real-sfx", False), ("openverse-audio", False)]:
        add(f"skill: {s}", req, s in found_skills, "", s in found_skills,
            "" if s in found_skills else "not in ~/.claude/skills (may be served from claude.ai account instead)")
    for d, why in [(HOME / "ai-audio-tools" / "earshot" / ".venv", "earshot venv"),
                   (HOME / "sfx-library" / "starter", "99-file CC0 starter SFX library"),
                   (skills_root / "video-edit" / "scripts" / "setup.py", "video-edit toolkit scripts")]:
        add(f"path: {d}", False, d.exists(), "", d.exists(), why)

    # --- credentials: presence only
    for k in ["OPENVERSE_TOKEN", "GEMINI_API_KEY", "APIFY_TOKEN"]:
        add(f"env {k}", False, k in os.environ, "set" if k in os.environ else "unset", True, "optional, never printed")

    report = {"machine": info, "results": results,
              "ready": all(r["status"] == "PASS" for r in results if r["required"])}
    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print("Machine: " + ", ".join(f"{k}={v}" for k, v in info.items()))
        w = max(len(r["component"]) for r in results)
        for r in results:
            print(f"{r['status']:<19} {r['component']:<{w}}  {r['version']:<28} {r['note']}")
        print("\nREADY" if report["ready"] else "\nNOT READY (fix the FAIL lines)")
    sys.exit(0 if report["ready"] else 1)


if __name__ == "__main__":
    main()
```

### `validation/scripts/ffmpeg_capability_tests.py`

```python
#!/usr/bin/env python3
"""Individual capability tests for the ffmpeg layer the video skills drive (video-edit, broll-auto-editor,
shortform-video-clipper, vox-animation assemble, real-sfx mixing). Each test makes its own inputs, runs the same
kind of command the skill runs, and checks the output with ffprobe.

  python ffmpeg_capability_tests.py [workdir]      (default ./capability-tests)

Standard library only. All filter graphs avoid absolute paths (cwd = workdir), so Windows drive letters never
need escaping inside -vf subtitles=... .
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

FF, FP = shutil.which("ffmpeg"), shutil.which("ffprobe")
if not (FF and FP):
    sys.exit("ffmpeg/ffprobe not on PATH")
W = Path(sys.argv[1] if len(sys.argv) > 1 else "capability-tests").resolve()
W.mkdir(parents=True, exist_ok=True)
results = []


def ff(*a):
    r = subprocess.run([FF, "-v", "error", "-y", *a], cwd=W, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-300:])


def probe(f, entries="stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration"):
    out = subprocess.run([FP, "-v", "error", "-show_entries", entries, "-of", "json", str(W / f)], capture_output=True,
                         text=True, stdin=subprocess.DEVNULL).stdout
    return json.loads(out or "{}")


def v(f):
    return next(s for s in probe(f)["streams"] if s["codec_type"] == "video")


def dur(f):
    return float(probe(f)["format"]["duration"])


def vol(f):
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / f), "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr
    for line in out.splitlines():
        if "mean_volume" in line:
            return float(line.split(":")[1].split()[0])
    return -999.0


def test(name):
    def deco(fn):
        try:
            detail = fn()
            results.append((name, True, detail or ""))
        except Exception as e:  # noqa: BLE001
            results.append((name, False, str(e)[:200]))
        return fn
    return deco


# --- shared inputs
ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30", "-f", "lavfi", "-i", "sine=f=330:d=8", "-t", "8",
   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "src_land.mp4")
ff("-f", "lavfi", "-i", "smptehdbars=size=1920x1080:rate=30", "-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p", "src_b.mp4")
ff("-f", "lavfi", "-i", "sine=f=110:d=12", "-f", "lavfi", "-i", "sine=f=165:d=12", "-filter_complex", "amix=2,volume=2",
   "-ac", "2", "-ar", "48000", "music.wav")
ff("-f", "lavfi", "-i", "sine=f=600:d=3,volume=3", "-ar", "48000", "-ac", "1", "voice.wav")
ff("-f", "lavfi", "-i", "anoisesrc=d=0.6:c=pink,afade=t=out:st=0.1:d=0.5", "-ar", "48000", "-ac", "2", "sfx.wav")


@test("import + probe")
def _():
    s = v("src_land.mp4")
    assert (s["width"], s["height"], s["r_frame_rate"]) == (1920, 1080, "30/1"), s
    return f"{s['width']}x{s['height']} {s['r_frame_rate']}"


@test("trim (frame-exact, re-encode)")
def _():
    ff("-ss", "1.5", "-i", "src_land.mp4", "-frames:v", "90", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "trim.mp4")
    n = probe("trim.mp4", "stream=nb_frames")["streams"][0]["nb_frames"]
    assert int(n) == 90, n
    return "90 frames"


@test("sequence / concat demuxer")
def _():
    ff("-i", "src_b.mp4", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "b_a.mp4")
    ff("-i", "trim.mp4", "-c", "copy", "-bsf:a", "aac_adtstoasc", "a_c.mp4")
    (W / "list.txt").write_text("file 'trim.mp4'\nfile 'b_a.mp4'\n", encoding="utf-8")
    ff("-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "concat.mp4")
    d = dur("concat.mp4")
    assert 6.8 < d < 7.3, d
    return f"{d:.2f}s"


@test("aspect conversion 16:9 -> 9:16 (crop + scale)")
def _():
    ff("-i", "src_land.mp4", "-t", "2", "-vf", "crop=ih*9/16:ih,scale=1080:1920,fps=30,setsar=1", "-c:v", "libx264",
       "-pix_fmt", "yuv420p", "-an", "vertical.mp4")
    s = v("vertical.mp4")
    assert (s["width"], s["height"]) == (1080, 1920), s
    return "1080x1920"


@test("resolution + frame-rate conversion (720p60)")
def _():
    ff("-i", "src_land.mp4", "-t", "2", "-vf", "scale=1280:720,fps=60", "-c:v", "libx264", "-an", "r720p60.mp4")
    s = v("r720p60.mp4")
    assert (s["height"], s["r_frame_rate"]) == (720, "60/1"), s
    return "1280x720 @60"


@test("layering / picture-in-picture overlay with fade")
def _():
    ff("-i", "src_land.mp4", "-i", "src_b.mp4", "-t", "3", "-filter_complex",
       "[1:v]scale=640:-2,format=yuva420p,fade=t=in:d=0.5:alpha=1[pip];[0:v][pip]overlay=W-w-60:60", "-an",
       "-c:v", "libx264", "overlay.mp4")
    return f"{dur('overlay.mp4'):.1f}s"


@test("text: drawtext animated (alpha + slide)")
def _():
    ff("-i", "src_b.mp4", "-t", "2", "-vf",
       "drawtext=text='Kinetic':fontsize=120:fontcolor=white:x=(w-tw)/2:y=h/2-60+40*max(0\\,1-t/0.5):alpha='min(1,t/0.5)'",
       "-c:v", "libx264", "drawtext.mp4")
    return "ok"


@test("captions: ASS karaoke burn-in (libass)")
def _():
    (W / "caps.ass").write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,84,&H00FFFFFF,&H007AE6FA,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,0,2,60,60,520,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.80,Cap,,0,0,0,,{\\k40}word {\\k50}by {\\k60}word
""", encoding="utf-8")
    ff("-i", "vertical.mp4", "-vf", "subtitles=caps.ass", "-c:v", "libx264", "captions.mp4")
    (W / "caps.srt").write_text("1\n00:00:00,000 --> 00:00:01,500\nPlain SRT caption\n", encoding="utf-8")
    ff("-i", "vertical.mp4", "-vf", "subtitles=caps.srt:force_style='FontSize=22,Bold=1,Outline=2'", "-c:v", "libx264", "captions_srt.mp4")
    return "ASS + SRT"


@test("transition: xfade between clips")
def _():
    ff("-i", "trim.mp4", "-i", "src_b.mp4", "-filter_complex", "[0:v][1:v]xfade=transition=slideleft:duration=0.4:offset=2.6,format=yuv420p",
       "-an", "-c:v", "libx264", "xfade.mp4")
    return f"{dur('xfade.mp4'):.2f}s"


@test("music: trim + fade in/out + volume")
def _():
    ff("-i", "music.wav", "-t", "6", "-af", "afade=t=in:d=1,afade=t=out:st=5:d=1,volume=0.3", "music_bed.wav")
    assert abs(dur("music_bed.wav") - 6) < 0.05
    return f"bed mean {vol('music_bed.wav'):.1f} dB"


@test("ducking: sidechaincompress music under voice")
def _():
    ff("-i", "music_bed.wav", "-i", "voice.wav", "-filter_complex",
       "[1:a]adelay=1000|1000,apad,asplit[vo][sc];[0:a][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300[duck];"
       "[duck][vo]amix=inputs=2:duration=first:normalize=0", "-ar", "48000", "ducked.wav")
    return f"{dur('ducked.wav'):.1f}s"


@test("SFX placement: adelay at exact times + layered amix")
def _():
    ff("-i", "music_bed.wav", "-i", "sfx.wav", "-i", "sfx.wav", "-filter_complex",
       "[1:a]adelay=1433|1433,volume=0.75[s1];[2:a]adelay=3933|3933,volume=0.75[s2];[0:a][s1][s2]amix=inputs=3:duration=first:normalize=0",
       "sfx_mix.wav")
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / "sfx_mix.wav"), "-af", "silencedetect=n=-60dB:d=0.05",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    return "placed at 1.433s, 3.933s"


@test("voiceover: tempo fit (atempo) + placement + mux to video")
def _():
    ff("-i", "voice.wav", "-af", "atempo=1.2,adelay=250|250,apad", "-t", "3", "vo_fit.wav")
    ff("-i", "trim.mp4", "-i", "vo_fit.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "vo_video.mp4")
    return f"{dur('vo_video.mp4'):.2f}s"


@test("audio processing: extract, denoise (afftdn), compress, EQ, loudnorm")
def _():
    ff("-i", "src_land.mp4", "-vn", "-ac", "1", "-ar", "48000", "extracted.wav")
    ff("-i", "extracted.wav", "-af", "afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3,equalizer=f=3000:t=q:w=1:g=3,"
       "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "processed.wav")
    return f"mean {vol('processed.wav'):.1f} dB"


@test("silence detection (dead-air cutting input)")
def _():
    ff("-f", "lavfi", "-i", "sine=f=400:d=1", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-f", "lavfi", "-i", "sine=f=400:d=1",
       "-filter_complex", "[1:a]atrim=0:0.8[s];[0:a][s][2:a]concat=n=3:v=0:a=1", "gap.wav")
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / "gap.wav"), "-af", "silencedetect=n=-40dB:d=0.08", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    assert "silence_start" in out
    return "gap found"


@test("alpha video: VP9 WebM with alphamerge (HyperFrames insert format)")
def _():
    ff("-f", "lavfi", "-i", "color=c=red:s=640x360:d=1", "-f", "lavfi", "-i", "color=c=black:s=640x360:d=1",
       "-filter_complex", "[1:v]drawbox=x=100:y=60:w=440:h=240:color=white:t=fill[m];[0:v][m]alphamerge,format=yuva420p",
       "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "alpha.webm")
    tags = subprocess.run([FP, "-v", "error", "-show_entries", "stream_tags=alpha_mode", "-of", "csv=p=0", str(W / "alpha.webm")],
                          capture_output=True, text=True).stdout.strip()
    assert tags == "1", tags
    return "alpha_mode=1"


@test("export presets: H.264 master, phone copy, ProRes, WebM")
def _():
    ff("-i", "concat.mp4", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", "master.mp4")
    ff("-i", "concat.mp4", "-vf", "scale=-2:720", "-c:v", "libx264", "-crf", "27", "-c:a", "aac", "-b:a", "96k", "phone.mp4")
    ff("-i", "trim.mp4", "-c:v", "prores_ks", "-profile:v", "3", "-c:a", "pcm_s16le", "master.mov")
    ff("-i", "trim.mp4", "-c:v", "libvpx-vp9", "-b:v", "2M", "-c:a", "libopus", "web.webm")
    return ", ".join(f"{f}={(W / f).stat().st_size // 1024}KB" for f in ["master.mp4", "phone.mp4", "master.mov", "web.webm"])


w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} passed  (outputs in {W})")
sys.exit(1 if fails else 0)
```

### `validation/scripts/make_test_assets.py`

```python
#!/usr/bin/env python3
"""Create the inputs for the validation composition in <project>/public/.

  python make_test_assets.py <remotion-replica dir> [--sfx-lib DIR] [--tts auto|edge|kokoro|none]

  footage.mp4   10 s synthetic 1080p30 clip with its own audio track (stands in for camera footage;
                pass --footage FILE to use a real clip instead)
  music.wav     16 s detuned-sine pad bed, 48 kHz stereo (the remotion skill's documented fallback
                when no music asset exists)
  whoosh/hit/riser/click.mp3   copied from the CC0 starter library (~/sfx-library/starter by default)
  vo1.wav, vo2.wav             narration: edge-tts (vox-animation's engine, needs internet) or
                               HyperFrames' local Kokoro TTS (brag's engine). auto tries edge first.
Standard library only; every tool is called with an argument list (no shell), so paths with spaces work.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

LINES = ["This video was assembled automatically, from footage to final mix.",
         "Motion graphics, music, and sound effects, all in sync."]
SFX = {"whoosh": ("whoosh", "Fast_Swoosh"), "hit": ("hit", "Corporate_Rise-and-Hit"),
       "riser": ("riser", "Bright_riser"), "click": ("click", "mouse_clicks")}


def tool(name):
    p = shutil.which(name)
    if not p:
        sys.exit(f"{name} not found on PATH")
    return p


def ff(*args):
    subprocess.run([tool("ffmpeg"), "-v", "error", "-y", *args], check=True, stdin=subprocess.DEVNULL)


def dur(f):
    out = subprocess.run([tool("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(f)], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip()
    return float(out or 0)


def tts_edge(text, out_mp3):
    exe = shutil.which("edge-tts")
    cmd = [exe] if exe else [sys.executable, "-m", "edge_tts"]
    r = subprocess.run(cmd + ["--voice", "en-US-ChristopherNeural", "--text", text, "--write-media", str(out_mp3)],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    ok = r.returncode == 0 and out_mp3.exists() and out_mp3.stat().st_size > 1000
    if not ok and out_mp3.exists():
        out_mp3.unlink()  # a failed run leaves an empty file behind
    return ok


def tts_kokoro(text, out_wav):
    npx = shutil.which("npx")
    if not npx:
        return False
    r = subprocess.run([npx, "--yes", "hyperframes@0.8.34", "tts", text, "--voice", "af_heart", "--output",
                        str(out_wav)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return r.returncode == 0 and out_wav.exists() and out_wav.stat().st_size > 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--sfx-lib", default=str(Path.home() / "sfx-library" / "starter"))
    ap.add_argument("--footage")
    ap.add_argument("--tts", default="auto", choices=["auto", "edge", "kokoro", "none"])
    a = ap.parse_args()
    pub = Path(a.project) / "public"
    pub.mkdir(parents=True, exist_ok=True)

    if a.footage:
        ff("-i", a.footage, "-t", "10", "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30",
           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", str(pub / "footage.mp4"))
    else:
        ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30,hue=s=0.6", "-f", "lavfi", "-i", "sine=f=220:d=10",
           "-t", "10", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", str(pub / "footage.mp4"))
    pad = ("0.12*sin(2*PI*130.81*t)+0.10*sin(2*PI*164.81*t*1.002)+0.10*sin(2*PI*196*t*0.998)"
           "+0.08*sin(2*PI*246.94*t)+0.05*sin(2*PI*65.4*t)*(0.6+0.4*sin(2*PI*2*t))")
    ff("-f", "lavfi", "-i", f"aevalsrc={pad}:s=48000:d=16", "-af", "lowpass=f=1800,aecho=0.6:0.5:120:0.3",
       "-ac", "2", str(pub / "music.wav"))

    lib = Path(a.sfx_lib).expanduser()
    for out_name, (folder, stem) in SFX.items():
        cands = sorted((lib / folder).glob(f"{stem}*.mp3")) or sorted((lib / folder).glob("*.mp3"))
        if cands:
            shutil.copyfile(cands[0], pub / f"{out_name}.mp3")
        else:  # no library: synthesize a stand-in so the render never ships silent
            synth = {"whoosh": "anoisesrc=d=1.2:c=pink,afade=t=in:d=0.5,afade=t=out:st=0.6:d=0.6,highpass=f=300",
                     "hit": "sine=f=55:d=1.5,afade=t=out:st=0.05:d=1.4", "riser": "anoisesrc=d=2:c=white,afade=t=in:d=1.9,bandpass=f=2000",
                     "click": "anoisesrc=d=0.03:c=white,highpass=f=2000"}[out_name]
            ff("-f", "lavfi", "-i", synth, "-ac", "2", "-ar", "48000", str(pub / f"{out_name}.mp3"))
            print(f"WARN {out_name}: no file in {lib / folder}, synthesized a stand-in")

    engine = "none"
    for i, line in enumerate(LINES, 1):
        wav = pub / f"vo{i}.wav"
        ok = False
        if a.tts in ("auto", "edge"):
            mp3 = pub / f"vo{i}.edge.mp3"
            if tts_edge(line, mp3):
                ff("-i", str(mp3), "-ar", "48000", "-ac", "1", str(wav))
                mp3.unlink()
                ok, engine = True, "edge-tts"
        if not ok and a.tts in ("auto", "kokoro"):
            ok = tts_kokoro(line, wav)
            engine = "kokoro (hyperframes tts)" if ok else engine
        if not ok:
            ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "3.5", str(wav))
            engine = "SILENT PLACEHOLDER (no TTS engine worked)"
        if dur(wav) > 4.4:
            print(f"WARN vo{i}.wav is {dur(wav):.2f}s; Video.tsx ducks music for 4.0s/3.2s windows")
    for f in sorted(pub.iterdir()):
        if f.is_file() and f.name != ".gitkeep":
            print(f"{f.name:12} {dur(f):7.2f}s")
    print(f"voiceover engine: {engine}")


if __name__ == "__main__":
    main()
```

### `validation/scripts/qa_render.py`

```python
#!/usr/bin/env python3
"""Master and verify a rendered video: loudness-normalise the audio, probe the streams, measure loudness and
silence, and build a contact sheet of frames to LOOK at (the remotion skill's mandatory verification step).

  python qa_render.py <raw.mp4> <final.mp4> [--lufs -14] [--times 0.4,1.8,3.2,5.5,8.5,11,12.8,13.9]

Writes <final>.qa.json and <final>.sheet.png next to the final file. Exit 1 when a hard check fails.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def t(name):
    p = shutil.which(name)
    if not p:
        sys.exit(f"{name} not found")
    return p


def run(args):
    return subprocess.run(args, capture_output=True, text=True, stdin=subprocess.DEVNULL, encoding="utf-8",
                          errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("final")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--times", default="0.4,1.8,3.2,5.5,8.5,11,12.8,13.9")
    a = ap.parse_args()
    FF, FP = t("ffmpeg"), t("ffprobe")
    final = Path(a.final)
    r = run([FF, "-v", "error", "-y", "-i", a.raw, "-c:v", "copy", "-af", f"loudnorm=I={a.lufs}:TP=-1.5:LRA=11",
             "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(final)])
    if r.returncode:
        sys.exit("mastering failed: " + r.stderr[-400:])

    probe = json.loads(run([FP, "-v", "error", "-show_entries",
                            "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,pix_fmt:format=duration,size",
                            "-of", "json", str(final)]).stdout)
    v = next((s for s in probe["streams"] if s["codec_type"] == "video"), {})
    au = next((s for s in probe["streams"] if s["codec_type"] == "audio"), {})
    ebu = run([FF, "-hide_banner", "-i", str(final), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    summary = ebu[ebu.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1)) if "I:" in summary else None
    peak = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    sil = run([FF, "-hide_banner", "-i", str(final), "-af", "silencedetect=n=-45dB:d=0.5", "-f", "null", "-"]).stderr
    silences = re.findall(r"silence_start: (-?[\d.]+)", sil)

    shots = []
    for i, ts in enumerate(a.times.split(",")):
        p = final.with_name(f"{final.stem}.f{i}.png")
        run([FF, "-v", "error", "-y", "-ss", ts, "-i", str(final), "-frames:v", "1", "-vf", "scale=480:-2", str(p)])
        if p.exists():
            shots.append(p)
    sheet = final.with_name(f"{final.stem}.sheet.png")
    if shots:
        n = len(shots)
        cols = 4 if n >= 4 else n
        rows = -(-n // cols)
        ins = [x for p in shots for x in ("-i", str(p))]
        grid = "|".join(f"{(i % cols) * 480}_{(i // cols) * 270}" for i in range(n))
        run([FF, "-v", "error", "-y", *ins, "-filter_complex",
             f"{''.join(f'[{i}]' for i in range(n))}xstack=inputs={n}:layout={grid}:fill=black", str(sheet)])
        for p in shots:
            p.unlink()

    checks = {
        "video_h264": v.get("codec_name") == "h264",
        "video_1080p": (v.get("width"), v.get("height")) in ((1920, 1080), (1080, 1920)),
        "video_30fps": v.get("r_frame_rate") == "30/1",
        "yuv420p": v.get("pix_fmt") == "yuv420p",
        "audio_aac_48k_stereo": au.get("codec_name") == "aac" and au.get("sample_rate") == "48000" and au.get("channels") == 2,
        "loudness_within_2LU": lufs is not None and abs(lufs - a.lufs) <= 2.0,
        "no_silence_gaps_over_0.5s": not silences,
        "contact_sheet": sheet.exists(),
    }
    report = {"file": str(final), "duration_s": float(probe["format"]["duration"]), "size_bytes": int(probe["format"]["size"]),
              "video": v, "audio": au, "integrated_lufs": lufs, "true_peak_dbfs": peak.group(1) if peak else None,
              "silence_starts": silences, "checks": checks, "sheet": str(sheet)}
    final.with_name(f"{final.stem}.qa.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    for k, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {k}")
    print(f"duration {report['duration_s']:.2f}s  loudness {lufs} LUFS  peak {report['true_peak_dbfs']} dBFS")
    print(f"contact sheet: {sheet}  <- open it and LOOK at every frame before delivering")
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
```

=== END PROMPT ===
