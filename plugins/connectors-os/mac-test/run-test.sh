#!/bin/sh
# Hi5 CapCut bridge: Mac TEST KIT (not the installer).
# Checks this Mac, then, if everything is present, runs the existing CapCut bridge from a temporary folder to make
# ONE test project called "Hi5 Mac Test" with the word Hello on screen. It installs nothing on the Mac itself:
# the bridge's Python helper packages go into a temporary folder that is deleted at the end.
# It never overwrites a CapCut project, and never asks for or prints a password, token, or personal data.
# Results: ~/Desktop/Hi5-Mac-Test/report.txt
#
# Run:  curl -fsSL https://raw.githubusercontent.com/hi5success/hi5-success-os/main/plugins/connectors-os/mac-test/run-test.sh | sh
# Or, from a copy of the repo:  sh plugins/connectors-os/mac-test/run-test.sh
# HI5_REF picks the branch or commit to download the bridge from (default main).

REF="${HI5_REF:-main}"
PROJECT="Hi5 Mac Test"
PORT=9077
OUT_DIR="$HOME/Desktop/Hi5-Mac-Test"
REPORT="$OUT_DIR/report.txt"
WORK=""
SERVER_PID=""
MISSING=""

mkdir -p "$OUT_DIR" || { echo "Could not create $OUT_DIR"; exit 1; }
: > "$REPORT"

