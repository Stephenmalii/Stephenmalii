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

## Appendix B: complete source of token-saver 0.2.0 (cross-platform)
Write each file at `token-saver/<path>` with exactly the content between the `~~~~~~` fences (LF line endings, UTF-8, no trailing text added). Files marked executable need `chmod +x` on macOS/Linux. The SHA-256 is of the file as written.
| Path | Bytes | Executable | SHA-256 |
|---|---|---|---|
| `.claude-plugin/plugin.json` | 296 |  | `f80d244651502ba0a162e9d49333f648594570665ea63d1f768cf4d9bde444b0` |
| `hooks/hooks.json` | 33 |  | `c835c92d8e1159d20a40ca78ad654da7433942c3694ffeda0b376b0c4dfd52cf` |
| `hooks/register.ts` | 3,882 |  | `d240b293c1c590b0a7f070f8d941e2064702838568aab60fb3fa1846e1404c81` |
| `bin/_imgkit.py` | 10,948 |  | `9af98e789d5910a68f2e83c1963c1830820bc2ab9f55c870fd65ca5e4dcef50e` |
| `bin/prep-design` | 8,327 | yes | `7a9d10a1e9ef989ef01f34b2d6b69272345426a185bc665f07ac46942975acfb` |
| `bin/prep-preview` | 5,207 | yes | `a58dc04c2ddab71cf3ca4026ff1d2c2b667b03dec78c36cddafce9f9b285d3e7` |
| `bin/prep-video` | 11,930 | yes | `b6eec1feee4f8941ddbedae289ee60e315774d6a75fa81b94a5171a8b238441c` |
| `bin/page_report.js` | 2,798 |  | `55ad69b6424e30a5f058a5da2550606ba93bba2ddd47b4cc4ebcace6827b7f34` |
| `bin/_snap_playwright.mjs` | 1,299 |  | `747a2de5d75e8c3f372bf68b17d02fc295e1c67bba20434ad5584494942083d2` |
| `bin/winocr.ps1` | 4,259 |  | `17b42e983b39c138c66de4446f611423494518300ba54ee384f00eaca384238f` |
| `classic-hooks/token_saver_hooks.py` | 4,350 |  | `fe2b1233b670bf4298388cdc6bf71c30da3b2d9bb556168a03c79f399c44a6a9` |
| `install.ps1` | 8,312 |  | `c8411dfb239a5a2f1668229c3e5cea935e7b17269632eac6f6d8123d85000d85` |
| `uninstall.ps1` | 2,091 |  | `0ec99bc5a5a3abd220bc3f87a06e63c5b4a138286f28884e10c8d5e0e465a14a` |
| `tests/register.test.ts` | 2,146 |  | `d11c33883888e4fe8975eee717809b564ab672b43c0a2ec30a6790cb9f5fd4bb` |
| `swift/tsvision.swift` | 6,278 |  | `95003c16f49edd9f7d72269914dfab7f4fb890b948b3c22a386874ab28be971b` |
| `swift/tssnap.swift` | 4,564 |  | `3b8c18194f3618986a78571ed02bf220e84dd37c2639e4a304c20c9f0e841437` |
| `install.sh` | 2,378 | yes | `4d791a8ac7f1374ecbc8628c633e9b93aa6535b95146f0dd0552933ec27feec5` |
| `README.md` | 3,457 |  | `53604a95f5bd00742dab817a10131b29e102d9c16d401cd33ae04a836f4af264` |

### FILE: `token-saver/.claude-plugin/plugin.json`
SHA-256 `f80d244651502ba0a162e9d49333f648594570665ea63d1f768cf4d9bde444b0`

~~~~~~
{ "name": "token-saver", "version": "0.2.0", "description": "Prep heavy design references, page checks and videos locally (macOS: Apple Vision/PDFKit/WebKit; Windows/Linux: Windows OCR or tesseract, poppler, Playwright, ffmpeg) so Claude reads a one-page summary and at most two small images." }
~~~~~~

### FILE: `token-saver/hooks/hooks.json`
SHA-256 `c835c92d8e1159d20a40ca78ad654da7433942c3694ffeda0b376b0c4dfd52cf`

~~~~~~
{ "modules": ["./register.ts"] }
~~~~~~

### FILE: `token-saver/hooks/register.ts`
SHA-256 `d240b293c1c590b0a7f070f8d941e2064702838568aab60fb3fa1846e1404c81`

~~~~~~
import type { Register } from 'claude-code'

// token-saver 0.2.0 (cross-platform port of the original macOS 0.1.0 mod).
// Changes from 0.1.0: Windows paths (drive letters, backslashes) are recognised,
// the .vprep/ output folder is exempt like .prep/ and .preview/, the prep commands
// are spelled `python "<root>/bin/prep-x"` on Windows (no shebang support there),
// and the clipboard tip names the Windows command. On macOS/Linux the text and
// behaviour are the same as 0.1.0.

const HEAVY = /\.(pdf|png|jpe?g|heic|tiff?|webp|gif)$/i
const PREPPED = /\.(prep|preview|vprep)[\\/]/i
const IMAGE_BYTES = 300_000   // below this a raw image read is cheap enough
const nudged = new Set<string>()

const isWindowsRoot = (root: string) => /^[A-Za-z]:[\\/]/.test(root) || root.includes('\\')
const fwd = (p: string) => p.replace(/\\/g, '/')

// How to call a prep script on this OS. Forward slashes work in Git Bash,
// PowerShell and cmd alike.
const cmd = (root: string, name: string) =>
  isWindowsRoot(root) ? `python "${fwd(root)}/bin/${name}"` : `${root}/bin/${name}`

const rules = (root: string) => {
  const win = isWindowsRoot(root)
  return `# Token saver
Prep heavy inputs locally before reading them; the scripts run on this ${win ? 'PC' : 'Mac'} for free.
- Design screenshot or full-page PDF to replicate: run \`${cmd(root, 'prep-design')} "<file>"\`, then Read \`<file>.prep/summary.md\`, \`overview.jpg\` and (if useful) \`detail.jpg\`. Exact copy is in \`text.txt\`. Never slice a PDF into many images.
- Checking a page you built: run \`${cmd(root, 'prep-preview')} "<file.html|URL>" [--mobile]\` once, then Read \`<name>.preview/summary.md\` and its one or two images. It reports fonts per role, links, failed images, overflow and console errors from the DOM, so skip screenshot-and-scroll loops in the browser pane.
- Video to edit, or a motion-graphics render to check: run \`${cmd(root, 'prep-video')} "<video>"\`, then Read \`<name>.vprep/summary.md\` (shots, silent gaps, loudness, transcript) and \`sheet.jpg\`. To inspect one moment or animation beat, rerun with \`--range START-END\` and Read \`range.jpg\`; never pull frames one by one. Plan cuts from the shot/silence/transcript timestamps, edit with ffmpeg, then check the result with prep-video again.
- Long files: grep/sed the part you need instead of re-reading the whole file; edit with Edit, not a full Write.
- Delivering code: save it to a file, ${win ? '`Get-Content -Raw <file> | Set-Clipboard` (PowerShell) or `clip < <file>` (cmd/Git Bash)' : '`pbcopy < file`'} so the person can paste it, and send the file; don't repeat the whole file in chat.`
}

export const register: Register = on => {
  on('prompt.compose', async ($, e, next) => {
    const r = await next(e)
    return { sections: [...r.sections, { id: 'token-saver:rules', text: rules($.plugin.root), scope: 'session' }] }
  })

  // One nudge per file: the first raw Read of a heavy image/PDF is turned back
  // with the prep command; reading it again goes through.
  on('tool.call', { tool: 'Read' }, async ($, e, next) => {
    const path = e.file_path
    if (!HEAVY.test(path) || PREPPED.test(path) || nudged.has(path)) return next(e)
    const stat = await $.fs.stat(path).catch(() => undefined)
    const isPdf = /\.pdf$/i.test(path)
    if (!stat || (!isPdf && stat.size < IMAGE_BYTES)) return next(e)
    nudged.add(path)
    $.ui.status(`token-saver: prep suggested for ${path.split(/[\\/]/).pop()}`)
    return {
      deny: `token-saver: ${Math.round(stat.size / 1024)} KB ${isPdf ? 'PDF' : 'image'} — prep it first: ` +
        `\`${cmd($.plugin.root, 'prep-design')} "${path}"\` then Read the .prep/summary.md and its images. ` +
        `If you truly need the raw file, Read it again and it will go through.`,
    }
  }).catch(($, e, next) => next(e))   // never block a Read because the nudge itself failed
}
~~~~~~

### FILE: `token-saver/bin/_imgkit.py`
SHA-256 `9af98e789d5910a68f2e83c1963c1830820bc2ab9f55c870fd65ca5e4dcef50e`

~~~~~~
"""Tiny image toolkit with zero pip installs.

On macOS it uses built-ins: `sips` for resizing/format conversion and the
compiled Swift helpers in ../swift (Apple Vision, PDFKit, WebKit).
Elsewhere it falls back to ffmpeg / pdftoppm / tesseract when present.
On Windows, OCR first tries the built-in Windows OCR engine (Windows.Media.Ocr,
through winocr.ps1 in this folder), then tesseract.  [0.2.0 cross-platform port]
Pixel work (palette, section bands, folding, cropping) is done on BMP files
in pure Python so nothing else is needed.
"""
import json, os, shutil, struct, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SWIFT_BIN = os.path.join(os.path.dirname(HERE), "swift", "build")
IS_MAC = sys.platform == "darwin"
IS_WIN = os.name == "nt"


def _which(cmd):
    p = shutil.which(cmd)
    if p or not IS_WIN:
        return p
    # winget/installer default locations that are often not on PATH
    for c in (rf"C:\Program Files\Tesseract-OCR\{cmd}.exe",
              rf"C:\Program Files (x86)\Tesseract-OCR\{cmd}.exe"):
        if os.path.exists(c):
            return c
    return None


def have(cmd):
    return _which(cmd) is not None


def run(args, **kw):
    if args and not os.path.isabs(args[0]) and _which(args[0]):
        args = [_which(args[0])] + list(args[1:])
    kw.setdefault("encoding", "utf-8")
    kw.setdefault("errors", "replace")
    return subprocess.run(args, check=True, capture_output=True, text=True, **kw)


def helper(name):
    """Path to a compiled Swift helper, or None when not built / not on a Mac."""
    p = os.path.join(SWIFT_BIN, name)
    return p if IS_MAC and os.access(p, os.X_OK) else None


# ---------- size / conversion ----------

def size(path):
    if IS_MAC:
        out = run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path]).stdout
        vals = [int(l.split(":")[1]) for l in out.splitlines() if "pixel" in l]
        return vals[0], vals[1]
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height", "-of", "csv=p=0", path]).stdout.strip()
    w, h = out.split(",")[:2]
    return int(w), int(h)


