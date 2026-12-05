# Windows installation guide (for a person)

The easiest route is to let Claude Code on the laptop do it: open Claude Code there and paste the whole of
**`WINDOWS_INSTALLATION_PROMPT.md`**. It checks your machine, asks before installing anything, installs, tests and
writes a report. The manual route is below.

## Manual route (about 15 minutes)

**1. Get the package onto the laptop.** In PowerShell (normal, not admin):
```powershell
git clone -b claude/relaxed-wright-8rgrln https://github.com/Stephenmalii/Stephenmalii.git $HOME\ts-migration
cd $HOME\ts-migration\CLAUDE_CODE_TOKEN_MANAGEMENT_MIGRATION\05_INSTALLATION\token-saver
```
(Or download the repository as a ZIP from GitHub and unzip it.)

**2. Check Python.** `python --version` must print 3.8 or newer. If it opens the Microsoft Store or fails:
```powershell
winget install -e --id Python.Python.3.12
```
then close and reopen PowerShell.

**3. Preview, then install.**
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -DryRun
```
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1 -InstallDeps
```
`-InstallDeps` installs ffmpeg, Poppler, Tesseract (only if needed), Node.js and Playwright's Chromium with winget/npm.
Leave it off to install them yourself. Afterwards **open a new PowerShell** and run `install.ps1` once more with no
switches: every tool should say `found`, and the self-test should say `Windows OCR OK`.

**4. Check the mod.**
```powershell
claude plugin validate $HOME\.claude\token-saver
```
```powershell
claude plugin test $HOME\.claude\token-saver
```
Expect "Validation passed" and "4 pass". If `claude plugin` doesn't exist in your version, use the fallback:
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File $HOME\.claude\token-saver\install.ps1 -Mode Classic
```
and remove the mod registration with `uninstall.ps1` first, so that only one of the two is active.

**5. Use it.** Quit and restart Claude Code (CLI, desktop app or VS Code). Give Claude **file paths**, for example
`C:\Users\you\Downloads\design.png`. Don't paste images into the chat, because pasted images skip the prep step.

## Uninstall
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File $HOME\.claude\token-saver\uninstall.ps1 -RemoveFolder
```
Or restore `settings.json.bak-token-saver-<time>` from `%USERPROFILE%\.claude`.
