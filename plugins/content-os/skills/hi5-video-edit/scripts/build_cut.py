"""Build the cut from keep.json: drop filler words, shorten long pauses, write the cut plan and cut audio.

Usage:
    python build_cut.py WORK/cut/words.json WORK/cut/keep.json [--max-pause 0.35] [--keep-fillers]
                        [--pad-in 0.08] [--pad-out 0.15]

Writes next to keep.json:
    cut_plan.json    segments: file, in, out (seconds in the raw file), at (start in the cut)
    cut_words.json   every kept word with its time in the CUT (captions and graphics use this)
    cut_audio.wav    the cut sound track (48 kHz)
    cut_text.txt     the kept words as plain text, to read against the script
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ffmpeg, ffmpeg_major, read_json, write_json  # noqa: E402

FILLERS = {"um", "uh", "umm", "uhh", "erm", "er", "ah", "hmm", "mm", "mhm"}
FADE = 0.012  # seconds; a tiny fade at every cut stops clicks


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("words", type=Path)
    ap.add_argument("keep", type=Path)
    ap.add_argument("--max-pause", type=float, default=0.35)
    ap.add_argument("--pad-in", type=float, default=0.08)
    ap.add_argument("--pad-out", type=float, default=0.15)
    ap.add_argument("--keep-fillers", action="store_true")
    a = ap.parse_args()
    words = read_json(a.words)
    out_dir = a.keep.parent

    kept = []
    for s, e in read_json(a.keep):
        if not (0 <= s <= e < len(words)):
            sys.exit(f"Bad range [{s}, {e}] in keep.json (words go 0 to {len(words) - 1}).")
        for w in words[s:e + 1]:
            if a.keep_fillers or re.sub(r"[^a-z]", "", w["text"].lower()) not in FILLERS:
                kept.append(w)
        kept.append(None)  # a range end always ends a segment
    # group into segments: same file, in order, no long gap
    groups, cur = [], []
    for w in kept:
        if w is None or (cur and (w["file"] != cur[-1]["file"] or w["start"] < cur[-1]["end"] - 0.01
                                  or w["start"] - cur[-1]["end"] > a.max_pause)):
            if cur:
                groups.append(cur)
            cur = []
        if w is not None:
            cur.append(w)
    if not groups:
        sys.exit("Nothing to keep.")

    plan, cut_words, at = [], [], 0.0
    for g in groups:
        idx = g[0]["id"]
        prev_end = words[idx - 1]["end"] if idx > 0 and words[idx - 1]["file"] == g[0]["file"] else 0.0
        nxt = g[-1]["id"] + 1
        next_start = words[nxt]["start"] if nxt < len(words) and words[nxt]["file"] == g[-1]["file"] else 1e9
        t_in = max(g[0]["start"] - a.pad_in, prev_end, 0.0)
        t_out = min(g[-1]["end"] + a.pad_out, next_start)
        dur = round(t_out - t_in, 3)
        plan.append({"file": g[0]["file"], "in": round(t_in, 3), "out": round(t_out, 3), "at": round(at, 3)})
        for w in g:
            cut_words.append({"id": w["id"], "text": w["text"], "start": round(at + w["start"] - t_in, 3),
                              "end": round(at + w["end"] - t_in, 3)})
        at += dur

    files = list(dict.fromkeys(p["file"] for p in plan))
    lines = []
    for i, p in enumerate(plan):
        d = p["out"] - p["in"]
        lines.append(f"[{files.index(p['file'])}:a]atrim={p['in']}:{p['out']},asetpts=PTS-STARTPTS,"
                     f"aformat=sample_rates=48000:channel_layouts=stereo,"
                     f"afade=t=in:d={FADE},afade=t=out:st={max(d - FADE, 0):.3f}:d={FADE}[a{i}];")
    lines.append("".join(f"[a{i}]" for i in range(len(plan))) + f"concat=n={len(plan)}:v=0:a=1[out]")
    # the filter goes in a file: hundreds of segments would pass Windows' command length limit
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write("\n".join(lines))
    args = []
    for fp in files:
        args += ["-i", fp]
    try:
        # FFmpeg 7+ reads a filter file with -/filter_complex; 9 removed -filter_complex_script
        opt = "-filter_complex_script" if 0 < ffmpeg_major() < 7 else "-/filter_complex"
        ffmpeg(*args, opt, f.name, "-map", "[out]", "-c:a", "pcm_s16le",
               str(out_dir / "cut_audio.wav"))
    finally:
        Path(f.name).unlink(missing_ok=True)

    write_json(out_dir / "cut_plan.json", plan)
    write_json(out_dir / "cut_words.json", cut_words)
    (out_dir / "cut_text.txt").write_text(" ".join(w["text"] for w in cut_words) + "\n", encoding="utf-8")
    raw = sum(1 for _ in words) and (words[-1]["end"] - words[0]["start"])
    print(f"{len(plan)} segments, cut is {at:.1f}s (speech in the raw: {raw:.1f}s) -> cut_plan.json, cut_audio.wav")


if __name__ == "__main__":
    main()
