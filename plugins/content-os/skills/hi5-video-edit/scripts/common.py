"""Shared helpers for the hi5-video-edit scripts. Standard library only."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HOME_DIR = Path.home() / ".hi5" / "video"


MODEL_DIR = HOME_DIR / "models" / "faster-whisper-large-v3-turbo"
MODEL_URL = "https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo/resolve/main/"
MODEL_FILES = ("config.json", "preprocessor_config.json", "tokenizer.json", "vocabulary.json", "model.bin")


def model_ok() -> bool:
    return all((MODEL_DIR / f).exists() for f in MODEL_FILES)


def ffmpeg_major() -> int:
    exe = shutil.which("ffmpeg")
    out = subprocess.run([exe, "-version"], capture_output=True, text=True).stdout if exe else ""
    digits = out.split(" version ")[1].lstrip("n").split(".")[0] if " version " in out else ""
    return int(digits) if digits.isdigit() else 0  # 0 = unknown (a git build): treated as new


def venv_python() -> Path:
    v = HOME_DIR / "whisper-venv"
    return v / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def fmt_time(t: float) -> str:
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def read_json(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(p: Path, data) -> None:
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, indent=1), encoding="utf-8")


def ffmpeg(*args: str) -> None:
    exe = shutil.which("ffmpeg") or sys.exit("FFmpeg is not installed. Run setup_check.py.")
    subprocess.run([exe, "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def probe(path: Path) -> dict:
    exe = shutil.which("ffprobe") or sys.exit("ffprobe is not installed (it comes with FFmpeg).")
    out = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    info = json.loads(out)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    return {"duration": float(info["format"]["duration"]), "width": v.get("width"), "height": v.get("height")}
