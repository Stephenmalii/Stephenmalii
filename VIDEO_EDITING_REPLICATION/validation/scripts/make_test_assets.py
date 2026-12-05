#!/usr/bin/env python3
"""Create the inputs for the validation composition in <project>/public/.

  python make_test_assets.py <remotion-replica dir> [--sfx-lib DIR] [--tts auto|edge|kokoro|none]

  footage.mp4   10 s synthetic 1080p30 clip with its own audio track (stands in for camera footage;
                pass --footage FILE to use a real clip instead)
  music.wav     16 s detuned-sine pad bed, 48 kHz stereo (the remotion skill's documented fallback
                when no music asset exists)
  whoosh/hit/riser/click.mp3   copied from the CC0 starter library (~/sfx-library/starter by default)
  vo1.wav, vo2.wav             narration: edge-tts (vox-animation's engine, needs internet) or
                               HyperFrames' local Kokoro TTS (brag's engine). auto tries edge first.
Standard library only; every tool is called with an argument list (no shell), so paths with spaces work.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

LINES = ["This video was assembled automatically, from footage to final mix.",
         "Motion graphics, music, and sound effects, all in sync."]
SFX = {"whoosh": ("whoosh", "Fast_Swoosh"), "hit": ("hit", "Corporate_Rise-and-Hit"),
       "riser": ("riser", "Bright_riser"), "click": ("click", "mouse_clicks")}


def tool(name):
    p = shutil.which(name)
    if not p:
        sys.exit(f"{name} not found on PATH")
    return p


def ff(*args):
    subprocess.run([tool("ffmpeg"), "-v", "error", "-y", *args], check=True, stdin=subprocess.DEVNULL)


def dur(f):
    out = subprocess.run([tool("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(f)], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip()
    return float(out or 0)


def tts_edge(text, out_mp3):
    exe = shutil.which("edge-tts")
    cmd = [exe] if exe else [sys.executable, "-m", "edge_tts"]
    r = subprocess.run(cmd + ["--voice", "en-US-ChristopherNeural", "--text", text, "--write-media", str(out_mp3)],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    ok = r.returncode == 0 and out_mp3.exists() and out_mp3.stat().st_size > 1000
    if not ok and out_mp3.exists():
        out_mp3.unlink()  # a failed run leaves an empty file behind
    return ok


def tts_kokoro(text, out_wav):
    npx = shutil.which("npx")
    if not npx:
        return False
    r = subprocess.run([npx, "--yes", "hyperframes@0.8.34", "tts", text, "--voice", "af_heart", "--output",
                        str(out_wav)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return r.returncode == 0 and out_wav.exists() and out_wav.stat().st_size > 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--sfx-lib", default=str(Path.home() / "sfx-library" / "starter"))
    ap.add_argument("--footage")
    ap.add_argument("--tts", default="auto", choices=["auto", "edge", "kokoro", "none"])
    a = ap.parse_args()
    pub = Path(a.project) / "public"
    pub.mkdir(parents=True, exist_ok=True)

    if a.footage:
        ff("-i", a.footage, "-t", "10", "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30",
           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", str(pub / "footage.mp4"))
    else:
        ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30,hue=s=0.6", "-f", "lavfi", "-i", "sine=f=220:d=10",
           "-t", "10", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", str(pub / "footage.mp4"))
    pad = ("0.12*sin(2*PI*130.81*t)+0.10*sin(2*PI*164.81*t*1.002)+0.10*sin(2*PI*196*t*0.998)"
           "+0.08*sin(2*PI*246.94*t)+0.05*sin(2*PI*65.4*t)*(0.6+0.4*sin(2*PI*2*t))")
    ff("-f", "lavfi", "-i", f"aevalsrc={pad}:s=48000:d=16", "-af", "lowpass=f=1800,aecho=0.6:0.5:120:0.3",
       "-ac", "2", str(pub / "music.wav"))

    lib = Path(a.sfx_lib).expanduser()
    for out_name, (folder, stem) in SFX.items():
        cands = sorted((lib / folder).glob(f"{stem}*.mp3")) or sorted((lib / folder).glob("*.mp3"))
        if cands:
            shutil.copyfile(cands[0], pub / f"{out_name}.mp3")
        else:  # no library: synthesize a stand-in so the render never ships silent
            synth = {"whoosh": "anoisesrc=d=1.2:c=pink,afade=t=in:d=0.5,afade=t=out:st=0.6:d=0.6,highpass=f=300",
                     "hit": "sine=f=55:d=1.5,afade=t=out:st=0.05:d=1.4", "riser": "anoisesrc=d=2:c=white,afade=t=in:d=1.9,bandpass=f=2000",
                     "click": "anoisesrc=d=0.03:c=white,highpass=f=2000"}[out_name]
            ff("-f", "lavfi", "-i", synth, "-ac", "2", "-ar", "48000", str(pub / f"{out_name}.mp3"))
            print(f"WARN {out_name}: no file in {lib / folder}, synthesized a stand-in")

    engine = "none"
    for i, line in enumerate(LINES, 1):
        wav = pub / f"vo{i}.wav"
        ok = False
        if a.tts in ("auto", "edge"):
            mp3 = pub / f"vo{i}.edge.mp3"
            if tts_edge(line, mp3):
                ff("-i", str(mp3), "-ar", "48000", "-ac", "1", str(wav))
                mp3.unlink()
                ok, engine = True, "edge-tts"
        if not ok and a.tts in ("auto", "kokoro"):
            ok = tts_kokoro(line, wav)
            engine = "kokoro (hyperframes tts)" if ok else engine
        if not ok:
            ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "3.5", str(wav))
            engine = "SILENT PLACEHOLDER (no TTS engine worked)"
        if dur(wav) > 4.4:
            print(f"WARN vo{i}.wav is {dur(wav):.2f}s; Video.tsx ducks music for 4.0s/3.2s windows")
    for f in sorted(pub.iterdir()):
        if f.is_file() and f.name != ".gitkeep":
            print(f"{f.name:12} {dur(f):7.2f}s")
    print(f"voiceover engine: {engine}")


if __name__ == "__main__":
    main()
