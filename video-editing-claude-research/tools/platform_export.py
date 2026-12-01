#!/usr/bin/env python3
"""Master + export one finished edit for each social platform, then QC every file.

    platform_export.py <final.mp4> [--platforms reels,tiktok,shorts,fb,linkedin45,linkedin11]
                       [--out-dir DIR] [--lufs -14] [--tp -1] [--fps keep|30|60]
                       [--crop center|top|blur]

What it does for each platform:
  1. Two-pass EBU R128 loudness normalisation (ffmpeg loudnorm) to -14 LUFS / -1 dBTP
     (measured on the source once, applied in every export).
  2. Scales / pads / crops to the platform's frame (9:16, 4:5 or 1:1). For 4:5 and 1:1 from a
     9:16 master, "center" crops, "top" keeps the upper part (faces), "blur" letterboxes on a
     blurred copy so nothing is cut off.
  3. Encodes H.264 High (yuv420p, +faststart), AAC 48 kHz. Never upscales below 1080 wide.
  4. Runs QC (resolution, fps, duration, codecs, integrated loudness, true peak) and writes
     <out-dir>/qc_report.json.

Specs used here are the common 2026 recommendations from secondary guides; confirm limits on
each platform's own help page before relying on them (see PLATFORM_SPECS in the docs).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PLATFORMS = {
    # name: (width, height, max_seconds_hint, video_bitrate, note)
    "reels":      (1080, 1920, 180, "16M", "Instagram Reels: 9:16; >3 min is not recommended to new audiences"),
    "tiktok":     (1080, 1920, 600, "16M", "TikTok: 9:16; keep captions out of the bottom ~20% / right rail UI"),
    "shorts":     (1080, 1920, 180, "16M", "YouTube Shorts: <=3 min and vertical/square to be classified as a Short"),
    "fb":         (1080, 1920, 90,  "16M", "Facebook Reels: 9:16; long Reels may not be shown as Reels everywhere"),
    "linkedin45": (1080, 1350, 600, "12M", "LinkedIn feed: 4:5 avoids the feed crop of 9:16"),
    "linkedin11": (1080, 1080, 600, "10M", "LinkedIn/X square fallback"),
}


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path: Path) -> dict:
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate:format=duration,bit_rate",
               "-of", "json", str(path)])
    return json.loads(out.stdout)


def measure_loudness(path: Path, lufs: float, tp: float) -> dict:
    out = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
               f"loudnorm=I={lufs}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"])
    block = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", out.stderr, re.S)
    if not block:
        sys.exit("loudnorm measurement failed:\n" + out.stderr[-2000:])
    return json.loads(block[-1])


def ebur128(path: Path) -> dict:
    out = run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(path),
               "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = out.stderr[out.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    p = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    return {"integrated_lufs": float(i.group(1)) if i else None,
            "true_peak_dbfs": float(p.group(1)) if p else None}


def video_filter(w: int, h: int, src_w: int, src_h: int, mode: str, fps: str) -> str:
    fr = "" if fps == "keep" else f",fps={fps}"
    src_ratio, dst_ratio = src_w / src_h, w / h
    if abs(src_ratio - dst_ratio) < 0.01:
        return f"scale={w}:{h}:flags=lanczos,setsar=1{fr}"
    if mode == "blur":
        return (f"split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
                f"boxblur=30:2,eq=brightness=-0.08[bg];[b]scale={w}:{h}:force_original_aspect_ratio=decrease"
                f"[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1{fr}")
    y = "0" if mode == "top" else "(ih-oh)/2"
    if mode == "top":
        y = "ih*0.08"  # keep a little headroom above the face
    return (f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={w}:{h}:(iw-ow)/2:{y},setsar=1{fr}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("master", type=Path)
    ap.add_argument("--platforms", default="reels,tiktok,shorts,fb,linkedin45")
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--fps", default="keep", help="keep|30|60")
    ap.add_argument("--crop", default=None, choices=["center", "top", "blur"],
                    help="default: top for 4:5 (keeps lower-third captions), blur for 1:1 (crop would cut captions)")
    ap.add_argument("--crf", type=int, default=16)
    args = ap.parse_args()

    src = args.master.resolve()
    out_dir = (args.out_dir or src.parent / "exports").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    info = probe(src)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    duration = float(info["format"]["duration"])

    m = measure_loudness(src, args.lufs, args.tp) if has_audio else None
    af = None
    if m:
        af = (f"loudnorm=I={args.lufs}:TP={args.tp}:LRA=11:measured_I={m['input_i']}:"
              f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
              f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
              f"aresample=48000")
        print(f"source loudness: {m['input_i']} LUFS, true peak {m['input_tp']} dBTP")

    report = {"master": str(src), "duration_s": duration, "exports": []}
    for name in [p.strip() for p in args.platforms.split(",") if p.strip()]:
        if name not in PLATFORMS:
            sys.exit(f"unknown platform {name}; choose from {', '.join(PLATFORMS)}")
        w, h, max_s, vbr, note = PLATFORMS[name]
        out = out_dir / f"{src.stem}_{name}_{w}x{h}.mp4"
        crop = args.crop or ("blur" if w == h else "top")
        vf = video_filter(w, h, int(v["width"]), int(v["height"]), crop, args.fps)
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src)]
        cmd += ["-filter_complex" if "split" in vf else "-vf", vf]
        cmd += ["-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", str(args.crf),
                "-maxrate", vbr, "-bufsize", "32M", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
        if af:
            cmd += ["-af", af, "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
        cmd += [str(out)]
        r = run(cmd)
        if r.returncode:
            print(f"[{name}] FAILED\n{r.stderr[-1500:]}")
            report["exports"].append({"platform": name, "ok": False, "error": r.stderr[-500:]})
            continue
        q = probe(out)
        qv = next(s for s in q["streams"] if s["codec_type"] == "video")
        loud = ebur128(out) if af else {}
        checks = {
            "resolution": (int(qv["width"]), int(qv["height"])) == (w, h),
            "h264_yuv420p": qv["codec_name"] == "h264" and qv.get("pix_fmt") == "yuv420p",
            "duration_within_hint": duration <= max_s,
            "loudness_within_1LU": (loud.get("integrated_lufs") is not None
                                    and abs(loud["integrated_lufs"] - args.lufs) <= 1.0) if af else None,
            "peak_below_0dBFS": (loud.get("true_peak_dbfs") is not None and loud["true_peak_dbfs"] < 0) if af else None,
        }
        entry = {"platform": name, "file": str(out), "fps": qv["r_frame_rate"],
                 "size_mb": round(out.stat().st_size / 1e6, 2), **loud, "checks": checks, "note": note,
                 "ok": all(c is not False for c in checks.values())}
        report["exports"].append(entry)
        flag = "OK " if entry["ok"] else "CHECK"
        print(f"[{flag}] {name:10s} {w}x{h} {qv['r_frame_rate']:>6} fps  "
              f"{loud.get('integrated_lufs')} LUFS  peak {loud.get('true_peak_dbfs')} dBFS  {entry['size_mb']} MB")
    (out_dir / "qc_report.json").write_text(json.dumps(report, indent=1))
    print(f"report: {out_dir / 'qc_report.json'}")
    sys.exit(0 if all(e.get("ok") for e in report["exports"]) else 1)


if __name__ == "__main__":
    main()
