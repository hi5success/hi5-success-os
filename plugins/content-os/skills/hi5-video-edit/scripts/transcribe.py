"""Transcribe one or more recordings with a time on every word (Whisper large-v3-turbo, on this computer).

Usage:
    python transcribe.py CLIP [CLIP ...] --out WORK/cut/words.json [--language en]

Runs inside the private Whisper environment made by `setup_check.py --install-whisper`
(it restarts itself there when needed). Writes:
    words.json      every word: id, file, start, end, text, prob
    transcript.txt  readable lines with word numbers, like "#120-137 [01:02] text", and pause marks
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import venv_python, fmt_time, MODEL_DIR, model_ok  # noqa: E402

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")  # harmless Windows warning


def in_venv() -> bool:
    try:
        import faster_whisper  # noqa: F401
        return True
    except ImportError:
        try:
            import mlx_whisper  # noqa: F401
            return True
        except ImportError:
            return False


def transcribe(path: Path, language: str | None):
    """Yield (start, end, text, prob) for each word."""
    try:
        import mlx_whisper  # Apple Silicon, uses the Mac's GPU
        result = mlx_whisper.transcribe(str(path), path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                                        word_timestamps=True, language=language)
        for seg in result["segments"]:
            for w in seg.get("words", []):
                yield w["start"], w["end"], w["word"].strip(), w.get("probability", 1.0)
        return
    except ImportError:
        pass
    from faster_whisper import WhisperModel
    try:
        import ctranslate2
        cuda = ctranslate2.get_cuda_device_count() > 0
    except Exception:
        cuda = False
    # decode with FFmpeg ourselves: faster-whisper's own decoder (PyAV) breaks with some versions
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    model_path = str(MODEL_DIR) if model_ok() else "large-v3-turbo"

    def run(device: str, compute: str) -> list:
        model = WhisperModel(model_path, device=device, compute_type=compute)
        segments, _ = model.transcribe(audio, word_timestamps=True, language=language, vad_filter=True)
        return [(w.start, w.end, w.word.strip(), w.probability) for seg in segments for w in seg.words or []]

    if cuda:
        try:
            yield from run("cuda", "float16")
            return
        except Exception as e:  # an NVIDIA card without the CUDA libraries (cublas64_12.dll and similar)
            print(f"The graphics card could not be used ({str(e)[:120]}). Using the processor instead.", flush=True)
    yield from run("cpu", "int8")


def write_transcript(words: list[dict], path: Path) -> None:
    lines, line, prev_end = [], [], None
    for w in words:
        gap = 0 if prev_end is None or w["file"] != line_file else w["start"] - prev_end
        if line and (gap > 0.8 or len(line) >= 14 or line[-1]["text"][-1:] in ".?!"):
            lines.append(line)
            line = []
            if gap > 0.8:
                lines.append(f"...pause {gap:.1f}s")
        if not line:
            line_file = w["file"]
        line.append(w)
        prev_end = w["end"]
    if line:
        lines.append(line)
    out = []
    for item in lines:
        if isinstance(item, str):
            out.append(item)
        else:
            out.append(f'#{item[0]["id"]}-{item[-1]["id"]} [{fmt_time(item[0]["start"])}] '
                       + " ".join(w["text"] for w in item))
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--language", default=None)
    a = ap.parse_args()

    if not in_venv():
        py = venv_python()
        if not py.exists():
            sys.exit("Whisper is not installed. Run: setup_check.py --install-whisper")
        sys.exit(subprocess.call([str(py), str(Path(__file__).resolve()), *sys.argv[1:]]))

    words = []
    for clip in a.clips:
        if not clip.exists():
            sys.exit(f"Not found: {clip}")
        print(f"Transcribing {clip.name} ...", flush=True)
        for start, end, text, prob in transcribe(clip, a.language):
            if text:
                words.append({"id": len(words), "file": str(clip.resolve()), "start": round(start, 3),
                              "end": round(end, 3), "text": text, "prob": round(prob, 3)})
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(words, indent=1), encoding="utf-8")
    write_transcript(words, a.out.with_name("transcript.txt"))
    print(f"{len(words)} words -> {a.out}")


if __name__ == "__main__":
    main()
