# Transcript

Every edited video gets its transcript saved as files in the project's `Transcripts/` folder, every time: `[Video Title] - Transcript.txt` (timestamped lines like `[00:00:12] text`; always keep the timestamps, because the YouTube chapters in the description are built from them) and `[Video Title] - Transcript.srt`. The YouTube title, description, chapters, captions, and the blog are written from it, so nobody waits hours for YouTube's captions. For a clip or short, save it in the same folder, named like the reel (`Reel 1 - [hook] - [Video Title] - Transcript.txt`).

Use the first path that is available, in this order.

| # | Path | What it needs | Notes |
|---|---|---|---|
| 1 | **Whisper on the computer** (`scripts/transcribe.py`) | Setup done (references/setup.md). Free, nothing uploaded. | A time on every word, which the cut and captions need. Write the .txt and .srt from `Edit/cut/words.json` (below). |
| 1b | **Groq, fast and free** (`scripts/groq_transcribe.py`, same arguments) | A saved key (setup.md, 3b) | Same files and word times in seconds. Sends a small audio file only. Use it on the `light` profile, with several edits queued, or when the member asks |
| 2 | **A transcript connector** the member already has (ElevenLabs, vidIQ) | That connector | Uses their credits. Ask before using it. Word times may be rougher. |
| 3 | **The member pastes it** | Nothing | Save it as the .txt. No word times, so the cut is done by hand. |

Make the files with:

```
python "<skill>/scripts/export_transcript.py" "Edit/cut/words.json" --out "Transcripts/[Video Title] - Transcript"
```

After the edit is approved, run it again on `Edit/cut/cut_words.json` so the times match the final video.

- **Not a transcript source:** YouTube's own captions only exist after the video is public, which is the wait this step avoids.
- A machine transcript mishears names, brands, and numbers. Read it against the script and the row, fix what you are sure of, and put [confirm: ...] on anything you are not. Never invent a word.
- Log which path was used in the row's Log: "Transcript: Whisper", "Transcript: [connector]", or "Transcript: pasted by the member". Tick Transcript saved.
