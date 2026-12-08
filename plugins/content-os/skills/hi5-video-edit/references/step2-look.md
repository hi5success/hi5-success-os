# Job 3: the video look (design system)

Goal: every video looks like the same channel. The look sets colors, fonts, caption style, how things move, where the speaker sits, and a ready component for each graphic used often. Without one, graphics fall back to a generic AI look.

## Style references: "show me what you like" (every member, first run)
Taste comes from examples. Ask for 2 to 4 (more is fine), any mix of:
| They give | What Claude does |
|---|---|
| **Screenshots or images** | Look at them directly. |
| **Pinterest pins or boards** | Open the link and look at the pin images. A board: the first 6 to 10 pins. If it will not open (sign-in wall), ask for screenshots. |
| **A website** | Screenshot it at 1920 wide (Playwright, or the browser tool) and read its real colors and fonts from the page, not from the screenshot. |
| **A sample video file** (short or long) | Grab a frame every few seconds with FFmpeg (`ffmpeg -i "sample.mp4" -vf fps=1/3,scale=960:-1 "Edit/look-refs/f%02d.jpg"`) and look at the frames with graphics on them. |
| **A Prompt Motion pick** (prompt-motion.com: a gallery of motion graphics made with Claude) | Suggest it when they have no motion examples. They paste the page link, or the prompt the site lets them copy. Watch the preview (grab frames as for a video) and read the prompt as a description of the movement only, then build that motion in their look. Never copy it into the skill or share it on. |
| **A video link** (YouTube, Instagram, TikTok) | Download it on the member's computer when the site allows it, and grab frames the same way; if not, ask for 2 or 3 screenshots of the moments they like (a timestamp each helps). |
Save every reference in the series' `style-refs/` folder (a link goes in `style-refs/links.md` with the date).

**Describe the look back before saving anything**, in 4 to 6 plain lines, and ask "Is that it?": for example "Dark, near-black backgrounds with one sage accent; big serif headlines, small clean body text; graphics slide in fast and settle softly; lots of empty space; numbers shown huge; the speaker framed in a rounded box." Fix what they correct, then build the look from it (below) and show 3 test stills (a title, a big number, a list) in it.

## Beginner: the ready-made Hi5 look (default)

The skill ships one: `references/look/look.css` (colors, fonts, captions, lower third, end card) and `references/look/components.md` (the graphics set and how to build each one in HyperFrames). The member does nothing, or adds three things:
1. **Logo** (PNG with a clear background) in `Content/Brand/`.
2. **Brand colors and fonts**: read the Style Guide and Brand folder first; ask only if neither has them.
3. **Headshot or a still** for covers.

Save their choices in `Content/Brand/Video Look/look.css`: a copy of the Hi5 look with their colors, fonts and logo swapped in. That copy wins over the shipped one in every project. Show one snapshot of a caption and the end card with their colors before going on.

## Pro: build the member's own look

When the member wants their own (Video Preferences `Graphics: pro`, or they ask), ask in one message, skipping what the brain already has:
1. **Existing brand** (website, slides, brand guide): reuse its colors and fonts, in a separate version made for video. Never edit their existing files.
2. **Platforms:** YouTube (16:9), Shorts, Reels, TikTok (9:16), LinkedIn (1:1, 4:5, 16:9). This sets frame sizes and the safe areas the apps' buttons cover.
3. **References they like:** 5 to 10 links or screenshots of motion graphics. If they have none: creators in their niche on YouTube and Instagram (a timestamp per video is enough), Dribbble or Pinterest ("motion graphics", "kinetic typography", "explainer video"), 21st.dev, Refero. If a link will not open, ask for a screenshot.
4. **Audience, niche, their main pain points, and 2 or 3 creators in the niche** whose videos do well. Look for the patterns that work for that audience.
5. **Graphics they use often:** bullet lists, pros and cons, steps, flowcharts, numbers, quotes, comparisons, maps, screenshots.

Build it in HTML and CSS, because HyperFrames is HTML and the same code goes straight into the video:
- **Colors:** background, surface, text, muted, one or two accents. Text must read on a phone in sunlight.
- **Type:** heading and body fonts that load from a link (Google Fonts) or files the member has. On 1920x1080, body text at least about 40 px, headings 80 to 140 px; bigger on 1080x1920. Few words per screen.
- **Motion:** one entrance, one exit, the easing, and exact durations (about 0.3 to 0.6 s for an element, 0.5 to 0.8 s for a scene change), so every graphic moves the same way.
- **Layout and camera:** where the speaker sits in each format, as fractions of the frame, and the safe areas. Graphics never cover the speaker.
- **Captions:** font, size, position, words at once, how the spoken word is highlighted.
- **Components:** one small HTML file per graphic type, with its in and out animation and clear places for text.
- **Room to be creative:** when an idea fits no component, design something new with the same colors, type and motion.

**Show it as a live artifact** (the Artifact tool), so the member can comment on any part. Read the comments each round, change what they ask, publish again to the same link, until they approve. Without an Artifact tool, save `preview.html` in the look folder and have them open it from their computer.

**Save** the approved look to `Content/Brand/Video Look/`: `look.css`, `components/` (one HTML file each), `motion.md`, `layout.md`, `captions.md`, `preview.html`, and `fonts.md` (which fonts and where they come from). Every later video reads it.

## Real estate rules built into every look

- Map and area graphics show place names and drive times only. No "family-friendly", "safe", "up-and-coming", school or safety ratings, or anything about who lives in an area.
- Numbers on screen come from the script, the row, or the member; otherwise [confirm: ...].
- The end card carries the member's disclosure line exactly as saved on their Compliance page, and the brokerage name where their rules require it.
