# Learn from this edit (end of job 6)

Goal: the next video is faster and closer to what the member likes. Members do not build their own skill; this skill keeps their choices.

## Series: every video in a series matches
Each video belongs to a series (ask once when a new one starts: "Is this part of a series? For example Area Guides or Market Updates." Default: the channel). A series keeps its own design in `Content/Brand/Video Look/series/[Series]/`: `look.css` (colors, fonts, sizes, built on the brand look), `templates/` (every approved graphic), and `style-refs/` (the screenshots the member likes). A new video in a series uses that look and those templates first, and builds something new only when nothing fits, in the same style. A new series starts as a copy of the brand look.

## Learn from every pick (automatic)
After each storyboard round and each preview note, update the series design without asking, and write one dated line per change in `Content/Brand/Video Look/design-log.md`:
`2026-12-08 | Area Guides | picked "departures board" over "cards" for topic lists | rule: topic lists use the board | templates/topic-board.html`
- A pick: its frame goes into the series `templates/`, and the kind of choice becomes a rule when it repeats (picked twice the same way).
- A rejection: note what was passed over, so the same option is offered less.
- A note ("too big", "more luxury"): change `look.css` or add a rule at once, and use it from the next frame on.
The member can say "show my design log" (show the last 10 lines in plain words) or "undo that" (reverse the last change, or the one they name, and log the undo). Never delete the log.

## At the end of an edit
Say in one line what was learned ("Saved 3 new templates and 2 rules for Area Guides. Say 'show my design log' to see them."), then:

1. **Templates:** copy each approved graphic (and approved storyboard frame) to the series' `templates/<name>.html`, with the script line it was made for in a comment. Next time, build from a template first and make something new only when none fits.
2. **Rules:** add each general preference, and each mistake the check caught, to the preferences file's `## Rules learned` (`Content/Brand/Content Preferences - [brand].md`) (or `Content/Brand/Video Preferences.md` until that file exists), one line each with the reason, for example "Max 6 words on screen: hard to read on a phone." Never remove a line without their OK.
3. **Defaults:** platforms, frame size, captions on or off, sound clean-up, the speaker's position, render size, Pro or Beginner graphics.
4. **Edit Log:** follow ../../hi5-content-plan/references/learning-edits.md for notes that came from a revision.

Video Preferences is for editing style only: never passwords, logins, or personal information.