def convert(src, dst, width=None, max_dim=None, quality=72):
    """Convert src to dst (format from extension), optionally scaling."""
    ext = os.path.splitext(dst)[1].lower().lstrip(".")
    fmt = {"jpg": "jpeg"}.get(ext, ext)
    if fmt == "bmp" and helper("tsvision"):
        # exact 24-bit BMP; sips' own BMP flavour varies by macOS version
        run([helper("tsvision"), "bmp", src, str(width or 0), dst])
        return dst
    if IS_MAC:
        args = ["sips", "-s", "format", fmt]
        if fmt == "jpeg":
            args += ["-s", "formatOptions", str(quality)]
        if width:
            w, h = size(src)
            args += ["-z", str(max(1, round(h * width / w))), str(width)]
        elif max_dim:
            args += ["-Z", str(max_dim)]
        run(args + [src, "--out", dst])
        return dst
    vf = []
    if width:
        vf.append(f"scale={width}:-2")
    elif max_dim:
        vf.append(f"scale='if(gt(iw,ih),min({max_dim},iw),-2)':'if(gt(iw,ih),-2,min({max_dim},ih))'")
    args = ["ffmpeg", "-loglevel", "error", "-y", "-i", src]
    if vf:
        args += ["-vf", ",".join(vf)]
    if fmt == "jpeg":
        args += ["-q:v", str(max(2, round((100 - quality) / 8)))]
    if fmt == "bmp":
        args += ["-pix_fmt", "bgr24"]
    run(args + ["-frames:v", "1", dst])
    return dst


# ---------- BMP read / write (24 or 32 bit, uncompressed) ----------

class Img:
    def __init__(self, w, h, rgb):
        self.w, self.h, self.rgb = w, h, rgb  # rgb: bytearray, top-down rows

    def px(self, x, y):
        i = (y * self.w + x) * 3
        return self.rgb[i], self.rgb[i + 1], self.rgb[i + 2]

    def crop_rows(self, y0, y1):
        return Img(self.w, y1 - y0, self.rgb[y0 * self.w * 3:y1 * self.w * 3])


def read_bmp(path):
    b = open(path, "rb").read()
    off = struct.unpack_from("<I", b, 10)[0]
    w, h = struct.unpack_from("<ii", b, 18)
    bpp = struct.unpack_from("<H", b, 28)[0]
    comp = struct.unpack_from("<I", b, 30)[0]
    if bpp not in (24, 32) or comp not in (0, 3):
        raise ValueError(f"unsupported BMP ({bpp} bpp, compression {comp})")
    top_down = h < 0
    h = abs(h)
    step = bpp // 8
    stride = (w * step + 3) & ~3
    rgb = bytearray(w * h * 3)
    for row in range(h):
        src_row = row if top_down else h - 1 - row
        line = b[off + src_row * stride: off + src_row * stride + w * step]
        o = row * w * 3
        # BMP stores BGR(A)
        rgb[o:o + w * 3:3] = line[2::step]
        rgb[o + 1:o + w * 3:3] = line[1::step]
        rgb[o + 2:o + w * 3:3] = line[0::step]
    return Img(w, h, rgb)


def write_bmp(path, img):
    stride = (img.w * 3 + 3) & ~3
    pad = b"\0" * (stride - img.w * 3)
    rows = []
    for row in range(img.h - 1, -1, -1):
        line = img.rgb[row * img.w * 3:(row + 1) * img.w * 3]
        bgr = bytearray(len(line))
        bgr[0::3], bgr[1::3], bgr[2::3] = line[2::3], line[1::3], line[0::3]
        rows.append(bytes(bgr) + pad)
    data = b"".join(rows)
    hdr = struct.pack("<2sIHHI", b"BM", 54 + len(data), 0, 0, 54)
    dib = struct.pack("<IiiHHIIiiII", 40, img.w, img.h, 1, 24, 0, len(data), 2835, 2835, 0, 0)
    open(path, "wb").write(hdr + dib + data)


def load(path, width=None, tmp=None):
    tmp = tmp or tempfile.mkdtemp(prefix="tsprep")
    bmp = os.path.join(tmp, f"{os.getpid()}_{width}_{os.path.basename(path)}.bmp")
    return read_bmp(convert(path, bmp, width=width))


# ---------- analysis ----------

def hexc(c):
    return "#%02x%02x%02x" % c


