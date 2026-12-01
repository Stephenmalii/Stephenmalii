# Repo notes for Claude

## Video editing toolkit
- For any request to edit, cut, caption or export a video, use the `talking-head-editor` skill
  (`.claude/skills/talking-head-editor/SKILL.md`). Docs: `video-editing-claude-research/PROJECT_README.md`.
- Tools: `~/video-tools/.venv/bin/python` (faster-whisper, librosa, scenedetect, yt-dlp), video-use at
  `~/Developer/video-use`, Remotion starter at `video-editing-claude-research/remotion-starter`.
  If they are missing (fresh cloud container), run `bash video-editing-claude-research/install.sh` first.
- Cloud sessions: `export HF_HUB_DISABLE_XET=1`; Remotion needs
  `--browser-executable=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`.
- Never modify source footage; outputs go to `<clip_dir>/edit/`. Never commit rendered media or third-party videos.
- Style lives in `video-editing-claude-research/brand/brand-sheet.md` (only follow it once the user has approved it).
