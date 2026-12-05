# 04 — Video Editing Workflow

There are five production pipelines. Each starts when the user asks for something that matches a skill's
trigger and is **automated end to end by Claude Code**, with user review gates where the skill says so.

## Pipeline 1: Motion-graphics video from scratch (`remotion-motion-graphics`), the general pipeline

| # | Stage | Exact implementation |
|---|---|---|
| 1 | Start | Request like "make a 30s promo / intro / reel". Scope: duration, fps 30, 1080×1920 or 1920×1080, assets |
| 2 | Project | `npm install remotion@4.0.548 @remotion/cli@4.0.548 react react-dom` (+ transitions, motion-blur, google-fonts, captions). Layout: `src/index.ts` (registerRoot) → `src/Root.tsx` (`<Composition>`) → `src/scenes/*.tsx` → `src/components/*.tsx`, theme in `src/theme.ts`, assets in `public/` via `staticFile()` |
| 3 | Footage import | `ffprobe` duration/fps → `<OffthreadVideo src={staticFile('clip.mp4')}/>` (never `<Video>`); composition duration derived from clip length |
| 4 | Motion graphics | five-layer stack per scene: background mesh (drifting radial gradients) → assets (Ken Burns on stills) → graphics/type → colour grade (soft-light tint) → grain (SVG feTurbulence) + vignette. Everything via `spring()` / eased `interpolate()` with clamp; stagger 3–6 frames; idle breathing; parallax; motion blur via `<Trail>` |
| 5 | Text | word-by-word spring reveal; pixel gaps; one hero word; exits ~10 frames; captions from Whisper word times → `@remotion/captions` `createTikTokStyleCaptions` |
| 6 | Intro/outro | 5 s logo sting: mark-in 0–0.8 s → wordmark 0.6–1.8 s → tagline 2–3.5 s → breathe → exit. Outro: CTA with glow. Reuse as separate `<Composition>`s |
| 7 | Transitions | `@remotion/transitions` `TransitionSeries` + `slide`/`fade` (8–14 frames), or hand-rolled whip pan / scale-through / mask wipe |
| 8 | Music | `<Audio src=… volume={(f)=>…}>`: 0.2–0.3, fades via interpolate, duck to ~0.12 under VO; derive `framesPerBeat = fps*60/BPM` |
| 9 | SFX | each hit in a `<Sequence from={hitFrame-2}>`; riser into cuts + bass hit on the cut. Source: `~/sfx-library` (starter/openverse), Real SFX, earshot, or a synthesized kit |
| 10 | Voiceover | edge-tts or `hyperframes tts` → wav in `public/` → `<Sequence from>` placement; music ducked during VO windows |
| 11 | Render | `npx remotion render src/index.ts <Id> out/video.mp4 --codec h264 --crf 16 --color-space=bt709` |
| 12 | Verify | `npx remotion still … --frame N` or `ffmpeg -ss T -i out.mp4 -frames:v 1 x.png` → **look at frames** → fix → re-render (`--overwrite`) |
| 13 | Master + deliver | `ffmpeg … -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11` → `qa_render.py` checks → send the file |

Automation level: fully automated; the user only reviews.

## Pipeline 2: Talking-head reel (`video-edit`)

1. Setup: `python SK/scripts/setup.py` → `READY` (writes `.platform.json`); `config.json` (name, handle, look, folders).
2. Ingest: `PY SK/scripts/ingest.py <project> <clips>` → `work/sheets.jpg`, `transcript.txt` (faster-whisper).
3. Takes → `edl.json` (last clean take, in-point 0.05–0.07 s before first word, `silencedetect n=-40dB d=0.08`).
4. `python SK/scripts/assemble.py <project>` → `aroll.mp4` (30 fps CFR) + `segments.json`.
5. `PY SK/scripts/transcribe_cut.py <project> "<keywords>"` → word times on the cut.
6. `python SK/scripts/cutout.py <project>` → `assets/subject.webm` (HyperFrames remove-background, VP9 alpha; frame count asserted).
7. `PY SK/scripts/headpos.py <project>` → head/body boxes for text placement.
8. Inserts: sub-agents build HyperFrames UI clips → `renders/<name>.webm` with alpha.
9. Build: copy `SK/assets/template/`, adapt `build.py`; `npx --yes hyperframes@0.8.34 lint` → `SAFE=1 python build.py` → `snapshot`.
10. Render: `npx --yes hyperframes@0.8.34 render -o renders/<slug>-vN.mp4 --quality high`; `python SK/scripts/check_cuts.py <project> renders/… --phone`.
11. Deliver 720p phone copy (crf 26–28) + full render. SFX at `SFX_GAIN = 0.75`; six template SFX downloaded by setup.

## Pipeline 3: Narrated explainer (`vox-animation`)
Idea → research → N×10 s script (18–20 words/scene) → style-key image prompt → per-scene video prompts (user
generates in Veo/Kling/etc., saves `clips/block0N.mp4`) → edge-tts narration per scene (`voice/block0N.mp3`,
re-voice if > 9.7 s or < 7.5 s) → `scripts/assemble.sh projects/<slug>` (cut each clip to 10 s, voice +0.25 s,
atempo if long, ambient at 0.22, x264 crf 19, concat) → `final.mp4`. Partially manual (clip generation is external).

## Pipeline 4: Launch video (`brag`)
Read project → `brag-plan.md` → `composition-brief.md` → HyperFrames composition (music in
`composition/assets/music/`, optional `hyperframes tts --voice af_heart`, `hyperframes beats` for cue sync) →
`npx hyperframes check` → `snapshot` → `render --quality high --output ../brag.mp4` → poster frame via ffmpeg.

## Pipeline 5: Footage utilities
- `broll-auto-editor`: faster-whisper words → B-roll catalog (motion windows, thumbnails, JSONL cache) → shot list → storyboard review → per-shot segments `scale…crop…fps=30`, `-an`, frame-exact → concat → original audio mapped → full + phone copy.
- `shortform-video-clipper`: ffprobe → transcript → 3 concepts (user picks) → word-boundary cuts `crop=ih*9/16:ih,scale=1080:1920` → SRT/ASS burn-in → check frame → MP4 + cover.
- `watch-video`: yt-dlp + frames + captions/Whisper (or Gemini) → answers.
- `logo-animation`: motion spec → clean SVG with ids → CSS/GSAP choreography → HTML demo → Playwright frames → GIF/MP4/WebM (Remotion for MP4 + audio).

## Sound-design sub-workflow (audio installer CLAUDE.md section)
real-sfx finds cues → library/uisfx sounds → gaps from Openverse (real, CC0) or earshot (synth, only if allowed)
→ earshot listens/critiques → real-sfx mixes (MP4 + SFX WAV + cue report). Credits for BY/BY-SA from `ATTRIBUTION.md`.

## Output conventions
`out/` (Remotion), `renders/<slug>-vN.mp4` + `_phone.mp4` (video-edit, broll), `projects/<slug>/final.mp4`
(vox), `<output-dir>/brag.mp4` (brag). Never overwrite the user's originals; keep every version.
