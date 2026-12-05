# MASTER CONFIGURATION PROMPT: reproduce the "token-saver" token-management setup on this computer

You are Claude Code running on the computer where this setup must be reproduced. This prompt is self-contained: it
carries the knowledge, the procedure and (in Appendix B) the complete source code of the system. You do not need the
original computer. Work through the phases in order. Act on your own findings about this machine; do not assume it
matches the source environment.

## 0. Ground rules (apply throughout)

- **Inspect before changing.** Read-only investigation first; no installs or edits until Phase 4.
- **Back up before editing.** Copy `settings.json` (and any file you modify) to `<name>.bak-token-saver-<timestamp>`
  first. Never overwrite a file you have not read.
- **Preserve what exists.** Merge into existing settings, do not replace them. Keep unrelated hooks, env vars,
  permissions, plugins, MCP servers and CLAUDE.md content exactly as they are.
- **Ask before anything destructive or system-wide**: deleting or overwriting files, removing existing settings,
  installing software (winget/brew/apt/npm/pip), changing PATH, anything needing admin rights. Show the exact
  command and wait for the user's yes. Reading, creating the new mod folder and running the tests need no approval.
- **Never touch credentials.** Do not read, print, copy or modify API keys, OAuth tokens, `.claude.json` account data,
  `.credentials.json`, SSH keys or browser data. Do not send any file anywhere.
- **Never fabricate results.** Every "works" in your report must come from a command you ran and its output.
  Separate *executed and passed*, *executed and failed*, *not executed (why)*, *expected from reading the code*.
- If a component cannot be reproduced here, say why and implement the closest valid alternative described below.

## 1. What you are reproducing (knowledge transfer)

**Origin.** On 2026-10-20 the user asked Claude Code (verbatim): *"Build me a token-saver mod for Claude Code. Start by
auditing my setup for token efficiency … For the top two, build a local prep step that saves a one-page summary and at
most two images, so you read that instead of the raw files. Show me a before-and-after token estimate for each, and wait
for my OK before installing anything."* On 2026-10-22 they added: *"Not just PDFs, i also want to create Motion graphics
videos and also edit videos with claude"*. The result, `token-saver`, was installed on their Mac.

**The problem it solves.** The audit of the user's sessions found the top token costs were images: design screenshots
(~1.2–3.3 k tokens each), browser-pane screenshots while checking a page (~480 each, 2–5 k per check, many wasted),
full-page PDFs cut into strips read one by one (~10.4 k per PDF), re-reading whole files, and video frames. Plus
~31 k output tokens from pasting whole files into chat, and a large fixed per-turn overhead from enabled connectors.

**The solution: two parts.**

1. **Three local prep scripts** (Python 3, no pip packages) that turn a heavy input into one `summary.md` plus at most
   two small images, written next to the input:
   - `prep-design <png|jpg|pdf>` → `<file>.prep/` with `summary.md` (palette, sections top→bottom with background
     colour, OCR text per section, headline sizes, faces on macOS), `overview.jpg` (whole page folded into ≤4 columns,
     ≤1280 px), `detail.jpg` (the busiest section, ≤1000 px), `text.txt` (all text, exact).
   - `prep-preview <file.html|URL> [--mobile]` → `<name>.preview/` with `summary.md` (console errors, images that
     failed to load, fonts actually used per element role with ⚠ on inconsistency, headings, links, horizontal
     overflow), `desktop.jpg`, `mobile.jpg` (390 px), `report.json`. Replaces screenshot-scroll-screenshot loops.
   - `prep-video <video> [--range A-B]` → `<name>.vprep/` with `summary.md` (format, shots with timestamps, silent gaps,
     loudness/clipping, transcript if Whisper is installed), `sheet.jpg` (one time-stamped frame per shot),
     `range.jpg` (close-up of a time range), `scenes.tsv`, `silences.tsv`, `transcript.txt`.
   Each prints JSON with `tokens_raw` vs `tokens_prepped` (images ≈ w×h/750 after scaling to ≤2000 px; text ≈ 4
   chars/token). Measured savings: PDF ~10.4 k → ~2.2 k; retina screenshot ~3.7 k → ~1.6 k; page check ~7.7 k → ~2.4 k;
   20 s 1080p video ~27.6 k → ~1.7 k.
