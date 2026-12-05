<#
token-saver installer for Windows 10/11 (port of the original macOS install.sh).

  powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 [-Mode Mod|Classic] [-InstallDeps] [-DryRun]

  -Mode Mod      (default) register the folder in CLAUDE_CODE_PLUGIN_DIRS, like install.sh did.
  -Mode Classic  for Claude Code builds that cannot load the TypeScript hooks module: add two
                 ordinary settings.json hooks (SessionStart + PreToolUse/Read) instead.
  -InstallDeps   also install missing tools with winget/npm (ffmpeg, tesseract, poppler,
                 Playwright Chromium). Without it the installer only reports what is missing.
  -DryRun        show what would change, change nothing.

What it does (nothing is downloaded unless -InstallDeps; nothing is uploaded):
  1. copies this folder to %USERPROFILE%\.claude\token-saver (keeps an existing node_modules)
  2. backs up %USERPROFILE%\.claude\settings.json to settings.json.bak-token-saver-<time>
  3. merges ONE entry into settings.json (Mod: env.CLAUDE_CODE_PLUGIN_DIRS + env.PYTHONUTF8=1;
     Classic: two hooks + env.PYTHONUTF8=1). Every other setting is kept as it is.
  4. reports which optional tools are present and runs a small self-test.
Uninstall: uninstall.ps1, or delete the folder and restore the backup.
#>
param(
    [ValidateSet('Mod', 'Classic')][string]$Mode = 'Mod',
    [switch]$InstallDeps,
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { Write-Host 'This installer is for Windows. On macOS use install.sh.'; exit 1 }

$Src = Split-Path -Parent $MyInvocation.MyCommand.Path
$ClaudeDir = Join-Path $env:USERPROFILE '.claude'
$Dest = Join-Path $ClaudeDir 'token-saver'
$Settings = Join-Path $ClaudeDir 'settings.json'

function Step($m) { Write-Host "-> $m" -ForegroundColor Cyan }
function Have($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }

# --- Python (required) ---
$Py = $null
foreach ($c in @('python', 'py')) {
    if (Have $c) {
        $args0 = @(); if ($c -eq 'py') { $args0 = @('-3') }
        try { $v = & $c @args0 -c "import sys;print(sys.version_info[:2] >= (3,8))" 2>$null } catch { $v = '' }
        if ($v -match 'True') { $Py = @($c) + $args0; break }
    }
}
if (-not $Py) {
    Write-Host 'Python 3.8+ is required. Install it with:  winget install -e --id Python.Python.3.12' -ForegroundColor Yellow
    Write-Host '(Turn off the Microsoft Store "python" alias in Settings > Apps > Advanced app settings > App execution aliases if it opens the Store.)'
    exit 1
}
if ($Py[0] -ne 'python') {
    Write-Host 'Note: only "py" is on PATH. The token rules call "python"; add Python to PATH or create a python alias.' -ForegroundColor Yellow
}
$PyExe = $Py[0]; $PyArgs = @($Py | Select-Object -Skip 1)

# --- 1. copy ---
Step "copying to $Dest"
if (-not $DryRun) {
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    robocopy $Src $Dest /MIR /XD node_modules models build __pycache__ /XF '*.pyc' /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "robocopy failed ($LASTEXITCODE)" }
    $global:LASTEXITCODE = 0
}

# --- 2. backup + 3. merge settings (JSON edited with Python, which keeps everything else intact) ---
Step "registering in $Settings (Mode: $Mode)"
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
if ((Test-Path $Settings) -and -not $DryRun) { Copy-Item $Settings "$Settings.bak-token-saver-$stamp" }
$merge = @'
import json, os, sys
path, dest, mode, dry = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] == "1"
s = json.load(open(path, encoding="utf-8-sig")) if os.path.exists(path) and os.path.getsize(path) else {}
env = s.setdefault("env", {})
env.setdefault("PYTHONUTF8", "1")
fwd = dest.replace("\\", "/")
if mode == "Mod":
    dirs = [d for d in env.get("CLAUDE_CODE_PLUGIN_DIRS", "").split(";") if d]
    if not any(os.path.normcase(os.path.normpath(d)) == os.path.normcase(os.path.normpath(dest)) for d in dirs):
        dirs.append(dest)
    env["CLAUDE_CODE_PLUGIN_DIRS"] = ";".join(dirs)     # Windows path delimiter is ';'
