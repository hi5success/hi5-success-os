"""Optional fast transcription on Groq's hosted Whisper (free key from console.groq.com). Same output as transcribe.py.

Usage:
    python groq_transcribe.py --save-key                  opens a small box for the key (never typed in the chat)
    python groq_transcribe.py --check                     says whether a key is saved
    python groq_transcribe.py CLIP [CLIP ...] --out WORK/cut/words.json [--language en]

Only the audio is uploaded, as a small mono MP3 (about 0.24 MB a minute), cut into parts under the free 25 MB limit.
The key is stored for this computer user only: Windows protects it (DPAPI), a Mac keeps it in the Keychain.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import HOME_DIR, ffmpeg, probe  # noqa: E402
from transcribe import write_transcript  # noqa: E402

URL = "https://api.groq.com/openai/v1/audio/transcriptions"
MODEL = "whisper-large-v3-turbo"
KEY_FILE = HOME_DIR / "groq.key"
PART_SECONDS = 20 * 60  # 20 min of 32 kbps mono is about 4.8 MB: far under the 25 MB free limit


def ask_key() -> str:
    import tkinter as tk
    from tkinter import simpledialog
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    key = simpledialog.askstring("Groq key", "Paste your Groq API key, then click OK.", show="*", parent=root)
    root.destroy()
    return (key or "").strip()


def save_key(key: str) -> None:
    if sys.platform == "darwin":
        subprocess.run(["security", "add-generic-password", "-U", "-a", "hi5", "-s", "hi5-groq", "-w", key], check=True)
        return
    KEY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        ps = ("Add-Type -AssemblyName System.Security; $b=[Text.Encoding]::UTF8.GetBytes([Console]::In.ReadToEnd().Trim());"
              "[Convert]::ToBase64String([Security.Cryptography.ProtectedData]::Protect($b,$null,'CurrentUser'))")
        key = subprocess.run(["powershell", "-NoProfile", "-Command", ps], input=key, capture_output=True,
                             text=True, check=True).stdout.strip()
    KEY_FILE.write_text(key, encoding="utf-8")
    os.chmod(KEY_FILE, 0o600)


def load_key() -> str:
    if os.environ.get("GROQ_API_KEY"):
        return os.environ["GROQ_API_KEY"]
    if sys.platform == "darwin":
        r = subprocess.run(["security", "find-generic-password", "-a", "hi5", "-s", "hi5-groq", "-w"],
                           capture_output=True, text=True)
        return r.stdout.strip()
    if not KEY_FILE.exists():
        return ""
    data = KEY_FILE.read_text(encoding="utf-8").strip()
    if os.name == "nt":
        ps = ("Add-Type -AssemblyName System.Security; $b=[Convert]::FromBase64String([Console]::In.ReadToEnd().Trim());"
              "[Text.Encoding]::UTF8.GetString([Security.Cryptography.ProtectedData]::Unprotect($b,$null,'CurrentUser'))")
        data = subprocess.run(["powershell", "-NoProfile", "-Command", ps], input=data, capture_output=True,
                              text=True).stdout.strip()
    return data


def parts(duration: float) -> list[tuple[float, float]]:
    """(start, length) of each upload part."""
    out, t = [], 0.0
    while t < duration:
        out.append((t, min(PART_SECONDS, duration - t)))
        t += PART_SECONDS
    return out


def words_from_response(resp: dict, offset: float) -> list[tuple[float, float, str]]:
    return [(w["start"] + offset, w["end"] + offset, w["word"].strip()) for w in resp.get("words", []) if w["word"].strip()]


def upload(mp3: Path, key: str, language: str | None) -> dict:
    boundary = uuid.uuid4().hex
    fields = {"model": MODEL, "response_format": "verbose_json", "timestamp_granularities[]": "word", "temperature": "0"}
    if language:
        fields["language"] = language
    body = b"".join(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
                    for k, v in fields.items())
    body += (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{mp3.name}"\r\n'
             "Content-Type: audio/mpeg\r\n\r\n").encode() + mp3.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(URL, data=body, headers={"Authorization": f"Bearer {key}",
                                                          "Content-Type": f"multipart/form-data; boundary={boundary}"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 401:
                sys.exit("Groq did not accept the key. Run: groq_transcribe.py --save-key")
            if e.code == 429 and attempt < 3:  # free-plan limit: wait and retry
                wait = int(e.headers.get("retry-after", "30") or 30)
                print(f"Groq is busy (free plan limit). Waiting {wait} s ...", flush=True)
                time.sleep(wait)
                continue
            sys.exit(f"Groq said {e.code}: {e.read()[:200]!r}. Use transcribe.py (on this computer) instead.")
        except urllib.error.URLError as e:
            sys.exit(f"Could not reach Groq ({e.reason}). Use transcribe.py (on this computer) instead.")
    sys.exit("Groq stayed busy. Use transcribe.py (on this computer) instead.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--language", default=None)
    ap.add_argument("--save-key", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    if a.save_key:
        key = ask_key()
        if not key:
            sys.exit("No key was entered, so nothing was saved.")
        save_key(key)
        print("Groq key saved for this computer user.")
        return
    key = load_key()
    if a.check:
        print("Groq key: saved" if key else "Groq key: not saved")
        return
    if not key:
        sys.exit("No Groq key saved. Run: groq_transcribe.py --save-key (or use transcribe.py, free on this computer).")
    if not a.clips or not a.out:
        sys.exit("Give the clips and --out WORK/cut/words.json")

    words = []
    with tempfile.TemporaryDirectory() as d:
        for clip in a.clips:
            if not clip.exists():
                sys.exit(f"Not found: {clip}")
            print(f"Transcribing {clip.name} on Groq ...", flush=True)
            for i, (start, length) in enumerate(parts(probe(clip)["duration"])):
                mp3 = Path(d) / f"part{i}.mp3"
                ffmpeg("-ss", str(start), "-t", str(length), "-i", str(clip), "-vn", "-ac", "1", "-ar", "16000",
                       "-b:a", "32k", str(mp3))
                for s, e, text in words_from_response(upload(mp3, key, a.language), start):
                    words.append({"id": len(words), "file": str(clip.resolve()), "start": round(s, 3),
                                  "end": round(e, 3), "text": text, "prob": 1.0})
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(words, indent=1), encoding="utf-8")
    write_transcript(words, a.out.with_name("transcript.txt"))
    print(f"{len(words)} words -> {a.out}")


if __name__ == "__main__":
    main()
