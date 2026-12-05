# Dependency map

```mermaid
graph LR
    S[settings.json<br/>env.CLAUDE_CODE_PLUGIN_DIRS] --> M[.claude-plugin/plugin.json]
    M --> HJ[hooks/hooks.json] --> RT[hooks/register.ts]
    RT -. names commands .-> PD[bin/prep-design]
    RT -. names commands .-> PP[bin/prep-preview]
    RT -. names commands .-> PV[bin/prep-video]
    S2[settings.json hooks<br/>SessionStart + PreToolUse Read] --> CH[classic-hooks/token_saver_hooks.py]
    CH -. names commands .-> PD
    CH -. names commands .-> PP
    CH -. names commands .-> PV
    PD --> IK[bin/_imgkit.py]
    PP --> IK
    PV --> IK
    PP --> PR[bin/page_report.js]
    PP --> SN[bin/_snap_playwright.mjs] --> PWT[(node + playwright<br/>+ Chromium)]
    PP --> TSS[swift/build/tssnap<br/>macOS] --> PR
    SN --> PR
    IK --> TSV[swift/build/tsvision<br/>macOS]
    IK --> WO[bin/winocr.ps1<br/>Windows]
    IK --> EXT[(sips macOS / ffmpeg+ffprobe<br/>tesseract, pdftoppm, pdftotext)]
    PV --> FF[(ffmpeg, ffprobe)]
    PV --> WH[(whisper-cli + models/*.bin<br/>or openai-whisper)]
    INS[install.sh / install.ps1] --> S
    INS --> S2
    INS --> TSV
    INS --> TSS
```

Required vs optional per platform:

| Dependency | macOS | Windows | Linux |
|---|---|---|---|
| Claude Code with the mod engine (TS hooks modules) | required for `register.ts` | same (else classic hooks) | same |
| Python 3.8+ | required (system `/usr/bin/python3`) | **required** | required |
| Xcode Command Line Tools (`swiftc`) | required for tsvision/tssnap | n/a | n/a |
| ffmpeg + ffprobe | prep-video only | **required for prep-design and prep-video** (image conversion) | required |
| OCR | built in (Vision) | Windows OCR (built in) or tesseract | tesseract |
| Poppler (pdftoppm, pdftotext) | not needed (PDFKit) | required for PDFs | required for PDFs |
| Node.js + Playwright Chromium | not needed (WebKit) | required for prep-preview | required for prep-preview |
| whisper-cpp / openai-whisper | optional | optional | optional |
| Face/person detection | built in (Vision) | **not available** (section omitted from summary) | not available |
