# Evidence and sources

## Where the evidence came from

| Evidence | Source | How it was read |
|---|---|---|
| Session list (14 sessions) | Claude Code session API (`list_sessions`, mine=true) | 2026-12-05 |
| Full token-saver session transcript (520 events) | `list_events` on `session_01AzP7zXHuGH37xkou71mzm4`, 6 pages, all event kinds, oldest 2026-10-20 07:00:43 → newest 2026-11-26 17:13:49 | each page saved to disk and parsed with Python; events de-duplicated by uuid and sorted by time |
| User prompts | user events whose content is a typed string/text block | copied verbatim by script → `raw_evidence/all_user_messages_verbatim.md` |
| Claude's explanations (audit table, measurements, install guidance) | assistant text blocks | `raw_evidence/original_session_assistant_replies_verbatim.md` |
| Source code | 8 `Write`, 2 `Edit` and 10 file-modifying `Bash` calls (heredocs, Python find/replace patches, `sed -i`) | replayed in time order into an empty folder (see below) |
| Local environment | `~/.claude`, env vars, repo branches, `/mnt/user-data` | direct inspection, read-only |

The bundled `plugin-authoring` skill text appears in the transcript as a user-role message at 07:03:17; it is Claude
Code product documentation loaded by the Skill tool, not something the user wrote, so it is not listed as a prompt.
Its key facts used here: a mod is `.claude-plugin/plugin.json` + `hooks/hooks.json` (`{"modules": ["./register.ts"]}`)
+ `hooks/register.ts`; `claude plugin validate` and `claude plugin test` check it; a mod loads from
`--plugin-dir <folder>` or a folder named in `CLAUDE_CODE_PLUGIN_DIRS`.

## How the code was rebuilt, and how it was checked

1. All `Write` calls up to 07:07:30 replayed (exact `content`), with the two `Edit`s on `_imgkit.py` (each `old_string`
   matched exactly once).
2. The file-modifying Bash commands replayed in order with `/home/user/token-saver` remapped, their trailing test/run
   lines removed: 07:08:18 (section-band fix, detail-crop fix, PDF text layer), 07:08:41 (`tail()` for long URLs),
   07:08:54 (manifest, hooks.json, register.ts), 07:09:00 (fail-open `.catch`), 07:09:26 + 07:09:29 (tests),
   07:09:53 (install.sh, README), 2026-10-22 16:43:56 (Swift `let result` warning fix), the 16:47:53 `Write` of
   `prep-video`, 16:48:55 (blank padding tiles), 16:49:23 (video rule, test, installer, README).
3. Each patch's marker string was then checked to be present (12/12).
4. Checks of the rebuilt code, run on 2026-12-05 in the Linux container:
   - `claude plugin validate` → "Validation passed with warnings" (warning: README lacks a marketplace install line).
   - `claude plugin test` → **3 pass, 0 fail**: the same "3 of 3" the original session reported.
   - `prep-video` on a 20 s, 5-shot 1080p test clip: **27,650 → 1,726 tokens**. The original reported
     "~27,600 → ~1,700" for the same kind of clip.
   - `prep-design` and `prep-preview` ran on new fixtures and reproduced the original's findings (broken image, mixed
     heading fonts flagged ⚠, both "Sign Up Here" links, horizontal overflow at 1440 and 390 px).

SHA-256 of every rebuilt file: `03_CONFIGURATION_FILES/original_configuration_files/SHA256SUMS.txt`.

## Classification summary

| Component / step | Category |
|---|---|
| Creation prompt (A1), install approvals (A2), Dispatch request (A3), Mac install prompt (A4), follow-ups (A5), manual install commands (A6), video prompt (A7) | **A: exact original** |
| Terminal screenshot content; original zip containers | B: partial (see that file) |
| Single rebuild prompt (C1) | **C: reconstructed** |
| How Claude Code itself was installed on the Mac | **D: unknown**, not recovered |
| Whether v2 (video) was installed on the Mac | **D: unknown**, the transcript ends after v2 was delivered |
| Context monitoring, summarisation, handoff, memory, checkpoint components | **Do not exist** in this system (nothing to recover); auto-compaction is Claude Code's built-in |
