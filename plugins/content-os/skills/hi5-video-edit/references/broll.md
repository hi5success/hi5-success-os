# B-roll, effects and sound (job 5)

Every long-form gets b-roll: a cutaway on every line the viewer can picture (a place, a thing, an action), 2 to 5 seconds each, with the voice going on underneath. Plan it on the storyboard (job 2) so the member approves the shots first.

## Where the clips come from (in this order)
1. **The member's own footage.** Ask once: "Do you have drone, driving, or walking footage of this area?" Look in the video's `B-Roll/` folder, then search the library (`broll_log.py find --library "Content/B-roll" katy park`). Their own footage of the real place always wins.
2. **Free stock** (Pexels, Pixabay). Download on the member's computer (the sites often block cloud servers). Use clips of the real area when they exist; a generic shot is labelled as such on the storyboard ("Houston-area street, not Cinco Ranch"). Never pass off a shot of another place as the named one.
3. **The website itself** when the line names a page or a saved link ("what $500K gets you in Houston"). Members never share their screen: Claude opens the saved link (from the script's PROOF or BROLL line) in a browser on the member's computer, takes a full-page screenshot at 1920 wide (Playwright), and builds it in the edit as a slow scroll or zoom to the part being talked about, with a highlight box drawn on the key listing, price or number. Hide anything personal (logins, other people's names), and show the page as it was that day (date in small text).
4. **Free royalty-free images** (Pexels, Pixabay, Unsplash) for stills, with a slow push. Same credit rules.
5. **Canva**, if the member has it: Claude says what to make or find (a graphic, a stock photo or clip from their Canva library, a Canva AI image), the member downloads it into the video's `B-Roll/` folder, and Claude places it. Their Canva plan covers it, so no extra cost.
6. **AI clips** (step5-ai-upgrades.md): last, only after showing the price, and never presented as real footage of a real property or neighborhood.

Always the cheapest option that gives the best result: go down this list in order and stop at the first that works.

Save every clip in `Edit/broll/` and one line per clip in `Edit/broll/credits.md`: file, source page, creator, license, date downloaded. The YouTube role copies credits into the description when the license asks for it.

## Placing it
- Cut to b-roll on the word that names the thing ("the lake", "the market"), not before.
- Slow push (scale 1.0 to 1.08 over the shot) on stills and static shots.
- Mute the clip's own sound unless it is the point; the voice stays on top.
- Fair housing: show places (streets, parks, trails, shops, homes from the street), never who lives there, and no shots built around people's race, religion, family, age, or disability. No shots that rate schools or safety.

## Effects pack (pick by feel, use sparingly)
- **Text behind the head:** a big word sits behind the speaker (needs a cutout of the speaker; skip it when the background is busy).
- **Cards fly out on a list:** each item lands on the word that says it.
- **Number roll-up:** digits spin and settle; a teaser (`$XXX,XXX`) when the real number comes later.
- **Punch-in on a key word:** scale 1.0 to 1.12 in about 0.3 s.
- **Quote pop-out:** the key line of a section types out and comes toward the viewer, 2 to 4 s, at most about once every 1 to 2 minutes.
- **Keyword captions** (shorts only): just the key words, big, in the brand accent.
The member can say a feel ("punchy", "calm and luxury") and Claude picks from the pack.

## Sound
- Clean the voice first (`scripts/clean_audio.py`).
- A soft sound effect only when a graphic lands (a whoosh or tick at about -24 dB), never on every cut. Use a free library downloaded on the member's computer, with a line in `credits.md`.
- Final loudness: about -14 LUFS for YouTube, Instagram and TikTok (`ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy out.mp4`).

## Music
- The member's own licensed music first, then a free library whose license covers YouTube (note it in `credits.md`).
- Under the voice at about -20 dB (duck it, never compete with the words); up at the hook and the end card.
- Ask once per brand for the feel (calm, upbeat, cinematic) and save it in Video Preferences.

## The b-roll library ("log my b-roll")
Members film short clips while they are out (restaurants, parks, shops, home tours, drives), drop them in one folder, and say "log my b-roll".
1. `python "<skill>/scripts/broll_log.py" scan "<folder>"` lists each clip's shape (horizontal or vertical), length and date.
2. Ask in one message what each group shows: the place ("Pho Saigon, Mason Rd") and the type (Restaurants, Parks, Shops, Home tours, Neighborhoods, Drives, Events, Office, Other).
3. Ask the media permission question once for the batch (below).
4. File each one: `broll_log.py file "<clip>" --library "Content/B-roll" --type "Parks" --place "Cinco Ranch lake trail"`. It moves into `Content/B-roll/[type]/[place]/` with a row in `index.csv`. Nothing is deleted.
5. Say how many were filed and how many were vertical only. Tips, once in a while: film 10 to 15 steady seconds, **film horizontal as well as vertical** (long-form needs horizontal), get the sign, the outside and the inside, and keep people's faces out of frame.

## Media permission (one question per batch)
When the member adds photos or video they did not film in this recording, ask once: "Do you have permission to use these files? (yes / no)". No copyright lecture. Log the answer with `broll_log.py permission --log "Content/B-roll/media-permissions.csv" --member "<their name>" --answer yes "<file>" ...` (date and time, member, answer, file names; no IP address). On a no, leave those files out of the edit. Stock downloaded by Claude is logged in `credits.md` instead.
