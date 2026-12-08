# Setup: the free tools, installed once

The member says "set up my video tools" (or it is their first edit). Claude checks, asks once, installs, and proves it works. The member only answers one question and watches for a system prompt.

## 1. Check, ask once, install, test

```
python "<skill>/scripts/setup_check.py"              report only (Mac: python3 ...)
python "<skill>/scripts/setup_check.py" --install    after the member's yes: Node.js, FFmpeg, then Whisper
python "<skill>/scripts/setup_check.py" --test       proves FFmpeg, HyperFrames, Remotion and Whisper all start
```

1. Run the check. If Python itself is missing, it cannot run: install Python first with the command in the table.
2. Ask ONE question for everything missing: "I need a few free tools: [list]. About 10 minutes, and Windows may show a prompt to allow each one. OK to install?" Install nothing before the yes. If they say no to one, say which step cannot run without it.
3. Run `--install`. On Windows, if anything was installed, ask the member to close and reopen Claude, then run `--install-whisper` and `--test`.
4. Run `--test` and show the result in plain words. Then install the HyperFrames skills (section 4).
5. Save `video_tools: ready` with the date in `Content/Brand/Video Preferences.md`, so the next edit skips setup.

## 2. What is needed

| Tool | Why | Windows (PowerShell) | Mac (Homebrew) |
|---|---|---|---|
| Node.js 22 or newer | Runs HyperFrames and Remotion | `winget install --id OpenJS.NodeJS.LTS -e` | `brew install node` |
| FFmpeg | Reads and writes sound and video | `winget install --id Gyan.FFmpeg -e` | `brew install ffmpeg` |
| Python 3.10 to 3.13 (3.12 is safest) | Runs the scripts and Whisper | `winget install --id Python.Python.3.12 -e` | `brew install python@3.12` |
| Whisper large-v3-turbo | Transcript with a time on every word, on this computer | `python "<skill>\scripts\setup_check.py" --install-whisper` | `python3 "<skill>/scripts/setup_check.py" --install-whisper` |
| HyperFrames | Edit, preview, render | nothing to install: `npx --yes hyperframes@latest` fetches it | same |
| Remotion | Data videos | nothing to install: a project is made with `npx --yes create-video@latest` when first needed | same |

- **Windows:** after a winget install, the new tools are only found after Claude (or the terminal) is closed and opened again. Say so, then run the check again.
- **Mac without Homebrew:** Homebrew is at brew.sh. It asks for the Mac's password in the terminal; the member types it there, never in the chat. Without Homebrew, use the installers on nodejs.org, ffmpeg.org and python.org.
- Some installers show a system prompt. Tell the member to watch for it.
- Work laptops may block installers. Then say which program to ask their IT team for.

## 3. Whisper

`--install-whisper` makes a private Python environment at `~/.hi5/video/whisper-venv` (Windows: `%USERPROFILE%\.hi5\video\whisper-venv`), so nothing else on the computer changes. It installs mlx-whisper on Apple Silicon Macs (uses the Mac's graphics chip) and faster-whisper everywhere else (uses an NVIDIA card when there is one, otherwise the processor).

It also downloads the model (about 1.6 GB) to `~/.hi5/video/models/` with a progress line every 5%, and picks up where it stopped if the connection drops (a Mac with Apple Silicon fetches its own model on the first transcript instead). `--test` loads the model for real, so a pass means a transcript will start. On a normal laptop processor, a transcript takes about a third of the video's length (measured: 3 minutes in 44 to 57 seconds). If an NVIDIA card can't be used (missing CUDA files such as cublas64_12.dll), the transcript says so and switches to the processor by itself.

Windows PowerShell shows normal progress from Python, Node and the downloads in red as "NativeCommandError". Tell the member that red text alone is not a failure; read the last lines for OK or FAIL.

## 3b. The computer profile and fast transcription
The report ends with a line like "Computer: 16 GB memory, 8 cores. Profile: standard (...)". Save it as `computer_profile` in the preferences file and follow it:
- **light** (about 8 GB): one edit at a time; transcribe, then render, never both at once; draft previews; render with `--low-memory-mode`. Offer the fast option below during setup.
- **standard** (about 16 GB): Whisper on the computer; render with `--workers 1`; one render at a time (a second edit may transcribe meanwhile).
- **full** (more): default render workers, several edits at once.

Why (measured on a 40 s video): a render with the default workers adds about 6.6 GB of memory, with 1 worker about 2.7 GB (and takes about twice as long); Whisper adds about 1.5 GB. Close other big apps on an 8 GB computer while editing.

**Fast transcription (optional, free):** Groq runs the same Whisper model online in seconds. The free plan needs no card (about 2 hours of audio an hour, 8 hours a day); only a small audio file is sent, and Groq says it does not keep it. Offer it on `light`, or later if the member says the computer feels slow:
1. "Go to console.groq.com, sign in with Google, open API Keys, click Create API Key, and copy it."
2. Run `python "<skill>/scripts/groq_transcribe.py" --save-key`. A small box opens: they paste the key there, never in the chat. It is saved for their computer user only.
3. `groq_transcribe.py --check` says "saved". If they skip it, everything still works on the computer.

## 4. HyperFrames skills for Claude

These teach Claude how to write HyperFrames videos. Install them once, from this chat (no questions asked):

```
npx --yes hyperframes@latest skills update
```

Check with `npx --yes hyperframes@latest skills check`. A new chat picks them up. Read the one named `hyperframes` before writing graphics (job 4).

## 5. Remotion skills for Claude (only when a data video is first asked for)

Inside a Remotion project (references/remotion.md makes it):

```
npx remotion skills add
```

Outside one: `npx --yes skills add remotion-dev/skills`. If it asks questions it cannot answer from the chat, give the member the line to paste in their own terminal.

## 6. Blocked by Windows (Smart App Control or a work policy)

Signs: an install or a tool stops with "An Application Control policy has blocked this file", "blocked by your organization", error 0x800711C7, or a Windows Security pop-up. `setup_check.py` says BLOCKED when it sees these.

Do this, in order:
1. **Say it plainly:** "Windows security blocked [tool]. It's a safety feature, not a problem with your computer."
2. **Use the signed installers.** Install with winget (above), which uses the publishers' signed installers, rather than downloaded scripts. Run the step again.
3. **If a tool is still blocked,** check Windows Security, Protection history: if it lists the block, the member can choose Allow for that one item when Windows offers it.
4. **A work laptop:** ask their IT team to allow Node.js, FFmpeg and Python. Do not try to get around a company policy.
5. **Smart App Control (home computers):** if the block names Smart App Control, the member can turn it off for setup: Windows Security, App & browser control, Smart App Control settings, Off. Then run the setup again.
   - After setup and the test pass, offer to turn it back on (same screen, On). On an up-to-date Windows 11 it turns back on without a reset.
   - If skills or tools keep getting blocked with it on, the member can leave it off. Say once: "With it off, Windows checks unknown apps less. Microsoft Defender still protects you."
   - If the On choice is grayed out, run Windows Update first (an October 2026 update caused this; later updates fix it).
   - The member flips the switch themselves. Never change it for them, and never on a work computer (step 4).

## 7. When something fails

Read the error and fix the cause; never retry the same command in a loop.
- `npx` or `node` not found: Node.js is missing, or (Windows) Claude was open during the install. Restart Claude.
- pip cannot find Whisper for this Python: install Python 3.12 and run `--install-whisper` again.
- The model download stops: check the internet connection and run the transcript again; it carries on where it stopped.

To remove everything later: delete `~/.hi5/video` and the model cache in `~/.cache/huggingface`.
