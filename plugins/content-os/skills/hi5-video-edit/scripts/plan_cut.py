"""Plan the cut from the transcript: which words to keep, matched to the script, keeping the LAST take.

Usage:
    python plan_cut.py WORK/cut/words.json [--script SCRIPT.md|.txt]

Writes next to words.json:
    keep.json        word ranges to keep, in play order: [[first_id, last_id], ...]. Edit it by hand to fix.
    cut_report.md    what was kept and removed, in plain words, to show the member before building.

Without a script every word is kept; build_cut.py still removes fillers and long pauses, and Claude
removes repeats by editing keep.json after reading transcript.txt.
"""
from __future__ import annotations

import argparse
import re
from difflib import SequenceMatcher
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read_json, write_json, fmt_time  # noqa: E402

GOOD = 0.72   # a take this close to the sentence counts as a real take


def norm(t: str) -> str:
    return re.sub(r"[^a-z0-9']", "", t.lower())


def sentences(text: str) -> list[str]:
    text = re.sub(r"(?m)^\s*(#+|[-*]|\d+\.)\s+", "", text)      # markdown headings, bullets
    parts = re.split(r"(?<=[.!?])\s+|\n\s*\n", text)
    return [p.strip() for p in parts if len(norm_tokens(p)) >= 3]


def norm_tokens(s: str) -> list[str]:
    return [t for t in (norm(w) for w in s.split()) if t]


def find_takes(sent: list[str], toks: list[str]) -> list[tuple[float, int, int]]:
    """All non-overlapping (score, start, end) windows in toks that match sent."""
    n = len(sent)
    heads = set(sent[:3])
    cands = []
    for i, t in enumerate(toks):
        if t not in heads:
            continue
        win = toks[i:i + int(n * 1.4) + 2]
        sm = SequenceMatcher(None, sent, win, autojunk=False)
        blocks = [b for b in sm.get_matching_blocks() if b.size]
        if not blocks:
            continue
        matched = sum(b.size for b in blocks)
        end = i + blocks[-1].b + blocks[-1].size - 1
        span = end - i + 1
        score = 2 * matched / (n + span)
        if score >= 0.5:
            cands.append((score, i, end))
    cands.sort(key=lambda c: -c[0])
    takes = []
    for c in cands:                       # best first, drop overlaps
        if all(c[2] < t[1] or c[1] > t[2] for t in takes):
            takes.append(c)
    return sorted(takes, key=lambda c: c[1])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("words", type=Path)
    ap.add_argument("--script", type=Path)
    a = ap.parse_args()
    words = read_json(a.words)
    if not words:
        sys.exit("words.json is empty: nothing was heard.")
    toks = [norm(w["text"]) for w in words]
    rep = ["# Cut plan", ""]
    keep: list[list[int]] = []

    if a.script:
        sents = sentences(a.script.read_text(encoding="utf-8"))
        rep += ["| # | script line | takes | kept | match |", "|---|---|---|---|---|"]
        prev_end = -1
        for k, s in enumerate(sents, 1):
            takes = find_takes(norm_tokens(s), toks)
            good = [t for t in takes if t[0] >= GOOD]
            later = [t for t in good if t[1] > prev_end]
            pick = (later or good or takes or [None])[-1]
            short = (s[:60] + "...") if len(s) > 60 else s
            if pick is None:
                rep.append(f"| {k} | {short} | 0 | NOT FOUND | |")
                continue
            flag = "" if pick[0] >= GOOD and pick in later else " (check)"
            rep.append(f"| {k} | {short} | {len(takes)} | {fmt_time(words[pick[1]]['start'])}{flag} | {pick[0]:.2f} |")
            keep.append([pick[1], pick[2]])
            prev_end = max(prev_end, pick[2])
    else:
        keep = [[0, len(words) - 1]]
        rep.append("No script: every word kept. Read transcript.txt and remove repeats and false starts in keep.json.")

    kept = set()
    for s, e in keep:
        kept.update(range(s, e + 1))
    dropped, run = [], []
    for w in words:
        if w["id"] in kept:
            if len(run) > 3:
                dropped.append(run)
            run = []
        else:
            run.append(w)
    if len(run) > 3:
        dropped.append(run)
    rep += ["", f"## Removed speech ({len(dropped)} parts longer than 3 words)", ""]
    for r in dropped:
        text = " ".join(w["text"] for w in r)
        rep.append(f"- {fmt_time(r[0]['start'])} to {fmt_time(r[-1]['end'])}: {text[:140]}")
    write_json(a.words.with_name("keep.json"), keep)
    a.words.with_name("cut_report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print(f"{len(keep)} ranges kept, {len(dropped)} spoken parts removed -> keep.json, cut_report.md")


if __name__ == "__main__":
    main()
