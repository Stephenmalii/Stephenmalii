# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `python` opens the Microsoft Store / "Python was not found" | Store alias | Install `Python.Python.3.12` with winget; Settings → Apps → Advanced app settings → App execution aliases → turn off `python.exe`/`python3.exe` aliases |
| `install.ps1 cannot be loaded because running scripts is disabled` | execution policy | run it as `powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1` (affects only that run) |
| Tools installed by winget "not found" | PATH not refreshed | open a new terminal (and restart Claude Code so its shell sees the new PATH) |
| summary says "OCR unavailable" | neither Windows OCR nor tesseract worked | run `powershell -ExecutionPolicy Bypass -File …\bin\winocr.ps1 some.png`; if it says "no OCR language installed", add the OCR feature for your language in Windows Settings, or install Tesseract |
| `winocr.ps1` errors about WinRT types | run under PowerShell 7 (`pwsh`) | it must run under `powershell.exe` (5.1); `_imgkit.py` already calls `powershell` |
| "Need the compiled tsvision helper (macOS) or pdftoppm to read PDFs." | Poppler missing | `winget install oschwartz10612.Poppler`, new terminal |
| "Need the compiled tssnap helper (macOS) or node + playwright." / `Cannot find module 'playwright'` | Node or Playwright missing, or installed somewhere else | `cd $HOME\.claude\token-saver; npm install playwright; npx playwright install chromium` |
| `UnicodeEncodeError` / `charmap codec` | Python not in UTF-8 mode on an old copy | make sure `env.PYTHONUTF8` is `"1"` in settings.json and you are on the 0.2.0 files |
| Video frames have no time labels | ffmpeg build without freetype, or font not found | harmless (frames still tile); `Gyan.FFmpeg` full builds include drawtext |
| Read is never intercepted | mod not loaded | check `CLAUDE_CODE_PLUGIN_DIRS` in `%USERPROFILE%\.claude\settings.json`; start a **new** session; run `claude plugin validate`; if your Claude Code has no mod engine, use `install.ps1 -Mode Classic` |
| Read intercepted twice / two rules sections | both mod and classic hooks registered | run `uninstall.ps1`, then install with one mode only |
| Claude Code says plugin dirs are invalid and won't start | bad entry in `CLAUDE_CODE_PLUGIN_DIRS` | Claude Code itself suggests removing the variable from the settings `env` block; restore the `.bak-token-saver-*` backup |
| A big image is read without prep | it was pasted into chat, or it is under 300 KB, or it was the second Read | expected; save images to a file and give the path |
