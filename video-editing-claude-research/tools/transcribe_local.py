#!/usr/bin/env python3
"""Free, local, word-level transcription with faster-whisper (no API key).

Writes the same JSON shape that video-use's ElevenLabs Scribe helper writes, so
video-use's pack_transcripts.py, timeline_view.py and render.py work unchanged:

    <edit_dir>/transcripts/<video_stem>.json
        {"language_code", "text", "words": [
            {"type": "word",    "text", "start", "end", "speaker_id", "logprob"},
            {"type": "spacing", "text": " ", "start", "end"}, ...],
         "source": "faster-whisper/<model>"}

It also writes <edit_dir>/transcripts/<video_stem>.srt (phrase level) for quick review.

What you lose vs Scribe: no speaker diarization (every word is speaker_0) and no
audio-event tags such as (laughter). Filler words are kept because we pass a
verbatim-style prompt and disable Whisper's text normalisation where possible.

Usage:
    transcribe_local.py <video> [--edit-dir DIR] [--model small|medium|large-v3]
                        [--language en] [--force]

Cached: an existing transcript is reused unless --force is given (video-use rule 9).
Models download once from Hugging Face (small ~ 480 MB, large-v3 ~ 3 GB).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

VERBATIM_PROMPT = "Umm, uh, so, like, you know, I mean... Okay. Hmm."


def load_audio(path: Path, sr: int = 16000) -> np.ndarray:
    """Decode any media file to mono float32 PCM with the system ffmpeg."""
    raw = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-vn",
         "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video", type=Path)
    ap.add_argument("--edit-dir", type=Path, default=None,
                    help="default: <video_parent>/edit (video-use convention)")
    ap.add_argument("--model", default="small",
                    help="tiny|base|small|medium|large-v3|distil-large-v3 (default small)")
    ap.add_argument("--language", default=None, help="ISO code, e.g. en; omit to auto-detect")
    ap.add_argument("--device", default="auto", help="auto|cpu|cuda")
    ap.add_argument("--force", action="store_true", help="re-transcribe even if cached")
    args = ap.parse_args()

    video = args.video.resolve()
    if not video.exists():
        sys.exit(f"video not found: {video}")
    edit_dir = (args.edit_dir or video.parent / "edit").resolve()
    out_dir = edit_dir / "transcripts"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir / f"{video.stem}.json"
    if out_json.exists() and not args.force:
        print(f"cached: {out_json}")
        return

    from faster_whisper import WhisperModel  # imported late so --help is fast

    compute = "int8" if args.device in ("auto", "cpu") else "float16"
    model = WhisperModel(args.model, device=args.device, compute_type=compute)
    segments, info = model.transcribe(
        load_audio(video),
        language=args.language,
        word_timestamps=True,
        vad_filter=False,              # keep real silence so gaps survive as spacing
        condition_on_previous_text=False,
        initial_prompt=VERBATIM_PROMPT,
    )

    words: list[dict] = []
    srt: list[str] = []
    prev_end = 0.0
    for i, seg in enumerate(segments, 1):
        srt.append(f"{i}\n{srt_time(seg.start)} --> {srt_time(seg.end)}\n{seg.text.strip()}\n")
        for w in seg.words or []:
            text = w.word.strip()
            if not text:
                continue
            start, end = round(float(w.start), 3), round(float(w.end), 3)
            if start > prev_end + 0.001:
                words.append({"type": "spacing", "text": " ", "start": round(prev_end, 3), "end": start})
            words.append({"type": "word", "text": text, "start": start, "end": end,
                          "speaker_id": "speaker_0", "logprob": round(float(np.log(max(w.probability, 1e-6))), 4)})
            prev_end = max(prev_end, end)

    payload = {
        "language_code": info.language,
        "language_probability": round(float(info.language_probability), 3),
        "text": " ".join(w["text"] for w in words if w["type"] == "word"),
        "words": words,
        "duration": round(float(info.duration), 3),
        "source": f"faster-whisper/{args.model}",
    }
    out_json.write_text(json.dumps(payload, indent=1))
    (out_dir / f"{video.stem}.srt").write_text("\n".join(srt))
    n = sum(1 for w in words if w["type"] == "word")
    print(f"saved: {out_json} ({n} words, language={info.language}, model={args.model})")


if __name__ == "__main__":
    main()