def palette(img, n=8):
    """Most common colours, quantised so near-identical shades merge."""
    counts = {}
    step = max(1, (img.w * img.h) // 40000)
    px = img.rgb
    for i in range(0, img.w * img.h, step):
        k = (px[3 * i] >> 3, px[3 * i + 1] >> 3, px[3 * i + 2] >> 3)
        counts[k] = counts.get(k, 0) + 1
    total = sum(counts.values())
    top = sorted(counts.items(), key=lambda kv: -kv[1])[:n]
    return [(hexc(tuple(v * 8 + 4 for v in k)), round(100 * c / total)) for k, c in top]


def row_profile(img):
    """Per-row dominant background colour (the most common shade in the row),
    so a line of text or a photo edge doesn't look like a new section."""
    out = []
    step = max(1, img.w // 80)
    for y in range(img.h):
        counts = {}
        o = y * img.w * 3
        for x in range(0, img.w, step):
            i = o + x * 3
            k = (img.rgb[i] >> 4, img.rgb[i + 1] >> 4, img.rgb[i + 2] >> 4)
            counts[k] = counts.get(k, 0) + 1
        k, n = max(counts.items(), key=lambda kv: kv[1])
        out.append((tuple(v * 16 + 8 for v in k), n / len(range(0, img.w, step))))
    return out


def bands(img, min_h_frac=0.04):
    """Split a page into visual sections where the background colour changes."""
    prof = row_profile(img)
    min_h = max(4, int(img.h * min_h_frac))
    cuts = [0]
    for y in range(1, img.h):
        (a, _), (b, share) = prof[y - 1], prof[y]
        jump = sum(abs(a[i] - b[i]) for i in range(3))
        # a real section edge: background changes and the new one fills most of the row
        if jump > 60 and share > 0.5 and y - cuts[-1] >= min_h:
            cuts.append(y)
    cuts.append(img.h)
    out = []
    for y0, y1 in zip(cuts, cuts[1:]):
        if y1 - y0 < 2:
            continue
        seg = img.crop_rows(y0, y1)
        out.append((y0, y1, palette(seg, 1)[0][0]))
    # merge tiny tail fragments
    merged = []
    for b in out:
        if merged and b[1] - b[0] < min_h:
            merged[-1] = (merged[-1][0], b[1], merged[-1][2])
        else:
            merged.append(b)
    return merged


# ---------- composition ----------

def fold(img, target_aspect=1.4, max_cols=4, gap=12):
    """Lay a very tall image out as side-by-side columns (like a contact sheet),
    so one picture shows the whole page at a readable scale."""
    cols = 1
    while cols < max_cols and (img.h / cols) / (img.w * cols) > 1 / target_aspect:
        cols += 1
    ch = -(-img.h // cols)
    W = img.w * cols + gap * (cols - 1)
    out = bytearray(b"\xff" * (W * ch * 3))
    for c in range(cols):
        for y in range(ch):
            sy = c * ch + y
            if sy >= img.h:
                break
            src = img.rgb[sy * img.w * 3:(sy + 1) * img.w * 3]
            o = (y * W + c * (img.w + gap)) * 3
            out[o:o + img.w * 3] = src
    return Img(W, ch, out), cols


def save_jpeg(img, path, max_dim, tmpdir):
    bmp = os.path.join(tmpdir, os.path.basename(path) + ".bmp")
    write_bmp(bmp, img)
    convert(bmp, path, max_dim=max_dim)
    return size(path)


def est_tokens(w, h):
    """Approximate vision tokens Claude spends on an image (≈ w·h/750, after the
    harness shrinks it to ≤2000px on the long edge, as seen in your transcripts)."""
    s = min(1.0, 2000 / max(w, h))
    return round(w * s * h * s / 750)


# ---------- OCR / faces ----------

def ocr(path):
    """[{text, x, y, w, h, conf}] with coords as fractions, origin top-left."""
    h = helper("tsvision")
    if h:
        return json.loads(run([h, "ocr", path]).stdout)
    if IS_WIN:
        lines = winocr(path)
        if lines is not None:
            return lines
    if have("tesseract"):
        W, H = size(path)
        out = run(["tesseract", path, "-", "tsv"]).stdout.splitlines()[1:]
        lines = {}
        for row in out:
            f = row.split("\t")
            if len(f) < 12 or not f[11].strip() or float(f[10]) < 40:
                continue
            key = (f[2], f[3], f[4])
            x, y, w, hh = map(int, f[6:10])
            L = lines.setdefault(key, {"words": [], "x0": x, "y0": y, "x1": x + w, "y1": y + hh})
            L["words"].append(f[11]); L["x1"] = max(L["x1"], x + w); L["y1"] = max(L["y1"], y + hh)
        return [{"text": " ".join(L["words"]), "x": L["x0"] / W, "y": L["y0"] / H,
                 "w": (L["x1"] - L["x0"]) / W, "h": (L["y1"] - L["y0"]) / H, "conf": 1}
                for L in lines.values()]
    return None


def winocr(path):
    """Windows built-in OCR (Windows 10/11). Returns lines like ocr(), or None
    when unavailable (no OCR language pack, PowerShell blocked, etc.)."""
    ps1 = os.path.join(HERE, "winocr.ps1")
    exe = shutil.which("powershell") or shutil.which("powershell.exe")
    if not (IS_WIN and exe and os.path.exists(ps1)):
        return None
    try:
        out = run([exe, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                   "-File", ps1, os.path.abspath(path)], timeout=120).stdout.strip()
        data = json.loads(out[out.index("["):]) if "[" in out else None
        return data if data else None
    except Exception:
        return None


def faces(path):
    h = helper("tsvision")
    return json.loads(run([h, "faces", path]).stdout) if h else None
~~~~~~

### FILE: `token-saver/bin/prep-design`  (executable)
SHA-256 `7a9d10a1e9ef989ef01f34b2d6b69272345426a185bc665f07ac46942975acfb`

~~~~~~
#!/usr/bin/env python3
"""prep-design — turn a design reference (screenshot or full-page PDF) into
one-page summary.md + at most two small images, so Claude reads those
instead of the raw file.

  prep-design <image-or-pdf> [--out DIR] [--detail TOP:BOTTOM] [--no-detail]

  --detail 0.2:0.45   crop for the 2nd image, as fractions of page height
                      (default: the section with the most text)
Output: <file>.prep/summary.md, overview.jpg, detail.jpg (optional)
"""
import argparse, json, os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _imgkit as K

OVERVIEW_MAX = 1280   # long edge of overview.jpg
DETAIL_MAX = 1000     # long edge of detail.jpg
WORK_W = 1000         # analysis width


def rasterise(src, tmp):
    """Return (raster_path, pdf_text or None, page_count)."""
    if not src.lower().endswith(".pdf"):
        return src, None, 1
    pdir = os.path.join(tmp, "pages")
    h = K.helper("tsvision")
    if h:
        info = json.loads(K.run([h, "pdf", src, pdir, "1600"]).stdout)
        files = [p["file"] for p in info["pages"]]
        text = open(os.path.join(pdir, "text.txt"), encoding="utf-8", errors="replace").read() if info["textChars"] else None
    elif K.have("pdftoppm"):
        os.makedirs(pdir, exist_ok=True)
        K.run(["pdftoppm", "-png", "-scale-to-x", "1600", "-scale-to-y", "-1", src, os.path.join(pdir, "page")])
        files = sorted(os.path.join(pdir, f) for f in os.listdir(pdir) if f.endswith(".png"))
        text = K.run(["pdftotext", "-layout", src, "-"]).stdout if K.have("pdftotext") else None
        text = text if text and text.strip() else None
    else:
        sys.exit("Need the compiled tsvision helper (macOS) or pdftoppm to read PDFs.")
    if len(files) == 1:
        return files[0], text, 1
    # stack pages into one tall raster
    imgs = [K.load(f, width=1600, tmp=tmp) for f in files]
    W = imgs[0].w
    rgb = bytearray().join(i.rgb for i in imgs if i.w == W)
    stacked = K.Img(W, len(rgb) // (W * 3), rgb)
    bmp = os.path.join(tmp, "stacked.bmp")
    K.write_bmp(bmp, stacked)
    png = K.convert(bmp, os.path.join(tmp, "stacked.png"))
    return png, text, len(files)


def clip(s, n):
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--detail")
    ap.add_argument("--no-detail", action="store_true")
    a = ap.parse_args()

    src = os.path.abspath(a.src)
    out = a.out or os.path.splitext(src)[0] + ".prep"
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="tsprep")
    raw_bytes = os.path.getsize(src)

    raster, pdf_text, pages = rasterise(src, tmp)
    W0, H0 = K.size(raster)
    work = K.load(raster, width=min(WORK_W, W0), tmp=tmp)
    small = K.load(raster, width=160, tmp=tmp)
    sy = work.h / small.h

    pal = K.palette(work, 8)
    secs = [(round(y0 * sy), round(y1 * sy), c) for y0, y1, c in K.bands(small)]
    secs[-1] = (secs[-1][0], work.h, secs[-1][2])

    lines = K.ocr(raster)
    fc = K.faces(raster)

    # --- assign OCR lines to sections; estimate relative text size ---
    by_sec = [[] for _ in secs]
    hs = sorted(l["h"] for l in lines or [] if l["h"] > 0)
    med = hs[len(hs) // 2] if hs else 0
    for l in sorted(lines or [], key=lambda l: (round(l["y"], 3), l["x"])):
        yc = (l["y"] + l["h"] / 2) * work.h
        i = next((i for i, (y0, y1, _) in enumerate(secs) if y0 <= yc < y1), len(secs) - 1)
        by_sec[i].append(l)

    # --- image 1: overview (tall pages folded into columns) ---
    folded, cols = K.fold(work)
    ov = os.path.join(out, "overview.jpg")
    ow, oh = K.save_jpeg(folded, ov, OVERVIEW_MAX, tmp)

    # --- image 2: detail crop of the busiest section (skip if overview is already near full size) ---
    det = None
    near_full = cols == 1 and ow >= 0.8 * min(W0, OVERVIEW_MAX)
    if not a.no_detail and not near_full and len(secs) > 1:
        if a.detail:
            f0, f1 = (float(v) for v in a.detail.split(":"))
            y0, y1 = int(f0 * work.h), int(f1 * work.h)
        else:
            # busiest section by text; without OCR, the tallest non-hero section
            score = (lambda i: sum(len(l["text"]) for l in by_sec[i])) if lines else \
                    (lambda i: (secs[i][1] - secs[i][0]) * (i > 0))
            i = max(range(len(secs)), key=score)
            y0, y1 = secs[i][0], secs[i][1]
        y1 = min(work.h, max(y1, y0 + int(work.w * 0.45)), y0 + int(work.w * 0.9))   # roughly landscape
        det = os.path.join(out, "detail.jpg")
        dw, dh = K.save_jpeg(work.crop_rows(y0, y1), det, DETAIL_MAX, tmp)
        det_range = (y0 / work.h, y1 / work.h)

    # --- summary.md (kept to ~one page) ---
    scale_css = W0 / 1440 if W0 > 1600 else 1.0   # retina screenshots are often 2-3x CSS px
    md = [f"# Design prep: {os.path.basename(src)}",
          f"Source: {W0}×{H0}px" + (f", {pages} PDF page(s)" if src.lower().endswith('.pdf') else "")
          + f", {raw_bytes // 1024} KB. Reading it raw would cost ≈{raw_cost(W0, H0, pages):,} tokens.",
          f"Images: `overview.jpg` {ow}×{oh} (≈{K.est_tokens(ow, oh):,} tok, {cols} column(s), top→bottom then left→right)"
          + (f"; `detail.jpg` {dw}×{dh} (≈{K.est_tokens(dw, dh):,} tok, page {det_range[0]:.0%}–{det_range[1]:.0%})" if det else ""),
          "",
          "## Palette (share of pixels)",
          " · ".join(f"`{c}` {p}%" for c, p in pal),
          "",
          "## Sections, top → bottom"]
    budget = 40
    for i, (y0, y1, bg) in enumerate(secs):
        ls = by_sec[i]
        big = [l for l in ls if med and l["h"] >= 1.6 * med]
        md.append(f"**{i + 1}. {y0 / work.h:.0%}–{y1 / work.h:.0%}** bg `{bg}`, {len(ls)} text line(s)"
                  + (f", headline ≈{round(max(l['h'] for l in big) * H0 / scale_css * 0.75)}px" if big else ""))
        for l in ls[:max(2, min(8, budget))]:
            tag = "H " if l in big else "  "
            md.append(f"    {tag}{clip(l['text'], 90)}")
            budget -= 1
        if len(ls) > 8:
            md.append(f"    … {len(ls) - 8} more line(s) (see text.txt)")
    if pdf_text and not lines:
        tl = [clip(t, 90) for t in pdf_text.splitlines() if t.strip()]
        md += ["", f"## PDF text layer ({len(tl)} lines, first 15)"] + [f"    {t}" for t in tl[:15]]
    if lines is None and not pdf_text:
        md += ["", "_OCR unavailable here (needs macOS Vision helper or tesseract) — text not extracted._"]
    if fc:
        md += ["", f"## People: {len(fc['faces'])} face(s), {len(fc['people'])} person box(es)"]
        for f in fc["faces"][:6]:
            md.append(f"    face at x {f['x']:.0%}, y {f['y']:.0%}, {f['w']:.0%} wide")
    md += ["", "_All text lines (exact OCR / PDF text) are in `text.txt`. "
           "Open the raw file only to check a detail the images can't show._"]
    open(os.path.join(out, "summary.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

    with open(os.path.join(out, "text.txt"), "w", encoding="utf-8") as f:
        if pdf_text:
            f.write("# PDF text layer\n" + pdf_text + "\n")
        if lines:
            f.write("# OCR, top→bottom (y%, x%, text)\n")
            for i, ls in enumerate(by_sec):
                f.write(f"\n## Section {i + 1}\n")
                for l in ls:
                    f.write(f"{l['y']:.3f}\t{l['x']:.2f}\t{l['text']}\n")

    after = K.est_tokens(ow, oh) + (K.est_tokens(dw, dh) if det else 0) + len("\n".join(md)) // 4
    print(json.dumps({"out": out, "summary": os.path.join(out, "summary.md"),
                      "images": [ov] + ([det] if det else []),
                      "tokens_raw": raw_cost(W0, H0, pages), "tokens_prepped": after}))
    shutil.rmtree(tmp, ignore_errors=True)


def raw_cost(W, H, pages):
    """What Claude would spend reading this the usual way: one image if it fits,
    otherwise the tall page cut into ~3.6:1 slices read one by one (as on Aug 31)."""
    if H <= W * 1.5:
        return K.est_tokens(W, H) * pages if pages > 1 else K.est_tokens(W, H)
    slice_h = W / 3.6
    n = -(-H // slice_h)
    return int(n * K.est_tokens(W, slice_h))


if __name__ == "__main__":
    main()
~~~~~~

### FILE: `token-saver/bin/prep-preview`  (executable)
SHA-256 `a58dc04c2ddab71cf3ca4026ff1d2c2b667b03dec78c36cddafce9f9b285d3e7`

~~~~~~
#!/usr/bin/env python3
"""prep-preview — check a web page (local HTML file or URL) without a
screenshot-and-scroll loop. Renders it once, reads the DOM, and saves a
one-page summary.md + at most two images.

  prep-preview <file.html|URL> [--out DIR] [--width 1440] [--mobile]

  --mobile   also render at 390px wide as the 2nd image
Output: <name>.preview/summary.md, desktop.jpg, mobile.jpg (optional)
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _imgkit as K

HERE = os.path.dirname(os.path.abspath(__file__))
REPORT_JS = os.path.join(HERE, "page_report.js")
IMG_MAX = 1280


def render(target, png, width):
    h = K.helper("tssnap")
    if h:
        args = [h, target, png, str(width), REPORT_JS]
    elif K.have("node"):
        args = ["node", os.path.join(HERE, "_snap_playwright.mjs"), target, png, str(width), REPORT_JS]
    else:
        sys.exit("Need the compiled tssnap helper (macOS) or node + playwright.")
    p = subprocess.run(args, capture_output=True, text=True, timeout=90)
    last = [l for l in p.stdout.splitlines() if l.startswith("{")]
    if not last:
        sys.exit(f"render failed: {p.stderr.strip()[:300]}")
    rep = json.loads(last[-1])
    if "loadError" in rep:
        sys.exit("page did not load: " + rep["loadError"])
    return rep


def clip(s, n):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--out")
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--mobile", action="store_true")
    a = ap.parse_args()

    is_url = a.target.startswith(("http://", "https://", "file://"))
    target = a.target if is_url else os.path.abspath(a.target)
    base = "page" if is_url else os.path.splitext(os.path.basename(target))[0]
    out = a.out or (os.path.join(os.getcwd(), base + ".preview") if is_url else os.path.splitext(target)[0] + ".preview")
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="tsprev")

    shots = [("desktop", a.width)] + ([("mobile", 390)] if a.mobile else [])
    md_imgs, reports, tok_imgs, raw_shots = [], {}, 0, 0
    for name, w in shots:
        png = os.path.join(tmp, name + ".png")
        rep = reports[name] = render(target, png, w)
        img = K.load(png, width=min(w, 1000) if name == "desktop" else w, tmp=tmp)
        folded, cols = K.fold(img)
        jpg = os.path.join(out, name + ".jpg")
        jw, jh = K.save_jpeg(folded, jpg, IMG_MAX, tmp)
        t = K.est_tokens(jw, jh)
        tok_imgs += t
        # the old way: 800x450 browser-pane screenshots, one per viewport-height of scrolling
        raw_shots += -(-rep.get("height", 900) * 800 // w // 450)
        md_imgs.append(f"`{name}.jpg` {jw}×{jh} (≈{t:,} tok; {w}px viewport, page {rep.get('height')}px tall, {cols} column(s))")

    d = reports["desktop"]
    md = [f"# Page check: {clip(d.get('title') or base, 60)}",
          f"Target: {a.target}",
          "Images: " + "; ".join(md_imgs),
          ""]
    if d.get("errors"):
        md += ["## ⚠ Errors"] + [f"- {clip(e, 110)}" for e in d["errors"]] + [""]
    bad = [i for i in d.get("images", []) if not i["ok"]]
    md += [f"## Images: {len(d.get('images', []))} <img>, {len(bad)} failed to load"]
    for i in (bad + [i for i in d.get("images", []) if i["ok"]])[:10]:
        md.append(f"- {'✗' if not i['ok'] else '✓'} {i['src']}  natural {i['natural']} shown {i['shown']}")
    for b in d.get("bgImages", [])[:4]:
        md.append(f"- bg {b}")
    md += ["", "## Fonts by role (family size/weight × count) — >1 entry per role = inconsistency"]
    for role, combos in d.get("fonts", {}).items():
        md.append(f"- **{role}**: " + "; ".join(f"{k} ×{v['n']}" for k, v in list(combos.items())[:4])
                  + (" ⚠" if len(combos) > 1 and role not in ("a", "li") else ""))
    md += ["", "## Headings (position down the page)"] + [f"- {h}" for h in d.get("headings", [])[:14]]
    md += ["", f"## Links ({len(d.get('links', []))})"]
    for l in d.get("links", [])[:16]:
        md.append(f"- “{l['text']}” → {clip(l['href'], 80)}")
    for name in reports:
        ov = reports[name].get("overflow")
        if ov:
            md += ["", f"## ⚠ Horizontal overflow at {reports[name].get('viewport')}px"] + [f"- {o}" for o in ov]
    md += ["", "_Fonts, links, image loads and overflow above are measured from the DOM, so trust them over the picture._"]
    open(os.path.join(out, "summary.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    json.dump(reports, open(os.path.join(out, "report.json"), "w", encoding="utf-8"), indent=1)

    after = tok_imgs + len("\n".join(md)) // 4
    before = raw_shots * K.est_tokens(800, 450)
    print(json.dumps({"out": out, "summary": os.path.join(out, "summary.md"),
                      "images": [os.path.join(out, n + ".jpg") for n, _ in shots],
                      "tokens_raw": before, "screenshots_replaced": raw_shots, "tokens_prepped": after}))
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
~~~~~~

### FILE: `token-saver/bin/prep-video`  (executable)
SHA-256 `b6eec1feee4f8941ddbedae289ee60e315774d6a75fa81b94a5171a8b238441c`

~~~~~~
#!/usr/bin/env python3
"""prep-video — summarise a video so Claude reads one page + at most two
contact sheets instead of many separate frames.

  prep-video <video> [--out DIR] [--range 4.5-7.0] [--frames 12] [--no-transcript]

  --range A-B      2nd image: a close-up sheet of that time range (seconds),
                   e.g. to check one animation beat
  --frames N       tiles on the overview sheet (default: one per scene, max 16)
Output: <name>.vprep/ summary.md, sheet.jpg, range.jpg (with --range),
        scenes.tsv, silences.tsv, transcript.txt (when Whisper is installed)
Needs ffmpeg (brew install ffmpeg). Transcripts: whisper-cpp (brew install
whisper-cpp + a model in ~/.claude/token-saver/models/) or openai-whisper.
"""
import argparse, glob, json, math, os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _imgkit as K

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEET_MAX = 1280
FONTS = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/segoeui.ttf"]


def ff(args, **kw):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin"] + args, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", **kw)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path],
                         capture_output=True, text=True, check=True, encoding="utf-8", errors="replace").stdout
    return json.loads(out)


def ts(t):
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:04.1f}"


def scenes(path, threshold):
    r = ff(["-i", path, "-an", "-vf", f"scale=320:-2,select='gt(scene,{threshold})',showinfo", "-f", "null", "-"])
    return [float(m) for m in re.findall(r"pts_time:([\d.]+)", r.stderr)]


def silences(path, db=-35, dur=0.5):
    r = ff(["-i", path, "-vn", "-af", f"silencedetect=noise={db}dB:d={dur}", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends + [None] * (len(starts) - len(ends))))


def loudness(path):
    r = ff(["-i", path, "-vn", "-af", "volumedetect", "-f", "null", "-"])
    mean = re.search(r"mean_volume: ([-\d.]+)", r.stderr)
    peak = re.search(r"max_volume: ([-\d.]+)", r.stderr)
    return (float(mean.group(1)) if mean else None, float(peak.group(1)) if peak else None)


def grab(path, t, dst, width, label):
    font = next((f for f in FONTS if os.path.exists(f)), None)
    base = ["-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-q:v", "3", "-y"]
    vf = f"scale={width}:-2"
    if font:
        txt = label.replace(":", r"\:")
        fontarg = font.replace("\\", "/").replace(":", r"\:")   # Windows C:/... must escape the colon
        lab = (f",drawtext=fontfile='{fontarg}':text='{txt}':x=6:y=6:fontsize={max(12, width // 22)}"
               ":fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4")
        if ff(base + ["-vf", vf + lab, dst]).returncode == 0:
            return dst
    ff(base + ["-vf", vf, dst])   # ffmpeg without freetype: no label
    return dst


def sheet(path, times, dst, width, tmp, portrait):
    cols = min(len(times), 6 if portrait else 4)
    rows = math.ceil(len(times) / cols)
    frames = []
    for i, t in enumerate(times):
        f = os.path.join(tmp, f"{os.path.basename(dst)}_{i:03d}.jpg")
        grab(path, t, f, width, ts(t))
        if os.path.exists(f):
            frames.append(f)
    # pad to a full grid with blank tiles so tile doesn't drop the last row
    fw, fh = K.size(frames[0])
    for j in range(len(frames), cols * rows):
        ff(["-y", "-f", "lavfi", "-i", f"color=c=white:s={fw}x{fh}", "-frames:v", "1",
            os.path.join(tmp, f"{os.path.basename(dst)}_{j:03d}.jpg")])
    r = ff(["-y", "-i", os.path.join(tmp, f"{os.path.basename(dst)}_%03d.jpg"),
            "-vf", f"tile={cols}x{rows}:padding=6:color=white,scale='min({SHEET_MAX},iw)':-2",
            "-frames:v", "1", "-q:v", "3", dst])
    if r.returncode:
        sys.exit("ffmpeg tile failed: " + r.stderr[-300:])
    return K.size(dst), cols, rows


def transcript(path, tmp):
    """Return [(start, end, text)] or None. Tries whisper-cpp, then openai-whisper."""
    wav = os.path.join(tmp, "audio.wav")
    if ff(["-y", "-i", path, "-vn", "-ac", "1", "-ar", "16000", wav]).returncode:
        return None
    models = sorted(glob.glob(os.path.join(ROOT, "models", "*.bin")))
    cli = shutil.which("whisper-cli") or shutil.which("whisper-cpp")
    if cli and models:
        base = os.path.join(tmp, "tr")
        subprocess.run([cli, "-m", models[0], "-f", wav, "-osrt", "-of", base], capture_output=True)
        srt = base + ".srt"
    elif shutil.which("whisper"):
        subprocess.run(["whisper", wav, "--model", "base", "--output_format", "srt", "--output_dir", tmp],
                       capture_output=True)
        srt = os.path.join(tmp, "audio.srt")
    else:
        return None
    if not os.path.exists(srt):
        return None
    out = []
    for block in open(srt, encoding="utf-8", errors="replace").read().strip().split("\n\n"):
        L = block.splitlines()
        m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)", L[1] if len(L) > 1 else "")
        if m:
            g = [int(x) for x in m.groups()]
            out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000,
                        " ".join(L[2:]).strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--range")
    ap.add_argument("--frames", type=int)
    ap.add_argument("--scene", type=float, default=0.3, help="scene-change sensitivity (lower = more cuts)")
    ap.add_argument("--no-transcript", action="store_true")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("prep-video needs ffmpeg: brew install ffmpeg (macOS) / winget install Gyan.FFmpeg (Windows) / apt install ffmpeg")

    src = os.path.abspath(a.src)
    out = a.out or os.path.splitext(src)[0] + ".vprep"
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="tsvid")

    info = probe(src)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        sys.exit("no video stream")
    dur = float(info["format"].get("duration") or v.get("duration") or 0)
    W, H = int(v["width"]), int(v["height"])
    rot = abs(int((v.get("tags") or {}).get("rotate", 0) or 0))
    if rot in (90, 270):
        W, H = H, W
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0
    portrait = H > W

    cuts = scenes(src, a.scene)
    shots = [0.0] + [c for c in cuts if c > 0.2]
    sil = silences(src) if au else []
    mean_db, peak_db = loudness(src) if au else (None, None)

    # overview tiles: a frame just inside each shot; evenly spaced if few/many shots
    n = a.frames or (len(shots) if 3 <= len(shots) <= 16 else min(16, max(6, round(dur / 2))))
    if not a.frames and 3 <= len(shots) <= 16:
        ends = shots[1:] + [dur]
        times = [min(s + 0.4 * (e - s), s + 1.0) for s, e in zip(shots, ends)]
    else:
        times = [dur * (i + 0.5) / n for i in range(n)]
    tile_w = 320 if portrait else 480
    (sw, sh), cols, rows = sheet(src, times, os.path.join(out, "sheet.jpg"), tile_w, tmp, portrait)

    rng = None
    if a.range:
        r0, r1 = (float(x) for x in a.range.split("-"))
        k = 8 if portrait else 12
        rtimes = [r0 + (r1 - r0) * i / (k - 1) for i in range(k)]
        (rw, rh), rc, rr = sheet(src, rtimes, os.path.join(out, "range.jpg"), 360 if portrait else 520, tmp, portrait)
        rng = (r0, r1, rw, rh, rtimes)

    tr = None if a.no_transcript or not au else transcript(src, tmp)

    # ---- files with full detail ----
    with open(os.path.join(out, "scenes.tsv"), "w", encoding="utf-8") as f:
        f.write("start\tend\tlength\n")
        for s, e in zip(shots, shots[1:] + [dur]):
            f.write(f"{s:.2f}\t{e:.2f}\t{e - s:.2f}\n")
    with open(os.path.join(out, "silences.tsv"), "w", encoding="utf-8") as f:
        f.write("start\tend\tlength\n")
        for s, e in sil:
            f.write(f"{s:.2f}\t{(e if e is not None else dur):.2f}\t{(e if e is not None else dur) - s:.2f}\n")
    if tr:
        with open(os.path.join(out, "transcript.txt"), "w", encoding="utf-8") as f:
            for s, e, t in tr:
                f.write(f"[{ts(s)}–{ts(e)}] {t}\n")

    # ---- summary.md ----
    raw = raw_cost(len(shots), dur, W, H)
    md = [f"# Video prep: {os.path.basename(src)}",
          f"{W}×{H}{' (portrait)' if portrait else ''}, {fps:.3g} fps, {ts(dur)} ({dur:.2f}s), "
          f"{v.get('codec_name')}, {os.path.getsize(src) // 1024:,} KB"
          + (f"; audio {au.get('codec_name')} {au.get('channels')}ch {au.get('sample_rate')} Hz" if au else "; no audio"),
          f"`sheet.jpg` {sw}×{sh} (≈{K.est_tokens(sw, sh):,} tok): {len(times)} frames, {cols}×{rows}, "
          "left→right then down, each stamped with its time",
          ]
    if rng:
        md.append(f"`range.jpg` {rng[2]}×{rng[3]} (≈{K.est_tokens(rng[2], rng[3]):,} tok): {ts(rng[0])}–{ts(rng[1])} "
                  f"every {(rng[1] - rng[0]) / (len(rng[4]) - 1):.2f}s")
    md += ["", f"## Shots: {len(shots)} (cut sensitivity {a.scene})"]
    for i, (s, e) in enumerate(zip(shots[:20], (shots[1:] + [dur])[:20])):
        md.append(f"    {i + 1:>2}. {ts(s)}–{ts(e)}  ({e - s:.1f}s)")
    if len(shots) > 20:
        md.append(f"    … {len(shots) - 20} more in scenes.tsv")
    if au:
        total = sum(((e if e is not None else dur) - s) for s, e in sil)
        md += ["", f"## Audio: mean {mean_db} dB, peak {peak_db} dB"
               + (" ⚠ clipping" if peak_db is not None and peak_db >= -0.1 else "")
               + f"; {len(sil)} silent gap(s) ≥0.5s totalling {total:.1f}s"]
        for s, e in sorted(sil, key=lambda p: -((p[1] or dur) - p[0]))[:8]:
            md.append(f"    {ts(s)}–{ts(e if e is not None else dur)}  ({(e or dur) - s:.1f}s)")
    if tr:
        words = sum(len(t.split()) for _, _, t in tr)
        md += ["", f"## Transcript: {len(tr)} lines, {words} words ({words / max(dur / 60, 1e-6):.0f} wpm) — full text in transcript.txt"]
        for s, e, t in tr[:18]:
            md.append(f"    [{ts(s)}] {t[:100]}")
        if len(tr) > 18:
            md.append(f"    … {len(tr) - 18} more lines")
    elif au and not a.no_transcript:
        md += ["", "_No transcript: install whisper-cpp and a model (see README) to get one._"]
    md += ["", "_For a closer look at one moment, rerun with `--range START-END` rather than pulling single frames._"]
    open(os.path.join(out, "summary.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

    after = K.est_tokens(sw, sh) + (K.est_tokens(rng[2], rng[3]) if rng else 0) + len("\n".join(md)) // 4
    print(json.dumps({"out": out, "summary": os.path.join(out, "summary.md"),
                      "images": [os.path.join(out, "sheet.jpg")] + ([os.path.join(out, "range.jpg")] if rng else []),
                      "tokens_raw": raw, "tokens_prepped": after}))
    shutil.rmtree(tmp, ignore_errors=True)


def raw_cost(n_shots, dur, W, H):
    """The usual way: a full-size frame per shot, or one every 2s when there are few cuts."""
    n = max(n_shots, math.ceil(dur / 2))
    return n * K.est_tokens(W, H)


if __name__ == "__main__":
    main()
~~~~~~

### FILE: `token-saver/bin/page_report.js`
SHA-256 `55ad69b6424e30a5f058a5da2550606ba93bba2ddd47b4cc4ebcace6827b7f34`

~~~~~~
// Evaluated inside the rendered page (WebKit on macOS, Chromium elsewhere).
// Returns a JSON string: what a reviewer would otherwise squint at screenshots for.
(() => {
  const vis = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 }
  const txt = el => (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim()
  const clip = (s, n) => (s.length > n ? s.slice(0, n - 1) + '…' : s)
  const tail = (s, n) => (s.length > n ? '…' + s.slice(-(n - 1)) : s)
  const H = document.documentElement.scrollHeight

  // font usage per role, grouped so inconsistencies stand out
  const roles = { h1: 'h1', h2: 'h2', h3: 'h3', h4: 'h4', p: 'p', a: 'a', button: 'button, .btn, [class*=button], [class*=btn]', li: 'li' }
  const fonts = {}
  for (const [role, sel] of Object.entries(roles)) {
    const seen = {}
    for (const el of document.querySelectorAll(sel)) {
      if (!vis(el) || !txt(el)) continue
      const cs = getComputedStyle(el)
      const key = `${cs.fontFamily.split(',')[0].replace(/["']/g, '').trim()} ${cs.fontSize}/${cs.fontWeight}`
      ;(seen[key] = seen[key] || { n: 0, color: cs.color, eg: clip(txt(el), 40) }).n++
    }
    if (Object.keys(seen).length) fonts[role] = seen
  }

  const links = [...document.querySelectorAll('a[href]')].filter(vis).slice(0, 40)
    .map(a => ({ text: clip(txt(a), 40), href: a.getAttribute('href'), y: Math.round(a.getBoundingClientRect().top + scrollY) }))

  const images = [...document.images].map(i => ({
    src: tail(i.currentSrc || i.src, 70),
    ok: i.complete && i.naturalWidth > 0,
    natural: `${i.naturalWidth}x${i.naturalHeight}`,
    shown: `${Math.round(i.getBoundingClientRect().width)}x${Math.round(i.getBoundingClientRect().height)}`,
    alt: i.alt ? clip(i.alt, 30) : '',
  }))
  const bgImages = [...document.querySelectorAll('*')].map(el => getComputedStyle(el).backgroundImage)
    .filter(b => b && b.startsWith('url(')).slice(0, 10).map(b => tail(b, 70))

  const overflow = [...document.querySelectorAll('body *')].filter(el => {
    const r = el.getBoundingClientRect(); return r.right > innerWidth + 1 && r.width > 0
  }).slice(0, 6).map(el => `${el.tagName.toLowerCase()}${el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : ''} → right edge ${Math.round(el.getBoundingClientRect().right)}px`)

  const headings = [...document.querySelectorAll('h1,h2,h3')].filter(vis).slice(0, 25)
    .map(h => `${h.tagName.toLowerCase()} @${Math.round((h.getBoundingClientRect().top + scrollY) / H * 100)}%: ${clip(txt(h), 70)}`)

  return JSON.stringify({
    title: document.title, viewport: innerWidth, height: H,
    headings, fonts, links, images, bgImages, overflow,
    errors: (window.__tsErrs || []).slice(0, 10),
  })
})()
~~~~~~

### FILE: `token-saver/bin/_snap_playwright.mjs`
SHA-256 `747a2de5d75e8c3f372bf68b17d02fc295e1c67bba20434ad5584494942083d2`

~~~~~~
// Fallback renderer when the macOS WebKit helper isn't built: uses Playwright's Chromium.
//   node _snap_playwright.mjs <url|file> <out.png> <width> <report.js>
import { createRequire } from 'module'
import fs from 'fs'
import path from 'path'
import { pathToFileURL } from 'url'

const require = createRequire(import.meta.url)
const { chromium } = require('playwright')
const [target, out, width, reportPath] = process.argv.slice(2)
const url = /^(https?|file):/.test(target) ? target : pathToFileURL(path.resolve(target)).href   // 0.2.0: correct file:/// URL on Windows

const browser = await chromium.launch()
const page = await browser.newPage({ viewport: { width: Number(width), height: 900 } })
await page.addInitScript(() => {
  window.__tsErrs = []
  window.addEventListener('error', e => window.__tsErrs.push(e.message || 'failed to load ' + (e.target?.src || e.target?.href)), true)
})
page.on('console', m => m.type() === 'error' && page.evaluate(t => window.__tsErrs?.push(t), m.text()).catch(() => {}))
await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 }).catch(e => console.error(e.message))
await page.waitForTimeout(800)
await page.screenshot({ path: out, fullPage: true })
console.log(await page.evaluate(fs.readFileSync(reportPath, 'utf8')))
await browser.close()
~~~~~~

### FILE: `token-saver/bin/winocr.ps1`
SHA-256 `17b42e983b39c138c66de4446f611423494518300ba54ee384f00eaca384238f`

~~~~~~
# winocr.ps1 - Windows built-in OCR (Windows.Media.Ocr) for token-saver 0.2.0.
# The Windows counterpart of the macOS helper `tsvision ocr` (Apple Vision).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File winocr.ps1 <image>
#
# Prints a JSON array of text lines: [{"text","x","y","w","h","conf"}], coordinates
# as fractions of the image size, origin top-left (the same shape _imgkit.ocr returns).
# Needs Windows PowerShell 5.1 (powershell.exe; WinRT types are not loadable from
# PowerShell 7) and an OCR language, which Windows normally installs with its display
# language. Reads the image only; writes nothing; sends nothing anywhere.
param([Parameter(Mandatory = $true)][string]$Path)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Foundation.IAsyncOperation`1, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.SoftwareBitmap, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Storage.Streams.RandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime]

$awaiter = [WindowsRuntimeSystemExtensions].GetMember('GetAwaiter').Where({
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' }, 'First')[0]
function Await($op, [Type]$type) { $awaiter.MakeGenericMethod($type).Invoke($null, @($op)).GetResult() }

$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($null -eq $engine) { [Console]::Error.WriteLine('no OCR language installed'); exit 3 }

$full = (Resolve-Path -LiteralPath $Path).Path
$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($full)) ([Windows.Storage.StorageFile])
$stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
$decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
$W = [double]$decoder.PixelWidth; $H = [double]$decoder.PixelHeight

# The engine refuses images larger than MaxImageDimension: scale those down (coordinates stay fractions).
$max = [double][Windows.Media.Ocr.OcrEngine]::MaxImageDimension
$scale = [Math]::Min(1.0, $max / [Math]::Max($W, $H))
if ($scale -lt 1.0) {
    $t = New-Object Windows.Graphics.Imaging.BitmapTransform
    $t.ScaledWidth = [uint32][Math]::Floor($W * $scale); $t.ScaledHeight = [uint32][Math]::Floor($H * $scale)
    $t.InterpolationMode = [Windows.Graphics.Imaging.BitmapInterpolationMode]::Fant
    $bmp = Await ($decoder.GetSoftwareBitmapAsync([Windows.Graphics.Imaging.BitmapPixelFormat]::Bgra8,
            [Windows.Graphics.Imaging.BitmapAlphaMode]::Premultiplied, $t,
            [Windows.Graphics.Imaging.ExifOrientationMode]::RespectExifOrientation,
            [Windows.Graphics.Imaging.ColorManagementMode]::DoNotColorManage)) ([Windows.Graphics.Imaging.SoftwareBitmap])
} else {
    $bmp = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
}
$sw = [double]$bmp.PixelWidth; $sh = [double]$bmp.PixelHeight
$result = Await ($engine.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])

$lines = New-Object System.Collections.ArrayList
foreach ($line in $result.Lines) {
    $x0 = [double]::MaxValue; $y0 = [double]::MaxValue; $x1 = 0.0; $y1 = 0.0
    foreach ($w in $line.Words) {
        $r = $w.BoundingRect
        $x0 = [Math]::Min($x0, $r.X); $y0 = [Math]::Min($y0, $r.Y)
        $x1 = [Math]::Max($x1, $r.X + $r.Width); $y1 = [Math]::Max($y1, $r.Y + $r.Height)
    }
    if ($line.Words.Count -eq 0) { continue }
    [void]$lines.Add([ordered]@{
        text = $line.Text
        x = [Math]::Round($x0 / $sw, 5); y = [Math]::Round($y0 / $sh, 5)
        w = [Math]::Round(($x1 - $x0) / $sw, 5); h = [Math]::Round(($y1 - $y0) / $sh, 5)
        conf = 1
    })
}
$stream.Dispose()
if ($lines.Count -eq 0) { '[]' } else { ConvertTo-Json -InputObject @($lines) -Compress -Depth 3 }
~~~~~~

### FILE: `token-saver/classic-hooks/token_saver_hooks.py`
SHA-256 `fe2b1233b670bf4298388cdc6bf71c30da3b2d9bb556168a03c79f399c44a6a9`

~~~~~~
#!/usr/bin/env python3
"""token-saver classic hooks: a FALLBACK for Claude Code builds that cannot load the
mod's TypeScript hooks module (hooks/register.ts). It reproduces the same two
behaviours with ordinary settings.json command hooks:

  python token_saver_hooks.py rules   (SessionStart)  -> adds the token rules to context
  python token_saver_hooks.py nudge   (PreToolUse, matcher "Read")
        -> the first Read of a raw PDF or a >300 KB image in a session is denied with
           the prep command; a second Read of the same file goes through.

Use EITHER the mod (preferred) OR these hooks, never both. Fails open: any error
lets the Read through. Standard library only; works on Windows, macOS and Linux.
"""
import json, os, re, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
WIN = os.name == "nt"
HEAVY = re.compile(r"\.(pdf|png|jpe?g|heic|tiff?|webp|gif)$", re.I)
PREPPED = re.compile(r"\.(prep|preview|vprep)[\\/]", re.I)
IMAGE_BYTES = 300_000


def cmd(name):
    return f'python "{ROOT}/bin/{name}"' if WIN else f"{ROOT}/bin/{name}"


def rules():
    clip = ("`Get-Content -Raw <file> | Set-Clipboard` (PowerShell) or `clip < <file>` (cmd/Git Bash)"
            if WIN else "`pbcopy < file`")
    return f"""# Token saver
Prep heavy inputs locally before reading them; the scripts run on this {'PC' if WIN else 'computer'} for free.
- Design screenshot or full-page PDF to replicate: run `{cmd('prep-design')} "<file>"`, then Read `<file>.prep/summary.md`, `overview.jpg` and (if useful) `detail.jpg`. Exact copy is in `text.txt`. Never slice a PDF into many images.
- Checking a page you built: run `{cmd('prep-preview')} "<file.html|URL>" [--mobile]` once, then Read `<name>.preview/summary.md` and its one or two images. It reports fonts per role, links, failed images, overflow and console errors from the DOM, so skip screenshot-and-scroll loops in the browser pane.
- Video to edit, or a motion-graphics render to check: run `{cmd('prep-video')} "<video>"`, then Read `<name>.vprep/summary.md` (shots, silent gaps, loudness, transcript) and `sheet.jpg`. To inspect one moment or animation beat, rerun with `--range START-END` and Read `range.jpg`; never pull frames one by one. Plan cuts from the shot/silence/transcript timestamps, edit with ffmpeg, then check the result with prep-video again.
- Long files: grep/sed the part you need instead of re-reading the whole file; edit with Edit, not a full Write.
- Delivering code: save it to a file, {clip} so the person can paste it, and send the file; don't repeat the whole file in chat."""


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    raw = sys.stdin.read()
    data = json.loads(raw) if raw.strip() else {}
    if mode == "rules":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": rules()}}))
        return
    if mode != "nudge" or data.get("tool_name") != "Read":
        return
    path = (data.get("tool_input") or {}).get("file_path") or ""
    if not HEAVY.search(path) or PREPPED.search(path) or not os.path.isfile(path):
        return
    is_pdf = path.lower().endswith(".pdf")
    size = os.path.getsize(path)
    if not is_pdf and size < IMAGE_BYTES:
        return
    sid = re.sub(r"[^A-Za-z0-9_-]", "", str(data.get("session_id") or "nosession"))[:80]
    state = os.path.join(tempfile.gettempdir(), f"token-saver-nudged-{sid}.txt")
    seen = set(open(state, encoding="utf-8").read().splitlines()) if os.path.exists(state) else set()
    if path in seen:
        return
    with open(state, "a", encoding="utf-8") as f:
        f.write(path + "\n")
    reason = (f"token-saver: {round(size / 1024)} KB {'PDF' if is_pdf else 'image'} — prep it first: "
              f"`{cmd('prep-design')} \"{path}\"` then Read the .prep/summary.md and its images. "
              "If you truly need the raw file, Read it again and it will go through.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit(0)   # never block the session because the hook failed
~~~~~~

### FILE: `token-saver/install.ps1`
SHA-256 `c8411dfb239a5a2f1668229c3e5cea935e7b17269632eac6f6d8123d85000d85`

~~~~~~
<#
token-saver installer for Windows 10/11 (port of the original macOS install.sh).

  powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 [-Mode Mod|Classic] [-InstallDeps] [-DryRun]

  -Mode Mod      (default) register the folder in CLAUDE_CODE_PLUGIN_DIRS, like install.sh did.
  -Mode Classic  for Claude Code builds that cannot load the TypeScript hooks module: add two
                 ordinary settings.json hooks (SessionStart + PreToolUse/Read) instead.
  -InstallDeps   also install missing tools with winget/npm (ffmpeg, tesseract, poppler,
                 Playwright Chromium). Without it the installer only reports what is missing.
  -DryRun        show what would change, change nothing.

What it does (nothing is downloaded unless -InstallDeps; nothing is uploaded):
  1. copies this folder to %USERPROFILE%\.claude\token-saver (keeps an existing node_modules)
  2. backs up %USERPROFILE%\.claude\settings.json to settings.json.bak-token-saver-<time>
  3. merges ONE entry into settings.json (Mod: env.CLAUDE_CODE_PLUGIN_DIRS + env.PYTHONUTF8=1;
     Classic: two hooks + env.PYTHONUTF8=1). Every other setting is kept as it is.
  4. reports which optional tools are present and runs a small self-test.
Uninstall: uninstall.ps1, or delete the folder and restore the backup.
#>
param(
    [ValidateSet('Mod', 'Classic')][string]$Mode = 'Mod',
    [switch]$InstallDeps,
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { Write-Host 'This installer is for Windows. On macOS use install.sh.'; exit 1 }

$Src = Split-Path -Parent $MyInvocation.MyCommand.Path
$ClaudeDir = Join-Path $env:USERPROFILE '.claude'
$Dest = Join-Path $ClaudeDir 'token-saver'
$Settings = Join-Path $ClaudeDir 'settings.json'

function Step($m) { Write-Host "-> $m" -ForegroundColor Cyan }
function Have($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }

# --- Python (required) ---
$Py = $null
foreach ($c in @('python', 'py')) {
    if (Have $c) {
        $args0 = @(); if ($c -eq 'py') { $args0 = @('-3') }
        try { $v = & $c @args0 -c "import sys;print(sys.version_info[:2] >= (3,8))" 2>$null } catch { $v = '' }
        if ($v -match 'True') { $Py = @($c) + $args0; break }
    }
}
if (-not $Py) {
    Write-Host 'Python 3.8+ is required. Install it with:  winget install -e --id Python.Python.3.12' -ForegroundColor Yellow
    Write-Host '(Turn off the Microsoft Store "python" alias in Settings > Apps > Advanced app settings > App execution aliases if it opens the Store.)'
    exit 1
}
if ($Py[0] -ne 'python') {
    Write-Host 'Note: only "py" is on PATH. The token rules call "python"; add Python to PATH or create a python alias.' -ForegroundColor Yellow
}
$PyExe = $Py[0]; $PyArgs = @($Py | Select-Object -Skip 1)

# --- 1. copy ---
Step "copying to $Dest"
if (-not $DryRun) {
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    robocopy $Src $Dest /MIR /XD node_modules models build __pycache__ /XF '*.pyc' /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "robocopy failed ($LASTEXITCODE)" }
    $global:LASTEXITCODE = 0
}

# --- 2. backup + 3. merge settings (JSON edited with Python, which keeps everything else intact) ---
Step "registering in $Settings (Mode: $Mode)"
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
if ((Test-Path $Settings) -and -not $DryRun) { Copy-Item $Settings "$Settings.bak-token-saver-$stamp" }
$merge = @'
import json, os, sys
path, dest, mode, dry = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] == "1"
s = json.load(open(path, encoding="utf-8-sig")) if os.path.exists(path) and os.path.getsize(path) else {}
env = s.setdefault("env", {})
env.setdefault("PYTHONUTF8", "1")
fwd = dest.replace("\\", "/")
if mode == "Mod":
    dirs = [d for d in env.get("CLAUDE_CODE_PLUGIN_DIRS", "").split(";") if d]
    if not any(os.path.normcase(os.path.normpath(d)) == os.path.normcase(os.path.normpath(dest)) for d in dirs):
        dirs.append(dest)
    env["CLAUDE_CODE_PLUGIN_DIRS"] = ";".join(dirs)     # Windows path delimiter is ';'
else:
    hooks = s.setdefault("hooks", {})
    script = f'python "{fwd}/classic-hooks/token_saver_hooks.py"'
    def add(event, matcher, arg):
        groups = hooks.setdefault(event, [])
        c = f"{script} {arg}"
        if any(h.get("command") == c for g in groups for h in g.get("hooks", [])):
            return
        g = {"hooks": [{"type": "command", "command": c}]}
        if matcher is not None:
            g["matcher"] = matcher
        groups.append(g)
    add("SessionStart", None, "rules")
    add("PreToolUse", "Read", "nudge")
out = json.dumps(s, indent=2, ensure_ascii=False)
if dry:
    print(out)
else:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    open(path, "w", encoding="utf-8").write(out + "\n")
    print("settings.json updated")
'@
$tmpPy = Join-Path $env:TEMP "token-saver-merge-$stamp.py"
Set-Content -Path $tmpPy -Value $merge -Encoding UTF8
$dryFlag = '0'; if ($DryRun) { $dryFlag = '1' }
& $PyExe @PyArgs $tmpPy $Settings $Dest $Mode $dryFlag
Remove-Item $tmpPy -ErrorAction SilentlyContinue

# --- 4. optional tools ---
Step 'checking tools'
$tess = (Have 'tesseract') -or (Test-Path 'C:\Program Files\Tesseract-OCR\tesseract.exe')
$report = [ordered]@{
    'ffmpeg + ffprobe (needed: images on Windows, prep-video)' = (Have 'ffmpeg') -and (Have 'ffprobe')
    'tesseract (OCR fallback)'                                   = $tess
    'pdftoppm/pdftotext (Poppler, needed for PDFs)'              = (Have 'pdftoppm')
    'node (needed for prep-preview)'                             = (Have 'node')
    'Playwright in token-saver folder (prep-preview)'            = (Test-Path (Join-Path $Dest 'node_modules\playwright'))
}
$report.GetEnumerator() | ForEach-Object { Write-Host ("   {0,-58} {1}" -f $_.Key, $(if ($_.Value) { 'found' } else { 'MISSING' })) }

if ($InstallDeps -and -not $DryRun) {
    Step 'installing missing tools (winget/npm)'
    if (-not ($report.Values -contains $false)) { Write-Host '   nothing to install' }
    if (-not ((Have 'ffmpeg') -and (Have 'ffprobe'))) { winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements }
    if (-not $tess) { winget install -e --id UB-Mannheim.TesseractOCR --accept-source-agreements --accept-package-agreements }
    if (-not (Have 'pdftoppm')) { winget install -e --id oschwartz10612.Poppler --accept-source-agreements --accept-package-agreements }
    if (-not (Have 'node')) { winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements }
    if ((Have 'npm') -and -not (Test-Path (Join-Path $Dest 'node_modules\playwright'))) {
        Push-Location $Dest
        npm install --no-save --no-fund --no-audit playwright
        npx playwright install chromium
        Pop-Location
    }
    Write-Host '   Open a NEW terminal so PATH changes from winget take effect, then re-run with no switches to re-check.' -ForegroundColor Yellow
} elseif ($report.Values -contains $false) {
    Write-Host '   Re-run with -InstallDeps to install the missing tools, or install them yourself (see README).' -ForegroundColor Yellow
}

# --- self-test (Windows OCR) ---
if (-not $DryRun -and (Have 'ffmpeg')) {
    Step 'self-test: Windows OCR'
    $png = Join-Path $env:TEMP "token-saver-selftest-$stamp.png"
    $font = 'C\:/Windows/Fonts/arial.ttf'
    ffmpeg -loglevel error -y -f lavfi -i 'color=c=white:s=900x200' -vf "drawtext=fontfile='$font':text='Token saver works':fontsize=64:x=40:y=60:fontcolor=black" -frames:v 1 $png 2>$null
    if (Test-Path $png) {
        $o = powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Dest 'bin\winocr.ps1') $png 2>&1
        if ("$o" -match 'Token') { Write-Host '   Windows OCR OK' } else { Write-Host "   Windows OCR did not read the test image ($o); tesseract will be used if installed." -ForegroundColor Yellow }
        Remove-Item $png -ErrorAction SilentlyContinue
    }
}

Write-Host ''
Write-Host 'Done. Start a NEW Claude Code session; the token rules and the Read nudge load automatically.' -ForegroundColor Green
Write-Host "Backup of your settings: $Settings.bak-token-saver-$stamp"
Write-Host 'Uninstall: powershell -ExecutionPolicy Bypass -File "%USERPROFILE%\.claude\token-saver\uninstall.ps1"'
~~~~~~

### FILE: `token-saver/uninstall.ps1`
SHA-256 `0ec99bc5a5a3abd220bc3f87a06e63c5b4a138286f28884e10c8d5e0e465a14a`

~~~~~~
<#
token-saver uninstaller for Windows. Removes ONLY what install.ps1 added:
the token-saver entry in env.CLAUDE_CODE_PLUGIN_DIRS, the two classic hooks that call
token_saver_hooks.py, and (with -RemoveFolder) %USERPROFILE%\.claude\token-saver.
env.PYTHONUTF8 is left in place (harmless); remove it by hand if you want.
  powershell -NoProfile -ExecutionPolicy Bypass -File uninstall.ps1 [-RemoveFolder]
#>
param([switch]$RemoveFolder)
$ErrorActionPreference = 'Stop'
$ClaudeDir = Join-Path $env:USERPROFILE '.claude'
$Dest = Join-Path $ClaudeDir 'token-saver'
$Settings = Join-Path $ClaudeDir 'settings.json'
$py = 'python'; if (-not (Get-Command python -ErrorAction SilentlyContinue)) { $py = 'py' }
if (Test-Path $Settings) {
    Copy-Item $Settings "$Settings.bak-token-saver-uninstall-$(Get-Date -Format yyyyMMdd-HHmmss)"
    $code = @'
import json, os, sys
path, dest = sys.argv[1], sys.argv[2]
s = json.load(open(path, encoding="utf-8-sig"))
env = s.get("env", {})
if "CLAUDE_CODE_PLUGIN_DIRS" in env:
    keep = [d for d in env["CLAUDE_CODE_PLUGIN_DIRS"].split(";") if d and os.path.normcase(os.path.normpath(d)) != os.path.normcase(os.path.normpath(dest))]
    if keep: env["CLAUDE_CODE_PLUGIN_DIRS"] = ";".join(keep)
    else: env.pop("CLAUDE_CODE_PLUGIN_DIRS")
for ev, groups in list(s.get("hooks", {}).items()):
    for g in groups:
        g["hooks"] = [h for h in g.get("hooks", []) if "token_saver_hooks.py" not in h.get("command", "")]
    s["hooks"][ev] = [g for g in groups if g.get("hooks")]
    if not s["hooks"][ev]: s["hooks"].pop(ev)
if "hooks" in s and not s["hooks"]: s.pop("hooks")
open(path, "w", encoding="utf-8").write(json.dumps(s, indent=2, ensure_ascii=False) + "\n")
print("settings.json cleaned")
'@
    $tmp = Join-Path $env:TEMP 'token-saver-uninstall.py'
    Set-Content -Path $tmp -Value $code -Encoding UTF8
    & $py $tmp $Settings $Dest
    Remove-Item $tmp -ErrorAction SilentlyContinue
}
if ($RemoveFolder -and (Test-Path $Dest)) { Remove-Item -Recurse -Force $Dest; Write-Host "removed $Dest" }
Write-Host 'Done. Start a new Claude Code session.'
~~~~~~

### FILE: `token-saver/tests/register.test.ts`
SHA-256 `d11c33883888e4fe8975eee717809b564ab672b43c0a2ec30a6790cb9f5fd4bb`

~~~~~~
import { expect, test } from 'claude-code/testing'

test('a big image is turned back once with the prep command, then reads', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 650_000, mtimeMs: 0, isLink: false } }))
  on('ui.status', () => ({ value: undefined }))
  on('tool.call', () => ({ result: {} }))

  const first = await $.tool.call({ tool: 'Read', file_path: '/Users/u/Downloads/design.png' })
  expect(first.deny).toMatch(/prep-design/)

  const second = await $.tool.call({ tool: 'Read', file_path: '/Users/u/Downloads/design.png' })
  expect(second.deny).toBeUndefined()
})

test('small images, prepped output and code files read straight through', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 40_000, mtimeMs: 0, isLink: false } }))
  on('tool.call', () => ({ result: {} }))

  for (const file_path of ['/x/icon.png', '/x/design.prep/overview.jpg', '/x/page.html']) {
    expect((await $.tool.call({ tool: 'Read', file_path })).deny).toBeUndefined()
  }
})

