# 05 — Cross-Platform Compatibility (source: Ubuntu 24.04 cloud container → destination: Windows 10/11 laptop)

## 1. Component-by-component

| Component | Linux source | Windows equivalent | Same component? | Notes |
|---|---|---|---|---|
| ffmpeg | apt 6.1.1 | `winget install --id Gyan.FFmpeg -e` (full build, 7.x) | yes (newer build) | needs libass/zimg/rubberband: full build has them |
| Node | 22.23.5 | `winget install --id OpenJS.NodeJS.LTS -e` (≥22) | yes | |
| Python | 3.13 | `winget install --id Python.Python.3.12 -e` | yes | 3.12 chosen for wheel coverage; use `py -3.12`, never the Store stub |
| Git | 2.43 | `winget install --id Git.Git -e` | yes | also enables Git Bash for Claude Code |
| Chromium | Playwright headless shell 1243 / Chrome for Testing 158 | `npx remotion browser ensure`, `npx --yes hyperframes@0.8.34 browser ensure` | yes (same vendor builds, downloaded per tool) | no `--browser-executable` needed on Windows |
| Remotion 4.0.548 | npm | npm | identical | ships its own ffmpeg/compositor binaries for win32-x64 |
| HyperFrames 0.8.34 | npm (needs `ONNXRUNTIME_NODE_INSTALL_CUDA=skip`) | npm (CUDA download not attempted on Windows) | identical | `remove-background` runs on CPU (no CoreML/CUDA): slower, upstream says "works, time depends on the processor" |
| faster-whisper 1.2.1 | pip | pip (x64 only) | identical | **Windows on ARM: install x64 Python**, no ARM wheels |
| edge-tts 7.4.2 | pip (blocked by source network) | pip, works on a normal connection | identical | |
| Kokoro (kokoro-onnx 0.6.1) | pip | pip | identical | `hyperframes tts` must find the venv's Python on PATH |
| earshot | venv `bin/` | venv `Scripts\` (installer adds it to user PATH) | identical | installer handles it (`install.ps1`) |
| Real SFX | python scripts | same | identical | set `PYTHONUTF8=1`; put JSON args in files (PowerShell quoting) |
| video-edit toolkit | `.py` scripts (zsh wrappers obsolete) | same `.py` scripts | identical | upstream `WINDOWS_TEST.md` is the reference test; it says Windows support is newer, unit-tested by simulation |
| vox `assemble.sh` | bash script embedded in the skill | run under **Git Bash** (`bash scripts/assemble.sh projects/<slug>`); it calls `python3`, so make sure `python3` resolves in Git Bash (or edit to `python`) | same script | see §3 |
| Fonts | Inter installed system-wide | not installed by default | adapted | validation project bundles Inter (OFL); skills use web fonts |
| Paths | `~/…` | `%USERPROFILE%\…` = `$HOME` in PowerShell | adapted | always quote paths (spaces in user names) |

**No essential component is substituted.** The only adaptations are path and shell syntax, Python 3.12
instead of 3.13, bundled fonts, and running bash scripts through Git Bash.

## 2. Claude Code on Windows
- Runs commands through **Git Bash** when Git for Windows is installed, otherwise **PowerShell**. Both must work. Skills written in bash syntax (`for f in …; do`, `$(…)`) need Git Bash.
- After any winget install, **quit and reopen Claude Code** so the new PATH is visible (winget changes PATH for new processes only).
- `python3` in PowerShell may open the Microsoft Store: use `python` or `py -3.12`. The video-edit toolkit tries `python3`, `python`, `py -3` in order.
- Long renders: run in the background and poll the file. Remotion and HyperFrames print progress.
- Windows Defender / Smart App Control can slow or block freshly downloaded `chrome-headless-shell.exe` / `ffmpeg.exe`. If a render hangs at "Getting composition", check Windows Security notifications.

## 3. Shell differences (examples)

| Task | Bash / Git Bash | PowerShell |
|---|---|---|
| env var for one command | `ONNXRUNTIME_NODE_INSTALL_CUDA=skip npm i` | `$env:ONNXRUNTIME_NODE_INSTALL_CUDA='skip'; npm i` |
| venv python | `.venv/bin/python` | `.venv\Scripts\python.exe` |
| activate | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` (needs `Set-ExecutionPolicy -Scope Process Bypass`) |
| null device | `/dev/null` | `$null` / `NUL` |
| ffmpeg `subtitles=` path | `subtitles=caps.ass` | use a **relative** path from the working dir; absolute `C:\` paths need `C\:/…` escaping |
| line continuation | `\` | `` ` `` |

## 4. Known Windows risks (not testable on the source)
1. Background cutout speed on a laptop CPU: measure and report (upstream asks for this).
2. `npx` first run may be slow behind antivirus scanning of `node_modules`.
3. HyperFrames `tts`/`transcribe` look for Python helpers. If `hyperframes doctor` shows `TTS (Kokoro) Not installed` even after pip, run it from a shell where the venv's `Scripts` folder is first on PATH.
4. Path length: enable long paths if npm reports `ENAMETOOLONG` (admin: `New-ItemProperty HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem -Name LongPathsEnabled -Value 1 -PropertyType DWORD -Force`). This is privileged, so ask first.
5. Synced skills: on the source they come from the claude.ai account into `~/.claude/skills/synced/…`. Whether Claude Code on Windows receives them depends on signing into the same account and on the product version. **Verify, don't assume** (checklist item S-1).
