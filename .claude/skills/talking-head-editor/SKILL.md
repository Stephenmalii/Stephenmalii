---
name: talking-head-editor
description: Edit a raw talking-head or vertical social clip end to end in this repo's toolkit - transcribe locally, cut pauses/fillers/retakes, plan captions, key phrases and illustrated concepts, render motion graphics with Remotion, SFX on motion frames, grade, master to -14 LUFS and export per platform (Reels, TikTok, Shorts, Facebook, LinkedIn). Use when the user gives a video file path and asks to edit, cut, caption, clean up, make a reel/short, or "edit my video" without asking for the cooked. browser editor.
---

# Talking-head editor (unified workflow)

This skill orchestrates the tools installed by `video-editing-claude-research/install.sh`. It combines
the methods from the five researched resources (see `video-editing-claude-research/VIDEO_EDITING_WORKFLOW.md`).
Read that file once per session if you need the reasoning; this file is the operating procedure.

Paths:
- `TK=video-editing-claude-research` (repo root relative), Python: `~/video-tools/.venv/bin/python`
- video-use helpers: `~/Developer/video-use/helpers/` (read `~/.claude/skills/video-use/SKILL.md` hard rules)
- Remotion starter: `$TK/remotion-starter` (composition `Edit`, props = edit plan JSON)
- Brand/style sheet: `$TK/brand/brand-sheet.md` (create it the first time; reuse after)

## Hard rules
1. Never modify the user's source file. All outputs go to `<video_dir>/edit/` (video-use rule 12).
2. Ask -> confirm -> execute. Propose the plan in plain English and wait for "go" before cutting.
3. Show still frames (or a storyboard sheet) before any full render. Full renders only after approval.
4. Never cover the face; one caption position for the whole video; one thing at a time
   (drop the caption while a concept card explains that sentence).
5. No background music unless the user supplies a track they have rights to. SFX are fine (use
   CC0 files from `~/sfx-library` or `audio-tools-installer/sfx-library-starter`, keep ATTRIBUTION.md).
6. Final deliverable: 1080x1920, H.264 CRF <= 16, AAC 320k, -14 LUFS / -1 dBTP, never below 1080p.
   60 fps only if the user asks or the brand sheet says so (minterpolate is slow: ~45 s of CPU per
   second of footage on 4 cores) - check stills for warping afterwards.
7. Avoid "AI slop": no italic serif headlines by default, no gratuitous camera moves, no overly
   animated stock images. Use the brand sheet's fonts and accent colour.
8. Save every new technique the user approves as a reusable note in the brand sheet or a new skill.

## Procedure

1. **Inventory**: `ffprobe` the clip (resolution, fps, duration, rotation, audio tracks).
2. **Transcribe** (free, local): 
   `HF_HUB_DISABLE_XET=1 ~/video-tools/.venv/bin/python $TK/tools/transcribe_local.py <clip> --model small --language en`
   (use `--model large-v3` for accuracy on a fast machine; ElevenLabs Scribe via video-use's own
   `transcribe.py` only if the user has supplied `ELEVENLABS_API_KEY` and wants diarization).
   Fix misheard words (product names, people) directly in `edit/transcripts/<stem>.json`.
3. **Pack + read**: `python ~/Developer/video-use/helpers/pack_transcripts.py --edit-dir <dir>/edit`
   then read `edit/takes_packed.md`. Use `timeline_view.py <clip> <start> <end>` only at ambiguous cuts.
4. **Plan** (show the user, wait for approval): hook line + cover frame, cuts (pauses > ~0.3 s for
   fast social, fillers, false starts, retakes - keep the best take), key phrases (accent colour),
   negative phrases (red strike), concepts to illustrate (one card each), SFX cue list, grade.
   Offer a storyboard with Keep / Change / Drop per segment.
5. **Cut**: write `edit/edl.json` (video-use format, cut edges snapped to word boundaries, 30-200 ms
   padding), render without burned subtitles for the Remotion path:
   `python ~/Developer/video-use/helpers/render.py edit/edl.json -o edit/cut.mp4 --no-subtitles --no-loudnorm`
   (for a quick captions-only edit, use `--build-subtitles` and skip step 6).
6. **Motion graphics** (Remotion): copy `edit/cut.mp4` (optionally `minterpolate` to 60 fps) into
   `$TK/remotion-starter/public/`, write `public/<name>-plan.json` (schema in `src/Edit.tsx`:
   hook, captions with style normal|accent|strike, cards, sfx at exact seconds, accent, font).
   Captions use OUTPUT-timeline times: `word.start - range.start + range_offset`.
   Stills: `npx remotion still src/index.ts Edit out/s.png --frame=N --props=./public/<plan>.json`
   (add `--browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` in cloud sessions).
   After approval: `npx remotion render src/index.ts Edit <dir>/edit/final_master.mp4 --codec=h264 --crf=16 --audio-bitrate=320k --props=./public/<plan>.json`
   For richer animation use the `remotion-*` skills or the `hyperframes` skill (HTML + GSAP).
7. **Finish + export**: `python3 $TK/tools/platform_export.py <dir>/edit/final_master.mp4 --platforms reels,tiktok,shorts,fb,linkedin45`
   It masters loudness (2-pass loudnorm), builds each frame size and writes `qc_report.json`.
   Look at one frame of every non-9:16 export (captions must survive the crop).
8. **Self-eval before handing over**: still frames at every cut boundary, captions readable and inside
   the safe area (keep text out of the bottom ~20% and right edge for TikTok/Reels UI), audio has no
   pops, QC all OK. Then tell the user exactly where each file is.
9. **Persist**: append decisions and approved style notes to `edit/project.md` and the brand sheet.

## Alternatives the user may ask for
- "Use cooked." / "open the editor": the cooked. plugin (`/ai-editor:start`, "edit my video") runs a
  browser UI with style analysis from 3-6 reference videos. Needs a desktop browser - best on the
  user's own computer, not in a headless cloud session.
- "Copy this creator's style": download refs with `yt-dlp` (public videos only; Instagram usually needs
  `--cookies-from-browser` on the user's machine), measure cuts with `scenedetect`, captions and pacing
  from transcripts, then write the brand sheet. Learn methods; don't copy signature lines or visuals.
- "Remake this video": `reverse-any-video` (HyperFrames).
