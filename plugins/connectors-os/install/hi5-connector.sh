#!/bin/sh
# Hi5 Connector installer for macOS. The /hi5-connector skill calls this script; the skill never installs anything itself.
#   -Action check     read only: prints JSON with what is installed, versions, and what is missing
#   -Action install -Connector capcut
#                     installs or updates the CapCut bridge (run again any time to update or repair)
#   -InstallMissing   let Homebrew install Python, Node.js and FFmpeg (only after the member said yes)
#   -InstallRoot DIR  default ~/.hi5-connector (same layout as Windows)
# Same actions and JSON as install/hi5-connector.ps1 for CapCut. GHL social and YouTube are Windows only for now.
# Writes only inside the install root. Never uses sudo, never edits Claude's config files: the plugin itself tells
# Claude Code how to start each connector.
set -u

ACTION=check
CONNECTOR=capcut
INSTALL_MISSING=0
INSTALL_ROOT="$HOME/.hi5-connector"
while [ $# -gt 0 ]; do
  case "$1" in
    -Action|--action) ACTION="${2:-}"; shift 2 ;;
    -Connector|--connector) CONNECTOR="${2:-}"; shift 2 ;;
    -InstallMissing|--install-missing) INSTALL_MISSING=1; shift ;;
    -InstallRoot|--install-root) INSTALL_ROOT="${2:-}"; shift 2 ;;
    *) shift ;;
  esac
done

PLUGIN_ROOT=$(cd "$(dirname "$0")/.." && pwd)
STAMP="$INSTALL_ROOT/installed.json"
PORT=9001
SOON='Mac support for this connector is coming. For now it works on Windows only.'
# Apps started from the Dock do not get the Terminal PATH, so add the usual Homebrew and installer folders.
PATH="/opt/homebrew/bin:/usr/local/bin:$PATH:/Library/Frameworks/Python.framework/Versions/Current/bin"
export PATH

