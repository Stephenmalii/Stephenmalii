#!/usr/bin/env bash
# Claude Code video-editing toolkit installer (macOS / Linux). Idempotent: safe to re-run.
#
#   bash video-editing-claude-research/install.sh            # install + quick verification
#   SKIP_TESTS=1 bash .../install.sh                         # install only
#   PRELOAD_MODEL=small bash .../install.sh                  # also download a Whisper model now
#
# Installs (user-level, nothing global is overwritten):
#   ~/video-tools/.venv        faster-whisper, librosa, matplotlib, pillow, numpy, requests,
#                              PySceneDetect + OpenCV (headless), yt-dlp, pytest
#   ~/Developer/video-use      browser-use/video-use, symlinked as ~/.claude/skills/video-use
#   remotion-starter/node_modules   Remotion 4 (pinned) for the starter composition
# Project-level (already committed in this repo, only verified here):
#   .claude/skills/            Remotion official skills + HyperFrames skills (skills-lock.json)
#   .claude/settings.json      cooked. plugins (ai-editor@nextwork, creator-teardown@nextwork)
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
VENV="$HOME/video-tools/.venv"
VU="$HOME/Developer/video-use"
ok()   { printf '  \033[32mOK\033[0m   %s\n' "$*"; }
warn() { printf '  \033[33mWARN\033[0m %s\n' "$*"; }
step() { printf '\n== %s\n' "$*"; }
FAIL=0

step "System tools"
if ! command -v ffmpeg >/dev/null; then
  if command -v brew >/dev/null; then brew install ffmpeg
  elif command -v apt-get >/dev/null; then if [ "$(id -u)" = 0 ]; then SUDO=""; else SUDO="sudo"; fi; $SUDO apt-get update -q && $SUDO apt-get install -y -q ffmpeg
  else warn "install ffmpeg manually (https://ffmpeg.org/download.html)"; FAIL=1; fi
fi
command -v ffmpeg >/dev/null && ok "$(ffmpeg -version | head -1 | cut -d' ' -f1-3)"
FILTERS="$(ffmpeg -hide_banner -filters 2>/dev/null || true)"
for f in minterpolate loudnorm subtitles drawtext; do
  grep -qw "$f" <<<"$FILTERS" && ok "ffmpeg filter $f" || { warn "ffmpeg lacks $f (install a full build, e.g. brew install ffmpeg)"; FAIL=1; }
done
command -v node >/dev/null && ok "node $(node --version)" || { warn "Node.js 22+ needed for Remotion/HyperFrames (https://nodejs.org)"; FAIL=1; }
PY=$(command -v python3 || true)
[ -n "$PY" ] && ok "$($PY --version)" || { warn "Python 3.10+ needed"; exit 1; }

step "Python venv ($VENV)"
[ -x "$VENV/bin/python" ] || "$PY" -m venv "$VENV"
"$VENV/bin/pip" install -q --upgrade pip >/dev/null 2>&1
"$VENV/bin/pip" install -q faster-whisper requests librosa matplotlib pillow numpy scenedetect opencv-python-headless yt-dlp pytest \
  && ok "python packages" || { warn "pip install failed"; FAIL=1; }
"$VENV/bin/python" -c "import faster_whisper, librosa, scenedetect, cv2, yt_dlp; print('  faster-whisper', faster_whisper.__version__, '| scenedetect', scenedetect.__version__, '| yt-dlp', yt_dlp.version.__version__)"

step "video-use skill ($VU)"
mkdir -p "$(dirname "$VU")" "$HOME/.claude/skills"
if [ -d "$VU/.git" ]; then git -C "$VU" pull -q --ff-only && ok "updated"; else git clone -q https://github.com/browser-use/video-use "$VU" && ok "cloned"; fi
if [ -e "$HOME/.claude/skills/video-use" ] && [ ! -L "$HOME/.claude/skills/video-use" ]; then
  warn "~/.claude/skills/video-use exists and is not a symlink; leaving it untouched"
else
  ln -sfn "$VU" "$HOME/.claude/skills/video-use" && ok "~/.claude/skills/video-use -> $VU"
fi

step "Remotion starter"
if command -v npm >/dev/null; then
  (cd "$HERE/remotion-starter" && npm install --no-audit --no-fund --silent) && ok "remotion-starter dependencies" || { warn "npm install failed"; FAIL=1; }
fi

step "Claude Code project skills and plugins"
n=$(ls -d "$REPO/.claude/skills"/*/ 2>/dev/null | wc -l | tr -d ' ')
[ "$n" -gt 0 ] && ok "$n project skills in .claude/skills" || warn "project skills missing: run  npx skills experimental_install  in $REPO"
if command -v claude >/dev/null; then
  (cd "$REPO" && claude plugin install ai-editor@nextwork --scope project >/dev/null 2>&1) && ok "cooked. plugin (ai-editor@nextwork) installed for this project" \
    || warn "cooked. plugin: open Claude Code in $REPO, trust the folder, then /plugin install ai-editor@nextwork"
else
  warn "claude CLI not found: https://claude.ai/install.sh"
fi

if [ -n "${PRELOAD_MODEL:-}" ]; then
  step "Whisper model ($PRELOAD_MODEL)"
  HF_HUB_DISABLE_XET="${HF_HUB_DISABLE_XET:-1}" "$VENV/bin/python" -c "from faster_whisper import WhisperModel; WhisperModel('$PRELOAD_MODEL', device='cpu', compute_type='int8')" && ok "model cached"
fi

if [ -z "${SKIP_TESTS:-}" ]; then
  step "Self-test"
  bash "$HERE/tools/selftest.sh" || FAIL=1
fi
step "Done"; [ "$FAIL" = 0 ] && ok "toolkit ready" || warn "finished with warnings (see above)"
exit 0