test('the rules section is added to the system prompt', async ($, on) => {
  on('prompt.compose', () => ({ sections: [{ id: 'intro', text: 'hi', scope: 'shared' }] }))
  const r = await $.prompt.compose({ model: 'm', promptModel: 'm', surfaces: ['terminal'], tools: ['Read'], outputStyle: null, traits: [] })
  const mine = r.sections.find(s => s.id === 'token-saver:rules')
  expect(mine?.text).toMatch(/prep-preview/)
  expect(mine?.text).toMatch(/prep-video/)
})

test('Windows paths: a big image is nudged, prepped output in .prep/.vprep reads through', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 650_000, mtimeMs: 0, isLink: false } }))
  on('ui.status', () => ({ value: undefined }))
  on('tool.call', () => ({ result: {} }))

  const first = await $.tool.call({ tool: 'Read', file_path: 'C:\\Users\\u\\Downloads\\design.png' })
  expect(first.deny).toMatch(/prep-design/)
  for (const file_path of ['C:\\x\\design.prep\\overview.jpg', 'C:\\x\\clip.vprep\\sheet.jpg', '/x/clip.vprep/sheet.jpg']) {
    expect((await $.tool.call({ tool: 'Read', file_path })).deny).toBeUndefined()
  }
})
~~~~~~

