"""Check what the video editing tools need on this computer, and install Whisper when asked.

Usage:
    python setup_check.py                    report only, installs nothing
    python setup_check.py --install          install what is missing (winget on Windows, Homebrew on a Mac),
                                             then Whisper. Run only after the member says yes.
    python setup_check.py --install-whisper  only the private Whisper environment (~/.hi5/video/whisper-venv)
    python setup_check.py --test             prove it works: make a 3 second test video with FFmpeg,
                                             check HyperFrames and Remotion start, and Whisper loads

HyperFrames and Remotion need no install of their own: npx fetches them on first use.
"""
from __future__ import annotations

import argparse
import platform
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import HOME_DIR, venv_python  # noqa: E402

WIN = {"node": "winget install --id OpenJS.NodeJS.LTS -e", "ffmpeg": "winget install --id Gyan.FFmpeg -e",
       "python": "winget install --id Python.Python.3.12 -e"}
MAC = {"node": "brew install node", "ffmpeg": "brew install ffmpeg", "python": "brew install python@3.12"}


def version(cmd: list[str]) -> str | None:
    if not shutil.which(cmd[0]):
        return None
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return (out.stdout or out.stderr).strip().splitlines()[0]
    except Exception:
        return None


def whisper_ok() -> bool:
    py = venv_python()
    if not py.exists():
        return False
    code = "import importlib.util as u,sys;sys.exit(0 if u.find_spec('faster_whisper') or u.find_spec('mlx_whisper') else 1)"
    return subprocess.run([str(py), "-c", code]).returncode == 0


def install_whisper() -> None:
    venv = HOME_DIR / "whisper-venv"
    HOME_DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
    py = str(venv_python())
    apple = platform.system() == "Darwin" and platform.machine() == "arm64"
    pkgs = ["mlx-whisper"] if apple else ["faster-whisper"]
    subprocess.run([py, "-m", "pip", "install", "--upgrade", "pip"], check=True)
    subprocess.run([py, "-m", "pip", "install", *pkgs], check=True)
    print(f"Whisper installed in {venv}. The model (about 1.6 GB) downloads on the first transcript.")


BLOCKED = ("application control", "0x800711c7", "blocked by your organization", "smart app control")


def run_install(cmd: str) -> bool:
    print(f"Installing: {cmd}", flush=True)
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    out = (r.stdout + r.stderr).lower()
    if any(b in out for b in BLOCKED):
        print("BLOCKED by Windows security (Smart App Control or a work policy). See setup.md, 'Blocked by Windows'.")
        return False
    if r.returncode != 0 and "already installed" not in out:
        print((r.stdout + r.stderr).strip()[-600:])
        return False
    return True


def smoke_test() -> int:
    import tempfile
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        clip = Path(d) / "test.mp4"
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=640x360:rate=30",
                            "-f", "lavfi", "-i", "sine=frequency=440", "-t", "3", "-pix_fmt", "yuv420p", str(clip)],
                           capture_output=True, text=True)
        ok = r.returncode == 0 and clip.exists()
        print(f"{'OK  ' if ok else 'FAIL'} FFmpeg made a test video")
        bad += not ok
    npx = shutil.which("npx") or "npx"
    for name, cmd in (("HyperFrames", [npx, "--yes", "hyperframes@latest", "--version"]),
                      ("Remotion", [npx, "--yes", "create-video@latest", "--help"])):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            ok, out = r.returncode == 0, (r.stdout + r.stderr).lower()
        except Exception as e:
            ok, out = False, str(e).lower()
        if any(b in out for b in BLOCKED):
            print(f"FAIL {name}: blocked by Windows security. See setup.md, 'Blocked by Windows'.")
        else:
            print(f"{'OK  ' if ok else 'FAIL'} {name} starts")
        bad += not ok
    ok = whisper_ok()
    print(f"{'OK  ' if ok else 'FAIL'} Whisper is installed")
    bad += not ok
    print("Everything works." if not bad else f"{bad} problem(s).")
    return bad


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--install", action="store_true")
    ap.add_argument("--install-whisper", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        sys.exit(smoke_test())
    if a.install:
        cmds = WIN if platform.system() == "Windows" else MAC
        if platform.system() == "Darwin" and not shutil.which("brew"):
            sys.exit("Homebrew is needed first: see brew.sh (the member types their Mac password in the terminal).")
        node = version(["node", "--version"])
        if not node or int(node.lstrip("v").split(".")[0]) < 22:
            run_install(cmds["node"])
        if not version(["ffmpeg", "-version"]):
            run_install(cmds["ffmpeg"])
        if platform.system() == "Windows":
            print("If anything was installed, close and reopen Claude, then run --install-whisper and --test.")
        a.install_whisper = not whisper_ok()
    if a.install_whisper:
        if sys.version_info < (3, 9):
            sys.exit("Python 3.9 or newer is needed. Install Python 3.12 first.")
        install_whisper()
    cmds = WIN if platform.system() == "Windows" else MAC
    node = version(["node", "--version"])
    node_ok = bool(node) and int(node.lstrip("v").split(".")[0]) >= 22
    rows = [
        ("Node.js 22+ (HyperFrames, Remotion)", node_ok, node, cmds["node"]),
        ("FFmpeg", bool(version(["ffmpeg", "-version"])), "", cmds["ffmpeg"]),
        ("Python 3.9+", sys.version_info >= (3, 9), platform.python_version(), cmds["python"]),
        ("Whisper large-v3-turbo", whisper_ok(), "", "python setup_check.py --install-whisper"),
    ]
    missing = 0
    for name, ok, ver, fix in rows:
        print(f"{'OK     ' if ok else 'MISSING'} {name} {ver or ''}".rstrip())
        if not ok:
            missing += 1
            print(f"        install: {fix}")
    if platform.system() == "Windows" and missing:
        print("After a winget install, close and reopen Claude so the new tools are found.")
    print("All set." if not missing else f"{missing} missing.")


if __name__ == "__main__":
    main()
