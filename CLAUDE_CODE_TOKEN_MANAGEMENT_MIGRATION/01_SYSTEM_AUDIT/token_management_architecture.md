# token-saver: how it works

## 1. In one paragraph

Most of the tokens in this user's sessions went to **images**: pasted design screenshots, full-page PDFs cut into strips
and read one at a time, browser-pane screenshots taken while checking a page, and video frames. `token-saver` moves that
work onto the user's own computer, where it is free. Three local "prep" scripts turn a heavy input into a one-page
`summary.md` plus **at most two small images**, and Claude reads those instead of the raw file. A small hooks module
(1) adds a "token rules" section to Claude's system prompt telling it to use the prep scripts, and (2) the first time
Claude tries to `Read` a raw PDF or an image over 300 KB, it refuses that read once and returns the exact prep command.

## 2. What kind of "token management" this is

| Concern | Does token-saver handle it? |
|---|---|
| **Token consumption optimisation** (fewer input tokens per task) | **Yes, its whole purpose.** Measured 57–94% fewer tokens per heavy input (§6). |
| **Context-window management** (what stays in the window, compaction) | Indirectly: smaller reads fill the window more slowly. It does **not** monitor context size, summarise conversations or trigger compaction. Claude Code's built-in auto-compaction does that. |
| **API usage / billing management** | No. It does not track spend, rate limits or usage. |
| **Session continuity** (handoffs, memory, checkpoints) | No. There is no handoff, memory file or checkpointing component. The prep outputs (`*.prep/`, `*.vprep/`) persist on disk beside the input, so a later session can re-read the summary instead of the raw file, but that is a side effect. |

Things the user's brief asked to look for, and the verdict: automatic context monitoring **no**; token tracking **only
per-run estimates printed by each prep script**; conversation summarisation **no (Claude Code built-in only)**; session
handoff **no**; persistent memory **no**; checkpointing **no**; custom hooks **yes (2)**; background processes **no**;
API usage monitoring **no**; custom commands/agents **no** (the prep scripts are shell commands, not slash commands).

## 3. Architecture

```mermaid
flowchart TD
    U[User gives a file path<br/>screenshot / PDF / HTML / video] --> C[Claude in a Claude Code session]
    subgraph MOD[token-saver mod, loaded from CLAUDE_CODE_PLUGIN_DIRS]
      R[hooks/register.ts]
      R -->|prompt.compose| SP[adds 'Token saver' rules<br/>section to system prompt]
      R -->|tool.call Read| N{heavy file?<br/>PDF, or image > 300 KB,<br/>not already prepped,<br/>first time this session}
    end
    SP --> C
    C -->|Read raw file| N
    N -- yes --> D[deny once + return the exact<br/>prep command]
    N -- no --> OK[Read goes through]
    D --> C
    C -->|Bash| PD[bin/prep-design]
    C -->|Bash| PP[bin/prep-preview]
    C -->|Bash| PV[bin/prep-video]
    PD --> K[bin/_imgkit.py<br/>pure-Python BMP pixel work]
    PP --> K
    PV --> K
    K -->|macOS| MAC[sips + swift/build/tsvision<br/>Apple Vision OCR, faces, PDFKit]
    K -->|Windows| WIN[ffmpeg/ffprobe + bin/winocr.ps1<br/>Windows OCR, or tesseract;<br/>Poppler for PDFs]
    PP -->|macOS| TS[swift/build/tssnap - WebKit]
    PP -->|Windows/Linux| PW[node bin/_snap_playwright.mjs<br/>Playwright Chromium]
    TS --> PR[bin/page_report.js<br/>DOM report in the page]
    PW --> PR
    PV --> FF[ffmpeg: scenes, silences,<br/>loudness, contact sheets<br/>+ optional whisper]
    PD --> O1[file.prep/ summary.md,<br/>overview.jpg, detail.jpg, text.txt]
    PP --> O2[name.preview/ summary.md,<br/>desktop.jpg, mobile.jpg, report.json]
    PV --> O3[name.vprep/ summary.md, sheet.jpg,<br/>range.jpg, scenes.tsv, silences.tsv, transcript.txt]
    O1 --> C
    O2 --> C
    O3 --> C
```

## 4. Each mechanism in plain English