### FILE: `token-saver/swift/tsvision.swift`
SHA-256 `95003c16f49edd9f7d72269914dfab7f4fb890b948b3c22a386874ab28be971b`

~~~~~~
// tsvision — Apple-framework helper for token-saver (macOS 13+).
//   tsvision ocr   <image>                 -> JSON [{text,x,y,w,h,conf}] (fractions, top-left origin)
//   tsvision faces <image>                 -> JSON {faces:[{x,y,w,h}], people:[{x,y,w,h}]}
//   tsvision pdf   <file.pdf> <outdir> <maxWidthPx>
//                                          -> renders each page to outdir/page_NNN.png and writes
//                                             outdir/text.txt (embedded text layer, if any); prints JSON
//   tsvision bmp   <image> <width|0> <out.bmp>  -> 24-bit top-down BMP (exact RGB for pure-Python analysis)
// Build: swiftc -O tsvision.swift -o build/tsvision
import AppKit
import Foundation
import PDFKit
import Vision

func fail(_ msg: String) -> Never {
    FileHandle.standardError.write((msg + "\n").data(using: .utf8)!)
    exit(1)
}

func emit(_ obj: Any) {
    let data = try! JSONSerialization.data(withJSONObject: obj, options: [])
    FileHandle.standardOutput.write(data)
    FileHandle.standardOutput.write("\n".data(using: .utf8)!)
}