esc() { printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g' | tr -d '\n\r'; }
str() { if [ -n "$1" ]; then printf '"%s"' "$(esc "$1")"; else printf 'null'; fi; }
bool() { if [ "$1" = 1 ]; then printf true; else printf false; fi; }
fail() { printf '{\n  "result": "failed",\n  "reason": "%s"\n}\n' "$(esc "$1")"; exit 1; }
say() { printf '%s\n' "$1" >&2; }   # progress goes to stderr so stdout stays one JSON object

# Python 3.10+ (never /usr/bin/python3 without the developer tools: running it pops up an install offer).
find_python() {
  for c in python3.12 python3.13 python3.11 python3.10 python3; do
    p=$(command -v "$c" 2>/dev/null) || continue
    if [ "$p" = /usr/bin/python3 ] && ! xcode-select -p >/dev/null 2>&1; then continue; fi
    if "$p" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then printf '%s' "$p"; return 0; fi
  done
  return 1
}
py_version() { "$1" -c 'import sys; print("%d.%d" % sys.version_info[:2])'; }
node_major() { v=$(node --version 2>/dev/null) || { printf 0; return; }; v=${v#v}; printf '%s' "${v%%.*}"; }
has_ffmpeg() { command -v ffprobe >/dev/null 2>&1; }
has_brew() { command -v brew >/dev/null 2>&1; }
capcut_app() { [ -d /Applications/CapCut.app ] || [ -d "$HOME/Applications/CapCut.app" ]; }
# Same order as the bridge's find_capcut_projects_dir(): ~/Movies first, then CapCut's sandbox container.
capcut_drafts() {
  for d in "$HOME/Movies/CapCut/User Data/Projects/com.lveditor.draft" \
           "$HOME/Library/Containers/com.lemon.lvoverseas/Data/Movies/CapCut/User Data/Projects/com.lveditor.draft"; do
    if [ -d "$d" ]; then printf '%s' "$d"; return 0; fi
  done
  return 1
}
bridge_up() { curl -s -o /dev/null -m 2 "http://127.0.0.1:$PORT/create_draft"; }   # any HTTP answer means it is running

# Version fields: node when present, otherwise a plain text match (installed.json is written by this script).
plugin_version() { sed -n 's/^  "version": "\([^"]*\)".*/\1/p' "$PLUGIN_ROOT/connectors/$1/connector.json" | head -n 1; }
installed_version() {
  [ -f "$STAMP" ] || return 0
  awk -v n="\"$1\": {" 'index($0, n) { f = 1 } f && /"version"/ { sub(/.*"version": *"/, ""); sub(/".*/, ""); print; exit }' "$STAMP"
}
whats_new_json() {   # changelog lines newer than the installed version, as a JSON array
  command -v node >/dev/null 2>&1 || { printf '[]'; return; }
  node -e '
    const c = require(process.argv[1]), have = process.argv[2];
    const n = v => v.split(".").map(Number), gt = (a, b) => { const x = n(a), y = n(b); for (let i = 0; i < 3; i++) if ((x[i]||0) !== (y[i]||0)) return (x[i]||0) > (y[i]||0); return false; };
    console.log(JSON.stringify(c.changelog.filter(e => gt(e.version, have)).map(e => `${e.version}: ${e.note}`)));
  ' "$PLUGIN_ROOT/connectors/$1/connector.json" "$2"
}
newer() { [ "$1" != "$2" ] && [ "$(printf '%s\n%s\n' "$1" "$2" | sort -t. -k1,1n -k2,2n -k3,3n | tail -n 1)" = "$1" ]; }

capcut_status() {
  avail=$(plugin_version capcut); have=$(installed_version capcut); state='not installed'; news='[]'
  if [ -n "$have" ]; then
    if newer "$avail" "$have"; then state='update available'; news=$(whats_new_json capcut "$have"); else state='up to date'; fi
    if [ ! -f "$INSTALL_ROOT/capcut/mcp-server/dist/index.js" ]; then state='broken'; news='["The program files are missing. Install again to repair."]'; fi
  fi
  up=0; bridge_up && up=1
  printf '{ "state": %s, "installed": %s, "available": %s, "whats_new": %s, "bridge_running": %s }' \
    "$(str "$state")" "$(str "$have")" "$(str "$avail")" "$news" "$(bool $up)"
}
soon_status() { printf '{ "state": "mac support coming", "installed": null, "available": %s, "whats_new": [] }' "$(str "$(plugin_version "$1")")"; }

do_check() {
  py=$(find_python) && pyv=$(py_version "$py") || pyv=''
  ff=0; has_ffmpeg && ff=1; br=0; has_brew && br=1; app=0; capcut_app && app=1; op=0; capcut_drafts >/dev/null && op=1
  cat <<EOF
{
  "windows": false,
  "mac": true,
  "capcut": $(capcut_status),
  "ghl_social": $(soon_status ghl-social),
  "youtube": $(soon_status youtube),
  "python": $(str "$pyv"),
  "node_major": $(node_major),
  "ffmpeg": $(bool $ff),
  "winget": false,
  "homebrew": $(bool $br),
  "capcut_app": $(bool $app),
  "capcut_opened": $(bool $op),
  "install_root": $(str "$INSTALL_ROOT")
}
EOF
}

install_missing() {
  plan=''
  find_python >/dev/null || plan="$plan python@3.12"
  [ "$(node_major)" -ge 18 ] 2>/dev/null || plan="$plan node"
  has_ffmpeg || plan="$plan ffmpeg"
  [ -z "$plan" ] && return 0
  names=$(printf '%s' "$plan" | sed 's/python@3.12/Python/; s/node/Node.js/; s/ffmpeg/FFmpeg/; s/^ //; s/ /, /g')
  [ "$INSTALL_MISSING" = 1 ] || fail "Missing: $names. Ask the member, then run again with -InstallMissing."
  has_brew || fail "Homebrew is not on this Mac, so $names must be installed by hand: Python 3.12 from python.org, Node.js LTS from nodejs.org, and FFmpeg needs Homebrew (brew.sh, which asks for the Mac password once). Then run this again."
  for f in $plan; do
    say "Installing $f with Homebrew ..."
    brew install "$f" >&2 || fail "Homebrew could not install $f. Run 'brew install $f' in Terminal to see why, then run this again."
  done
  find_python >/dev/null && [ "$(node_major)" -ge 18 ] && has_ffmpeg || fail 'Python, Node.js or FFmpeg still cannot be found. Quit Claude (Cmd+Q), open it again, then run the install again.'
}

copy_tree() {   # program files only; keep the member's venv, node_modules, config.json and logs
  mkdir -p "$2"
  rsync -a --delete --exclude venv --exclude node_modules --exclude dist --exclude __pycache__ \
    --exclude config.json --exclude bridge.log "$1/" "$2/" || fail "Copying files to $2 failed."
}

stop_our_bridge() {   # only a capcut_server.py listening on our port
  for pid in $(lsof -ti "tcp:$PORT" -sTCP:LISTEN 2>/dev/null); do
    case "$(ps -o command= -p "$pid" 2>/dev/null)" in *capcut_server.py*) kill "$pid" 2>/dev/null ;; esac
  done
  sleep 1
}

install_capcut() {
  [ "$(uname -s)" = Darwin ] || fail 'This installer is for a Mac. On Windows, use hi5-connector.ps1.'
  capcut_app || fail 'CapCut is not installed. Install CapCut for Mac from capcut.com or the App Store, open it once, then run this again.'
  capcut_drafts >/dev/null || fail 'CapCut has not been opened yet on this Mac. Open CapCut once, make any new project, close CapCut, then run this again.'
  install_missing

  src="$PLUGIN_ROOT/connectors/capcut"; dst="$INSTALL_ROOT/capcut"
  mkdir -p "$dst" || fail "Could not create $dst."
  stop_our_bridge
  copy_tree "$src/bridge" "$dst/bridge"
  copy_tree "$src/mcp-server" "$dst/mcp-server"

  say 'Setting up the bridge (Python) ...'
  bridge="$dst/bridge"; vpy="$bridge/venv/bin/python"
  if [ ! -x "$vpy" ]; then "$(find_python)" -m venv "$bridge/venv" >&2 || fail 'Could not create the Python environment.'; fi
  "$vpy" -m pip install --disable-pip-version-check -q -r "$bridge/requirements.txt" >&2 \
    || fail 'Installing the bridge requirements failed. Check the internet connection and run again.'
  [ -f "$bridge/config.json" ] || cp "$bridge/config.json.example" "$bridge/config.json"

  say 'Getting the transcript model (about 500 MB, one time) ...'
  "$vpy" "$bridge/transcribe.py" --download small.en "$dst/models" >&2 \
    || fail 'Downloading the transcript model failed. Check the internet connection and run again.'

  say 'Building the connector (Node.js) ...'
  (cd "$dst/mcp-server" && npm ci --ignore-scripts --no-audit --no-fund --loglevel=error >&2) \
    || fail 'Installing the connector packages failed. Check the internet connection and run again.'
  (cd "$dst/mcp-server" && npx --no-install tsc >&2) || fail 'Building the connector failed.'

  # Settings and stamp: written by the bridge's own Python, so the JSON is always valid.
  version=$(plugin_version capcut)
  "$vpy" - "$dst/settings.json" "$STAMP" "$version" "$dst" "$PORT" "$HOME" <<'PY' || fail 'Could not save the settings.'
import json, os, sys, time
settings, stamp, version, dst, port, home = sys.argv[1:]
roots = [os.path.join(home, f) for f in ('Movies', 'Downloads', 'Desktop', 'Documents')]
json.dump({"port": int(port), "moveFrom": [r for r in roots if os.path.isdir(r)]}, open(settings, "w"), indent=2)
all_ = {}
if os.path.exists(stamp):
    try: all_ = json.load(open(stamp, encoding="utf-8-sig"))
    except ValueError: all_ = {}
all_["capcut"] = {"version": version, "installed_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "install_dir": dst}
json.dump(all_, open(stamp, "w"), indent=2)
PY

  # Smoke test: start the bridge the same way Claude will and make one draft (it is not saved).
  log="$dst/bridge.log"
  if ! bridge_up; then (cd "$bridge" && nohup "$vpy" capcut_server.py </dev/null >>"$log" 2>&1 &); fi
  ok=0; i=0
  while [ $i -lt 30 ]; do
    i=$((i + 1)); sleep 1
    if curl -s -m 3 -X POST -H 'Content-Type: application/json' -d '{"width":1080,"height":1920}' \
         "http://127.0.0.1:$PORT/create_draft" 2>/dev/null | grep -q '"success": *true'; then ok=1; break; fi
  done
  [ $ok = 1 ] || fail "The bridge did not start. Details are in $log"
  cat <<EOF
{
  "result": "installed",
  "connector": "capcut",
  "version": $(str "$version"),
  "smoke_test": "passed",
  "next": "Fully quit Claude (Claude menu in the menu bar, Quit Claude, or Cmd+Q) and open it again, then start a new chat."
}
EOF
}

case "$ACTION" in
  check) do_check ;;
  install)
    case "$CONNECTOR" in
      capcut) install_capcut ;;
      ghl-social|youtube) fail "$SOON" ;;
      *) fail "Unknown connector: $CONNECTOR" ;;
    esac ;;
  add-account|import-accounts|set-client|add-channel|remove-channel) fail "$SOON" ;;
  *) fail "Unknown action: $ACTION" ;;
esac
