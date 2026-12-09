# Find What Works in My Market

Used by `SKILL.md` option B and by step 2 of the monthly plan. Works with no setup: with no workspace, ask the market, the niche, and the goal in a few short questions and return the results on screen. The order is fixed: search demand first, then long-tail gaps, then what similar local creators' best videos did. YouTube comes first (long-form makes the best content everywhere); Instagram and other platforms are adapted from it.

Real estate members: also read `real-estate-pack.md` (starter video types, Fair Housing examples).

## Step 1: Read what exists
Find the workspace and Master Profile (the FINDING THE WORKSPACE rule in core.md). Carry on without it if it is not found. Read, when they exist:
- `market`, service areas, `niche`, `industry`, `channel_goal`, `content_categories`
- The Neighborhood pages from setup (real estate): the areas the member already chose to cover. Start from them and ask only what is missing.
- The preferences file (`../../../references/preferences-format.md`): `competitors_local`, `competitors_comparable`, `market_map`, `area_focus`
- The Voice Profile (for idea titles that sound like them)
- Research tools: vidIQ if connected (`vidiq_` tools), the `YOUTUBE_API_KEY` from Project Instructions, the member's own YouTube analytics (youtube_analytics from the uploader, if installed)

**Tools we recommend, never require.** If neither vidIQ nor an API key is there, say once: "I'll use web search and Google Trends. For real search numbers, I recommend vidIQ (the Boost plan shows what people actually search), or your own free YouTube API key from Google, which setup can walk you through. With vidIQ you don't need the key right away." Then carry on.

## Step 2: The niche statement
If the niche is missing or vague, offer 3 one-line niche statements built from:
- **Where:** the city, suburbs, or areas they serve.
- **Who, by situation:** relocating, first home, moving up, downsizing, investor, new construction, luxury, 55+ communities (real estate), or the customer's situation in other industries.
- **The angle:** what the member knows or does that others don't.
Never a niche by a protected class or a stand-in for one (real-estate-pack.md). The member picks or edits one. Save it as `niche`.

