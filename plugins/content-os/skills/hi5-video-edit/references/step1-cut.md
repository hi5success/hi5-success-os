# Job 1: the cut

Goal: a tight cut matched to the script, checked by the member in the preview. Nothing is rendered in this step.

Why the words: once Claude knows every word and exactly when it was said, it can take out pauses, repeats, and wrong takes precisely, and later time every caption and graphic to the word.

Paths below are from the video's folder. `<skill>` is this skill's folder. Commands show `python` (Windows); on a Mac type `python3`.

## 1. Transcript, with a time on every word

```
python "<skill>/scripts/transcribe.py" "Clips/part1.mp4" "Clips/part2.mp4" --out "Edit/cut/words.json" --language en
```

- List the raw files in the order of the video. Set `--language` when you know it.
- Long footage: run it in the background and tell the member about how long (a quarter to a half of the video's length on a normal laptop; 1 to 3 times on an older one).
- **Fast option:** when a Groq key is saved (`groq_transcribe.py --check`), the same command with `groq_transcribe.py` gives the same files in seconds. Use it on the `light` profile, when several edits are queued, or when the member asks. See references/transcript.md.
- Writes `words.json` (each word with its file, start, end) and `transcript.txt` (lines with word numbers like `#120-137` and `...pause 1.4s` marks).
- Save the transcript to `Transcripts/` right away (references/transcript.md).

## 2. Plan the cut against the script

```
python "<skill>/scripts/plan_cut.py" "Edit/cut/words.json" --script "script.md"
```

It finds each script line in the transcript. When a line was said more than once, it keeps the **last good take** (people redo a line until it is right). It writes `keep.json` (word ranges to keep, in play order) and `cut_report.md` (each line, how many takes, which one was kept, and every removed part longer than three words).

The script is a helper, not the judge. Read `cut_report.md` next to `transcript.txt` and fix `keep.json` by hand:
- **NOT FOUND:** the member said it differently. Find it in `transcript.txt` and add its range.
- **(check):** a weak match, or not the last take. Look at the words and decide.
- **Removed speech:** a good ad-lib that is not in the script stays. A false start, "let me say that again", or a repeat goes.
- Each range is `[first_word, last_word]` using the `#` numbers. Ranges play in the order listed.

No script: the same command without `--script` keeps every word. Read `transcript.txt` and take out repeats and false starts in `keep.json` yourself (look for a phrase said twice in a row, "sorry", "let me start over", long pauses before a restart).

## 3. Show the cut list (plain words)

Before building, tell the member in one or two lines what goes (no stop; they can say "put that word back" at any time, and the word's range goes back into `keep.json` and the cut is rebuilt), for example: "Cutting 14 spots, 2 min 10 s in all. The biggest: 0:42 to 1:05, you restarted the intro. Keeping the last take of each line." Then carry on.

**Line swap:** when the member re-records one line ("the price changed"), transcribe the new take as an extra file, put its range in `keep.json` in place of the old line's range, and rebuild.

**Sync check:** after the build, compare the cut's length with the sum of the kept ranges (`ffprobe`); if they differ by more than a frame, or lips look late in the preview, rebuild that segment.

## 4. Build the cut

```
python "<skill>/scripts/build_cut.py" "Edit/cut/words.json" "Edit/cut/keep.json"
```

Inside the kept ranges it drops filler words (um, uh, erm) and shortens every pause longer than 0.35 s, with a tiny fade at each cut so there are no clicks. It writes `cut_plan.json` (each segment: file, in, out, its place in the cut), `cut_words.json` (each kept word with its time in the CUT: captions and graphics use this), `cut_audio.wav`, and `cut_text.txt` (read it against the script).

Looser or tighter: `--max-pause 0.5` (more air), `--keep-fillers`, `--pad-in`, `--pad-out` (sound kept around the words, in seconds).

## 5. Clean the sound (default yes; skip if the member says no)

```
python "<skill>/scripts/clean_audio.py" "Edit/cut/cut_audio.wav"
```

Takes out low rumble, reduces steady hiss, and sets loudness to -14 LUFS (where YouTube plays). Writes `cut_audio.clean.wav`, the same length, so every word time stays right. Say plainly: it does not remove room echo or fix a distorted recording. For those, ElevenLabs' voice cleanup can help if the member has it (step 5).

## 6. Check the cut in the preview (no render)

Build the project with the cut only (step 4 adds the look on the same project later):

```
python "<skill>/scripts/make_project.py" "Edit/cut/cut_plan.json" --out "Edit/video" --audio "Edit/cut/cut_audio.clean.wav"
```

Add `--fit contain` for screen shares and slides (keeps the whole picture). Then, inside `Edit/video`:

```
npx --yes hyperframes@latest lint
npx --yes hyperframes@latest preview --background --no-open
```

`lint` must show 0 errors. `preview` prints a local address; give it to the member (in the Claude desktop app, open it in the built-in browser for them). Stop it later with `npx --yes hyperframes@latest preview --stop`.

Say: "Play it and tell me what to change, with the time from the player. For example: 1:23 cut this sentence, 2:05 keep the first take."

## 7. Changes

Map each time the member gives to words in `cut_words.json`, find those words in `keep.json` by `id`, change the ranges, and run 4 to 6 again. When the member says the cut is good, write it in PROGRESS.md. Do not render the cut on its own: step 4 renders once, with the look.
