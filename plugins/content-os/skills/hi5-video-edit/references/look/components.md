# Hi5 look: the graphics set

Beginner videos use only these, built from `look.css` (or the member's copy in `Content/Brand/Video Look/`). `make_project.py` adds captions, the lower third, and the end card itself. Claude builds the others in the HyperFrames project when the script calls for them, up to about one every 30 to 60 seconds, timed to the words that say them (`cut_words.json`). Read the installed `hyperframes` skill for how to add a timed element and its GSAP animation.

| # | Component | Use it when the speaker... | Content rules |
|---|---|---|---|
| 1 | Captions | always (members can turn them off in Video Preferences) | The spoken words only, 1 to 2 lines, the current word in the accent color |
| 2 | Lower third | first appears on camera | Name, title, and brokerage if their Compliance page requires it. Small: about a third of the frame wide at most, bottom left inside the safe margin, below the chin, never over the face |
| 3 | Three-point list | lists two to four things | Few words per point; each point appears on the word that says it |
| 4 | Big number | says a number that matters | Only numbers from the script, row, or member; else [confirm: ...] |
| 5 | Steps | walks through a process ("how escrow works") | 3 to 5 steps, numbered |
| 6 | Pros and cons | weighs two sides | Two columns, short lines |
| 7 | Map card | names a place and a drive time | Place names and drive times only |
| 8 | Quote card | quotes a real, approved review | Never an invented or edited quote |
| 9 | Chapter card | starts a new section of a long-form | 2 to 5 words |
| 10 | End card | the video ends | Call to action, logo, disclosure line. YouTube long-form: the last 20 s are the end screen (`--end-screen`): the speaker keeps talking in a frame on the left, "Watch this video", contact lines and the slots for YouTube's next-video and subscribe elements on the right. Shorts and reels: the calling card (`--calling-card`), with a "Watch the full video on YouTube" card first when the short is a clip (`--full-video`) |

## Real estate pack
Ready-made pieces in the member's look, for real estate members. All of them show places, never who lives there; no school or safety ratings; numbers only with a dated source, or a teaser.

| Piece | Use it for | Content rules |
|---|---|---|
| Listing intro | the first seconds of a listing video | Address or area, price only if the member gives it, 3 features from the listing |
| Home value teaser | an intro that promises a number later | `$XXX,XXX`, spinning digits, "Watch to learn today's median home value" |
| Market stat count-up | a market number | Counts up, then compares; source and month on screen |
| Neighborhood topic board | the topics of a community video | Tiles flip in on the word that names each topic (a departures board) |
| Map card | places and drive times | Drive times from a map, never "safe" or "good schools" |
| Open house card | an open house | Day, time, address, the member's name and brokerage |
| Just sold card | a sold listing | "Just sold" and the area; price only with the client's OK |
| Moving b-roll close | the call to action | Boxes or a truck, the CTA line beside it |
| Area end card | the end of the video | The speaker in a framed panel beside area b-roll, closing line, logo, phone, brokerage line |

Shared rules: one entrance (slide 40 px and fade, 0.35 s) and one exit (fade, 0.25 s); the speaker's face stays clear (put the graphic on the free side, or go full screen for a moment); captions move up or skip a line rather than cover a graphic; 3 to 8 seconds on screen unless the speaker is still talking about it.
