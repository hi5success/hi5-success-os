# Jobs 4 and 6: motion, the check, review, render

Goal: the cut built from the approved storyboard (b-roll, motion graphics, name tag, punch-ins, music, end card; captions on shorts only), reviewed by the member in the preview, then rendered once. Read the installed `hyperframes` skill before writing graphics: it is the reference for how a project works.

## 1. Edits by video type

| Type | Edits that fit |
|---|---|
| **Talking head** | Tight cut, a hook in the first 3 seconds, b-roll on every topic or place named, a motion graphic on each list, number, or step, the name tag the first time on camera, a slow zoom or punch-in (scale 1.0 to 1.12) every 4 to 8 seconds of talking (calm mode; 2 to 4 in fast mode), music under the voice. No captions on a long-form |
| **Property tour** | Order: outside, entry, main rooms, best feature first or last. Short room and feature labels from the listing facts only. Light music if the member has licensed music. No captions over the room |
| **Community tour** | Place-name labels, a map card with drive times, music. Describe places, never people |
| **Interview or podcast** | Lower thirds the first time each person speaks, captions, the strongest answers for clips |
| **Screen share or slides** | `--fit contain`, trim the start and end, captions only if wanted, no color changes |
| **Other** | Ask one question: "What should this feel like?" with A, B, C options |

## 2. Build the project

Start from the cut with the look's built-in pieces:

```
python "<skill>/scripts/make_project.py" "Edit/cut/cut_plan.json" --out "Edit/video" --audio "Edit/cut/cut_audio.clean.wav" --lower-third "Name" "Title" --end-screen --calling-card "Content/Brand/Video Look/calling-card.json" --disclosure "disclosure line exactly as saved" --logo "Content/Brand/logo.png"
```

