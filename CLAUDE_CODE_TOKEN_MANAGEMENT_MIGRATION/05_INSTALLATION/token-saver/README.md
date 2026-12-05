# token-saver 0.2.0 (cross-platform)

Makes your computer do the heavy reading for free, so Claude reads a one-page summary and at most two small images.
0.2.0 is the cross-platform port of the original macOS-only 0.1.0 (kept unchanged in
`03_CONFIGURATION_FILES/original_configuration_files/token-saver`). Behaviour on macOS is the same as 0.1.0.

| Command | Use it for | macOS built-ins | Windows / Linux tools |
| --- | --- | --- | --- |
| `bin/prep-design <png/jpg/pdf>` | design screenshots and full-page PDF snapshots you want replicated | Vision (text + faces), PDFKit, sips | ffmpeg/ffprobe; OCR: Windows OCR (`bin/winocr.ps1`) or tesseract; PDFs: Poppler (pdftoppm/pdftotext) |
| `bin/prep-preview <file.html or URL> [--mobile]` | checking a page Claude built: fonts per role, links, broken images, overflow, console errors | WebKit | Node.js + Playwright Chromium |
| `bin/prep-video <video> [--range 4-7]` | footage to edit, or a motion-graphics render to check: shots, silent gaps, loudness, transcript, one timestamped contact sheet (+ a close-up sheet of a time range) | ffmpeg, optional whisper-cpp | same |

Outputs go beside the input: `name.prep/` (summary.md, overview.jpg, detail.jpg, text.txt), `name.preview/` (summary.md, desktop.jpg, mobile.jpg, report.json) or `name.vprep/` (summary.md, sheet.jpg, range.jpg, scenes.tsv, silences.tsv, transcript.txt).

The mod part (`hooks/register.ts`) adds a short "token rules" section to Claude's instructions and, the first time Claude goes to Read a raw PDF or a >300 KB image, sends back the prep command instead (a second Read goes through).
`classic-hooks/token_saver_hooks.py` does the same two things with ordinary settings.json hooks, for Claude Code builds that cannot load the mod (use one or the other, never both).

On Windows run the scripts as `python "<folder>/bin/prep-design" <file>` (Windows does not run `#!` scripts); the token rules already spell them that way.

## Install

**Windows 10/11** (PowerShell, not as admin), from this folder:
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1              # report missing tools
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -InstallDeps # also winget/npm-install them
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -Mode Classic # fallback without the mod engine
```
Tools (winget IDs): Python `Python.Python.3.12` (required), ffmpeg `Gyan.FFmpeg`, Poppler `oschwartz10612.Poppler`, Tesseract `UB-Mannheim.TesseractOCR` (only if Windows OCR is unavailable), Node.js `OpenJS.NodeJS.LTS` + `npm install playwright` and `npx playwright install chromium` inside `%USERPROFILE%\.claude\token-saver`.

**macOS**: `bash install.sh` (needs Xcode Command Line Tools; `brew install ffmpeg` for video).

**Linux**: copy the folder to `~/.claude/token-saver`, `chmod +x bin/prep-*`, install ffmpeg, poppler-utils, tesseract-ocr, and Node + Playwright, then add the folder to `env.CLAUDE_CODE_PLUGIN_DIRS` in `~/.claude/settings.json` (`:`-separated).

Transcripts (optional, all systems): whisper-cpp (`whisper-cli` on PATH) plus a model in `<folder>/models/`, e.g.
`https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin` (~140 MB), or `pip install openai-whisper`.

## Remove
Windows: `uninstall.ps1 [-RemoveFolder]`. macOS/Linux: delete `~/.claude/token-saver` and its `CLAUDE_CODE_PLUGIN_DIRS` entry (backup: `settings.json.bak-token-saver`).
