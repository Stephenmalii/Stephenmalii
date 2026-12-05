# token-saver

Makes your Mac do the heavy reading for free, so Claude reads a one-page summary and at most two small images.

| Command | Use it for | Built-ins used |
| --- | --- | --- |
| `bin/prep-design <png/jpg/pdf>` | design screenshots and full-page PDF snapshots you want replicated | Vision (text + faces), PDFKit, sips |
| `bin/prep-preview <file.html or URL> [--mobile]` | checking a page Claude built: fonts per role, links, broken images, overflow, console errors | WebKit |
| `bin/prep-video <video> [--range 4-7]` | footage to edit, or a motion-graphics render to check: shots, silent gaps, loudness, transcript, one timestamped contact sheet (+ a close-up sheet of a time range) | ffmpeg, optional whisper-cpp |

Outputs go beside the input: `name.prep/` (summary.md, overview.jpg, detail.jpg, text.txt) , `name.preview/` (summary.md, desktop.jpg, mobile.jpg, report.json) or `name.vprep/` (summary.md, sheet.jpg, range.jpg, scenes.tsv, silences.tsv, transcript.txt).

Video needs `brew install ffmpeg`. Transcripts (optional): `brew install whisper-cpp`, then download a model once:
`mkdir -p ~/.claude/token-saver/models && curl -L -o ~/.claude/token-saver/models/ggml-base.en.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin`

The mod part (`hooks/register.ts`) adds a short "token rules" section to Claude's instructions and, the first time Claude goes to Read a raw PDF or a >300 KB image, sends back the prep command instead (a second Read goes through).

Install: `bash install.sh` (macOS, needs Xcode Command Line Tools). Remove: delete `~/.claude/token-saver` and its `CLAUDE_CODE_PLUGIN_DIRS` entry in `~/.claude/settings.json`.
