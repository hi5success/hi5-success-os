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
from common import HOME_DIR, MODEL_DIR, MODEL_FILES, MODEL_URL, model_ok, venv_python  # noqa: E402

APPLE = platform.system() == "Darwin" and platform.machine() == "arm64"  # mlx-whisper fetches its own model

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
    pkgs = ["mlx-whisper"] if APPLE else ["faster-whisper"]
    subprocess.run([py, "-m", "pip", "install", "--upgrade", "pip"], check=True)
    subprocess.run([py, "-m", "pip", "install", *pkgs], check=True)
    print(f"Whisper installed in {venv}.")
    if not APPLE:
        download_model()


def download_model() -> None:
    """Fetch the Whisper model ourselves, with progress, resume and retries (the Hugging Face library can hang on Windows)."""
    import time
    import urllib.request
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    for name in MODEL_FILES:
        dest = MODEL_DIR / name
        if dest.exists():
            continue
        part = dest.with_name(name + ".part")
        for attempt in range(1, 6):
            try:
                have = part.stat().st_size if part.exists() else 0
                req = urllib.request.Request(MODEL_URL + name, headers={"Range": f"bytes={have}-"} if have else {})
                with urllib.request.urlopen(req, timeout=60) as r, open(part, "ab" if have and r.status == 206 else "wb") as out:
                    total = have + int(r.headers.get("Content-Length") or 0) if r.status == 206 else int(r.headers.get("Content-Length") or 0)
                    done, shown = (have if r.status == 206 else 0), -1
                    while chunk := r.read(1 << 20):
                        out.write(chunk)
                        done += len(chunk)
                        pct = done * 100 // total if total else -1
                        if total > 50_000_000 and pct != shown and pct % 5 == 0:
                            print(f"  Whisper model {pct}% ({done >> 20} of {total >> 20} MB)", flush=True)
                            shown = pct
                part.replace(dest)
                break
            except Exception as e:
                print(f"  Download of {name} stopped ({e}). Retrying ({attempt} of 5)...", flush=True)
                time.sleep(5 * attempt)
        else:
            sys.exit("Could not download the Whisper model. Check the internet connection and run --install-whisper again.")
    print(f"Whisper model ready in {MODEL_DIR}.")


def model_loads() -> bool:
    """Load the model for real, so --test proves a transcript will start."""
    if APPLE:
        return whisper_ok()
    if not (whisper_ok() and model_ok()):
        return False
    code = f"from faster_whisper import WhisperModel; WhisperModel({str(MODEL_DIR)!r}, device='cpu', compute_type='int8')"
    return subprocess.run([str(venv_python()), "-c", code], capture_output=True).returncode == 0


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
    ok = model_loads()
    print(f"{'OK  ' if ok else 'FAIL'} Whisper model loads" + ("" if ok else " (run: setup_check.py --install-whisper)"))
    bad += not ok
    print("Everything works." if not bad else f"{bad} problem(s).")
    return bad


def ram_gb() -> float:
    """Total memory in GB (0 if unknown). Standard library only."""
    try:
        if platform.system() == "Windows":
            import ctypes

            class M(ctypes.Structure):
                _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("total", ctypes.c_ulonglong),
                            ("avail", ctypes.c_ulonglong), ("pt", ctypes.c_ulonglong), ("pa", ctypes.c_ulonglong),
                            ("vt", ctypes.c_ulonglong), ("va", ctypes.c_ulonglong), ("ve", ctypes.c_ulonglong)]
            m = M(); m.l = ctypes.sizeof(M)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return m.total / 2**30
        if platform.system() == "Darwin":
            return int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout) / 2**30
        return int(Path("/proc/meminfo").read_text().split()[1]) / 2**20
    except Exception:
        return 0.0


def profile(gb: float) -> tuple[str, str]:
    """The computer's editing profile: name and what it means (saved as video.computer_profile)."""
    if 0 < gb <= 10:
        return "light", ("one edit at a time; transcribe, then render (never both at once); offer the free Groq key "
                         "for faster transcription; draft previews; render with --low-memory-mode")
    if gb <= 20:
        return "standard", ("Whisper on this computer; render with --workers 1; one render at a time "
                         "(a second edit may transcribe while it renders)")
    return "full", "Whisper on this computer; render with the default workers; several edits at once"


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
        ran = False
        if not node or int(node.lstrip("v").split(".")[0]) < 22:
            run_install(cmds["node"]); ran = True
        if not version(["ffmpeg", "-version"]):
            run_install(cmds["ffmpeg"]); ran = True
        if ran and platform.system() == "Windows":
            print("New tools were installed: close and reopen Claude, then run --install-whisper and --test.")
        a.install_whisper = not (whisper_ok() and (model_ok() or APPLE))
    if a.install_whisper:
        if sys.version_info < (3, 9):
            sys.exit("Python 3.9 or newer is needed. Install Python 3.12 first.")
        if not whisper_ok():
            install_whisper()
        elif not APPLE:
            download_model()  # the package is there, only the model is missing
    cmds = WIN if platform.system() == "Windows" else MAC
    node = version(["node", "--version"])
    node_ok = bool(node) and int(node.lstrip("v").split(".")[0]) >= 22
    rows = [
        ("Node.js 22+ (HyperFrames, Remotion)", node_ok, node, cmds["node"]),
        ("FFmpeg", bool(version(["ffmpeg", "-version"])), "", cmds["ffmpeg"]),
        ("Python 3.9+", sys.version_info >= (3, 9), platform.python_version(), cmds["python"]),
        ("Whisper large-v3-turbo", whisper_ok() and (model_ok() or APPLE), "", "python setup_check.py --install-whisper"),
    ]
    missing = 0
    for name, ok, ver, fix in rows:
        print(f"{'OK     ' if ok else 'MISSING'} {name} {ver or ''}".rstrip())
        if not ok:
            missing += 1
            print(f"        install: {fix}")
    print("All set." if not missing else f"{missing} missing.")
    import os
    gb = ram_gb()
    name, rule = profile(gb)
    print(f"Computer: {gb:.0f} GB memory, {os.cpu_count()} cores. Profile: {name} ({rule}).")


if __name__ == "__main__":
    main()
