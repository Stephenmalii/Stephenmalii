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