2. **A Claude Code mod** (`hooks/register.ts`, a TypeScript hooks module) that
   - on `prompt.compose` appends a "Token saver" rules section to the system prompt (use the prep scripts; grep/sed
     and `Edit` instead of re-reading or rewriting long files; deliver code as a file + clipboard, not pasted in chat);
   - on `tool.call` for `Read`: the first time per session that Claude reads a raw **PDF** or an **image ≥300,000
     bytes** (png/jpg/jpeg/heic/tif/tiff/webp/gif) that is not inside `.prep/`, `.preview/` or `.vprep/`, it denies the
     read and returns the exact prep command; reading the same path again goes through. Fails open on any error.
   The mod loads in every session because its folder is listed in `env.CLAUDE_CODE_PLUGIN_DIRS` in the user-level
   `settings.json` (entries separated by the OS path delimiter: `;` on Windows, `:` on macOS/Linux).

**What it is not.** It does not monitor the context window, summarise conversations, hand off between sessions, keep
memory files or checkpoint. Claude Code's built-in auto-compaction handles context limits. Do not build those parts;
they never existed. (The source cloud environment also had `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=92`, set by the cloud
platform, not by the user. Do not add it unless the user asks.)

**Known limits to tell the user.** Images pasted into the chat bypass everything: save them to a file and give the
path. The second Read of a file is allowed on purpose. Face/person detection exists only on macOS.

## 2. Platform mapping (how each piece runs per OS)

| Function | macOS (original) | Windows 10/11 | Linux |
|---|---|---|---|
| Run a prep script | `<mod>/bin/prep-design …` | `python "<mod>/bin/prep-design" …` (no shebang support) | `<mod>/bin/prep-design …` |
| Image size / convert | `sips` | ffmpeg + ffprobe | ffmpeg + ffprobe |
| OCR | Apple Vision (`swift/build/tsvision ocr`) | built-in Windows OCR (`bin/winocr.ps1`, Windows PowerShell 5.1) → else tesseract | tesseract |
| PDF render + text layer | PDFKit (`tsvision pdf`) | Poppler `pdftoppm` + `pdftotext` | poppler-utils |
| Face/person boxes | Vision | none (line omitted) | none |
| Page render for prep-preview | WebKit (`swift/build/tssnap`) | Node.js + Playwright Chromium (`bin/_snap_playwright.mjs`) | same as Windows |
| Video | ffmpeg (+ optional whisper-cpp) | same | same |
| Text encoding | UTF-8 default | force UTF-8 (`PYTHONUTF8=1`; code opens files as UTF-8) | UTF-8 default |
| Load the mod | `env.CLAUDE_CODE_PLUGIN_DIRS` (`:`) | same, `;` delimiter | same, `:` |
| Installer | `install.sh` (compiles Swift) | `install.ps1` / `uninstall.ps1` | manual steps in Phase 4 |
| Fallback if the mod engine is missing | `classic-hooks/token_saver_hooks.py` via settings hooks | same | same |

Package IDs. Windows winget: `Python.Python.3.12`, `Gyan.FFmpeg`, `oschwartz10612.Poppler`,
`UB-Mannheim.TesseractOCR`, `OpenJS.NodeJS.LTS`; then inside the mod folder `npm install playwright` and
`npx playwright install chromium`. macOS: Xcode Command Line Tools (`xcode-select --install`), `brew install ffmpeg`.
Debian/Ubuntu: `apt install ffmpeg poppler-utils tesseract-ocr nodejs npm`. Optional transcripts on every OS:
whisper-cpp (`whisper-cli`) + `ggml-base.en.bin` from
`https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin` saved in `<mod>/models/`.

## 3. Phase 1: investigate this computer (read-only)

Record each answer; it drives Phase 3.
1. OS and version, CPU architecture, shell(s) available to your Bash/PowerShell tool, home folder path.
2. Claude Code version (`claude --version`), and the user-level config folder (`~/.claude` /
   `%USERPROFILE%\.claude`). Read `settings.json` if it exists. Note existing `env`, `hooks`, `permissions`,
   `enabledPlugins`. Do not open credential files.
3. Is `token-saver` (or anything similar) already present? Check `<config>/token-saver/`, `CLAUDE_CODE_PLUGIN_DIRS`,
   hooks mentioning `token_saver`, plugins named token-saver.
