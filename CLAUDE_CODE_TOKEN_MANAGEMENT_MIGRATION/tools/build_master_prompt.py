#!/usr/bin/env python3
"""Builds 05_INSTALLATION/WINDOWS_INSTALLATION_PROMPT.md = _prompt_body.md + Appendix B (every file of
05_INSTALLATION/token-saver embedded verbatim with its SHA-256). Re-run after changing any file."""
import hashlib, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INST = os.path.join(HERE, "05_INSTALLATION")
SRC = os.path.join(INST, "token-saver")
ORDER = [".claude-plugin/plugin.json", "hooks/hooks.json", "hooks/register.ts", "bin/_imgkit.py", "bin/prep-design",
         "bin/prep-preview", "bin/prep-video", "bin/page_report.js", "bin/_snap_playwright.mjs", "bin/winocr.ps1",
         "classic-hooks/token_saver_hooks.py", "install.ps1", "uninstall.ps1", "tests/register.test.ts",
         "swift/tsvision.swift", "swift/tssnap.swift", "install.sh", "README.md"]
files = []
for root, _, fs in os.walk(SRC):
    for f in fs:
        rel = os.path.relpath(os.path.join(root, f), SRC).replace(os.sep, "/")
        if "__pycache__" in rel or rel.endswith(".pyc"):
            continue
        files.append(rel)
assert sorted(files) == sorted(ORDER), (sorted(set(files) ^ set(ORDER)))
body = open(os.path.join(INST, "_prompt_body.md"), encoding="utf-8").read().rstrip() + "\n"
out = [body, "\n## Appendix B: complete source of token-saver 0.2.0 (cross-platform)\n",
       "Write each file at `token-saver/<path>` with exactly the content between the `~~~~~~` fences (LF line endings, "
       "UTF-8, no trailing text added). Files marked executable need `chmod +x` on macOS/Linux. The SHA-256 is of the "
       "file as written.\n",
       "| Path | Bytes | Executable | SHA-256 |\n|---|---|---|---|\n"]
blocks = []
for rel in ORDER:
    p = os.path.join(SRC, rel)
    data = open(p, "rb").read()
    assert b"~~~~~~" not in data and b"\r\n" not in data, rel
    ex = "yes" if os.access(p, os.X_OK) else ""
    h = hashlib.sha256(data).hexdigest()
    out.append(f"| `{rel}` | {len(data):,} | {ex} | `{h}` |\n")
    text = data.decode("utf-8")
    if not text.endswith("\n"):
        raise SystemExit(f"{rel} lacks a final newline")
    blocks.append(f"\n### FILE: `token-saver/{rel}`{'  (executable)' if ex else ''}\nSHA-256 `{h}`\n\n~~~~~~\n{text}~~~~~~\n")
out += blocks
out.append("\n---\nEnd of master configuration prompt. Start with Phase 1.\n")
dst = os.path.join(INST, "WINDOWS_INSTALLATION_PROMPT.md")
open(dst, "w", encoding="utf-8", newline="\n").write("".join(out))
print(dst, os.path.getsize(dst), "bytes,", len(ORDER), "files")