func cgImage(_ path: String) -> CGImage {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { fail("cannot open image \(path)") }
    return img
}

// Vision boxes are normalised with a bottom-left origin; flip to top-left.
func box(_ r: CGRect) -> [String: Double] {
    ["x": Double(r.minX), "y": Double(1 - r.maxY), "w": Double(r.width), "h": Double(r.height)]
}

let args = CommandLine.arguments
guard args.count >= 3 else { fail("usage: tsvision ocr|faces|pdf|bmp ...") }

switch args[1] {
case "ocr":
    let img = cgImage(args[2])
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = true
    // Very tall pages: tell Vision the smallest text is small relative to the image.
    req.minimumTextHeight = Float(min(0.03, 10.0 / Double(img.height)))
    try? VNImageRequestHandler(cgImage: img, options: [:]).perform([req])
    let lines: [[String: Any]] = (req.results ?? []).compactMap { obs in
        guard let top = obs.topCandidates(1).first else { return nil }
        var d: [String: Any] = box(obs.boundingBox)
        d["text"] = top.string
        d["conf"] = Double(top.confidence)
        return d
    }
    emit(lines)

case "faces":
    let img = cgImage(args[2])
    let f = VNDetectFaceRectanglesRequest()
    let p = VNDetectHumanRectanglesRequest()
    try? VNImageRequestHandler(cgImage: img, options: [:]).perform([f, p])
    emit(["faces": (f.results ?? []).map { box($0.boundingBox) },
          "people": (p.results ?? []).map { box($0.boundingBox) }])

case "pdf":
    guard args.count >= 5, let doc = PDFDocument(url: URL(fileURLWithPath: args[2])) else { fail("cannot open pdf") }
    let out = args[3], maxW = Double(args[4]) ?? 1600
    try? FileManager.default.createDirectory(atPath: out, withIntermediateDirectories: true)
    var pages: [[String: Any]] = []
    var text = ""
    for i in 0..<doc.pageCount {
        guard let page = doc.page(at: i) else { continue }
        let b = page.bounds(for: .mediaBox)
        let scale = min(maxW / Double(b.width), 4.0)
        let w = Int(Double(b.width) * scale), h = Int(Double(b.height) * scale)
        guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                                  space: CGColorSpaceCreateDeviceRGB(),
                                  bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { continue }
        ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
        ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
        ctx.scaleBy(x: CGFloat(scale), y: CGFloat(scale))
        page.draw(with: .mediaBox, to: ctx)
        let file = String(format: "%@/page_%03d.png", out, i + 1)
        let rep = NSBitmapImageRep(cgImage: ctx.makeImage()!)
        try? rep.representation(using: .png, properties: [:])?.write(to: URL(fileURLWithPath: file))
        pages.append(["file": file, "w": w, "h": h])
        text += (page.string ?? "") + "\n"
    }
    try? text.write(toFile: out + "/text.txt", atomically: true, encoding: .utf8)
    let result: [String: Any] = ["pages": pages, "textChars": text.trimmingCharacters(in: .whitespacesAndNewlines).count]
    emit(result)

case "bmp":
    guard args.count >= 5 else { fail("usage: tsvision bmp <image> <width|0> <out.bmp>") }
    let img = cgImage(args[2])
    let want = Int(args[3]) ?? 0
    let w = want > 0 ? want : img.width
    let h = max(1, Int((Double(img.height) * Double(w) / Double(img.width)).rounded()))
    var buf = [UInt8](repeating: 255, count: w * h * 4)
    let ok: Bool = buf.withUnsafeMutableBytes { raw in
        guard let ctx = CGContext(data: raw.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                                  space: CGColorSpaceCreateDeviceRGB(),
                                  bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { return false }
        ctx.interpolationQuality = .high
        ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
        return true
    }
    if !ok { fail("cannot draw image") }
    // CGContext memory is top row first; write a top-down BMP (negative height), BGR order.
    let stride = (w * 3 + 3) & ~3
    var data = Data(capacity: 54 + stride * h)
    func u32(_ v: UInt32) { withUnsafeBytes(of: v.littleEndian) { data.append(contentsOf: $0) } }
    func u16(_ v: UInt16) { withUnsafeBytes(of: v.littleEndian) { data.append(contentsOf: $0) } }
    data.append(contentsOf: [0x42, 0x4D]); u32(UInt32(54 + stride * h)); u32(0); u32(54)
    u32(40); u32(UInt32(w)); u32(UInt32(bitPattern: Int32(-h))); u16(1); u16(24); u32(0)
    u32(UInt32(stride * h)); u32(2835); u32(2835); u32(0); u32(0)
    var row = [UInt8](repeating: 0, count: stride)
    for y in 0..<h {
        for x in 0..<w {
            let s = (y * w + x) * 4
            row[x * 3] = buf[s + 2]; row[x * 3 + 1] = buf[s + 1]; row[x * 3 + 2] = buf[s]
        }
        data.append(contentsOf: row)
    }
    try? data.write(to: URL(fileURLWithPath: args[4]))
    print(args[4])

default:
    fail("unknown command \(args[1])")
}
~~~~~~

### FILE: `token-saver/swift/tssnap.swift`
SHA-256 `3b8c18194f3618986a78571ed02bf220e84dd37c2639e4a304c20c9f0e841437`

~~~~~~
// tssnap — render a page with macOS's built-in WebKit, no browser window or pane.
//   tssnap <url-or-html-file> <out.png> <viewportWidth> <report.js>
// Writes a full-page PNG and prints the DOM report (JSON) from report.js.
// Build: swiftc -O tssnap.swift -o build/tssnap
import AppKit
import WebKit

let args = CommandLine.arguments
guard args.count >= 5 else {
    FileHandle.standardError.write("usage: tssnap <url|file> <out.png> <width> <report.js>\n".data(using: .utf8)!)
    exit(2)
}
let target = args[1], outPath = args[2]
let width = CGFloat(Double(args[3]) ?? 1440)
let reportJS = (try? String(contentsOfFile: args[4], encoding: .utf8)) ?? "JSON.stringify({})"
let maxHeight: CGFloat = 16000

// Capture console errors and failed resources before any page script runs.
let catcher = """
window.__tsErrs = [];
window.addEventListener('error', e => window.__tsErrs.push(e.message || ('failed to load ' + (e.target && (e.target.src || e.target.href)))), true);
const _ce = console.error; console.error = (...a) => { window.__tsErrs.push(a.join(' ')); _ce(...a) };
"""

final class Snapper: NSObject, WKNavigationDelegate {
    let web: WKWebView
    let window: NSWindow
    init(width: CGFloat) {
        let cfg = WKWebViewConfiguration()
        cfg.userContentController.addUserScript(WKUserScript(source: catcher, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        web = WKWebView(frame: NSRect(x: 0, y: 0, width: width, height: 900), configuration: cfg)
        // An off-screen window makes WebKit actually lay out and paint.
        window = NSWindow(contentRect: web.frame, styleMask: [.borderless], backing: .buffered, defer: false)
        window.contentView = web
        window.setFrameOrigin(NSPoint(x: -20000, y: -20000))
        window.orderBack(nil)
        super.init()
        web.navigationDelegate = self
    }

    func start() {
        if target.hasPrefix("http://") || target.hasPrefix("https://") || target.hasPrefix("file://") {
            web.load(URLRequest(url: URL(string: target)!))
        } else {
            let url = URL(fileURLWithPath: target)
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        }
        // Give up after 45s rather than hang.
        DispatchQueue.main.asyncAfter(deadline: .now() + 45) { self.finish(error: "timed out loading page") }
    }

    func webView(_ w: WKWebView, didFinish _: WKNavigation!) {
        // let web fonts and lazy images settle, then measure
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.2) { self.measure() }
    }

    func webView(_: WKWebView, didFail _: WKNavigation!, withError e: Error) { finish(error: e.localizedDescription) }
    func webView(_: WKWebView, didFailProvisionalNavigation _: WKNavigation!, withError e: Error) { finish(error: e.localizedDescription) }

    func measure() {
        web.evaluateJavaScript("Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0)") { h, _ in
            let height = min(maxHeight, CGFloat((h as? Double) ?? 900))
            self.window.setContentSize(NSSize(width: width, height: height))
            self.web.frame = NSRect(x: 0, y: 0, width: width, height: height)
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.8) { self.snap(height: height) }
        }
    }

    func snap(height: CGFloat) {
        let cfg = WKSnapshotConfiguration()
        cfg.rect = NSRect(x: 0, y: 0, width: width, height: height)
        cfg.snapshotWidth = NSNumber(value: Double(width))   // 1 CSS px = 1 image px, not retina 2x
        web.takeSnapshot(with: cfg) { img, err in
            if let img = img, let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
               let png = rep.representation(using: .png, properties: [:]) {
                try? png.write(to: URL(fileURLWithPath: outPath))
            }
            self.web.evaluateJavaScript(reportJS) { r, e in
                let json = (r as? String) ?? "{\"reportError\": \"\(e?.localizedDescription ?? "none")\"}"
                print(json)
                if let err = err { FileHandle.standardError.write("snapshot: \(err.localizedDescription)\n".data(using: .utf8)!) }
                exit(0)
            }
        }
    }

    func finish(error: String) {
        print("{\"loadError\": \"\(error.replacingOccurrences(of: "\"", with: "'"))\"}")
        exit(1)
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.prohibited)
let snapper = Snapper(width: width)
snapper.start()
app.run()
~~~~~~

