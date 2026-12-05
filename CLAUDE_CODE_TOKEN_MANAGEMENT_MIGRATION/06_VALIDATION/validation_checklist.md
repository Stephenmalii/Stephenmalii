# Validation checklist

Status legend: ✅ executed and passed · ❌ executed and failed · ⏳ not yet executed (must be done on the target) ·
📖 expected from reading the code.

## A. Done in the source environment (Linux cloud container, 2026-12-05)

| # | Check | Status | Evidence |
|---|---|---|---|
| A1 | Recovered 0.1.0 mod passes `claude plugin validate` | ✅ | "Validation passed with warnings" (README marketplace line) |
| A2 | Recovered 0.1.0 passes `claude plugin test` | ✅ | 3 pass, 0 fail, matching the original session's "3 of 3" |
| A3 | Recovered prep-video reproduces original measurement | ✅ | 27,650 → 1,726 tokens (original: ~27,600 → ~1,700) |
| A4 | Port 0.2.0 passes validate + test (incl. Windows-path test) | ✅ | 4 pass, 0 fail |
| A5 | Port prep-design PNG with OCR (tesseract) | ✅ | 4,699 → 1,347; headlines and body text extracted |
| A6 | Port prep-design PDF (Poppler) | ✅ | 6,636 → 1,765 |
| A7 | Port prep-preview `--mobile` (Playwright) | ✅ | broken image, mixed h2 fonts ⚠, links, overflow at 1440 & 390 px all reported |
| A8 | Port prep-video `--range` | ✅ | 5 shots, silences 2.0 s + 2.5 s, sheet.jpg + range.jpg |
| A9 | install.ps1/uninstall.ps1 JSON merge logic (Python part) | ✅ | idempotent; keeps unrelated env/hooks; `;` delimiter; uninstall removes only its keys |
| A10 | Classic hooks: rules output, deny once, second read allowed, prepped folder exempt | ✅ | outputs captured |
| A11 | Master prompt is self-contained | ✅ | 18 files extracted from the prompt alone, 0 hash mismatches, extracted mod 4/4 tests |
| A12 | PowerShell scripts parse and run | ⏳ | no Windows/PowerShell here (download was declined), so this must happen on the target |

## B. To do on the Windows laptop (the master prompt walks through these)

| # | Check | Expected |
|---|---|---|
| B1 | `install.ps1 -DryRun` | prints merged settings JSON, changes nothing |
| B2 | `install.ps1` | "settings.json updated", backup file created, tool report, "Windows OCR OK" |
| B3 | `settings.json` | `env.CLAUDE_CODE_PLUGIN_DIRS` contains `…\.claude\token-saver` (`;`-joined with any earlier value); `env.PYTHONUTF8 = "1"`; everything else unchanged |
| B4 | `claude plugin validate` / `claude plugin test` on `%USERPROFILE%\.claude\token-saver` | passed / 4 pass |
| B5 | `python "%USERPROFILE%/.claude/token-saver/bin/prep-design" test.png` | `test.prep\summary.md` with recognised text |
| B6 | same on a PDF | page text in summary ("PDF text layer" or OCR lines) |
| B7 | `prep-preview test.html --mobile` | summary with errors/fonts/links/overflow; desktop.jpg + mobile.jpg |
| B8 | `prep-video clip.mp4 --range 8-12` | 5 shots, 2 silences, labelled frames (Windows font + escaped colon) |
| B9 | New Claude Code session: ask it to Read a PDF | first Read denied with the prep command; second Read allowed |
| B10 | New session's instructions contain "# Token saver" with `python "C:/…/bin/prep-…"` commands | yes |
| B11 | `uninstall.ps1` then `install.ps1` again | clean removal / clean reinstall, no duplicates |
