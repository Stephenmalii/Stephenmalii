#!/usr/bin/env bash
# Generate a synthetic, rights-free "raw talking-head" test clip (1080x1920, 30 fps)
# with long pauses, a filler word and a retake, so every pipeline stage has something to fix.
# Usage: make_sample_clip.sh [out.mp4]
set -euo pipefail
OUT="${1:-raw_clip.mp4}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
lines=(
  "Most people edit their videos by hand."
  "Um, so"
  "Claude Code can cut the pauses for you."
  "Claude Code can cut the pauses, add captions, and grade the colour for you."
  "Then you export once for every platform."
)
gaps=(1.6 0.9 1.4 1.8 1.0)
: > "$TMP/list.txt"
for i in "${!lines[@]}"; do
  espeak-ng -v en-us -s 155 -w "$TMP/l$i.wav" "${lines[$i]}"
  ffmpeg -v error -y -i "$TMP/l$i.wav" -ar 48000 -ac 1 "$TMP/s$i.wav"
  ffmpeg -v error -y -f lavfi -i "anullsrc=r=48000:cl=mono" -t "${gaps[$i]}" "$TMP/g$i.wav"
  printf "file '%s'\nfile '%s'\n" "$TMP/s$i.wav" "$TMP/g$i.wav" >> "$TMP/list.txt"
done
ffmpeg -v error -y -f concat -safe 0 -i "$TMP/list.txt" -c:a pcm_s16le "$TMP/voice.wav"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$TMP/voice.wav")
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
ffmpeg -v error -y \
  -f lavfi -i "gradients=s=1080x1920:c0=0x2b3a55:c1=0x6b4f3a:speed=0.02:r=30" \
  -i "$TMP/voice.wav" -t "$DUR" \
  -vf "eq=contrast=0.85:saturation=0.8,drawbox=x=340:y=560:w=400:h=520:color=0xd9b38c@1:t=fill,drawtext=fontfile=$FONT:text='SOURCE %{pts\:hms}':x=40:y=1840:fontsize=34:fontcolor=white" \
  -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k "$OUT"
echo "wrote $OUT ($DUR s)"
