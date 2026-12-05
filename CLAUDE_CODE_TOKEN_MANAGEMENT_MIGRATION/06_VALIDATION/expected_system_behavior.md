# Expected behaviour once installed

**At session start.** Claude Code reads `env.CLAUDE_CODE_PLUGIN_DIRS`, loads `token-saver`, and every system prompt
gets a "# Token saver" section. Nothing visible happens.

**When you give Claude a big screenshot or PDF by path.** Claude's first `Read` of it is turned back with a message
like `token-saver: 812 KB image — prep it first: python "C:/Users/you/.claude/token-saver/bin/prep-design" "C:\…\design.png" …`,
and the status line shows `token-saver: prep suggested for design.png`. Claude runs the command (a few seconds), then
reads `design.prep/summary.md`, `overview.jpg` and maybe `detail.jpg`. A `design.prep` folder stays next to your file.

**Small images (<300 KB), code files, and files inside `.prep`, `.preview` and `.vprep` folders** are read normally.
A second Read of the same big file in the same session also goes through.

**When Claude checks a web page it built.** It runs `prep-preview page.html --mobile` once and reads the summary,
instead of taking many browser screenshots. A `page.preview` folder appears.

**When you ask for video editing or a motion-graphics check.** Claude runs `prep-video` and works from shot
timestamps, silent gaps and one contact sheet; for a close look it uses `--range`.

**Output from each prep script** is a JSON line such as
`{"tokens_raw": 4699, "tokens_prepped": 1347, …}`: the estimated saving for that file.

**What does not change.** Context compaction, model, permissions, other hooks and plugins all behave as before. Images
pasted into the chat are not intercepted.