# Write to the screen and the report, with the home folder shown as ~ so no user name leaves the Mac.
say() {
  line=$(printf '%s' "$*" | sed "s#$HOME#~#g")
  printf '%s\n' "$line"
  printf '%s\n' "$line" >> "$REPORT"
}
need() { MISSING="$MISSING
- $1"; }

cleanup() {
  [ -n "$SERVER_PID" ] && kill "$SERVER_PID" 2>/dev/null
  [ -n "$WORK" ] && [ -d "$WORK" ] && rm -rf "$WORK"
}
trap cleanup EXIT INT TERM

say "Hi5 CapCut bridge, Mac test kit"
say "Date: $(date '+%Y-%m-%d %H:%M %Z')"
say "Bridge source: $REF"
say ""

# 1. This Mac
if [ "$(uname -s)" != "Darwin" ]; then
  say "This test is for a Mac. This computer is $(uname -s). Stopping."
  exit 0
fi
say "macOS: $(sw_vers -productVersion 2>/dev/null)"
ARCH=$(uname -m)
CHIP=$(sysctl -n machdep.cpu.brand_string 2>/dev/null)
say "Chip: $ARCH ${CHIP:+($CHIP)}"
if [ "$ARCH" = "x86_64" ] && [ "$(sysctl -n sysctl.proc_translated 2>/dev/null)" = "1" ]; then
  say "Note: Terminal is running in Rosetta (Intel mode) on an Apple chip."
fi

# 2. Python 3.10 or newer. /usr/bin/python3 is only a stub until Apple's developer tools are installed, and running
# it would pop up an install offer, so only use it when those tools are present.
PY=""
for p in python3.13 python3.12 python3.11 python3.10 python3; do
  c=$(command -v "$p" 2>/dev/null) || continue
  if [ "$c" = "/usr/bin/python3" ] && ! xcode-select -p >/dev/null 2>&1; then continue; fi
  if "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then PY="$c"; break; fi
done
if [ -n "$PY" ]; then
  say "Python: $("$PY" --version 2>&1) at $PY"
else
  say "Python: not found (3.10 or newer is needed)"
  need "Install Python 3.12 from python.org (Downloads, macOS), then run this test again."
fi

# 3. Node.js (not used by this test; the real connector will need it)
if command -v node >/dev/null 2>&1; then say "Node.js: $(node --version)"; else
  say "Node.js: not found (not needed for this test; the real connector will need it later)"; fi

# 4. FFmpeg (the bridge uses ffprobe for video and audio; a text-only test does not need it)
if command -v ffprobe >/dev/null 2>&1; then say "FFmpeg: $(ffprobe -version 2>/dev/null | head -n 1)"; else
  say "FFmpeg: not found (not needed for this test; the real connector will need it for videos)"; fi

# 5. CapCut and its projects folder
APP=""
for a in "/Applications/CapCut.app" "$HOME/Applications/CapCut.app"; do [ -d "$a" ] && APP="$a" && break; done
[ -z "$APP" ] && APP=$(mdfind "kMDItemFSName == 'CapCut.app'" 2>/dev/null | head -n 1)
if [ -n "$APP" ]; then
  V=$(defaults read "$APP/Contents/Info" CFBundleShortVersionString 2>/dev/null)
  B=$(defaults read "$APP/Contents/Info" CFBundleIdentifier 2>/dev/null)
  say "CapCut: found at $APP, version ${V:-unknown}, id ${B:-unknown}"
else
  say "CapCut: not found"
  need "Install CapCut for Mac (from capcut.com or the App Store), open it once, close it, then run this test again."
fi

# The bridge expects the first folder below. The second is the Jianying Pro sandbox path another part of the bridge
# looks at. Any other com.lveditor.draft folder found is listed so we learn where CapCut for Mac really keeps projects.
DEFAULT_DRAFTS="$HOME/Movies/CapCut/User Data/Projects/com.lveditor.draft"
DRAFTS=""
for d in "$DEFAULT_DRAFTS" \
         "$HOME/Library/Containers/com.lemon.lvoverseas/Data/Movies/CapCut/User Data/Projects/com.lveditor.draft" \
         "$HOME/Library/Containers/com.lemon.lvpro/Data/Documents/JianyingPro/User Data/Projects/com.lveditor.draft"; do
  if [ -d "$d" ]; then say "Projects folder: found $d"; [ -z "$DRAFTS" ] && DRAFTS="$d"; fi
done
OTHERS=$(find "$HOME/Movies" "$HOME/Library/Containers" -maxdepth 8 -type d -name com.lveditor.draft 2>/dev/null | head -n 5)
[ -n "$OTHERS" ] && say "Any com.lveditor.draft folders on this Mac:" && printf '%s\n' "$OTHERS" | while IFS= read -r o; do say "  $o"; done
if [ -z "$DRAFTS" ] && [ -n "$OTHERS" ]; then DRAFTS=$(printf '%s\n' "$OTHERS" | head -n 1); fi
if [ -z "$DRAFTS" ]; then
  say "Projects folder: not found"
  [ -n "$APP" ] && need "Open CapCut once, make any new project, close CapCut, then run this test again (that creates CapCut's projects folder)."
else
  say "Existing projects: $(find "$DRAFTS" -mindepth 1 -maxdepth 1 -type d ! -name '.*' 2>/dev/null | wc -l | tr -d ' ')"
fi
say ""

if [ -n "$MISSING" ]; then
  say "NOT READY. Next steps:$MISSING"
  say ""
  say "Nothing was changed on this Mac."
  exit 0
fi

if [ -d "$DRAFTS/$PROJECT" ]; then
  say "A project called \"$PROJECT\" already exists, so nothing was written (this test never replaces a project)."
  say "Open CapCut and look for \"$PROJECT\". To test again, delete that project in CapCut first."
  exit 0
fi

# 6. Get the bridge code (the same code the Windows connector runs) into a temporary folder
WORK=$(mktemp -d "${TMPDIR:-/tmp}/hi5-mac-test.XXXXXX") || { say "Could not make a temporary folder."; exit 1; }
HERE=$(cd "$(dirname "$0")" 2>/dev/null && pwd)
LOCAL_BRIDGE="$HERE/../connectors/capcut/bridge"
if [ -f "$LOCAL_BRIDGE/capcut_server.py" ]; then
  cp -R "$LOCAL_BRIDGE" "$WORK/bridge"
  say "Bridge: copied from this folder"
else
  say "Bridge: downloading $REF from GitHub ..."
  if ! curl -fsSL "https://codeload.github.com/hi5success/hi5-success-os/tar.gz/$REF" -o "$WORK/repo.tgz" 2>>"$REPORT"; then
    say "FAILED: could not download the bridge. Check the internet connection."; exit 1; fi
  mkdir "$WORK/repo" && tar -xzf "$WORK/repo.tgz" -C "$WORK/repo" 2>>"$REPORT"
  SRC=$(find "$WORK/repo" -type d -path '*/connectors/capcut/bridge' | head -n 1)
  [ -f "$SRC/capcut_server.py" ] || { say "FAILED: the download has no bridge in it."; exit 1; }
  mv "$SRC" "$WORK/bridge"
fi
BR="$WORK/bridge"

# 7. Its Python packages, in the temporary folder only (the transcript package is skipped: this test does not need it)
say "Setting up the bridge's Python packages in the temporary folder (a minute or two) ..."
"$PY" -m venv "$WORK/venv" >>"$REPORT" 2>&1 || { say "FAILED: Python could not make a temporary environment."; exit 1; }
grep -v '^faster-whisper' "$BR/requirements.txt" > "$WORK/req.txt"
if ! "$WORK/venv/bin/python" -m pip install --disable-pip-version-check -q -r "$WORK/req.txt" >>"$REPORT" 2>&1; then
  say "FAILED: installing the bridge's packages failed (details above in this report)."; exit 1; fi
sed "s/\"port\": 9001/\"port\": $PORT/" "$BR/config.json.example" > "$BR/config.json"

# 8. Start the bridge and make the test project
say "Starting the bridge ..."
(cd "$BR" && exec "$WORK/venv/bin/python" capcut_server.py) > "$WORK/bridge.log" 2>&1 &
SERVER_PID=$!
UP=""
i=0
while [ $i -lt 60 ]; do
  if curl -s -o /dev/null "http://127.0.0.1:$PORT/"; then UP=1; break; fi
  kill -0 "$SERVER_PID" 2>/dev/null || break
  sleep 1; i=$((i + 1))
done
if [ -z "$UP" ]; then
  say "FAILED: the bridge did not start. Its log:"; sed "s#$HOME#~#g" "$WORK/bridge.log" | tail -n 40 >> "$REPORT"; exit 1; fi

post() { curl -s -X POST "http://127.0.0.1:$PORT/$1" -H 'Content-Type: application/json' -d "$2"; }
field() { "$WORK/venv/bin/python" -c 'import json,sys; d=json.load(sys.stdin); o=d.get("output") or {}; print(o.get(sys.argv[1], "") if isinstance(o, dict) else "")' "$1"; }

R1=$(post create_draft '{"width":1920,"height":1080}')
DRAFT_ID=$(printf '%s' "$R1" | field draft_id 2>/dev/null)
if [ -z "$DRAFT_ID" ]; then say "FAILED at create_draft: $R1"; exit 1; fi
say "create_draft: ok"

R2=$(post add_text "{\"draft_id\":\"$DRAFT_ID\",\"text\":\"Hello\",\"start\":0,\"end\":5,\"font_size\":12,\"color\":\"#FFFFFF\"}")
case "$R2" in *'"success": true'*|*'"success":true'*) say "add_text: ok";; *) say "FAILED at add_text: $R2"; exit 1;; esac

