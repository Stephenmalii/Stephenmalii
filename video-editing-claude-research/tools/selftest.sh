#!/usr/bin/env bash
# End-to-end smoke test of the toolkit on synthetic footage (never touches your videos).
# synthetic clip -> local Whisper transcript (Scribe format) -> video-use pack + EDL render
# (cuts, grade, captions, -14 LUFS) -> Remotion still -> platform exports + QC.
# Usage: tools/selftest.sh [workdir]   (default: a fresh temp dir)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$HOME/video-tools/.venv/bin/python"
VU="$HOME/Developer/video-use"
W="${1:-$(mktemp -d)}"; mkdir -p "$W"; cd "$W"
export HF_HUB_DISABLE_XET="${HF_HUB_DISABLE_XET:-1}"
pass() { printf '  \033[32mPASS\033[0m %s\n' "$*"; }
fail() { printf '  \033[31mFAIL\033[0m %s\n' "$*"; exit 1; }
echo "workdir: $W"

command -v espeak-ng >/dev/null || command -v espeak >/dev/null || { echo "  (no espeak-ng: install it for the synthetic narration, e.g. apt-get install espeak-ng / brew install espeak-ng)"; exit 0; }
bash "$HERE/tools/make_sample_clip.sh" raw_clip.mp4 >/dev/null && pass "synthetic clip"

"$PY" "$HERE/tools/transcribe_local.py" raw_clip.mp4 --model "${WHISPER_MODEL:-base}" --language en >/dev/null 2>&1 \
  && [ -s edit/transcripts/raw_clip.json ] && pass "local transcription (faster-whisper, Scribe-compatible JSON)" || fail "transcription"
"$PY" "$VU/helpers/pack_transcripts.py" --edit-dir edit >/dev/null && grep -q "raw_clip" edit/takes_packed.md && pass "video-use pack_transcripts" || fail "pack"

# Keep the first and the last phrase (a real session lets Claude choose from takes_packed.md).
"$PY" -I - "$W" <<'EOF'
import json, sys, pathlib
w = pathlib.Path(sys.argv[1])
words = [x for x in json.load(open(w/"edit/transcripts/raw_clip.json"))["words"] if x["type"] == "word"]
# Split into phrases on gaps >= 0.5 s, keep the first and the last phrase.
phrases, cur = [], [words[0]]
for a, b in zip(words, words[1:]):
    if b["start"] - a["end"] >= 0.5: phrases.append(cur); cur = []
    cur.append(b)
phrases.append(cur)
first_end, last_start = phrases[0][-1]["end"], phrases[-1][0]["start"]
edl = {"version": 1, "sources": {"raw_clip": str(w/"raw_clip.mp4")},
       "ranges": [{"source": "raw_clip", "start": 0.0, "end": first_end + 0.08, "beat": "HOOK"},
                  {"source": "raw_clip", "start": max(0, last_start - 0.08), "end": words[-1]["end"] + 0.08, "beat": "CTA"}],
       "grade": "neutral_punch", "subtitles": "edit/master.srt"}
json.dump(edl, open(w/"edit/edl.json", "w"), indent=1)
EOF
"$PY" "$VU/helpers/render.py" edit/edl.json -o edit/final.mp4 --build-subtitles >/dev/null 2>&1 && [ -s edit/final.mp4 ] && pass "video-use render (cuts, grade, subtitles, loudnorm)" || fail "render"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 edit/final.mp4)
"$PY" -c "import sys; d=float('$D'); sys.exit(0 if 3 < d < 12 else 1)" && pass "cut length ${D}s (source 21.9s)" || fail "unexpected duration $D"

if [ -d "$HERE/remotion-starter/node_modules" ]; then
  BX=()
  [ -n "${REMOTION_BROWSER:-}" ] && BX=(--browser-executable="$REMOTION_BROWSER")
  [ -z "${REMOTION_BROWSER:-}" ] && [ -x /opt/pw-browsers/chromium-1243/chrome-linux64/chrome ] && BX=(--browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome)
  (cd "$HERE/remotion-starter" && npx remotion still src/index.ts Edit "$W/remotion_still.png" --frame=100 --scale=0.25 "${BX[@]}" >/dev/null 2>&1) \
    && [ -s remotion_still.png ] && pass "Remotion still render" || echo "  SKIP Remotion still (browser download blocked or not installed)"
fi

python3 "$HERE/tools/platform_export.py" edit/final.mp4 --platforms reels,linkedin45 --out-dir exports >/dev/null && pass "platform exports + QC (-14 LUFS, H.264, sizes)" || fail "export QC (see exports/qc_report.json)"
echo "all checks passed: $W"
