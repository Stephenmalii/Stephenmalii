# Configuration inventory

## `original_configuration_files/token-saver/`: the original macOS mod (0.1.0 + video v2), rebuilt, unmodified

| File | Bytes | Executable | Role |
|---|---|---|---|
| `.claude-plugin/plugin.json` | 213 | | manifest, `name: token-saver`, `version: 0.1.0` |
| `hooks/hooks.json` | 33 | | `{ "modules": ["./register.ts"] }` |
| `hooks/register.ts` | 2,844 | | rules section + Read nudge |
| `bin/_imgkit.py` | 9,436 | | shared image toolkit |
| `bin/prep-design` | 8,255 | yes | design/PDF prep |
| `bin/prep-preview` | 5,171 | yes | page check |
| `bin/prep-video` | 11,447 | yes | video prep |
| `bin/page_report.js` | 2,798 | | DOM report |
| `bin/_snap_playwright.mjs` | 1,211 | | non-mac renderer |
| `swift/tsvision.swift` | 6,278 | | Vision/PDFKit/BMP helper source |
| `swift/tssnap.swift` | 4,564 | | WebKit renderer source |
| `tests/register.test.ts` | 1,489 | | 3 hook tests |
| `install.sh` | 2,378 | yes | macOS installer |
| `README.md` | 1,686 | | usage |

Checksums: `original_configuration_files/SHA256SUMS.txt`.

## Settings the system changes on the target machine

| File | Key | Value | Written by |
|---|---|---|---|
| `~/.claude/settings.json` | `env.CLAUDE_CODE_PLUGIN_DIRS` | the mod folder appended, OS path delimiter (`:` macOS/Linux, `;` Windows; Claude Code splits on `path.delimiter`, confirmed in the 2.1.337 binary) | install.sh / install.ps1 |
| `~/.claude/settings.json` | `env.PYTHONUTF8` | `"1"` (port only: makes Python read/write UTF-8 on Windows) | install.ps1 |
| `~/.claude/settings.json` | `hooks.SessionStart`, `hooks.PreToolUse` (matcher `Read`) | `python "<mod>/classic-hooks/token_saver_hooks.py" rules` / `… nudge` | install.ps1 `-Mode Classic` only |
| `~/.claude/settings.json.bak-token-saver[-time]` | n/a | backup taken before editing | installers |

Nothing else is changed: no credentials, no permissions, no MCP config, no CLAUDE.md.

## Not part of the system (deliberately excluded from the package)

- `launcher-settings.json`, `stop-hook-git-check.sh`, `session-start-setup-script-failure.sh`,
  `user-prompt-submit-reply-reminder.py`: Anthropic cloud-container plumbing.
- Synced skills/plugins (business, content, prospecting): unrelated to token management; they sync to the user's
  account on every device anyway.
- `.claude.json` (account state, feature flags), session keys, tokens: private, never copied.
