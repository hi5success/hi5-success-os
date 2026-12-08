"""Clean the cut's sound: remove low rumble, reduce steady hiss, set loudness for YouTube and social.

Usage:
    python clean_audio.py WORK/cut/cut_audio.wav [--lufs -14]

Writes cut_audio.clean.wav beside it, the same length, so every word time stays right.
It does NOT remove room echo or fix a distorted (clipped) recording.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ffmpeg, probe  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("audio", type=Path)
    ap.add_argument("--lufs", type=float, default=-14.0)  # YouTube plays at about -14 LUFS
    a = ap.parse_args()
    out = a.audio.with_name(a.audio.stem + ".clean.wav")
    # shortcut: one-pass loudnorm can land within about 1 LU of the target; use two passes if members need exact
    chain = (f"highpass=f=80,afftdn=nr=10:nf=-45,"
             f"loudnorm=I={a.lufs}:TP=-1.5:LRA=11,aresample=48000")
    ffmpeg("-i", str(a.audio), "-af", chain, "-c:a", "pcm_s16le", str(out))
    before, after = probe(a.audio)["duration"], probe(out)["duration"]
    if abs(before - after) > 0.05:
        sys.exit(f"Length changed ({before:.2f}s to {after:.2f}s): do not use {out.name}.")
    print(f"Clean sound -> {out}")


if __name__ == "__main__":
    main()
