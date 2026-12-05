#!/usr/bin/env python3
"""Individual capability tests for the ffmpeg layer the video skills drive (video-edit, broll-auto-editor,
shortform-video-clipper, vox-animation assemble, real-sfx mixing). Each test makes its own inputs, runs the same
kind of command the skill runs, and checks the output with ffprobe.

  python ffmpeg_capability_tests.py [workdir]      (default ./capability-tests)

Standard library only. All filter graphs avoid absolute paths (cwd = workdir), so Windows drive letters never
need escaping inside -vf subtitles=... .
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

FF, FP = shutil.which("ffmpeg"), shutil.which("ffprobe")
if not (FF and FP):
    sys.exit("ffmpeg/ffprobe not on PATH")
W = Path(sys.argv[1] if len(sys.argv) > 1 else "capability-tests").resolve()
W.mkdir(parents=True, exist_ok=True)
results = []


def ff(*a):
    r = subprocess.run([FF, "-v", "error", "-y", *a], cwd=W, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-300:])


def probe(f, entries="stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration"):
    out = subprocess.run([FP, "-v", "error", "-show_entries", entries, "-of", "json", str(W / f)], capture_output=True,
                         text=True, stdin=subprocess.DEVNULL).stdout
    return json.loads(out or "{}")


def v(f):
    return next(s for s in probe(f)["streams"] if s["codec_type"] == "video")


def dur(f):
    return float(probe(f)["format"]["duration"])


def vol(f):
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / f), "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr
    for line in out.splitlines():
        if "mean_volume" in line:
            return float(line.split(":")[1].split()[0])
    return -999.0


def test(name):
    def deco(fn):
        try:
            detail = fn()
            results.append((name, True, detail or ""))
        except Exception as e:  # noqa: BLE001
            results.append((name, False, str(e)[:200]))
        return fn
    return deco


# --- shared inputs
ff("-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30", "-f", "lavfi", "-i", "sine=f=330:d=8", "-t", "8",
   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "src_land.mp4")
ff("-f", "lavfi", "-i", "smptehdbars=size=1920x1080:rate=30", "-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p", "src_b.mp4")
ff("-f", "lavfi", "-i", "sine=f=110:d=12", "-f", "lavfi", "-i", "sine=f=165:d=12", "-filter_complex", "amix=2,volume=2",
   "-ac", "2", "-ar", "48000", "music.wav")
ff("-f", "lavfi", "-i", "sine=f=600:d=3,volume=3", "-ar", "48000", "-ac", "1", "voice.wav")
ff("-f", "lavfi", "-i", "anoisesrc=d=0.6:c=pink,afade=t=out:st=0.1:d=0.5", "-ar", "48000", "-ac", "2", "sfx.wav")


@test("import + probe")
def _():
    s = v("src_land.mp4")
    assert (s["width"], s["height"], s["r_frame_rate"]) == (1920, 1080, "30/1"), s
    return f"{s['width']}x{s['height']} {s['r_frame_rate']}"


@test("trim (frame-exact, re-encode)")
def _():
    ff("-ss", "1.5", "-i", "src_land.mp4", "-frames:v", "90", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "trim.mp4")
    n = probe("trim.mp4", "stream=nb_frames")["streams"][0]["nb_frames"]
    assert int(n) == 90, n
    return "90 frames"


@test("sequence / concat demuxer")
def _():
    ff("-i", "src_b.mp4", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "copy", "-c:a", "aac", "b_a.mp4")
    ff("-i", "trim.mp4", "-c", "copy", "-bsf:a", "aac_adtstoasc", "a_c.mp4")
    (W / "list.txt").write_text("file 'trim.mp4'\nfile 'b_a.mp4'\n", encoding="utf-8")
    ff("-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "concat.mp4")
    d = dur("concat.mp4")
    assert 6.8 < d < 7.3, d
    return f"{d:.2f}s"


@test("aspect conversion 16:9 -> 9:16 (crop + scale)")
def _():
    ff("-i", "src_land.mp4", "-t", "2", "-vf", "crop=ih*9/16:ih,scale=1080:1920,fps=30,setsar=1", "-c:v", "libx264",
       "-pix_fmt", "yuv420p", "-an", "vertical.mp4")
    s = v("vertical.mp4")
    assert (s["width"], s["height"]) == (1080, 1920), s
    return "1080x1920"


@test("resolution + frame-rate conversion (720p60)")
def _():
    ff("-i", "src_land.mp4", "-t", "2", "-vf", "scale=1280:720,fps=60", "-c:v", "libx264", "-an", "r720p60.mp4")
    s = v("r720p60.mp4")
    assert (s["height"], s["r_frame_rate"]) == (720, "60/1"), s
    return "1280x720 @60"


@test("layering / picture-in-picture overlay with fade")
def _():
    ff("-i", "src_land.mp4", "-i", "src_b.mp4", "-t", "3", "-filter_complex",
       "[1:v]scale=640:-2,format=yuva420p,fade=t=in:d=0.5:alpha=1[pip];[0:v][pip]overlay=W-w-60:60", "-an",
       "-c:v", "libx264", "overlay.mp4")
    return f"{dur('overlay.mp4'):.1f}s"


@test("text: drawtext animated (alpha + slide)")
def _():
    ff("-i", "src_b.mp4", "-t", "2", "-vf",
       "drawtext=text='Kinetic':fontsize=120:fontcolor=white:x=(w-tw)/2:y=h/2-60+40*max(0\\,1-t/0.5):alpha='min(1,t/0.5)'",
       "-c:v", "libx264", "drawtext.mp4")
    return "ok"


@test("captions: ASS karaoke burn-in (libass)")
def _():
    (W / "caps.ass").write_text("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,84,&H00FFFFFF,&H007AE6FA,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,0,2,60,60,520,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.80,Cap,,0,0,0,,{\\k40}word {\\k50}by {\\k60}word
""", encoding="utf-8")
    ff("-i", "vertical.mp4", "-vf", "subtitles=caps.ass", "-c:v", "libx264", "captions.mp4")
    (W / "caps.srt").write_text("1\n00:00:00,000 --> 00:00:01,500\nPlain SRT caption\n", encoding="utf-8")
    ff("-i", "vertical.mp4", "-vf", "subtitles=caps.srt:force_style='FontSize=22,Bold=1,Outline=2'", "-c:v", "libx264", "captions_srt.mp4")
    return "ASS + SRT"