# Save into CapCut's folder. The bridge picks the default folder itself; another folder is passed only if CapCut uses one.
if [ "$DRAFTS" = "$DEFAULT_DRAFTS" ]; then
  BODY="{\"draft_id\":\"$DRAFT_ID\",\"project_name\":\"$PROJECT\"}"
else
  say "Note: CapCut's projects folder is not where the bridge expects it; saving into the folder found instead."
  BODY=$("$WORK/venv/bin/python" -c 'import json,sys; print(json.dumps({"draft_id":sys.argv[1],"project_name":sys.argv[2],"draft_folder":sys.argv[3]}))' "$DRAFT_ID" "$PROJECT" "$DRAFTS")
fi
R3=$(post save_draft "$BODY")
case "$R3" in *'"success": true'*|*'"success":true'*) : ;; *) say "FAILED at save_draft: $(printf '%s' "$R3" | sed "s#$HOME#~#g")"; sed "s#$HOME#~#g" "$WORK/bridge.log" | tail -n 40 >> "$REPORT"; exit 1;; esac

if [ -f "$DRAFTS/$PROJECT/draft_meta_info.json" ]; then
  say "save_draft: ok. Wrote $DRAFTS/$PROJECT"
  say "Files: $(ls "$DRAFTS/$PROJECT" | tr '\n' ' ')"
else
  say "save_draft said ok, but no project folder is at $DRAFTS/$PROJECT. Bridge answer: $(printf '%s' "$R3" | sed "s#$HOME#~#g")"
fi
say ""
say "DONE. Now open CapCut (if it was open, quit it and open it again) and look for \"$PROJECT\" in your projects."
say "Send back: a screenshot of CapCut's project list, and this file: ~/Desktop/Hi5-Mac-Test/report.txt"
