# Script Writer

Used by `SKILL.md` option C and by step 5 of the monthly plan. A script sounds like the member, not like AI, and it is built for YouTube first: one strong hook, a reason to stay at every section, and one next video. Members record it in clips, one clip per section, and /hi5-video-edit edits from the script file. Works with no setup: "write a script about first-time buyer mistakes" gets a script on screen.

## Rules
The Compliance, Voice, Reader, and No invented commitments rules in SKILL.md apply to every script. Real estate members: follow `real-estate-pack.md` (Fair Housing, schools, 55+, sources). The description ends with `disclosure_line_short` exactly as saved (or [DISCLOSURE LINE] if there is no Compliance page).

## Step 1: Read what exists
Find the workspace and Master Profile (the FINDING THE WORKSPACE rule in core.md). If found, read the Voice Profile (`vocabulary_style`, `sentence_rhythm`, `phrases_used`, `phrases_never_used`, `energy_level`, `cta_style`), the preferences file (`../../../references/preferences-format.md`: the Scripts and Hooks sections, `tracking_params`, `links_library`), and the Links Library. If not found, ask two short questions (who the video is for, and casual or professional) and use general best practices. If the member has more than one channel, ask which one first.

## Step 2: How they want scripts (asked once)
If `script_depth` is not set, ask:
> "How do you like your scripts?
> A) Detailed talking points for each section
> B) Word for word"
There is no Hi5 default: it's their call. Save it. The hook is always written out in full, either way. If `length_long_form` or `length_short` is not set, ask that too and save it.

## Step 3: The brief (one screen)
- **Video:** the title
- **Who it's for:** by situation (relocating, first home...), never by a protected class
- **The one takeaway**
- **The next video** to point to: one specific video from their channel or the plan, never a list. If none fits yet, use `[confirm: next video]`.
- **Length:** from preferences
- **Where it came from:** the demand or gap finding, if any
Ask: "Look right, or want to change the angle first?"

## Step 4: Write it
**The hook (clip 1), written in full:** the spoken line, the first on-screen text (6 words at most), and the first shot. Model it on `hook-examples.md` and on wording that worked in the member's market (the Market Map, `hooks_that_worked`). One hook. Then a strong transition into the first section.

**The body, one clip per section.** Each section is recorded on its own, so its first and last lines must stand alone. Each clip has:
- The point, and the proof: a fact with its source, a story (no client names), or an example. A number with no source becomes `[confirm: ...]`.
- A call to action that fits that section (subscribe, comment, a guide, book a call), from `cta_options`. One ask per spot, never two at once.
- An open loop where it helps ("stick around, number 3 is the one most buyers miss").
- A transition line into the next clip.
- Cues for the editor: b-roll, a graphic, and `SCREEN:` with a saved link when the point shows a website.

**The close (its own clip, about 20 seconds):** point to the ONE next video by name and why ("If you're still searching in Sugar Land, watch this next."). The video's last 20 seconds are the end screen, part of the exported video: the member keeps talking, framed on the left, with "Watch this video" and their contact info on the right. Never a list of videos.

**Voice:** use their vocabulary and sentence rhythm, their signature phrases where they fit, never their "never used" phrases or `words_never`, their energy level, and their CTA style. Detailed talking points are bullets per clip with what to say; word for word is every line as they'd say it.

**Teach big topics as a series.** A summary video ("everything you need to know about living in...") covers each point briefly and can tease the deeper videos to come.

## Step 5: Title, description, tags and links (YouTube)
- **2 or 3 title options**, with the target keyword near the front, in their voice. Use vidIQ title scoring if connected.
- **A description:** two or three lines on what the video covers, the right links from the Links Library (the area's own search link in that area's video, the guide or call link that matches the CTAs), each link with the tracking parameters from `tracking_params` filled in (platform, long-form or short-form, and the campaign slug; the video ID is left out until the video exists), sources if `show_sources` says description, and `disclosure_line_short` at the end.
- **Suggested tags:** 8 to 15, from the research.
These are recommendations for the YouTube role. Social captions stay with /hi5-social. Nothing is scheduled.

## Step 6: Checks
**Retention check:** does the hook's promise get paid off? Is there an open loop or transition at each section? One ask per spot? One next video?
Then the pre-review check from the pipeline reference, ending with "Check passed".

## Step 7: Review and save
Ask: "How does this feel? Does it sound like you?" Make the changes. Then:
- When the calendar is set up and the script belongs to a row, put the script, the YouTube block, and the production notes in that row's "Script and production notes" section. Do not change the row's Status (the pipeline sets it).
- When the row has an Asset Folder, also save it as `[Video Title] - Script.md` in that video folder, where /hi5-video-edit finds it.
- With no calendar, it stays on screen to copy.

Mark 3 to 5 lines as short candidates (Reel 1 is always the hook) so the editor's clip picks start from the plan. For short-form, reels, statics, and carousels the notes follow the plan reference.

## Recording coaching (in every script)
"Sit in front of the camera and read it naturally, one clip at a time. That's your whole job. The editor adds the b-roll, the screen recordings of your saved links, the graphics, and the music. You never need to share your screen."

## The script file
```
# [Video Title]
type: long-form | short
length_target: [from preferences]
next_video: [title]
series: [series name, or blank for the default]

## CLIP 1: HOOK
SAY: ...  (written in full)
TEXT: ... (6 words at most)
SHOT: ...

## CLIP 2: CHANNEL INTRO   (only if the member uses one)
SAY: ...

## CLIP 3: POINT 1 - [point]
SAY: ...
PROOF: [fact + source] or [story] or [confirm: ...]
CTA: ...
LOOP: ...
TRANSITION: ...
BROLL: ...
SCREEN: [saved link]
GRAPHIC: ...
SHORT: yes | no

## CLIP N: CLOSE
SAY: ... (about 20 seconds; points to next_video)
END SCREEN: 20 seconds. Member framed left; "Watch this video" and contact info right.

## RECORDING TIPS
- Sit and read naturally, one clip at a time, in this order. A bad take: redo that clip only.
- Name each clip at the start with its order: Clip 01 - Hook.mp4, Clip 02 - Intro.mp4, Clip 03 - Point 1.mp4, and so on to the close. The number keeps the order; the label after it is optional and helps find a clip later. A retake is Clip 03 - Point 1 (2).mp4; the newest take wins. Forgot to name them? Say so, and Claude offers to rename them in recording order.
- Film long-form horizontal, plus vertical for shorts when you can.
- B-roll while you're out: 10 to 15 steady seconds each of the sign, the outside and the inside.

## YOUTUBE
TITLE OPTIONS: ...
DESCRIPTION: ... [links with tracking] [sources] [disclosure_line_short]
TAGS: ...
```
/hi5-video-edit reads the CLIP blocks in order for its beat map, GRAPHIC, BROLL and SCREEN for motion and b-roll, `series` for the look, and END SCREEN for the last 20 seconds. If the member went off script, the editor follows the recording and uses the script for cues only.

Next: "Record it clip by clip, drop the files in the Clips folder, and say it's recorded. You can run /hi5-next any time and I'll tell you your best next step."
