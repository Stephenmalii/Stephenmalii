# Required Windows adaptations

The full line-by-line change set is `port_0.1.0_to_0.2.0.diff` (original → port). Summary of every change and the
reason for it; none changes what the system does, only how it runs.

1. **Script invocation.** Windows does not honour `#!/usr/bin/env python3`. Rules and nudge messages now say
   `python "C:/Users/<you>/.claude/token-saver/bin/prep-design" "<file>"` on Windows (forward slashes work in Git Bash,
   PowerShell and cmd). `python` must resolve to a real Python 3.8+ (not the Microsoft Store alias).
2. **Text encoding.** Every text file is written and read as UTF-8 and subprocess output is decoded as UTF-8 with
   `errors="replace"`; installers also set `env.PYTHONUTF8=1`. Without this, summaries containing `→ ≈ ⚠ ×` crash
   under the Windows ANSI code page.
3. **OCR.** Apple Vision → Windows' built-in OCR engine through `bin/winocr.ps1` (Windows PowerShell 5.1, WinRT
   `Windows.Media.Ocr`; large images are scaled to the engine's `MaxImageDimension`). Fallback: tesseract
   (`winget install UB-Mannheim.TesseractOCR`; found in `C:\Program Files\Tesseract-OCR` even if not on PATH).
4. **PDF rendering + text layer.** PDFKit → Poppler (`winget install oschwartz10612.Poppler`): the original code's
   own non-mac branch (`pdftoppm -scale-to-x 1600`, `pdftotext -layout`).
5. **Image size/conversion.** `sips` → ffmpeg/ffprobe (`winget install Gyan.FFmpeg`): the original's own non-mac branch.
6. **Page rendering.** WebKit (`tssnap`) → Node.js + Playwright Chromium (`_snap_playwright.mjs`, original non-mac
   branch), with a correct `file:///C:/…` URL. Playwright is installed inside the mod folder so `require('playwright')`
   resolves from `bin/`.
7. **Video labels.** Windows font paths added for ffmpeg `drawtext`; the drive colon is escaped.
8. **Face/person detection.** No built-in Windows equivalent that works from a script without extra SDKs; the
   "People" line is simply absent from summaries (the original treated it as optional too: `faces()` returns `None`).
9. **Installer.** `install.sh` → `install.ps1` (copy with robocopy, timestamped settings backup, JSON merge done by
   Python so nothing else in settings.json is touched, `;` delimiter for `CLAUDE_CODE_PLUGIN_DIRS`, optional winget/npm
   installs only with `-InstallDeps`, Windows OCR self-test) and `uninstall.ps1`.
10. **Fallback loader.** `classic-hooks/token_saver_hooks.py` + `install.ps1 -Mode Classic` reproduce both hook
    behaviours with ordinary `settings.json` hooks if the Windows Claude Code cannot load TypeScript hook modules.

Not adapted because not needed: WSL, Git Bash (optional; Claude Code uses PowerShell without it), admin rights
(everything installs per user; winget may show a UAC prompt for some packages).
