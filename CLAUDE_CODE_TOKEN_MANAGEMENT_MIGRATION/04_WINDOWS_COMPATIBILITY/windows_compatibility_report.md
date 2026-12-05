# Windows compatibility report

Target: Claude Code on Windows 10/11 (native install; Bash tool via Git for Windows when installed, otherwise PowerShell).
Classes: **1** directly compatible · **2** minor modification · **3** substantial modification · **4** not compatible ·
**5** needs investigation on the target.

| Component | Class | Why | What the port does |
|---|---|---|---|
| `.claude-plugin/plugin.json`, `hooks/hooks.json` | 1 | plain JSON | version → 0.2.0, description mentions Windows tools |
| `hooks/register.ts` | 2 | prep commands were bare paths (`<root>/bin/prep-design`), which Windows cannot execute because it ignores `#!`; the basename split and prepped-folder regex assumed `/`; `.vprep/` outputs were not exempt; the rule said `pbcopy` and "this Mac" | uses `python "<root>/bin/…"` when the root is a Windows path, splits on `/` or `\`, exempts `.vprep`, names `Set-Clipboard`/`clip`; macOS output unchanged. Tested: 4/4 incl. a Windows-path test |
| Mod engine itself (TS hooks module loading) | 5 | depends on the Windows Claude Code version having the mod engine (it did on 2.1.304+ in the cloud; validated on 2.1.337) | the master prompt checks it with `claude plugin validate` / `claude plugin test` and falls back to classic hooks |
| `bin/_imgkit.py` | 2 | macOS path uses `sips` + Swift; non-mac fallback (ffmpeg, pdftoppm, tesseract) already existed; on Windows `subprocess` text decoding uses the ANSI code page (cp1252) and tesseract is installed outside PATH by winget | UTF-8 decoding in `run()`, finds tesseract in `C:\Program Files\Tesseract-OCR`, adds **Windows OCR** (`winocr.ps1`) before tesseract |
| `bin/prep-design`, `bin/prep-preview` | 2 | write `summary.md` with `→ ≈ ⚠ ×` characters using the default encoding → `UnicodeEncodeError` under cp1252 | `open(..., encoding="utf-8")` everywhere (+ `PYTHONUTF8=1` in settings) |
| `bin/prep-video` | 2 | same encoding issue; ffmpeg `drawtext` font list had only macOS/Linux fonts, and a Windows font path's `C:` colon breaks the filter syntax | adds `C:/Windows/Fonts/arialbd.ttf` etc. and escapes the colon (`C\:/…`); UTF-8 subprocess decoding |
| `bin/page_report.js` | 1 | runs inside the browser | unchanged |
| `bin/_snap_playwright.mjs` | 2 | built `file://` + `C:\path` (invalid URL) | `pathToFileURL()` |
| `swift/tsvision.swift` (Vision OCR, faces, PDFKit, BMP) | 4 | Apple frameworks | **OCR** → `bin/winocr.ps1` (Windows.Media.Ocr, built into Windows) with tesseract fallback; **PDF** → Poppler `pdftoppm`/`pdftotext` (already supported by the original code); **BMP** → ffmpeg `-pix_fmt bgr24` (already supported); **faces/person detection → no equivalent; omitted** (only used for a "People" line in the summary) |
| `swift/tssnap.swift` (WebKit) | 4 | Apple frameworks | Playwright Chromium via `_snap_playwright.mjs` (already supported by the original code) |
| `sips` | 4 | macOS only | ffmpeg/ffprobe (already supported by the original code) |
| `install.sh` | 3 | bash, rsync, swiftc, `:` delimiter, `/usr/bin/python3` | new `install.ps1` / `uninstall.ps1` (robocopy, Python for JSON, `;` delimiter, winget) |
| `tests/register.test.ts` | 1 | run by Claude Code | + one Windows-path test |
| `classic-hooks/` (new) | n/a | fallback for builds without the mod engine | standard `SessionStart` + `PreToolUse` command hooks, stdlib Python |
| `models/` + whisper | 1 | `whisper-cli` exists for Windows; script already looks it up on PATH | unchanged |
| WSL | not needed | everything runs natively | none |

## What was and was not tested

| Test | Where | Result |
|---|---|---|
| `claude plugin validate` + `claude plugin test` on the port | Linux, Claude Code 2.1.337 | passed, 4/4 |
| prep-design (PNG + PDF, tesseract OCR), prep-preview (`--mobile`), prep-video (`--range`) on the port | Linux | all ran; numbers in the architecture file |
| settings merge/unmerge logic embedded in install.ps1/uninstall.ps1 | Linux (the Python part) | idempotent, keeps other settings, removes only its own entries |
| classic hooks (`rules`, `nudge` deny-once, prepped exempt) | Linux | passed |
| `install.ps1`, `uninstall.ps1`, `winocr.ps1` as PowerShell | **not executed**: no Windows here, and downloading PowerShell into the container was declined by the session's safety classifier | **must be run and verified on the Windows laptop** (the master prompt does this) |
| Windows-specific paths in the Python (`IS_WIN` branches, font colon escaping) | **not executed** on Windows | verified by reading; tested on target |
