# Claude Code skills, plugins and MCP servers for video work

Status key: ✅ installed and verified · 🟡 installed, not exercised here · 📄 documented only · ⛔ not recommended.
"Scope" says where it lives: **project** = committed in this repo's `.claude/` (loads for anyone who opens the repo
in Claude Code); **user** = `~/.claude/` on the machine; **synced** = your claude.ai account skills (already
existed before this project).

## Installed by this project

| Skill / plugin | Scope | Status | What it gives Claude | Keys / cost |
|---|---|---|---|---|
| `talking-head-editor` (written for you) | project | ✅ listed | The unified workflow (transcribe → cut → plan → Remotion → master → export → QC) as one operating procedure | none |
| `video-use` (browser-use) | user → `~/Developer/video-use` | ✅ end-to-end render | Transcript-driven cutting, EDL, grade presets, subtitles, loudnorm, self-eval filmstrips, Manim sub-skill | ElevenLabs optional (local adapter replaces it) |
| `remotion-best-practices`, `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-render`, `remotion-studio`, `remotion-elements`, `remotion-interactivity`, `remotion-multimedia`, `remotion-maps`, `remotion-upgrade`, `remotion-docs`, `remotion-license`, `remotion-saas` | project | ✅ listed; ✅ starter renders | Remotion authoring rules: animations, transitions, text highlights, SFX placement, silence detection, colour correction, light leaks, motion blur, captions, rendering | Free ≤ 3-employee companies; company licence above that |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling` | project | ✅ listed; ✅ CLI renders | HTML/GSAP motion graphics, ~450 blocks (kinetic type, captions, transitions, charts), media sourcing/grades/audio mixing, remake-a-video, proven series styles | Free; HeyGen voices/music and Studio Pro are paid options |
| `ai-editor@nextwork` (cooked.) | project plugin | 🟡 installed + enabled | Browser editor: style analysis from 3-6 references, transcript cut, stills sheet, timestamped notes, local/Lambda render; plus clips-from-long-video, product video, logo pack, trial reels, skill-maker | Optional Gemini, ElevenLabs, AWS |
| `creator-teardown@nextwork` | project plugin | 🟡 installed + enabled | Measures a creator's videos: views, transcripts, pace, cuts, zooms, caption style | Optional keys as above |

Verification: after installation, Claude Code's own skill list in this session showed `video-use`, all 14
`remotion-*` skills and all 6 HyperFrames skills. `claude plugin list` shows both NextWork plugins as `√ enabled`.

## Already on your account before this project (synced skills), and how they overlap

These are your claude.ai skills. They overlap with parts of the new toolkit. Nothing was removed.

| Synced skill | Overlap | When to prefer it |
|---|---|---|
| `video-edit` | Talking-head → Instagram reel (takes, dead air, cutout, looks, captions, SFX, safe-zone QA) | When you want its preset "looks" (bold / cool girl / cool dude) and background cutout |
| `broll-auto-editor` | B-roll matching from your own library | Talking head with full B-roll coverage |
| `shortform-video-clipper` | Long video → shorts | Clipping podcasts/long videos (cooked. `clips` does this too) |
| `remotion-motion-graphics` | Remotion motion-design fixes | Polishing generic-looking Remotion output |
| `watch-video` | "Watch" a URL/local video | Quick summaries of reference videos |
| `reel-to-skill` | Reel link → new skill | Ola's "learn from creators" step, for Instagram |
| `brag` | HyperFrames launch video for a project | Product/launch videos |
| `motion-design`, `paper-animation`, `claymation`, `vox-animation`, `logo-animation` | Style prompt packs | Specific animation looks |

**Recommendation:** for a new talking-head video, say "use the talking-head-editor skill". Use `video-edit` when you
want its built-in looks. Don't run two editing skills on the same project folder at once, because they keep different
state files (`edit/project.md` vs others).

## MCP servers

| Server | Status | Relevance |
|---|---|---|
| Canva (connected, claude.ai) | ✅ available in this session | `create-video`, `import-claude-motion-from-url`, `export-design`: thumbnails, covers, simple video assembly in your Canva account |
| Figma (connected) | ✅ available | `export_video`, design → motion; HyperFrames also has a `figma` skill |
| Metricool (connected) | ✅ available | **Scheduling posts** to Instagram/TikTok/YouTube/LinkedIn/Facebook after export (`createScheduledPost`) |
| earshot (from your audio kit) | 📄 not registered in this container (the new environment has no setup script yet; see REMAINING_REQUIREMENTS) | Listens to and judges SFX |
| HyperFrames by HeyGen connector | 📄 | claude.ai connector to make videos in chat; not needed with the local CLI |
| Blender MCP (`mcp-for-blender`) | 📄 needs desktop Blender | 3D scenes |
| Claude in Chrome | 📄 on your computer | Ola used it to grab his real profile picture from X; also useful for logged-in Instagram reference downloads |

## Not installed, and why

| Candidate | Reason |
|---|---|
| whisper.cpp, openai/whisper | Duplicate of faster-whisper |
| auto-editor | Silence cutting without word boundaries; video-use is better |
| Real-ESRGAN | ⛔ unmaintained since 2024-08, GPU-heavy |
| rembg | Overlaps with the existing `video-edit` cutout and Remotion `video-matting`; install when needed (`pip install "rembg[cpu]"`) |
| anidoodle, mg-styles-15, papercraft | Style libraries. Install on demand per project to keep the skill list focused (Claude loads every skill's description each session) |
| HyperFrames `figma`, `slideshow`, `remotion-to-hyperframes` | Not needed for talking-head editing |