4. Does this Claude Code have the mod engine? Run `claude plugin validate --help` and `claude plugin test --help`. If
   both exist, the TS hooks module can be used; otherwise plan the classic-hooks fallback.
5. Tools on PATH (and versions): python/python3/py (≥3.8; on Windows make sure `python` is not the Store alias),
   ffmpeg, ffprobe, tesseract (Windows: also `C:\Program Files\Tesseract-OCR\tesseract.exe`), pdftoppm, pdftotext,
   node, npm, whisper-cli, swiftc (macOS), powershell.exe (Windows).
6. Existing CLAUDE.md files (user and project) and other hooks/plugins that touch `Read`, `PreToolUse` or the system
   prompt, which could conflict.

## 4. Phase 2: obtain the source files

- If the user gave you the package folder `CLAUDE_CODE_TOKEN_MANAGEMENT_MIGRATION`, use
  `05_INSTALLATION/token-saver/` from it.
- Otherwise create a staging folder (e.g. `<home>/token-saver-staging/token-saver/`) and write every file in
  **Appendix B** with its exact content: copy each block byte for byte, with no reformatting and no "improvements".
- Either way, verify each file's SHA-256 against the value printed in Appendix B (Windows:
  `Get-FileHash -Algorithm SHA256 <file>`; macOS: `shasum -a 256`; Linux: `sha256sum`). Line endings matter: write
  files with LF (`\n`) endings. If a hash differs, fix the file before going on, and report it.

## 5. Phase 3: gap analysis and plan

Compare Phase 1 with sections 1–2 and write a short table: component → present / missing / conflicting → action.
Decide:
- **Loader:** mod (preferred, when the engine exists) or classic hooks (fallback). Never both.
- **Dependencies to install** for this OS (section 2). Required on Windows/Linux: Python, ffmpeg/ffprobe, Poppler (PDFs),
  Node + Playwright (prep-preview); OCR: Windows OCR if `winocr.ps1` works, else tesseract. Optional: whisper.
- **Conflicts:** an existing `CLAUDE_CODE_PLUGIN_DIRS` value (append, never replace); existing PreToolUse/Read hooks
  (keep them; the new one is additive); an older token-saver (back it up and update in place).
Show the plan, the exact install commands, and the exact `settings.json` change, then **wait for the user's approval**.

## 6. Phase 4: install and configure (after approval)

1. **Copy** the mod to `<config>/token-saver` (Windows `%USERPROFILE%\.claude\token-saver`). Keep any existing
   `node_modules/` and `models/` there. On macOS/Linux `chmod +x bin/prep-design bin/prep-preview bin/prep-video`.
2. **Dependencies:** run the approved installs. Windows: open a new terminal (or refresh PATH) after winget.
   For Playwright: `cd <config>/token-saver && npm install playwright && npx playwright install chromium`.
   macOS: `swiftc -O swift/tsvision.swift -o swift/build/tsvision` and the same for `tssnap` (Xcode CLT).
3. **Register** (with backup first):
   - Windows, the easy route: `powershell -NoProfile -ExecutionPolicy Bypass -File <config>\token-saver\install.ps1`
     (add `-Mode Classic` for the fallback, `-InstallDeps` only if the user approved installs, `-DryRun` to preview).
     It backs up settings.json, merges only its own keys with `;`, and self-tests Windows OCR.
   - macOS: `bash install.sh` from the staged folder.
   - Linux or manual: in `<config>/settings.json` set `env.CLAUDE_CODE_PLUGIN_DIRS` to the existing value plus the
     mod folder (OS delimiter), and `env.PYTHONUTF8 = "1"`. Classic fallback instead adds
     `hooks.SessionStart: [{hooks:[{type:"command", command:"python \"<mod>/classic-hooks/token_saver_hooks.py\" rules"}]}]` and
     `hooks.PreToolUse: [{matcher:"Read", hooks:[{type:"command", command:"python \"<mod>/classic-hooks/token_saver_hooks.py\" nudge"}]}]`,
     appended to any existing arrays.
   - Validate the JSON after editing (parse it).
4. **Adapt only if a test fails.** If something does not work on this machine, fix the smallest thing (a path, a
   tool location, an encoding), keep the intended behaviour, and record the change and its reason.

