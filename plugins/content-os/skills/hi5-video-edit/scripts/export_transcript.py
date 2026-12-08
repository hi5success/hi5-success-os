"""Write the transcript files for Transcripts/ from word times.

Usage:
    python export_transcript.py WORK/cut/cut_words.json --out "Transcripts/[Video Title] - Transcript"

Writes .txt (one line per sentence, "[00:00:12] text") and .srt (cues of up to 2 lines, about 7 words each).
Use cut_words.json for a finished edit (times match the final video), words.json for the raw recording.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read_json  # noqa: E402


def srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunks(words, size, stop=".?!"):
    cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= size or w["text"][-1:] in stop:
            yield cur
            cur = []
    if cur:
        yield cur


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("words", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    words = read_json(a.words)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    txt = []
    for c in chunks(words, 40):
        t = int(c[0]["start"])
        txt.append(f"[{t // 3600:02d}:{t // 60 % 60:02d}:{t % 60:02d}] " + " ".join(w["text"] for w in c))
    Path(f"{a.out}.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    cues = []
    for i, c in enumerate(chunks(words, 14), 1):
        half = (len(c) + 1) // 2
        lines = (" ".join(w["text"] for w in c) if len(c) <= 7 else
                 " ".join(w["text"] for w in c[:half]) + "\n" + " ".join(w["text"] for w in c[half:]))
        cues.append(f"{i}\n{srt_time(c[0]['start'])} --> {srt_time(c[-1]['end'])}\n{lines}\n")
    Path(f"{a.out}.srt").write_text("\n".join(cues), encoding="utf-8")
    print(f"Transcript -> {a.out}.txt and .srt")


if __name__ == "__main__":
    main()
