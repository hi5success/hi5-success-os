# Job 2: the beat map and storyboard (every long-form; the key stop)

Goal: the whole video, frame by frame, next to the script, as a live artifact. The member picks one option per frame and comments. Their picks become the plan for motion (job 4) and start their template bank. Nothing renders until they have picked.

Cover every moment the picture changes: the hook, the name tag (small, bottom left, about a third of the frame wide), each topic (with its b-roll shot and graphic), each data graphic, the call to action, and the end card. Show the b-roll planned for each moment (a still or a drawn stand-in labelled "B-ROLL: ..." with its source). Data graphics show blanks (`$___`) until the numbers come from a dated public source or the member; never invent a number.

## The beat map (before any frame is drawn)
Split the cut into beats (a sentence or short thought each, from `cut_words.json`). For each beat, choose what the viewer sees: **the speaker**, **a small graphic beside the speaker**, **a full-screen graphic**, or **b-roll**.
- A beat gets a graphic only when the speaker says a number, a list, a step, or something the viewer can picture. Everything else stays on the speaker or b-roll.
- Aim for graphics and b-roll on 1/4 to 1/3 of a calm video (1/3 to 1/2 of a fast one), busiest at the hook, the re-engage beat and the end (editing-primer.md, section 2). Count it and write the share on the page ("graphics and b-roll: 29% of the time").
- Every number spoken matches the number on screen, word for word.
- Clip by clip (the first few videos): one beat map and storyboard per clip.
- Script cues from the content plan: `SCREEN: [saved link]` becomes that page as b-roll (broll.md, source 3, never a screen share); `END SCREEN: 20 seconds` on the close clip means build with `--end-screen` and name the header's `next_video`. CTA, LOOP and TRANSITION lines are spoken and need no edit action.
Then check the stills before publishing: nothing over a face, no text off the edge or under the apps' buttons, and every word readable at phone size.

## 1. Ask (one message)
1. "How many options per frame? I suggest 3, with one creative one that is clearly different."
2. "Should each frame play its animation when you hover over it? Takes a bit longer, but you see the motion first." Default yes.

## 2. Plan the frames
- Split the script into sentences or short paragraphs, one row each.
- One finished frame for each idea where the picture actually changes, not one per second. A 10 minute video is often 40 to 80 frames.
- Use a component from the look where one fits; otherwise design something new with the look's colors, type, and motion.
- Keep the speaker's space free in every frame (from the look's layout). Few words on screen: the voice says the sentence, the screen shows the one idea.
- If `Edit/cut/cut_words.json` exists, put the cut time next to each row.

## 3. Build the page
Copy `<skill>/assets/storyboard.html` to `Edit/storyboard/storyboard.html` and fill only the JSON in `<script id="data">`: `size` (1920x1080 or 1080x1920), `fonts` (stylesheet links), `camera` (the speaker's box as fractions of the frame), `face` (a full-frame still of the member as a data URI with `camera` 0, 0, 1, 1, so frames show over the real shot), `"cutaway": true` on options that hide the speaker (b-roll, full-screen graphics), and `rows`, each with `frames`, each with `options` whose `html` is the full frame in inline HTML and CSS. Frames use single-quoted style attributes, so write font names unquoted (`font: 700 90px Playfair Display, serif`). Use CSS animations that end on the finished frame (`animation-fill-mode: both`); the page plays them on hover. Scripts inside a frame do not run.

The still: `ffmpeg -ss 5 -i "Clips/part1.mp4" -frames:v 1 -vf scale=480:-1 "Edit/storyboard/face.jpg"`, then base64 it into `data:image/jpeg;base64,...`. Pick a moment where the member looks at the camera.

Build long videos in batches of rows (subagents, when available), then join the JSON. Open the page and fix frames that overflow, cover the speaker, or have small text before showing it.

## 4. Show it as a live artifact (no copy and paste)
1. Publish the page with the Artifact tool, then declare its capabilities `{"db": {}, "comments": {}}` (declare first on a page that already exists, then publish). Give the member the link.
2. The member clicks one option per frame and types notes. Every click saves to the page's database (`picks/latest`) by itself.
3. They press **Send picks to Claude**. Where Claude can be reached from the page, that posts the picks as a comment to Claude. Either way they are saved, so the member only has to say "done" (or "my picks are in") in the chat.
4. Read them with `db_get` (path `picks/latest`) and read any comments on frames with `read_comments`. Never ask the member to paste. **Copy picks** is only a fallback for when the database can't be reached.
5. Change the frames, publish again to the same link, and repeat until every frame has a pick and they approve.

Without an Artifact tool, have them open the file from their computer and give notes in the chat.

## 5. Save
Save the picks as `Edit/storyboard/picks.json` and each picked option as `Edit/storyboard/approved-frames/<frame-id>.html` with the script line in a comment at the top. Motion (job 4) builds from these. Then learn from the picks right away (step6-learn.md, "Learn from every pick"): the picked option, the ones passed over, and every note update the series design and the design log.

In a series, start every frame's options from the series' templates, so the videos match.
