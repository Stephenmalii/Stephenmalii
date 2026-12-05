# Category C: reconstructed prompts (NOT original wording)

These were written during the 2026-12-05 audit. They are reconstructions from the recovered code and transcript, not
anything the user typed.

## C1. One prompt that rebuilds the finished system from scratch (equivalent of A1 + A7 + the fixes made during the build)

> RECONSTRUCTED. Use the master prompt in `05_INSTALLATION/WINDOWS_INSTALLATION_PROMPT.md` instead when you have the
> package; this one is for rebuilding without the code.

```
Build a Claude Code mod called "token-saver" that saves input tokens by preparing heavy files locally.

1. Three Python 3 scripts (no pip packages) in <mod>/bin, sharing a helper module _imgkit.py that does pixel work on
   24-bit BMP files in pure Python and converts images with sips (macOS) or ffmpeg (elsewhere):
   - prep-design <png/jpg/pdf>: render PDFs to one tall image (PDFKit via a Swift helper on macOS, pdftoppm elsewhere)
     and keep the PDF text layer; analyse at 1000 px wide: 8-colour palette, horizontal sections where the dominant
     background colour changes (a new colour must fill >50% of the row), OCR lines (Apple Vision via Swift on macOS,
     else Windows OCR or tesseract) assigned to sections with headline detection (>=1.6x median line height).
     Write <file>.prep/: overview.jpg (whole page folded into up to 4 columns, long edge <=1280), detail.jpg (the
     section with most text, long edge <=1000), summary.md (one page) and text.txt (all text). Print JSON with
     tokens_raw vs tokens_prepped (image tokens ~= w*h/750 after scaling to <=2000 px; text ~= chars/4; raw tall pages
     cost one image per 3.6:1 slice).
   - prep-preview <file.html|URL> [--mobile]: render once headless (WebKit via Swift on macOS, Playwright Chromium
     elsewhere), evaluate page_report.js in the page (console errors, <img> load status, background images, fonts per
     element role, headings with % position, links, elements overflowing the viewport), write <name>.preview/ with
     summary.md, desktop.jpg (+ mobile.jpg at 390 px), report.json.
   - prep-video <video> [--range A-B]: ffmpeg scene cuts (scene>0.3), silences (-35 dB, 0.5 s), volumedetect loudness
     (flag peak >= -0.1 dB), one time-stamped frame per shot tiled into sheet.jpg (<=1280 px), range.jpg for a time
     span, optional whisper transcript; write <name>.vprep/ with summary.md, scenes.tsv, silences.tsv, transcript.txt.
2. A TypeScript hooks module (hooks/register.ts, listed in hooks/hooks.json): a prompt.compose hook that appends a
   "Token saver" rules section telling Claude to use the three scripts, grep/Edit instead of re-reading or rewriting
   long files, and to deliver code as a file + clipboard; and a tool.call hook on Read that denies, once per path per
   session, a raw PDF or an image >= 300,000 bytes (not inside .prep/.preview/.vprep) with the exact prep command,
   failing open on any error.
3. Tests for the hooks with claude plugin test; validate with claude plugin validate.
4. An installer that copies the folder to ~/.claude/token-saver, builds the helpers, backs up ~/.claude/settings.json
   and adds the folder to env.CLAUDE_CODE_PLUGIN_DIRS (OS path delimiter), then self-tests.
Show before/after token estimates measured on test files, and ask before installing anything.
```

## C2. Reconstructed: how Claude Code itself was installed on the Mac

Category **D** in practice (see `evidence_and_sources.md`): the "Git installation" session from 2026-08-31 ran through
the Mac (bridge environment), but its install prompt was not part of this audit and no install prompt for Claude Code
was recovered. The receiving installation must already have Claude Code; the official Windows command is
`irm https://claude.ai/install.ps1 | iex` (see the user's own report on branch `claude/adoring-hamilton-380xeh`).
