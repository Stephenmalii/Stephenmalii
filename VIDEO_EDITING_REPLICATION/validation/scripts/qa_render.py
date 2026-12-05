#!/usr/bin/env python3
"""Master and verify a rendered video: loudness-normalise the audio, probe the streams, measure loudness and
silence, and build a contact sheet of frames to LOOK at (the remotion skill's mandatory verification step).

  python qa_render.py <raw.mp4> <final.mp4> [--lufs -14] [--times 0.4,1.8,3.2,5.5,8.5,11,12.8,13.9]

Writes <final>.qa.json and <final>.sheet.png next to the final file. Exit 1 when a hard check fails.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def t(name):
    p = shutil.which(name)
    if not p:
        sys.exit(f"{name} not found")
    return p


def run(args):
    return subprocess.run(args, capture_output=True, text=True, stdin=subprocess.DEVNULL, encoding="utf-8",
                          errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("final")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--times", default="0.4,1.8,3.2,5.5,8.5,11,12.8,13.9")
    a = ap.parse_args()
    FF, FP = t("ffmpeg"), t("ffprobe")
    final = Path(a.final)
    r = run([FF, "-v", "error", "-y", "-i", a.raw, "-c:v", "copy", "-af", f"loudnorm=I={a.lufs}:TP=-1.5:LRA=11",
             "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(final)])
    if r.returncode:
        sys.exit("mastering failed: " + r.stderr[-400:])

    probe = json.loads(run([FP, "-v", "error", "-show_entries",
                            "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,pix_fmt:format=duration,size",
                            "-of", "json", str(final)]).stdout)
    v = next((s for s in probe["streams"] if s["codec_type"] == "video"), {})
    au = next((s for s in probe["streams"] if s["codec_type"] == "audio"), {})
    ebu = run([FF, "-hide_banner", "-i", str(final), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    summary = ebu[ebu.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1)) if "I:" in summary else None
    peak = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    sil = run([FF, "-hide_banner", "-i", str(final), "-af", "silencedetect=n=-45dB:d=0.5", "-f", "null", "-"]).stderr
    silences = re.findall(r"silence_start: (-?[\d.]+)", sil)

    shots = []
    for i, ts in enumerate(a.times.split(",")):
        p = final.with_name(f"{final.stem}.f{i}.png")
        run([FF, "-v", "error", "-y", "-ss", ts, "-i", str(final), "-frames:v", "1", "-vf", "scale=480:-2", str(p)])
        if p.exists():
            shots.append(p)
    sheet = final.with_name(f"{final.stem}.sheet.png")
    if shots:
        n = len(shots)
        cols = 4 if n >= 4 else n
        rows = -(-n // cols)
        ins = [x for p in shots for x in ("-i", str(p))]
        grid = "|".join(f"{(i % cols) * 480}_{(i // cols) * 270}" for i in range(n))
        run([FF, "-v", "error", "-y", *ins, "-filter_complex",
             f"{''.join(f'[{i}]' for i in range(n))}xstack=inputs={n}:layout={grid}:fill=black", str(sheet)])
        for p in shots:
            p.unlink()

    checks = {
        "video_h264": v.get("codec_name") == "h264",
        "video_1080p": (v.get("width"), v.get("height")) in ((1920, 1080), (1080, 1920)),
        "video_30fps": v.get("r_frame_rate") == "30/1",
        "yuv420p": v.get("pix_fmt") == "yuv420p",
        "audio_aac_48k_stereo": au.get("codec_name") == "aac" and au.get("sample_rate") == "48000" and au.get("channels") == 2,
        "loudness_within_2LU": lufs is not None and abs(lufs - a.lufs) <= 2.0,
        "no_silence_gaps_over_0.5s": not silences,
        "contact_sheet": sheet.exists(),
    }
    report = {"file": str(final), "duration_s": float(probe["format"]["duration"]), "size_bytes": int(probe["format"]["size"]),
              "video": v, "audio": au, "integrated_lufs": lufs, "true_peak_dbfs": peak.group(1) if peak else None,
              "silence_starts": silences, "checks": checks, "sheet": str(sheet)}
    final.with_name(f"{final.stem}.qa.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    for k, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {k}")
    print(f"duration {report['duration_s']:.2f}s  loudness {lufs} LUFS  peak {report['true_peak_dbfs']} dBFS")
    print(f"contact sheet: {sheet}  <- open it and LOOK at every frame before delivering")
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
