# Component inventory

Paths are relative to the mod folder (`~/.claude/token-saver` on the Mac where it was installed; `%USERPROFILE%\.claude\token-saver` on Windows).
"Orig" = in the original 0.1.0 (macOS); "Port" = added or changed in the 0.2.0 cross-platform port.

| # | Name | Location | Purpose | How it works | Trigger | Depends on | Automatic? |
|---|---|---|---|---|---|---|---|
| 1 | Plugin manifest | `.claude-plugin/plugin.json` | Names the mod (`token-saver`) | JSON read by Claude Code at load | session start | — | yes |
| 2 | Hooks index | `hooks/hooks.json` | Points to the hooks module | `{ "modules": ["./register.ts"] }` | session start | 3 | yes |
| 3 | Hooks module | `hooks/register.ts` | Token rules in system prompt + one-time Read nudge | `prompt.compose` hook appends section `token-saver:rules`; `tool.call` hook on `Read` returns `{deny}` once per heavy path | every prompt compose; every Read | Claude Code mod engine (`claude-code` types), 4–6 paths | yes |
| 4 | prep-design | `bin/prep-design` (Python 3) | Screenshot/PDF → summary + ≤2 images | §4 of architecture | Claude runs it via Bash (told by rules/nudge) | 7; macOS: 10, sips; else ffmpeg/ffprobe, OCR (11 or tesseract), Poppler | manual (Claude-invoked) |
| 5 | prep-preview | `bin/prep-preview` (Python 3) | Page check without screenshot loops | renders once, DOM report | Claude via Bash | 7, 8; macOS 12; else 9 + Node + Playwright | manual (Claude-invoked) |
| 6 | prep-video | `bin/prep-video` (Python 3) | Video → shots/silences/loudness/transcript + ≤2 sheets | ffmpeg filters, tiled frames | Claude via Bash | 7, ffmpeg/ffprobe, optional whisper-cpp/openai-whisper + model | manual (Claude-invoked) |
| 7 | Image toolkit | `bin/_imgkit.py` | Shared helpers: size, convert, BMP read/write, palette, section bands, fold, JPEG save, token estimate, OCR, faces | pure Python pixel work on 24-bit BMP; conversions via sips/ffmpeg | imported by 4–6 | sips or ffmpeg; 10/11/tesseract | — |
| 8 | DOM report | `bin/page_report.js` | Collects errors, images, fonts per role, headings, links, overflow | evaluated inside the rendered page, returns JSON | by 12 or 9 | — | — |
| 9 | Playwright renderer | `bin/_snap_playwright.mjs` | Non-mac renderer for prep-preview | headless Chromium full-page screenshot + 8 | by 5 | Node, `playwright` package + Chromium | — |
| 10 | Vision/PDF helper (Orig, macOS) | `swift/tsvision.swift` → `swift/build/tsvision` | `ocr`, `faces`, `pdf` (render pages + text layer), `bmp` (exact 24-bit BMP) | Apple Vision, PDFKit, CoreGraphics | by 7 | Xcode CLT `swiftc` | — |
| 11 | Windows OCR helper (Port) | `bin/winocr.ps1` | Windows counterpart of `tsvision ocr` | Windows.Media.Ocr via WinRT in Windows PowerShell 5.1 | by 7 on Windows | Windows 10/11 OCR language | — |
| 12 | WebKit renderer (Orig, macOS) | `swift/tssnap.swift` → `swift/build/tssnap` | Off-screen page render + 8 | WKWebView | by 5 | `swiftc` | — |
| 13 | Tests | `tests/register.test.ts` | 3 tests (Orig) + 1 Windows-path test (Port) | `claude plugin test` | manual | Claude Code CLI | — |
| 14 | macOS installer | `install.sh` | copy to `~/.claude/token-saver`, compile Swift, add to `env.CLAUDE_CODE_PLUGIN_DIRS` (`:`), backup settings | bash + python3 | run once by user | rsync, swiftc, python3 | — |
| 15 | Windows installer (Port) | `install.ps1` / `uninstall.ps1` | copy, backup, merge settings (`;` delimiter), report/install tools, OCR self-test | PowerShell 5.1 + Python for JSON | run once | Python 3.8+, robocopy; winget for `-InstallDeps` | — |
| 16 | Classic hooks fallback (Port) | `classic-hooks/token_saver_hooks.py` | Same 2 behaviours as 3 using settings.json `SessionStart` + `PreToolUse`(Read) hooks | stdlib Python; per-session state file in temp dir | session start; every Read | Python | yes (when chosen instead of 3) |
| 17 | Settings entry | `~/.claude/settings.json` → `env.CLAUDE_CODE_PLUGIN_DIRS` (+ Port: `env.PYTHONUTF8=1`) | Loads the mod in every session (CLI and desktop app) | Claude Code reads plugin dirs from this env var, split by the OS path delimiter | session start | 1–3 | yes |
| 18 | Optional models | `models/*.bin` | whisper-cpp model for transcripts | downloaded by the user | — | whisper-cli | — |