### FILE: `token-saver/install.sh`  (executable)
SHA-256 `4d791a8ac7f1374ecbc8628c633e9b93aa6535b95146f0dd0552933ec27feec5`

~~~~~~
#!/bin/bash
# token-saver installer for macOS. Run from the unzipped folder:  bash install.sh
# 1. copies the mod to ~/.claude/token-saver
# 2. compiles the two Swift helpers (Apple Vision/PDFKit and WebKit) — needs Xcode Command Line Tools
# 3. adds the folder to CLAUDE_CODE_PLUGIN_DIRS in ~/.claude/settings.json (backup kept)
set -euo pipefail
[ "$(uname)" = "Darwin" ] || { echo "This installer is for macOS."; exit 1; }
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/token-saver"

command -v swiftc >/dev/null || { echo "swiftc missing — run: xcode-select --install"; exit 1; }

echo "→ copying to $DEST"
mkdir -p "$DEST"
rsync -a --delete --exclude 'swift/build' --exclude 'models' "$SRC/" "$DEST/"
chmod +x "$DEST/bin/prep-design" "$DEST/bin/prep-preview" "$DEST/bin/prep-video"

echo "→ compiling Swift helpers (≈1 min the first time)"
mkdir -p "$DEST/swift/build"
swiftc -O "$DEST/swift/tsvision.swift" -o "$DEST/swift/build/tsvision"
swiftc -O "$DEST/swift/tssnap.swift" -o "$DEST/swift/build/tssnap"