## 7. Phase 5: verify (run these; report real output)

Create test inputs in a scratch folder (not inside the mod): a ≥300 KB full-page PNG and a PDF of a simple page with
headings, two fonts, a broken `<img>` and an element wider than the viewport (render them with Playwright, or use any
real screenshot/PDF the user has), the HTML page itself, and a 20 s video with 5 coloured shots and two silent gaps
(`ffmpeg -f lavfi -i color=…` ×5 + `sine` with `volume='if(between(t,6,8)+between(t,13,15.5),0,1)':eval=frame`).
1. `claude plugin validate <mod>` → passes (warnings about a marketplace line are fine).
2. `claude plugin test <mod>` → 4 pass (3 original + 1 Windows-path test).
3. `prep-design` on the PNG and on the PDF → `summary.md` lists real text (not "OCR unavailable"), sections and
   palette; JSON shows `tokens_prepped` well below `tokens_raw`.
4. `prep-preview page.html --mobile` → summary flags the broken image, the mixed heading fonts (⚠), the links and
   the overflow at both widths.
5. `prep-video clip.mp4 --range 8-12` → 5 shots, 2 silent gaps (~2.0 s and ~2.5 s), `sheet.jpg` and `range.jpg`
   exist; expected around 27,650 → 1,700 tokens for 1080p.
6. Windows only: `powershell -NoProfile -ExecutionPolicy Bypass -File <mod>\bin\winocr.ps1 <png>` prints a JSON array of
   lines. If it fails, make sure tesseract works and say that OCR uses tesseract.
7. Classic mode only: pipe `{"session_id":"t","tool_name":"Read","tool_input":{"file_path":"<pdf>"}}` into
   `python <mod>/classic-hooks/token_saver_hooks.py nudge` twice: the first prints a deny JSON, the second nothing.
8. **Live check (needs a new session):** tell the user to start a new Claude Code session and ask it "Read <the PDF>".
   Expected: the first attempt comes back with the token-saver prep command; the session's instructions contain a
   "# Token saver" section. You cannot observe a new session from this one, so list this as *pending user
   confirmation* unless the user reports the result.
Delete the scratch test files afterwards (ask first if they are anywhere other than your scratch folder).

## 8. Phase 6: final report

Write `TOKEN_SAVER_INSTALL_REPORT.md` in the user's home folder (and summarise it in chat) with: machine summary;
what was installed and where; every settings change with the backup path; loader used and why; dependency status;
each test with its real output and pass/fail; adaptations you made and why; what is not reproduced (e.g. face
detection on Windows/Linux) and the alternative; what the user must do (start a new session; save images to files
instead of pasting; optionally install whisper and disable unused connectors to cut per-turn overhead); how to uninstall
(`uninstall.ps1 [-RemoveFolder]` on Windows; otherwise delete the folder, remove the `CLAUDE_CODE_PLUGIN_DIRS` entry or
the two hooks, or restore the backup).

## Appendix A: the token rules text the mod injects (for reference)

On Windows the commands read `python "C:/Users/<you>/.claude/token-saver/bin/prep-…"` and the clipboard tip names
`Set-Clipboard`/`clip`; on macOS they are `<mod>/bin/prep-…` and `pbcopy`.

```
# Token saver
Prep heavy inputs locally before reading them; the scripts run on this PC for free.
- Design screenshot or full-page PDF to replicate: run `<prep-design> "<file>"`, then Read `<file>.prep/summary.md`, `overview.jpg` and (if useful) `detail.jpg`. Exact copy is in `text.txt`. Never slice a PDF into many images.
- Checking a page you built: run `<prep-preview> "<file.html|URL>" [--mobile]` once, then Read `<name>.preview/summary.md` and its one or two images. …
- Video to edit, or a motion-graphics render to check: run `<prep-video> "<video>"`, then Read `<name>.vprep/summary.md` … and `sheet.jpg`. … rerun with `--range START-END` and Read `range.jpg`; never pull frames one by one. …
- Long files: grep/sed the part you need instead of re-reading the whole file; edit with Edit, not a full Write.
- Delivering code: save it to a file, copy it to the clipboard so the person can paste it, and send the file; don't repeat the whole file in chat.
```
The authoritative text is in `hooks/register.ts` and `classic-hooks/token_saver_hooks.py` below.
