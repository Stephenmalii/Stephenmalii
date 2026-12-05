#!/usr/bin/env python3
"""Inventory this machine against the source video-editing environment specification.

Standard library only. Works on Windows (PowerShell / Git Bash), macOS and Linux.
  python check_environment.py            # table + exit code 0 when every REQUIRED item passes
  python check_environment.py --json     # machine-readable report
Reads nothing secret: environment variables are reported as set/unset only, never by value.
"""
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
IS_WIN = os.name == "nt"

# name -> (required?, why)
FFMPEG_ENCODERS = ["libx264", "libx265", "libvpx-vp9", "aac", "libmp3lame", "libopus", "prores_ks"]
FFMPEG_FILTERS = ["subtitles", "ass", "drawtext", "loudnorm", "sidechaincompress", "silencedetect", "afftdn",
                  "zscale", "amix", "adelay", "atempo", "alphamerge", "ebur128"]


def run(cmd, timeout=60):
    exe = shutil.which(cmd[0])
    if not exe:
        return None
    try:
        r = subprocess.run([exe] + cmd[1:], capture_output=True, text=True, timeout=timeout,
                           stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:  # noqa: BLE001
        return f"ERROR {e}"


def first(pattern, text, default="?"):
    m = re.search(pattern, text or "")
    return m.group(1) if m else default


def ver_tuple(s):
    return tuple(int(x) for x in re.findall(r"\d+", s)[:3]) or (0,)


results = []


def add(component, required, found, version, ok, note=""):
    results.append({"component": component, "required": required, "found": found, "version": version,
                    "status": "PASS" if ok else ("FAIL" if required else "MISSING (optional)"), "note": note})


def main():
    as_json = "--json" in sys.argv
    info = {"os": platform.system(), "release": platform.release(), "version": platform.version(),
            "machine": platform.machine(), "python": sys.version.split()[0], "cpus": os.cpu_count(),
            "home": str(HOME)}
    try:
        total, used, free = shutil.disk_usage(str(HOME))
        info["disk_free_gb"] = round(free / 1e9, 1)
    except OSError:
        info["disk_free_gb"] = None

    # --- core tools
    out = run(["ffmpeg", "-version"])
    v = first(r"ffmpeg version (\S+)", out, "")
    add("ffmpeg", True, bool(out), v, bool(out), "video/audio engine for every skill")
    if out:
        enc = run(["ffmpeg", "-hide_banner", "-encoders"]) or ""
        flt = run(["ffmpeg", "-hide_banner", "-filters"]) or ""
        miss_e = [e for e in FFMPEG_ENCODERS if not re.search(rf"\s{re.escape(e)}\s", enc)]
        miss_f = [f for f in FFMPEG_FILTERS if not re.search(rf"\s{re.escape(f)}\s", flt)]
        add("ffmpeg encoders", True, True, ",".join(sorted(set(FFMPEG_ENCODERS) - set(miss_e))), not miss_e,
            "missing: " + ",".join(miss_e) if miss_e else "")
        add("ffmpeg filters", True, True, f"{len(FFMPEG_FILTERS) - len(miss_f)}/{len(FFMPEG_FILTERS)}", not miss_f,
            "missing: " + ",".join(miss_f) if miss_f else "")
    out = run(["ffprobe", "-version"])
    add("ffprobe", True, bool(out), first(r"ffprobe version (\S+)", out, ""), bool(out))

    out = run(["node", "-v"])
    v = (out or "").strip()
    add("node (>=22)", True, bool(out), v, bool(out) and ver_tuple(v) >= (22,), "Remotion + HyperFrames runtime")
    out = run(["npm", "-v"])  # shutil.which resolves npm.cmd on Windows via PATHEXT
    add("npm", True, bool(out), (out or "").strip(), bool(out))

    pv = sys.version_info
    add("python (>=3.10)", True, True, platform.python_version(), pv >= (3, 10),
        "running interpreter: " + sys.executable)
    if IS_WIN and "WindowsApps" in sys.executable:
        results[-1]["note"] += " (Microsoft Store stub path: install python.org / winget Python instead)"
    if IS_WIN and platform.machine().lower() in ("arm64", "aarch64"):
        results[-1]["note"] += " ARM64: use x64 Python for faster-whisper"

    out = run(["git", "--version"])
    add("git", True, bool(out), first(r"git version (\S+)", out, ""), bool(out), "clones upstream skill toolkits")
    out = run(["claude", "--version"])
    add("claude (Claude Code CLI)", False, bool(out), (out or "").strip().splitlines()[0] if out else "", bool(out),
        "needed for 'claude mcp add earshot'")

    # --- python tools (any interpreter on PATH or common venvs)
    for name, exe, req, why in [
        ("edge-tts", "edge-tts", False, "vox-animation narration (Microsoft neural voices, free, online)"),
        ("yt-dlp", "yt-dlp", False, "watch-video / shortform-video-clipper downloads"),
        ("earshot CLI", "earshot", False, "procedural SFX + listening (audio-tools-installer)"),
    ]:
        out = run([exe, "--version"])
        add(name, req, bool(out), (out or "").strip().splitlines()[-1][:40] if out else "", bool(out), why)

    # --- directories / installed skill payloads
    skills_root = HOME / ".claude" / "skills"
    found_skills = {p.parent.name for p in skills_root.rglob("SKILL.md")} if skills_root.exists() else set()
    for s, req in [("remotion-motion-graphics", True), ("video-edit", True), ("vox-animation", True),
                   ("logo-animation", True), ("brag", False), ("broll-auto-editor", False),
                   ("shortform-video-clipper", False), ("watch-video", False),
                   ("earshot", False), ("real-sound", False), ("real-sfx", False), ("openverse-audio", False)]:
        add(f"skill: {s}", req, s in found_skills, "", s in found_skills,
            "" if s in found_skills else "not in ~/.claude/skills (may be served from claude.ai account instead)")
    for d, why in [(HOME / "ai-audio-tools" / "earshot" / ".venv", "earshot venv"),
                   (HOME / "sfx-library" / "starter", "99-file CC0 starter SFX library"),
                   (skills_root / "video-edit" / "scripts" / "setup.py", "video-edit toolkit scripts")]:
        add(f"path: {d}", False, d.exists(), "", d.exists(), why)

    # --- credentials: presence only
    for k in ["OPENVERSE_TOKEN", "GEMINI_API_KEY", "APIFY_TOKEN"]:
        add(f"env {k}", False, k in os.environ, "set" if k in os.environ else "unset", True, "optional, never printed")

    report = {"machine": info, "results": results,
              "ready": all(r["status"] == "PASS" for r in results if r["required"])}
    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print("Machine: " + ", ".join(f"{k}={v}" for k, v in info.items()))
        w = max(len(r["component"]) for r in results)
        for r in results:
            print(f"{r['status']:<19} {r['component']:<{w}}  {r['version']:<28} {r['note']}")
        print("\nREADY" if report["ready"] else "\nNOT READY (fix the FAIL lines)")
    sys.exit(0 if report["ready"] else 1)


if __name__ == "__main__":
    main()
