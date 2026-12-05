<#
token-saver uninstaller for Windows. Removes ONLY what install.ps1 added:
the token-saver entry in env.CLAUDE_CODE_PLUGIN_DIRS, the two classic hooks that call
token_saver_hooks.py, and (with -RemoveFolder) %USERPROFILE%\.claude\token-saver.
env.PYTHONUTF8 is left in place (harmless); remove it by hand if you want.
  powershell -NoProfile -ExecutionPolicy Bypass -File uninstall.ps1 [-RemoveFolder]
#>
param([switch]$RemoveFolder)
$ErrorActionPreference = 'Stop'
$ClaudeDir = Join-Path $env:USERPROFILE '.claude'
$Dest = Join-Path $ClaudeDir 'token-saver'
$Settings = Join-Path $ClaudeDir 'settings.json'
$py = 'python'; if (-not (Get-Command python -ErrorAction SilentlyContinue)) { $py = 'py' }
if (Test-Path $Settings) {
    Copy-Item $Settings "$Settings.bak-token-saver-uninstall-$(Get-Date -Format yyyyMMdd-HHmmss)"
    $code = @'
import json, os, sys
path, dest = sys.argv[1], sys.argv[2]
s = json.load(open(path, encoding="utf-8-sig"))
env = s.get("env", {})
if "CLAUDE_CODE_PLUGIN_DIRS" in env:
    keep = [d for d in env["CLAUDE_CODE_PLUGIN_DIRS"].split(";") if d and os.path.normcase(os.path.normpath(d)) != os.path.normcase(os.path.normpath(dest))]
    if keep: env["CLAUDE_CODE_PLUGIN_DIRS"] = ";".join(keep)
    else: env.pop("CLAUDE_CODE_PLUGIN_DIRS")
for ev, groups in list(s.get("hooks", {}).items()):
    for g in groups:
        g["hooks"] = [h for h in g.get("hooks", []) if "token_saver_hooks.py" not in h.get("command", "")]
    s["hooks"][ev] = [g for g in groups if g.get("hooks")]
    if not s["hooks"][ev]: s["hooks"].pop(ev)
if "hooks" in s and not s["hooks"]: s.pop("hooks")
open(path, "w", encoding="utf-8").write(json.dumps(s, indent=2, ensure_ascii=False) + "\n")
print("settings.json cleaned")
'@
    $tmp = Join-Path $env:TEMP 'token-saver-uninstall.py'
    Set-Content -Path $tmp -Value $code -Encoding UTF8
    & $py $tmp $Settings $Dest
    Remove-Item $tmp -ErrorAction SilentlyContinue
}
if ($RemoveFolder -and (Test-Path $Dest)) { Remove-Item -Recurse -Force $Dest; Write-Host "removed $Dest" }
Write-Host 'Done. Start a new Claude Code session.'
