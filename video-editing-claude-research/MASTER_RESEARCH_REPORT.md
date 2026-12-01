# Master research report: AI-assisted video editing with Claude Code

Date: 2026-12-01 · Environment: Claude Code cloud session (Ubuntu 24.04, 4 vCPU, no GPU) · Branch `claude/stoic-shannon-i6lvdf`

## 1. Summary

All five resources were accessed and analysed. The three Instagram reels were downloaded, transcribed word for word
and reviewed frame by frame. The NextWork page was rendered and its linked 5-step project read in full. Ola's tutorial
and its linked "Turn X pages into skills" prompt were read in full. Gaps: x.com content, DM-gated extras, and 8 of the 15 repos in R5.

The five resources teach one pattern with different tooling:

> **Give Claude Code real media tools (ffmpeg, word-level Whisper, a code-based motion renderer) → teach it your style
> from reference videos → it cuts on the transcript, plans graphics as data, shows you stills/storyboard → you give
> editor-style notes → it renders, masters and exports → every approved technique is saved as a skill.**

The result is a working, tested toolkit in this repo:

- 21 new Claude Code skills (video-use, 14 Remotion, 6 HyperFrames) + the cooked. plugins + one orchestrating skill (`talking-head-editor`).
- A **free, key-less** transcription path into video-use (`tools/transcribe_local.py`, Scribe-compatible).
- A Remotion starter driven by an edit-plan JSON (hook, accent phrases, red strike, captions, concept cards, SFX).
- A mastering + multi-platform export tool with QC (`tools/platform_export.py`).
- An idempotent installer with an end-to-end self-test (all PASS).

## 2. What each resource contributes (details in RESOURCE_BREAKDOWN.md)

| | Core teaching | Best idea to keep | Weak spot |
|---|---|---|---|
| R1 @millee.md | DIY "AI video editor" in the Claude desktop Code tab: Remotion, HyperFrames, FFmpeg, whisper.cpp, yt-dlp; `public/` + `out/` folders; brand sheet → plan → storyboard → render | **Brand sheet from reference links**, **storyboard with Keep/Change/Drop before rendering**, "check captions and audio before saying done" | "Cut every pause > 0.1 s" is too aggressive; the install prompt isn't shown |
| R2 NextWork / cooked. | Packaged plugin with a browser UI: measured style from 6 refs, transcript-level cut editing, stills sheet, timestamped notes, approvals, style rules | **Measured style parameters** (cut interval, zooms/min, words per caption), **two-stage approval (cut, then look)**, **timestamped notes** | Needs a desktop browser; heavy (1.5 GB); fast-moving versions |
| R3 The Great Ola | Remotion + video-use toolkit; setup prompt + per-video prompt; concrete production spec; token/time economics | **Edit plan as JSON**, one caption position, one thing at a time, SFX on motion frames, -14 LUFS, stills first, **new session per video**, save techniques as skills | 60 fps via minterpolate is slow and can warp |
| R4 @paytkaleiwahea | "One prompt edit": tools by link + reference reel + footage path + voice review + "turn this into a skill" | **faster-whisper**, OpenCV CSRT speaker tracking for vertical crops, voice notes | Real setup is private and much larger than "one prompt" |
| R5 @moresaraev | 15 repos for animations that don't look AI-made (anidoodle, papercraft, mg-styles-15, Blender MCP, HyperFrames, rembg, Real-ESRGAN ...) | **Style libraries** to avoid generic motion (mg-styles-15 prompts, anidoodle) | A list, not a workflow; Real-ESRGAN unmaintained |

### Where they disagree and what I chose
- **Transcription:** whisper.cpp (R1) vs faster-whisper (R4) vs ElevenLabs (video-use/cooked.). → faster-whisper locally
  (free, Python, the same output video-use needs). ElevenLabs only if you want diarization.