## Step 3: Search demand first
Is anyone asking? Gather, with the source and date for each:
- YouTube search results and autocomplete for the area and topic.
- Google Trends interest for the main topics (direction over 90 days: rising, stable, or declining).
- **What the public asks.** Search Google the way a buyer would ("Katy Texas real estate", "moving to Katy", "living in Katy"), and collect the "People also ask" questions (open a few: Google adds more as they open), the autocomplete suggestions, and the related searches at the bottom. Do the same for each service area. These are the questions people ask AI too, and AI answers from videos and pages that answer them plainly, so each good question becomes a video, a short, or a blog post (and the blog's FAQ). Use the built-in browser or web search; save the question, where it came from, and the date.
- vidIQ keyword volume and competition if connected.
Score each keyword with the scoring below.

## Step 4: Long-tail gaps
Find specific searches and questions with few or weak videos in the member's market: one subdivision, one builder, one commute, "what $500K buys in [suburb]", one question nobody answers well. Small numbers are fine, and some won't even register in vidIQ: the goal is a small niche the member can own. Area guide videos ("everything you need to know about living in [area]") answer exactly what people ask AI, so they lead here.

## Step 5: Study the competition
Start with the creators the member admires (`competitors_admired`, from discovery.md). Then up to 10 creators similar to the member, in the same market: for real estate, local agents (YouTube searches like "living in [city]", "[city] realtor", "moving to [city]", plus any handles the member names). Outside the area only for **comparable markets**, similar in size and type (a Houston suburb with a Dallas or Austin suburb, never a small Texas town with New York City). Show the list and let the member remove any. We study them to see the competition, never to copy.

## Step 6: Read their best videos (and audit the ones that matter)
For the admired creators and the 3 to 5 closest local ones, also run the competitor audit in `discovery.md` (most watched, least watched, most recent; transcripts, hooks, CTAs, clarity, engagement; what they do well, where they could improve, and the member's edge).

For each creator, find the videos that did far better than their usual: more than 3 times their typical views (the median of their last 20 videos). This number is fixed; never ask the member to set it. For each standout, note:
- Views, likes and comments compared with that creator's usual.
- The topic, the exact title wording, and the hook (the first line and the first on-screen text).
- The format (talking head, walk-and-talk, tour, list, map, data), the length, and the ending.
Watch time and retention are private to each channel owner. Say once that we can't see them for other people's videos. For the member's own channel they come from their YouTube analytics, if connected.

Sources, in order: vidIQ (outliers, channel videos) if connected, the YouTube Data API key, the built-in browser on public pages. Never log in to someone else's account. Every number carries the date it was pulled and its source; anything not checked says "not checked".

**Using what we find.** The same video idea is fine, and staying close to what works is good. It must not look like a carbon copy: never the same title, never the same thumbnail, never their script word for word. Never download their videos. A standout that breaks Fair Housing is marked "not a model: Fair Housing issue" and never suggested.

## Step 6b: What's happening locally (trending)
Search the news for each service area in the last 30 days: new laws or rules that affect buying, selling or owning a home (state and local, such as Florida's Amendment 3), road projects and closures, new developments and new construction, new businesses and openings, school district facts (no ratings), and local events. Each item worth sharing becomes a quick reel or story idea for this week (marked "trending", with its source and date), and the bigger ones become a full video. Never report a rumor: only items with a named source, said as fact only when the source says it.
- **The weekly check:** offer once to run this every week (or daily for a busy market) as a scheduled task (tasks.md), adding trending reel ideas to the Content Planner as Brainstorming rows for the member to pick.

## Step 7: Save the Market Map and offer ideas
Show the Market Map on screen first:
- The niche statement
- Demand: the top searches and questions, with scores and sources
- Long-tail gaps
- Competition notes: link, views and engagement vs their usual, title and hook wording, format, date pulled, source
- 10 ideas, each tied to a demand or gap finding, with a title, a one-line hook, the target keyword, and the source

Ask: "Want me to save the Market Map and add any of these ideas to your Content Planner?" With the member's OK:
- Save the Market Map as one dated page per brand under Hi5 Content (or, with no workspace, keep it on screen), and put its link and date in the preferences file (`market_map`).
- Add approved ideas to the Content Planner with Status Brainstorming (only when `content_settings_page_id` is in the Page IDs). Set Deliverable Type from `default_deliverable_type` (Long Form if not set).
- Save the competitor lists in the preferences file.

Refresh: the monthly plan reruns steps 3 to 6 on the saved lists and says in a few lines what changed since the last Market Map.

## Keyword scoring
**Competition** (from YouTube search results): total results under 10,000 and average views of the top 10 under 50,000 is Low; under 100,000 and under 200,000 is Medium; anything else is High.
**Trend** (Google Trends, no key needed): interest over the past 90 days, scored 0 to 100. Last 30 days against the prior 30: Rising, Stable, or Declining.
**Opportunity:** a trend over 60 with Low competition is High; a trend over 40 with Low or Medium competition is Medium; anything else is Low. A long-tail gap the member can own is worth planning even when its opportunity is Low: say so.

When the calendar is set up, update the Keyword Tracker (`keyword_tracker_db_id`): Keyword, Competition Level, Trend Score, Trend Direction, Opportunity Score, YouTube Video Count, Avg Views Top 10, Last Updated.

**YouTube API calls** (with `YOUTUBE_API_KEY`): `search.list` (q = the keyword, type video, order viewCount, maxResults 10, part snippet), then `videos.list` (the IDs, part snippet,statistics,contentDetails). For a channel: `channels.list` (part contentDetails) for the uploads playlist, `playlistItems.list` (maxResults 20), then `videos.list` for their stats.

Never invent a search volume, a view count, or a trend. Label anything you could not check.

Next: "Ready to plan the month from this? Choose Plan my month. You can run /hi5-next any time and I'll tell you your best next step."
