"""The member's b-roll library: list new clips, file each one by type and place, and log media permission.

Usage:
    python broll_log.py scan INBOX                         lists the clips (shape, length, date) as JSON
    python broll_log.py file CLIP --library LIB --type "Restaurants" --place "Pho Saigon, Katy"
    python broll_log.py permission --log LIB/media-permissions.csv --member "Name" --answer yes FILE [FILE ...]
    python broll_log.py find --library LIB WORDS           clips whose type, place or note match

LIB is Content/B-roll. Clips move to LIB/[type]/[place]/ and get a row in LIB/index.csv.
Nothing is ever deleted; a name already taken gets " 2".
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import probe  # noqa: E402

MEDIA = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".jpg", ".jpeg", ".png", ".heic", ".webp"}
INDEX_COLS = ["filed", "file", "type", "place", "shape", "seconds", "filmed", "note"]


def safe(name: str) -> str:
    return re.sub(r'[<>:"/\\|?*]+', "-", name).strip(" .") or "Other"


def shape(w, h) -> str:
    if not w or not h:
        return "photo"
    return "horizontal" if w > h else "vertical" if h > w else "square"


def info(p: Path) -> dict:
    filmed = dt.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d")
    if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".heic", ".webp"}:
        return {"file": str(p), "shape": "photo", "seconds": 0, "filmed": filmed}
    m = probe(p)
    return {"file": str(p), "shape": shape(m["width"], m["height"]), "seconds": round(m["duration"], 1), "filmed": filmed}


def unique(p: Path) -> Path:
    n = 2
    out = p
    while out.exists():
        out = p.with_name(f"{p.stem} {n}{p.suffix}")
        n += 1
    return out


def append_csv(path: Path, cols: list[str], row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerow(row)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan"); s.add_argument("inbox", type=Path)
    f = sub.add_parser("file"); f.add_argument("clip", type=Path); f.add_argument("--library", type=Path, required=True)
    f.add_argument("--type", required=True); f.add_argument("--place", required=True); f.add_argument("--note", default="")
    p = sub.add_parser("permission"); p.add_argument("files", nargs="+"); p.add_argument("--log", type=Path, required=True)
    p.add_argument("--member", required=True); p.add_argument("--answer", choices=["yes", "no"], required=True)
    q = sub.add_parser("find"); q.add_argument("words", nargs="+"); q.add_argument("--library", type=Path, required=True)
    a = ap.parse_args()

    if a.cmd == "scan":
        clips = sorted(x for x in a.inbox.rglob("*") if x.suffix.lower() in MEDIA)
        print(json.dumps([info(c) for c in clips], indent=1))
    elif a.cmd == "file":
        meta = info(a.clip)
        dest = unique(a.library / safe(a.type) / safe(a.place) / a.clip.name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(a.clip), str(dest))
        append_csv(a.library / "index.csv", INDEX_COLS, {
            "filed": dt.date.today().isoformat(), "file": str(dest.relative_to(a.library)), "type": a.type,
            "place": a.place, "shape": meta["shape"], "seconds": meta["seconds"], "filmed": meta["filmed"], "note": a.note})
        print(dest)
    elif a.cmd == "permission":
        append_csv(a.log, ["date_time", "member", "answer", "files"], {
            "date_time": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "member": a.member,
            "answer": a.answer, "files": "; ".join(Path(x).name for x in a.files)})
        print(f"Logged {a.answer} for {len(a.files)} file(s) in {a.log}")
    elif a.cmd == "find":
        idx = a.library / "index.csv"
        rows = list(csv.DictReader(idx.open(encoding="utf-8"))) if idx.exists() else []
        want = [w.lower() for w in a.words]
        hits = [r for r in rows if all(w in " ".join(r.values()).lower() for w in want)]
        print(json.dumps(hits, indent=1))


if __name__ == "__main__":
    main()
