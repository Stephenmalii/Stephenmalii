#!/bin/bash
# token-saver installer for macOS. Run from the unzipped folder:  bash install.sh
# 1. copies the mod to ~/.claude/token-saver
# 2. compiles the two Swift helpers (Apple Vision/PDFKit and WebKit) — needs Xcode Command Line Tools
# 3. adds the folder to CLAUDE_CODE_PLUGIN_DIRS in ~/.claude/settings.json (backup kept)
set -euo pipefail
[ "$(uname)" = "Darwin" ] || { echo "This installer is for macOS."; exit 1; }
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/token-saver"

command -v swiftc >/dev/null || { echo "swiftc missing — run: xcode-select --install"; exit 1; }

echo "→ copying to $DEST"
mkdir -p "$DEST"
rsync -a --delete --exclude 'swift/build' --exclude 'models' "$SRC/" "$DEST/"
chmod +x "$DEST/bin/prep-design" "$DEST/bin/prep-preview" "$DEST/bin/prep-video"

echo "→ compiling Swift helpers (≈1 min the first time)"
mkdir -p "$DEST/swift/build"
swiftc -O "$DEST/swift/tsvision.swift" -o "$DEST/swift/build/tsvision"
swiftc -O "$DEST/swift/tssnap.swift" -o "$DEST/swift/build/tssnap"

echo "→ registering the mod in ~/.claude/settings.json"
SETTINGS="$HOME/.claude/settings.json"
[ -f "$SETTINGS" ] && cp "$SETTINGS" "$SETTINGS.bak-token-saver"
/usr/bin/python3 - "$SETTINGS" "$DEST" <<'PY'
import json, os, sys
path, dest = sys.argv[1], sys.argv[2]
s = json.load(open(path)) if os.path.exists(path) else {}
env = s.setdefault("env", {})
dirs = [d for d in env.get("CLAUDE_CODE_PLUGIN_DIRS", "").split(":") if d]
if dest not in dirs:
    dirs.append(dest)
env["CLAUDE_CODE_PLUGIN_DIRS"] = ":".join(dirs)
json.dump(s, open(path, "w"), indent=2)
PY

echo "→ self-test"
"$DEST/swift/build/tsvision" ocr /System/Library/Desktop\ Pictures/*.heic >/dev/null 2>&1 && echo "  Vision OK" || echo "  Vision helper built (no sample image to test)"
echo
echo "Video (prep-video, editing): ffmpeg $(command -v ffmpeg >/dev/null && echo found || echo 'NOT found — brew install ffmpeg')"
echo "Transcripts (optional): whisper-cpp $(command -v whisper-cli >/dev/null && echo found || echo 'not found — brew install whisper-cpp'); model $(ls "$DEST"/models/*.bin >/dev/null 2>&1 && echo found || echo 'not found — see README')"
echo "Done. Start a new Claude Code session; the token-saver rules and Read nudge load automatically."
echo "Uninstall: remove $DEST and the CLAUDE_CODE_PLUGIN_DIRS entry (backup: $SETTINGS.bak-token-saver)."
