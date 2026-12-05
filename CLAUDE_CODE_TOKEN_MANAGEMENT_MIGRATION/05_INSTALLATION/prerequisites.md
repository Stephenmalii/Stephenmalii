# Prerequisites (Windows 10/11)

| Need | Required for | Install (winget ID) | Check |
|---|---|---|---|
| Claude Code (native) | everything | `irm https://claude.ai/install.ps1 \| iex` | `claude --version` |
| Claude Code with `claude plugin validate/test` (mod engine) | loading `hooks/register.ts` | update Claude Code | `claude plugin test --help` (else use `-Mode Classic`) |
| Python 3.8+ as `python` | all three prep scripts, installers, classic hooks | `Python.Python.3.12` | `python --version` |
| ffmpeg + ffprobe | prep-design (image conversion) and prep-video | `Gyan.FFmpeg` | `ffmpeg -version` |
| OCR language (Windows built-in) | text in prep-design (preferred) | Settings → Time & language → Language → your language → Optical character recognition | `winocr.ps1` self-test in install.ps1 |
| Tesseract | OCR fallback if Windows OCR unavailable | `UB-Mannheim.TesseractOCR` | `& 'C:\Program Files\Tesseract-OCR\tesseract.exe' --version` |
| Poppler (pdftoppm, pdftotext) | PDFs in prep-design | `oschwartz10612.Poppler` | `pdftoppm -v` |
| Node.js LTS | prep-preview | `OpenJS.NodeJS.LTS` | `node --version` |
| Playwright + Chromium, inside `%USERPROFILE%\.claude\token-saver` | prep-preview | `npm install playwright` then `npx playwright install chromium` | `Test-Path $HOME\.claude\token-saver\node_modules\playwright` |
| Windows PowerShell 5.1 (`powershell.exe`) | install scripts, Windows OCR | built into Windows | `powershell -c '$PSVersionTable.PSVersion'` |
| Git for Windows | optional (gives Claude a Bash tool; not needed by token-saver) | `Git.Git` | `git --version` |
| whisper-cpp + model | optional: video transcripts | whisper.cpp Windows release; model `ggml-base.en.bin` into `token-saver\models\` | `whisper-cli --help` |

Disk: ~300 MB for Playwright's Chromium, ~150 MB for ffmpeg, ~140 MB per whisper model. No admin rights needed except
where winget asks for elevation. Not needed: WSL, Xcode, Swift.