echo "→ registering the mod in ~/.claude/settings.json"
SETTINGS="$HOME/.claude/settings.json"
[ -f "$SETTINGS" ] && cp "$SETTINGS" "$SETTINGS.bak-token-saver"
/usr/bin/python3 - "$SETTINGS" "$DEST" <<'PY'
import json, os, sys
path, dest = sys.argv[1], sys.argv[2]
s = json.load(open(path)) if os.path.exists(path) else {}
env = s.setdefault("env", {})
dirs = [d for d in env.get("CLAUDE_CODE_PLUGIN_DIRS", "").split(":") if d]
if dest not in dirs:
    dirs.append(dest)
env["CLAUDE_CODE_PLUGIN_DIRS"] = ":".join(dirs)
json.dump(s, open(path, "w"), indent=2)
PY

echo "→ self-test"
"$DEST/swift/build/tsvision" ocr /System/Library/Desktop\ Pictures/*.heic >/dev/null 2>&1 && echo "  Vision OK" || echo "  Vision helper built (no sample image to test)"
echo
echo "Video (prep-video, editing): ffmpeg $(command -v ffmpeg >/dev/null && echo found || echo 'NOT found — brew install ffmpeg')"
echo "Transcripts (optional): whisper-cpp $(command -v whisper-cli >/dev/null && echo found || echo 'not found — brew install whisper-cpp'); model $(ls "$DEST"/models/*.bin >/dev/null 2>&1 && echo found || echo 'not found — see README')"
echo "Done. Start a new Claude Code session; the token-saver rules and Read nudge load automatically."
echo "Uninstall: remove $DEST and the CLAUDE_CODE_PLUGIN_DIRS entry (backup: $SETTINGS.bak-token-saver)."
~~~~~~

### FILE: `token-saver/README.md`
SHA-256 `53604a95f5bd00742dab817a10131b29e102d9c16d401cd33ae04a836f4af264`

~~~~~~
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
~~~~~~

---
End of master configuration prompt. Start with Phase 1.