- If the member has their own look (`Content/Brand/Video Look/look.css`), copy it over `Edit/video/look.css` after the script runs.
- `--end-screen` (every YouTube long-form, with `--calling-card` for the contact lines) makes the last 20 s of the exported video the end screen, when YouTube shows its recommended videos. The member keeps talking: the close clip (about 20 s, the script's `END SCREEN` line) shrinks into a frame on the left, and the right side shows "Watch this video" over an empty slot where YouTube Studio places the next-video element, their name and contact lines, and a round slot for the subscribe element. Nothing static is added after the talking ends. Keep b-roll and graphics off those 20 s. The script names one next video ("If you're still searching in Sugar Land, watch this next"): note it in the row so the YouTube role picks that video in the end screen. - **Shorts and reels** end on the member's calling card every time (`--calling-card "Content/Brand/Video Look/calling-card.json"`, 4 s: round photo, name, title, contact pills, brokerage logo) instead of `--end-card`. When the short is a clip of a long video, add `--full-video "Long video title"`: a 3.5 s "Watch the full video on YouTube" card with the title and handle comes first (default). In setup, offer once: A) separate watch card, then the calling card (default), or B) one combined card; B saves `"layout": "combined"` in `calling-card.json`. No 20 s end screen on shorts. The first time, ask once for the card details (photo, name, title, up to 4 contact lines such as email, site, Instagram and YouTube handles, brokerage logo, YouTube handle) and save `calling-card.json` beside the photo; never put a phone number or address on it unless they ask.
- No disclosure line saved yet: use `[DISCLOSURE LINE]` and point it out.
- Long-forms have no captions (add `--captions "Edit/cut/cut_words.json"` only when the preferences say `captions_long_form: yes`; older files may say plain `captions`). Shorts get them unless `captions_shorts: no`.
- Leave out the lower third or the end card when Video Preferences say so.

Then add graphics in `Edit/video/index.html`:
- **Library first:** reuse a template from `Content/Brand/Video Look/templates/` (or the Hi5 real estate pack, look/components.md) before building anything new.
- One graphic per approved storyboard frame (components from `references/look/components.md` are the starting point), built from `Edit/storyboard/approved-frames/`, keeping what the member approved and adding only the motion.
- **Timing from the words:** find the words in `cut_words.json` where the idea is said. The graphic starts on the first of them; each bullet, number, or step appears on the word that says it. Never guess times.
- **The speaker:** graphics never enter the keep-out zone (the face, half a face width around it, and the space above the head; editing-primer.md, 3b). Put the graphic on the free third, or go full screen for a moment.
- **Stills first:** critique each graphic as a still on its frame (editing-primer.md, 3d) before animating it.
- Big videos: build graphics in parts (one per section), with subagents when available, then join them.

## 3. The check (job 6), before the member sees it
**Two passes, frame by frame** (snapshots every 0.5 s around each graphic, or `--at` a list of times): pass 1 looks only at graphics and motion (timing on the word, text fits, nothing cut off, nothing over a face); pass 2 looks only at the person and the sound (lips in sync, no jump that looks broken, no clipped word). Fix only the bad seconds, never rebuild the whole thing. Each fix that came from a mistake becomes a line in `## Rules learned` (step6-learn.md) so it does not happen again.

Inside `Edit/video`:

```
npx --yes hyperframes@latest lint
npx --yes hyperframes@latest check
npx --yes hyperframes@latest snapshot --at 5,60,120
```

`lint` must show 0 errors; fix what `check` reports. Look at the snapshots (pick times with graphics): text readable, nothing over the face, nothing cut off, captions not covering a graphic. Run the pre-review check on every word on screen.

**Quality gates.** The member sees nothing until all six pass. Fix and re-check; never show a preview that fails one:
1. **Mechanics:** lint 0 errors, no black frames or gaps, audio and picture in sync, the length is right.
2. **Story:** the hook lands in the first 3 seconds, every topic named in the script has its b-roll or graphic, and it ends on the call to action and end card.
3. **Visual:** nothing covers a face, the text fits and is readable on a phone, the brand colors and fonts loaded (not a fallback font).
4. **Audio:** the voice is clear, the music sits under it, and no clip's own sound leaks.
5. **On-screen words:** captions (shorts) match the transcript, every number on screen has its source, and nothing is invented.
6. **Cold viewer:** watched with no context, does the first 5 seconds make you want the rest? If not, tighten the hook.
Write one line per gate in PROGRESS.md ("gates: 6/6").

## 4. Review in the preview (no render)

```
npx --yes hyperframes@latest preview --background --no-open
```

Give the member the address (open it in the built-in browser for them when you can). "Tell me what to change, with the time from the player, for example 2:14 the list comes in too late." Fix each note, run `lint`, and the page reloads. A general preference ("less text everywhere", "slower") is a rule: apply it everywhere and note it for step 6.

## 5. Render (after the member approves)

Follow the computer profile (setup.md, 3b): `light` adds `--low-memory-mode` and never renders while a transcription runs; `standard` adds `--workers 1` and runs one render at a time; `full` uses the defaults. Check `render --help` first, since flags change.

Ask once: "I'll render at 1080p. Want a faster smaller copy for review, or 4K?" Run `npx --yes hyperframes@latest render --help` first (flags change between versions). Inside `Edit/video`:

```
npx --yes hyperframes@latest render --quality delivery --output "../../Export/[Video Title] - Final.mp4"
```

- Review copy: `--quality draft`, named `[Video Title] - review.mp4`.
- 4K: add `--resolution 4k` (vertical: `--resolution portrait-4k`). Footage only gains if the raw files are 4K.
- A render takes a while (measured: a 24 second vertical draft in about 70 seconds on 4 cores). Run it in the background and say so.
- Check the file: not empty, `ffprobe` shows the full length, a few frames look right. Then give the full path.

## 6. Shorts

For each clip from "Find the clips" (cut times START to END):

```
python "<skill>/scripts/make_project.py" "Edit/cut/cut_plan.json" --out "Edit/shorts/reel-1" --audio "Edit/cut/cut_audio.clean.wav" --captions "Edit/cut/cut_words.json" --size 1080x1920 --range START END --end-card "Call to action" --disclosure "..."
```

- `--fit cover` (default) fills the frame from the center, right for a talking head. For a screen share, use `--fit contain`, or ask the member which part of the screen to keep.
- Captions sit higher on vertical, clear of the apps' buttons.
- On a cropped talking head the face fills the frame: in the snapshot, captions must sit on the shirt, under the chin. If they touch the face, lower `--cap-bottom-v` in that project's look.css.
- Lint, snapshot, preview the first one, get the OK, then render each to `Export/Shorts/Reel N - [hook] - [Video Title].mp4`.