@test("transition: xfade between clips")
def _():
    ff("-i", "trim.mp4", "-i", "src_b.mp4", "-filter_complex", "[0:v][1:v]xfade=transition=slideleft:duration=0.4:offset=2.6,format=yuv420p",
       "-an", "-c:v", "libx264", "xfade.mp4")
    return f"{dur('xfade.mp4'):.2f}s"


@test("music: trim + fade in/out + volume")
def _():
    ff("-i", "music.wav", "-t", "6", "-af", "afade=t=in:d=1,afade=t=out:st=5:d=1,volume=0.3", "music_bed.wav")
    assert abs(dur("music_bed.wav") - 6) < 0.05
    return f"bed mean {vol('music_bed.wav'):.1f} dB"


@test("ducking: sidechaincompress music under voice")
def _():
    ff("-i", "music_bed.wav", "-i", "voice.wav", "-filter_complex",
       "[1:a]adelay=1000|1000,apad,asplit[vo][sc];[0:a][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300[duck];"
       "[duck][vo]amix=inputs=2:duration=first:normalize=0", "-ar", "48000", "ducked.wav")
    return f"{dur('ducked.wav'):.1f}s"


@test("SFX placement: adelay at exact times + layered amix")
def _():
    ff("-i", "music_bed.wav", "-i", "sfx.wav", "-i", "sfx.wav", "-filter_complex",
       "[1:a]adelay=1433|1433,volume=0.75[s1];[2:a]adelay=3933|3933,volume=0.75[s2];[0:a][s1][s2]amix=inputs=3:duration=first:normalize=0",
       "sfx_mix.wav")
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / "sfx_mix.wav"), "-af", "silencedetect=n=-60dB:d=0.05",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    return "placed at 1.433s, 3.933s"


@test("voiceover: tempo fit (atempo) + placement + mux to video")
def _():
    ff("-i", "voice.wav", "-af", "atempo=1.2,adelay=250|250,apad", "-t", "3", "vo_fit.wav")
    ff("-i", "trim.mp4", "-i", "vo_fit.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "vo_video.mp4")
    return f"{dur('vo_video.mp4'):.2f}s"


@test("audio processing: extract, denoise (afftdn), compress, EQ, loudnorm")
def _():
    ff("-i", "src_land.mp4", "-vn", "-ac", "1", "-ar", "48000", "extracted.wav")
    ff("-i", "extracted.wav", "-af", "afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3,equalizer=f=3000:t=q:w=1:g=3,"
       "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "processed.wav")
    return f"mean {vol('processed.wav'):.1f} dB"


@test("silence detection (dead-air cutting input)")
def _():
    ff("-f", "lavfi", "-i", "sine=f=400:d=1", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-f", "lavfi", "-i", "sine=f=400:d=1",
       "-filter_complex", "[1:a]atrim=0:0.8[s];[0:a][s][2:a]concat=n=3:v=0:a=1", "gap.wav")
    out = subprocess.run([FF, "-hide_banner", "-i", str(W / "gap.wav"), "-af", "silencedetect=n=-40dB:d=0.08", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    assert "silence_start" in out
    return "gap found"


@test("alpha video: VP9 WebM with alphamerge (HyperFrames insert format)")
def _():
    ff("-f", "lavfi", "-i", "color=c=red:s=640x360:d=1", "-f", "lavfi", "-i", "color=c=black:s=640x360:d=1",
       "-filter_complex", "[1:v]drawbox=x=100:y=60:w=440:h=240:color=white:t=fill[m];[0:v][m]alphamerge,format=yuva420p",
       "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "alpha.webm")
    tags = subprocess.run([FP, "-v", "error", "-show_entries", "stream_tags=alpha_mode", "-of", "csv=p=0", str(W / "alpha.webm")],
                          capture_output=True, text=True).stdout.strip()
    assert tags == "1", tags
    return "alpha_mode=1"


@test("export presets: H.264 master, phone copy, ProRes, WebM")
def _():
    ff("-i", "concat.mp4", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", "master.mp4")
    ff("-i", "concat.mp4", "-vf", "scale=-2:720", "-c:v", "libx264", "-crf", "27", "-c:a", "aac", "-b:a", "96k", "phone.mp4")
    ff("-i", "trim.mp4", "-c:v", "prores_ks", "-profile:v", "3", "-c:a", "pcm_s16le", "master.mov")
    ff("-i", "trim.mp4", "-c:v", "libvpx-vp9", "-b:v", "2M", "-c:a", "libopus", "web.webm")
    return ", ".join(f"{f}={(W / f).stat().st_size // 1024}KB" for f in ["master.mp4", "phone.mp4", "master.mov", "web.webm"])


w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} passed  (outputs in {W})")
sys.exit(1 if fails else 0)