else:
    hooks = s.setdefault("hooks", {})
    script = f'python "{fwd}/classic-hooks/token_saver_hooks.py"'
    def add(event, matcher, arg):
        groups = hooks.setdefault(event, [])
        c = f"{script} {arg}"
        if any(h.get("command") == c for g in groups for h in g.get("hooks", [])):
            return
        g = {"hooks": [{"type": "command", "command": c}]}
        if matcher is not None:
            g["matcher"] = matcher
        groups.append(g)
    add("SessionStart", None, "rules")
    add("PreToolUse", "Read", "nudge")
out = json.dumps(s, indent=2, ensure_ascii=False)
if dry:
    print(out)
else:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    open(path, "w", encoding="utf-8").write(out + "\n")
    print("settings.json updated")
'@
$tmpPy = Join-Path $env:TEMP "token-saver-merge-$stamp.py"
Set-Content -Path $tmpPy -Value $merge -Encoding UTF8
$dryFlag = '0'; if ($DryRun) { $dryFlag = '1' }
& $PyExe @PyArgs $tmpPy $Settings $Dest $Mode $dryFlag
Remove-Item $tmpPy -ErrorAction SilentlyContinue

# --- 4. optional tools ---
Step 'checking tools'
$tess = (Have 'tesseract') -or (Test-Path 'C:\Program Files\Tesseract-OCR\tesseract.exe')
$report = [ordered]@{
    'ffmpeg + ffprobe (needed: images on Windows, prep-video)' = (Have 'ffmpeg') -and (Have 'ffprobe')
    'tesseract (OCR fallback)'                                   = $tess
    'pdftoppm/pdftotext (Poppler, needed for PDFs)'              = (Have 'pdftoppm')
    'node (needed for prep-preview)'                             = (Have 'node')
    'Playwright in token-saver folder (prep-preview)'            = (Test-Path (Join-Path $Dest 'node_modules\playwright'))
}
$report.GetEnumerator() | ForEach-Object { Write-Host ("   {0,-58} {1}" -f $_.Key, $(if ($_.Value) { 'found' } else { 'MISSING' })) }

if ($InstallDeps -and -not $DryRun) {
    Step 'installing missing tools (winget/npm)'
    if (-not ($report.Values -contains $false)) { Write-Host '   nothing to install' }
    if (-not ((Have 'ffmpeg') -and (Have 'ffprobe'))) { winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements }
    if (-not $tess) { winget install -e --id UB-Mannheim.TesseractOCR --accept-source-agreements --accept-package-agreements }
    if (-not (Have 'pdftoppm')) { winget install -e --id oschwartz10612.Poppler --accept-source-agreements --accept-package-agreements }
    if (-not (Have 'node')) { winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements }
    if ((Have 'npm') -and -not (Test-Path (Join-Path $Dest 'node_modules\playwright'))) {
        Push-Location $Dest
        npm install --no-save --no-fund --no-audit playwright
        npx playwright install chromium
        Pop-Location
    }
    Write-Host '   Open a NEW terminal so PATH changes from winget take effect, then re-run with no switches to re-check.' -ForegroundColor Yellow
} elseif ($report.Values -contains $false) {
    Write-Host '   Re-run with -InstallDeps to install the missing tools, or install them yourself (see README).' -ForegroundColor Yellow
}

# --- self-test (Windows OCR) ---
if (-not $DryRun -and (Have 'ffmpeg')) {
    Step 'self-test: Windows OCR'
    $png = Join-Path $env:TEMP "token-saver-selftest-$stamp.png"
    $font = 'C\:/Windows/Fonts/arial.ttf'
    ffmpeg -loglevel error -y -f lavfi -i 'color=c=white:s=900x200' -vf "drawtext=fontfile='$font':text='Token saver works':fontsize=64:x=40:y=60:fontcolor=black" -frames:v 1 $png 2>$null
    if (Test-Path $png) {
        $o = powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Dest 'bin\winocr.ps1') $png 2>&1
        if ("$o" -match 'Token') { Write-Host '   Windows OCR OK' } else { Write-Host "   Windows OCR did not read the test image ($o); tesseract will be used if installed." -ForegroundColor Yellow }
        Remove-Item $png -ErrorAction SilentlyContinue
    }
}

Write-Host ''
Write-Host 'Done. Start a NEW Claude Code session; the token rules and the Read nudge load automatically.' -ForegroundColor Green
Write-Host "Backup of your settings: $Settings.bak-token-saver-$stamp"
Write-Host 'Uninstall: powershell -ExecutionPolicy Bypass -File "%USERPROFILE%\.claude\token-saver\uninstall.ps1"'
