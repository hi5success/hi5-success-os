"""Self-check for the cut logic, with made-up words (no video, no Whisper needed).

Usage: python selftest.py     prints "selftest ok" or fails with an assertion.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def words_from(text_times):
    out = []
    for text, start in text_times:
        out.append({"id": len(out), "file": "demo.mp4", "start": start, "end": start + 0.3, "text": text, "prob": 0.9})
    return out


def main() -> None:
    t, seq = 0.0, []
    # the member says line 1, restarts it (first take is wrong), then says line 2 with an "um"
    for w in "Welcome to Demo Realty, today we talk prices.".split():
        seq.append((w, t)); t += 0.4
    t += 1.5
    for w in "Welcome to Demo Realty, today we talk about pricing your home.".split():
        seq.append((w, t)); t += 0.4
    t += 0.2
    for w in "um Pricing starts with the comps.".split():
        seq.append((w, t)); t += 0.4
    words = words_from(seq)
    with tempfile.TemporaryDirectory() as d:
        wp = Path(d) / "words.json"
        wp.write_text(json.dumps(words))
        sp = Path(d) / "script.md"
        sp.write_text("# Intro\n\nWelcome to Demo Realty, today we talk about pricing your home. Pricing starts with the comps.\n")
        subprocess.run([sys.executable, str(HERE / "plan_cut.py"), str(wp), "--script", str(sp)], check=True)
        keep = json.loads((Path(d) / "keep.json").read_text())
        assert keep[0][0] == 8, f"should keep the LAST take of line 1 (starts at word 8), got {keep}"
        assert words[keep[1][1]]["text"] == "comps.", keep
        report = (Path(d) / "cut_report.md").read_text()
        assert "Removed speech (1 parts" in report, report
    print("selftest ok")


if __name__ == "__main__":
    main()
