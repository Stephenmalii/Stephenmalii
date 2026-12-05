# Complete migration report: token-saver → Windows

## The prompt to give the Windows laptop

**`05_INSTALLATION/WINDOWS_INSTALLATION_PROMPT.md`.** Paste the whole file into Claude Code on the laptop. It is
self-contained: knowledge, step-by-step procedure, safety rules, tests, and all 18 source files embedded with SHA-256
checksums. It works on macOS and Linux too, which makes it a universal self-configuration prompt.

## What the token-management system is

`token-saver`, a Claude Code mod the user had Claude build on 2026-10-20 (video support added 2026-10-22) and then
installed on their Mac. Three local prep scripts turn screenshots, PDFs, web pages and videos into a one-page summary
plus at most two small images; a hooks module tells Claude to use them and turns back the first raw read of a heavy
file. Measured savings are 57–94% per heavy input. It is a **token-consumption optimiser**. It does not do context
monitoring, summarisation, session handoff, memory or billing tracking; those components never existed, and Claude
Code's built-in auto-compaction covers context limits.

## How it was found and recovered

- This cloud container had no trace of it except the session list: the session *"Token-saver mod for Claude Code"*.
- The code had never been committed and the original container was gone. I read the whole transcript (520 events, 6
  pages) and rebuilt all 14 files by replaying every Write, Edit and file-patching command in order.
- Proof of fidelity: the rebuilt mod passes Claude Code's own validator and its 3 original tests, and prep-video
  reproduces the original measurement (27,650 → 1,726 tokens vs "~27,600 → ~1,700").
- The exact creation prompt and every follow-up message were recovered verbatim (Category A). No prompt needed
  reconstructing; a one-shot rebuild prompt is provided anyway (Category C). Unknown (Category D): how Claude Code itself
  was installed on the Mac, and whether the video update was installed there.

## Windows port (0.2.0)

Cross-platform rather than a fork: on macOS it behaves exactly like 0.1.0. Ten adaptations (see
`04_WINDOWS_COMPATIBILITY/required_windows_adaptations.md` and the 713-line diff): `python "<path>"` invocation, UTF-8
everywhere, Windows built-in OCR (`winocr.ps1`) with tesseract fallback, Poppler for PDFs, ffmpeg instead of sips,
Playwright instead of WebKit (with a correct `file:///` URL), Windows fonts for video labels, a PowerShell installer and
uninstaller using the `;` delimiter (confirmed against the Claude Code binary), and a classic-hooks fallback for Claude
Code builds without the mod engine. Not reproducible on Windows: Apple Vision face/person detection (optional line in the
summary, omitted).

## Test status (honest)

- **Executed and passed (Linux):** validate + 4/4 tests on the port; all three prep scripts on fixtures; installer JSON
  merge/unmerge logic; classic hooks; prompt self-containment (18/18 files byte-identical, 4/4 tests on the extracted copy).
- **Not executed:** anything that needs Windows: `install.ps1`, `uninstall.ps1`, `winocr.ps1`, the `IS_WIN` code paths,
  and a live new session with the mod loaded. Downloading PowerShell into the container for a parse check was blocked
  by the session's safety classifier, so I didn't do it. The master prompt makes the laptop run all of these (Phase 5)
  and report real results.

## Package contents

| Folder | Contents |
|---|---|
| 01_SYSTEM_AUDIT | environment report, architecture (Mermaid), component inventory, dependency map |
| 02_ORIGINAL_SETUP_PROMPTS | exact prompts (A), partial (B: none), reconstructed (C), evidence & sources, raw verbatim transcripts |
| 03_CONFIGURATION_FILES | original 0.1.0+video mod as rebuilt, untouched, + SHA256SUMS + settings inventory |
| 04_WINDOWS_COMPATIBILITY | per-component compatibility classes, adaptations, full diff |
| 05_INSTALLATION | `token-saver/` 0.2.0 (ready to install), **WINDOWS_INSTALLATION_PROMPT.md**, guide, prerequisites |
| 06_VALIDATION | checklist (done vs to-do), expected behaviour, troubleshooting |
| tools | `build_master_prompt.py`: regenerates the prompt after any file change |

## Recommendations beyond the mod (from the original audit, unchanged)

Disable connectors and skills you don't use in a given project: they were most of a ~108 k-token context re-read
every turn, the largest single saving, and it needs no code. Save images to files rather than pasting them.
