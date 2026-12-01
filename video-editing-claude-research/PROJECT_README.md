# Claude Code video-editing toolkit: how to use it

A researched, installed and tested environment for editing short-form videos with Claude Code.
Start with [MASTER_RESEARCH_REPORT.md](MASTER_RESEARCH_REPORT.md) for the why. This page is the how.

## Layout

```
.claude/
  settings.json                    cooked. plugins enabled for this repo (ai-editor, creator-teardown)
  skills/                          20 Remotion + HyperFrames skills (locked in /skills-lock.json)
  skills/talking-head-editor/      the orchestrating workflow skill (start here)
CLAUDE.md                          tells Claude where the toolkit is
video-editing-claude-research/
  install.sh                       idempotent installer + self-test
  tools/transcribe_local.py        free word-level transcription (Scribe-compatible for video-use)
  tools/platform_export.py         -14 LUFS mastering + Reels/TikTok/Shorts/FB/LinkedIn exports + QC report
  tools/make_sample_clip.sh        synthetic test footage
  tools/selftest.sh                end-to-end smoke test
  remotion-starter/                Remotion 4 composition driven by an edit-plan JSON (1080x1920@60)
  brand/brand-sheet.md             your style (template until approved)
  samples/                         test evidence (QC report, verification frames); generated media is git-ignored
  MASTER_RESEARCH_REPORT.md  RESOURCE_BREAKDOWN.md  GITHUB_REPOSITORIES.md  CLAUDE_CODE_SKILLS.md
  ENVIRONMENT_AUDIT.md  INSTALLATION_LOG.md  VIDEO_EDITING_WORKFLOW.md  VIDEO_EDITING_COMMANDS.md
  REMAINING_REQUIREMENTS.md  PROJECT_README.md
```

## First time (on any Mac/Linux computer or a fresh cloud session)

```bash
git clone -b claude/stoic-shannon-i6lvdf https://github.com/Stephenmalii/Stephenmalii.git
```
```bash
cd Stephenmalii && bash video-editing-claude-research/install.sh
```
Then run `claude` in the repo folder and trust it. Check that the skills are there with `/skills`.
On Windows, use WSL (the scripts are bash). cooked. also works natively on Windows (see its README).

## Every video

1. Start a **new** Claude Code session in this repo (keeps token cost low; your style lives in files).
2. Put the raw clip in its own folder, e.g. `~/Videos/2026-12-05-hook-test/raw.mp4`.
3. Say:
   ```text
   Use the talking-head-editor skill. Here is my raw clip: ~/Videos/2026-12-05-hook-test/raw.mp4
   Hook: [first line]. Concepts to illustrate: [words]. End card: [name, @handle].
   Platforms: Reels, TikTok, Shorts, LinkedIn.
   ```
4. Approve the **plan** → approve the **cut** → approve the **stills** → Claude renders and exports.
5. Watch every export in full. Give timestamped notes ("0:12 caption covers my chin"). Approve.
6. Files land in `<clip folder>/edit/exports/` with `qc_report.json`. Upload the 1080x1920 file (Instagram: Upload at highest quality).
7. Say "save what we learned to my brand sheet".

First video only: send 3-6 reference videos and ask Claude to fill in `brand/brand-sheet.md` (prompt in VIDEO_EDITING_COMMANDS.md).

## Other modes
- **GUI editor (own computer):** say `edit my video` → cooked. opens in your browser.
- **Remake a video you like:** "use reverse-any-video on [file]" (HyperFrames).
- **Long video → shorts:** your `shortform-video-clipper` skill or cooked. clips.
- **Quick captions only:** video-use with `--build-subtitles`.

## Health check
```bash
bash video-editing-claude-research/tools/selftest.sh
```