- **Motion engine:** Remotion (R1, R3, cooked.) vs HyperFrames (R1, R4, R5). → **Remotion as the default** for
  talking-head overlays driven by a plan JSON (typed, deterministic, Ola's tested path). **HyperFrames** for its ~450
  ready blocks, remakes (`reverse-any-video`) and HTML/GSAP styles. Both skill sets are installed. Licence: Remotion is
  free for individuals and ≤ 3-employee companies; HyperFrames is Apache-2.0.
- **GUI vs chat:** cooked. (GUI) vs the others (chat). → Chat-first in Claude Code (works in the cloud and the terminal).
  cooked. is installed for when you work on your own computer and want word-level clicking and a style card.
- **Pause threshold:** 0.1 s (R1) vs padded word-boundary cuts (video-use). → 0.25-0.4 s + 30-200 ms padding.
- **Frame rate:** always 60 (R3) vs source. → source fps by default, 60 on request.

## 3. External resources discovered (all verified 2026-12-01)

Core: browser-use/video-use · remotion-dev/remotion · remotion-dev/skills · heygen-com/hyperframes ·
nextwork-projects/ai-video-editor-cooked · SYSTRAN/faster-whisper · yt-dlp/yt-dlp · FFmpeg.
Secondary: ggml-org/whisper.cpp · openai/whisper · opencv + contrib · puppeteer · PySceneDetect · auto-editor ·
mg-styles-15 · anidoodle · papercraft (unverified match) · mcp-for-blender · rembg · Real-ESRGAN ·
hyperframes-community-skills · vercel-labs/skills. Docs: https://www.remotion.dev/docs/ai/skills ·
https://www.remotion.dev/docs/license · https://hyperframes.heygen.com · NextWork project page.
See [GITHUB_REPOSITORIES.md](GITHUB_REPOSITORIES.md).

## 4. Implementation and proof

| Capability | Proof |
|---|---|
| Watch/analyse a reel | 3 reels: transcripts + contact sheets + legible full-res prompt frames |
| Transcribe locally, word level | 36 words with timings; filler kept; retake visible |
| Cut pauses/filler/retake by EDL | 21.9 s → 10.6 s, cut points verified on frames |
| Captions | burned 2-word captions (video-use) and styled Remotion captions |
| Motion graphics | Remotion: hook + accent underline, red strike, accent phrase; HyperFrames render |
| SFX on motion frames | CC0 whoosh/hit/click placed at 0.0/1.32/2.5 s |
| 60 fps rebuild | minterpolate mci → exactly 300 frames @ 60 |
| Mastering | -14.1 LUFS / -1.0 dBFS on all exports |
| Platform exports | 9:16 x4, 4:5, 1:1 with QC; caption-crop bug found and fixed |
| Repeatability | `install.sh` + `tools/selftest.sh` all PASS |

## 5. Professional assessment: the most effective way to use Claude Code as a video editor

1. **Treat Claude as an editor who reads, not one who watches.** The winning architecture (video-use, cooked., Ola) is
   *transcript-first*: word-level timestamps are the timeline, and frames are sampled only at decision points. This is
   cheap in tokens, precise (cuts on word boundaries) and reviewable as text.
2. **Make every creative decision data.** An EDL for cuts and a plan JSON for graphics, captions and SFX. Notes then become
   small diffs ("move the strike to 0:04", "drop card 3") instead of re-prompting the whole edit, and re-renders cost no tokens.
3. **Two approval gates, then one render.** Approve the cut (spoken content), then the look (stills/storyboard), then render
   once. This is where cooked., R1 and Ola agree, and it's what saves the 10-40 min renders.
4. **Capture style as measured numbers plus rules, and persist them.** A brand sheet (cut interval, words per caption,
   zooms/min, fonts, colours, SFX density) beats "make it like this reel". Save every approved note as a rule or skill,
   and start a **new session per video** to keep token use low (Ola measured 8-18 M input tokens per round in a 2-day-old session).
5. **Automate the boring correctness, keep taste human.** Claude reliably handles loudness, codecs, frame sizes, safe areas,
   caption sync and QC. You choose takes, hooks, music and final approval, and you must watch the final export.
6. **Avoid the "AI look" on purpose.** No italic-serif default, no gratuitous camera moves, one thing on screen at a time,
   real assets (your profile photo, real product pages) over generated ones. Borrow distinct styles from mg-styles-15 / anidoodle.

**Recommended daily workflow:** new Claude Code session in this repo → "Use the talking-head-editor skill on [clip]" →
approve the plan → approve the cut → approve the stills → render → `platform_export.py` → watch → post (or schedule via Metricool).

**Most useful tools, ranked:** (1) video-use (cut engine + rules), (2) faster-whisper, (3) Remotion + its skills,
(4) `platform_export.py` mastering/QC, (5) HyperFrames for blocks and remakes, (6) cooked. on your own computer for GUI review and style measurement.
