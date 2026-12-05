# Environment report (source environment audit)

Audit date: 2026-12-05. Audited from a Claude Code cloud session (Linux container, Claude Code 2.1.337 CLI on disk,
`CLAUDE_CODE_ENTRYPOINT=remote_desktop`), repository `Stephenmalii/Stephenmalii`.

## Key finding

The token-management system is **not installed in this container**. It is a Claude Code mod called **`token-saver`**,
built on 2026-10-20 in the cloud session *"Token-saver mod for Claude Code"* and installed by the user on their
**Mac** (the user reported the installer ending with "Done." and "Vision OK" on 2026-10-22). A video step was added the same day (v2).
The source files were never committed to git and the container that built them has been reclaimed, so **the session
transcript was the only remaining copy**. All 14 files were rebuilt from it (see `02_ORIGINAL_SETUP_PROMPTS/evidence_and_sources.md`).

## What was inspected

| Location | Found | Relevant to token management? |
|---|---|---|
| `~/.claude/` (`/root/.claude`, `/home/claude/.claude`) | `launcher-settings.json`, 3 hook scripts, synced skills/plugins, backups, `projects/`, `sessions/`, `state/`, `rm-guard/` | Only indirectly: platform hooks, see below |
| `~/.claude/settings.json` | **absent** (cloud sessions use `launcher-settings.json`, written by the platform) | n/a |
| `CLAUDE.md` files (global, project, plugin) | none for the user/project; one inside the `linkedin-skills` plugin (about that plugin) | No |
| `.claude/` in the repo, custom slash commands, agents | none | No |
| Hooks in `launcher-settings.json` | `SessionStart` → `session-start-setup-script-failure.sh`; `Stop` → `stop-hook-git-check.sh`; `user-prompt-submit-reply-reminder.py` present (registered only when an env var is set) | No: cloud-platform hooks (git hygiene, setup-failure notice, reply reminder) |
| Synced skills (61) | business/content skills; `unlazy` (completion discipline), `parallel-task-execution` | No token-management function |
| Synced plugins (5) | Vibe Prospecting, Apollo (×2), linkedin-skills, facebook-skills | No |
| MCP servers | Canva, Figma, Whimsical, Make, Metricool, WordPress.com, Vibe Prospecting, Apollo (failed), Claude Docs, artifacts | No (but they add per-turn context: see architecture §5) |
| Environment variables | `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=92`, `MAX_THINKING_TOKENS=31999`, `CLAUDE_EFFORT=medium`, `CLAUDE_AFTER_LAST_COMPACT=true` | Context/thinking settings **set by the cloud launcher**, not by the user |
| Shell history | none kept in the container | n/a |
| Repository branches (8) | installers for audio tools, B-roll studio, video-editing research, music library, client-acquisition research, a Windows research report | No token-saver files on any branch |
| Claude Code session list (14 sessions) | `session_01AzP7zXHuGH37xkou71mzm4` "Token-saver mod for Claude Code" (2026-10-20 → 10-22) | **Yes: the origin of the system** |

## Platform-level context management observed (not user-built)

These are present in every cloud session and are **not** part of the user's system. They are documented so the receiving
installation does not mistake them for missing components:

- **Auto-compaction** at 92% of the context window (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=92`). Claude Code summarises the
  conversation automatically when the window fills; this is built into Claude Code everywhere, the variable only moves the threshold.
- **Thinking budget** `MAX_THINKING_TOKENS=31999` and **effort** `medium`: launcher defaults.
- **Cloud hooks** (git check on Stop, setup-script failure notice on SessionStart): container plumbing, irrelevant on a laptop.

Optional: the receiving installation *may* set `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` in its own settings `env`, but that
was not part of what the user built and the migration prompt treats it as optional.

## Privacy

No credentials, tokens, account IDs or e-mail addresses were copied into the package. The recovered scripts contain none.
