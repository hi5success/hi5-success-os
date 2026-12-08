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
sys.path.insert(0, str(HERE))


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
    # groq: parts stay under the free size limit, and word times are shifted by each part's start
    import groq_transcribe as g
    assert g.parts(50 * 60) == [(0.0, 1200), (1200.0, 1200), (2400.0, 600.0)], g.parts(50 * 60)
    assert g.words_from_response({"words": [{"word": " Hi", "start": 0.5, "end": 0.9}, {"word": " ", "start": 1, "end": 1}]}, 1200) == [(1200.5, 1200.9, "Hi")]
    # computer profile
    import setup_check as sc
    assert [sc.profile(x)[0] for x in (7.8, 15.7, 31.4)] == ["light", "standard", "full"]
    # b-roll library: a photo is filed by type and place, indexed, found, and permission is logged
    import csv
    with tempfile.TemporaryDirectory() as d:
        inbox, lib = Path(d) / "in", Path(d) / "lib"
        inbox.mkdir()
        (inbox / "IMG_1.jpg").write_bytes(b"x")
        run = lambda *a: subprocess.run([sys.executable, str(HERE / "broll_log.py"), *a], check=True, capture_output=True, text=True).stdout
        run("file", str(inbox / "IMG_1.jpg"), "--library", str(lib), "--type", "Parks", "--place", "Cinco Ranch: Lake/Trail")
        assert (lib / "Parks" / "Cinco Ranch- Lake-Trail" / "IMG_1.jpg").exists()
        assert '"place": "Cinco Ranch: Lake/Trail"' in run("find", "--library", str(lib), "parks", "lake")
        run("permission", "--log", str(lib / "media-permissions.csv"), "--member", "Demo Agent", "--answer", "yes", "a.mp4", "b.jpg")
        row = next(csv.DictReader((lib / "media-permissions.csv").open()))
        assert row["files"] == "a.mp4; b.jpg" and row["answer"] == "yes" and "ip" not in row, row
    with tempfile.TemporaryDirectory() as d:  # shorts end: full-video card, then calling card
        d = Path(d)
        for f in ("clip.mp4", "cut_audio.wav", "me.jpg"):
            (d / f).write_bytes(b"x")
        (d / "cut_plan.json").write_text(json.dumps([{"file": str(d / "clip.mp4"), "in": 0, "out": 5, "at": 0}]))
        (d / "card.json").write_text(json.dumps({"photo": "me.jpg", "name": "Demo <Agent>", "lines": ["demo.com"]}))
        subprocess.run([sys.executable, str(HERE / "make_project.py"), str(d / "cut_plan.json"), "--out", str(d / "v"),
                        "--size", "1080x1920", "--calling-card", str(d / "card.json"), "--full-video", "Full"],
                       check=True, capture_output=True)
        page = (d / "v" / "index.html").read_text()
        (d / "card.json").write_text(json.dumps({"photo": "me.jpg", "name": "D", "layout": "combined"}))
        subprocess.run([sys.executable, str(HERE / "make_project.py"), str(d / "cut_plan.json"), "--out", str(d / "c"),
                        "--size", "1080x1920", "--calling-card", str(d / "card.json"), "--full-video", "Full"],
                       check=True, capture_output=True)
        one = (d / "c" / "index.html").read_text()
        assert 'data-duration="9.000"' in one and 'id="full"' not in one and 'class="watch"' in one, one[-800:]
        (d / "plan30.json").write_text(json.dumps([{"file": str(d / "clip.mp4"), "in": 0, "out": 30, "at": 0}]))
        subprocess.run([sys.executable, str(HERE / "make_project.py"), str(d / "plan30.json"), "--out", str(d / "w"),
                        "--audio", str(d / "cut_audio.wav"), "--end-screen", "--calling-card", str(d / "card.json")],
                       check=True, capture_output=True)
        wide = (d / "w" / "index.html").read_text()  # end screen inside the last 20 s, nothing added after
        assert 'data-duration="30.000"' in wide and 'id="end" class="endscreen clip" data-start="10.000"' in wide, wide[-900:]
        assert 'data-duration="12.500"' in page and 'id="full"' in page and "Demo &lt;Agent&gt;" in page, page[-800:]
    print("selftest ok")


if __name__ == "__main__":
    main()