**prep-design** (screenshots, full-page PDFs). Renders PDFs to one tall image (PDFKit on Mac, `pdftoppm` elsewhere) and
keeps the PDF text layer. Shrinks the page to 1000 px wide for analysis and finds the 8 main colours and the horizontal
"sections" (where the dominant background colour changes). OCR (Apple Vision / Windows OCR / tesseract) gets every
text line with its position, and lines are assigned to sections; big lines are marked as headlines with an estimated
px size. It writes **overview.jpg** (the whole page folded into up to 4 columns, ≤1280 px), **detail.jpg** (the
section with the most text, ≤1000 px), **summary.md** (palette, sections, text, faces) and **text.txt** (all text, exact).

**prep-preview** (checking a page Claude built). Renders the HTML file or URL once, headless (WebKit on Mac, Playwright
Chromium elsewhere), runs `page_report.js` inside the page and gets: console errors, every `<img>` and whether it loaded,
background images, fonts actually used per element role (flags roles with more than one font), headings, links, and
elements that overflow the viewport horizontally. With `--mobile` it also renders at 390 px. This replaces the
"screenshot, scroll, screenshot" loop in the browser pane (16 screenshots → 1 call in the original test).

**prep-video** (footage to edit, motion-graphics renders to check). ffmpeg finds scene cuts (`select=gt(scene,0.3)`),
silent gaps (`silencedetect -35 dB, 0.5 s`), loudness (`volumedetect`, flags clipping), takes one time-stamped frame per
shot and tiles them into **sheet.jpg**; `--range A-B` adds **range.jpg**, 8–12 frames across that time span (for checking
one animation beat). Optional transcript through whisper-cpp or openai-whisper.

**The Read nudge.** Fires on the `Read` tool only. Heavy = extension pdf/png/jpg/jpeg/heic/tif/tiff/webp/gif. PDFs are
always nudged; images only when ≥300 000 bytes. Files inside `*.prep/`, `*.preview/` (and in 0.2.0 `*.vprep/`) are never
nudged. Each path is nudged **once per session**; reading it again goes through, so Claude is never blocked from a
file it really needs. Any error in the nudge lets the read through (fail-open).

**The rules section.** Added to the system prompt on every compose: use the three prep scripts; read
`summary.md` + images rather than raw files; for long files use grep/sed and `Edit`, not re-reading or full rewrites;
deliver code as a file + clipboard instead of pasting it into chat (pasting full pages had cost ~31 k output tokens in
the audited sessions).

## 5. Limits and failure conditions

- **Pasted images bypass everything.** An image pasted into the chat is already in the context; the hook only sees
  `Read` of a file path. The user must save the image and give Claude its path.
- **The rules are advice.** Claude can still read a raw file the second time (deliberately allowed).
- **Missing tools degrade, they don't fail silently**: no OCR → summary says "OCR unavailable"; no Poppler/helper →
  prep-design exits with "Need … to read PDFs"; no Node/Playwright → prep-preview exits; no ffmpeg → prep-video exits.
- **The mod engine is required** for `hooks/register.ts` (a Claude Code TypeScript hooks module; validated here on
  Claude Code 2.1.337, built on 2.1.304). Older builds that can't load it should use `classic-hooks/` (0.2.0).
- **Fixed per-turn overhead is not addressed by code.** The original audit found connectors/skills made up most of a
  ~108 k-token context re-read every turn; its advice was to disable unused connectors. That is a manual setting.
- The token numbers are estimates: images ≈ width×height/750 after scaling to ≤2000 px; text ≈ 4 chars/token.

## 6. Measured effect

| Input | Before (usual way) | After (prep) | Source |
|---|---|---|---|
| Full-page PDF (7 strips) | ~10,400 | ~2,200 | original session, 2026-10-20 |
| 3240 px retina screenshot | ~3,700 | ~1,600 | original session |
| Page check, desktop + mobile | ~7,700 (16 pane shots) | ~2,400 | original session |
| 20 s 1080p video | ~27,600 | ~1,700 | original session; **reproduced exactly here: 27,650 → 1,726** |
| 3480×3066 screenshot (new fixture) | 4,699 | 1,347 | this audit, recovered code, tesseract OCR |
| Full-page PDF (new fixture) | 6,636 | 1,765 | this audit |
| Page check (new fixture) | 4,800 | 986 | this audit |
