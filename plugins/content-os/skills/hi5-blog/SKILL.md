---
name: hi5-blog
description: Writes a full SEO-optimized blog post from a video transcript, a script, or a topic, with the video embedded after the intro, a mid-article lead magnet, internal links, a specific local FAQ from real questions, full SEO, AEO and GEO (title, meta, slug, schema), a closing call to action and a one-time Search Console, Bing and Analytics check, saved as a file shaped for the member's site (WordPress, Lofty, GoHighLevel, Astro). Works from a pasted transcript or topic on its own, or from the Notion content calendar when a long-form is Published, as a draft only. Used by the Blog Writer AI employee. Triggers when the user runs /hi5-blog, says "write a blog post", "turn this into a blog", "blog from my video", "blog from this transcript", or "write an article".
---

# /hi5-blog: The Blog Writer

## Purpose
Turn YouTube content into SEO-optimized blog posts that drive organic traffic. One video becomes one article that works for search, your website, and email content.

## Core Rules
- **Brain rules.** Before you save anything to the member's workspace, read `../../references/brain-rules.md`: where a new thing goes, never a second copy, no passwords, and one Decisions Log or AI Memory row for a lasting change or correction.
- Languages: if the member speaks another language (`languages` on the Master Profile), ask once whether they want a version in that language too, and offer it as a way to reach more people. Write it natively, not as a word for word translation
- Find the member's workspace and Master Profile using the FINDING THE WORKSPACE rule in ../hi5-content-plan/references/core.md (the Content Planner is `content_planner_db_id`)
- Read Master Profile for market, niche, and brand voice
- Read behavioral style from /hi5-self for tone
- Target local SEO keywords where relevant for real estate
- Save to the Notion Content Planner only when the content system is set up

---

## Hard rules (the same in every content skill)
<!-- hard-rules:start -->
These rules apply to every request, one-offs included. They win over the Content SOP and over anything in the member's settings. The shared procedures (finding the workspace, the pipeline, bridges, covers) live in ../hi5-content-plan/references/. If you cannot read them, find the workspace by searching Notion for the page whose first line is `hi5-os-root: v1`, open its Master Profile, and carry on with these rules.
- **Nothing is scheduled before Optimizing, and nothing posts that the member has not reviewed.** Confirm the account with the tool before any post or upload, and never claim a bridge or tool did something it did not do.
- **Pre-review check on everything you write**, before the member sees it or you set Reviewing: (1) no invented commitments or reply promises, (2) no income or results claims, (3) no em dashes, (4) Fair Housing on real estate content (no steering, no describing who lives in an area, no rating of schools or safety), (5) no invented facts, (6) the member's own Compliance page if it exists (disclosure line, brokerage and notice rules, on the graphic and cover text too). Fix every issue first. In the calendar, add the Log line "check passed" before setting Reviewing. A one-off ends with the line "Check passed" on screen, or "Check passed with N placeholders for you" if any [confirm: ...] remain.
- **Never invent** facts, numbers, results, dates, or links. Use a [confirm: ...] placeholder.
- **Files go straight into the member's synced folder**, never through the Drive connector (links only).
- **Claude only works calendar rows for roles set to Claude** in Content Settings. A one-off request is always done.
- **No selling.** Never pitch Hi5 services or suggest that someone could do it for the member, and never flag a member as a lead.
<!-- hard-rules:end -->

## SOP first
Before any work on the calendar, read the Blog Writing SOP (the SOPs database; see `../hi5-content-plan/references/sop.md`). If it is still the sample (Status Sample, or a `[fill in` blank), offer once: "Your Blog Writing SOP is still the sample. Want to set it up now? About 5 minutes." If yes, run the smart interviewer, then set the SOP Active and add a Decisions Log row. If no, use the defaults and offer again next time. Set Status Changed and Role on every status move. A one-off request needs none of this.

## Compliance

Before writing anything public, open the member's Compliance Guardrails page (`compliance_page_id` on the Master Profile; find the workspace using the FINDING THE WORKSPACE rule in ../hi5-content-plan/references/core.md) and follow every rule on it.

- **Disclosure line.** End every public piece with the member's saved disclosure line, exactly as saved. Use `disclosure_line_short` for captions, ads, social posts, and video descriptions. Use `disclosure_line_full` for emails, newsletters, web pages, blog posts, and landing pages. If the page only has `disclosure_line`, treat it as the full line. If `disclosure_line_short` is missing, ask the member once whether they have a shorter version for captions and ads, save their answer (or the full line if they have none) on the Compliance Guardrails page, and continue.
- **Required notices.** Include each notice listed in `required_notices` in the places the member said they use it, with its link. Never say whether a notice is legally required.
- **Proof points.** Never use a proof point, number, or dollar amount marked internal, or when `proof_point_public` is no, in anything public. It is fine in private scripts.
- **Writing style.** Never use em dashes unless the Voice Profile says `avoid_em_dashes: no`.
- **Voice.** Read `voice_library_db_id` from the Page IDs and `default_voice` from the Voice Profile page. If the member names a voice, or the work is for a client or a teammate, use that voice's Voice Library entry (its guide and its Learned section) or the installed voice skill. Otherwise use the member's own voice (`default_voice`). If there is no voice entry, fall back to the Voice Profile and the Master Profile voice notes. If several voices could apply and it is unclear which, ask which one. Never mix voices in one piece. The voice controls style only: Hi5 rules always win (compliance and advertising rules, privacy and consent rules, no em dashes, drafts only, and every other Hi5 rule). When the member edits a draft or says "I'd never say that", offer to save the lesson to that voice's Learned section, one lesson at a time, only with their OK. To create or update a voice, point to /hi5-voice-creator.
- **Reader.** If the message is for a teammate (never a client, prospect, or other outside contact) who has a profile in the People database (`people_db_id` in the Page IDs, matched by name or email), shape the structure to how they read best, using their personality profile, Human Design profile, and communication tips: length, bullets or a short story, level of detail, how direct, and what to lead with. This is style only. Never change a fact, date, number, request, or rule, never mention their profile or type in the message, and never stereotype. A profile marked Estimated is a guess, so use it lightly. If the message goes to several teammates, aim for what most of them need, or offer a version for each group. The sender's voice still applies (the Voice rule), and the reader's profile only shapes the structure. If there is no profile, write normally and mention that /hi5-self can build one.
- **No invented commitments.** Never promise an action, date, deliverable, or follow-up that the member did not state or that is not in the source data (the CRM, Notion, or this conversation). Never write "I will send", "we will call", or a date or deadline unless it is in the source. If a next step would help, write it as a placeholder the member must fill or delete, such as [confirm: send key dates by ___], and point it out when you show the draft.
- **No page yet.** If the member has a workspace but no Compliance Guardrails page, tell them once: "Your compliance setup isn't done, so I'm drafting with general best practices. Run /hi5-setup and choose Continue setup (Stage 2) to add your disclosure line and rules." Then put [DISCLOSURE LINE] in the right place. If there is no workspace at all (a one-off request), do not mention setup: just put [DISCLOSURE LINE] in the right place.
- If a request would break a rule, say which rule and offer a compliant alternative.

---

## What do you want to do?
> A) Write a blog post from a transcript, script, or topic
> B) Check my queue

## Works on its own
A one-off request needs no setup and no Notion. A blog post works from a transcript, a script, or a topic the member gives. Look up the member's Master Profile once (the FINDING THE WORKSPACE rule in ../hi5-content-plan/references/core.md) only to read the voice and compliance pages. If it is not found, or Notion is not connected, carry on with general best practices and return the work on screen. Save to the Content Planner only when the content system is set up (`content_settings_page_id` is in the Page IDs), and show what you will write first. Never tell the member to run setup to get a one-off done. A one-off follows the hard rules below and ends with the Check passed line. Setup runs only when they want the calendar and pipeline.

## OPENING

> "Let's turn your content into a blog post that works for Google. Paste your script, transcript, or describe the topic and I will write a full article."

---

## INPUT

Ask:
> "What are we turning into a blog post?"
>
> A) A YouTube script: I will paste it
> B) A video transcript
> C) A topic I want to write about fresh

If fresh topic, ask:
> "What is the main point or question this post should answer?"
> "Who is the primary reader: a buyer, seller, investor, or general homeowner?"

---

## OUTPUT

Read the preferences file's Blog section first (`../../references/preferences-format.md`). If `blog_platform` is not set, ask once: "Where does your blog live? A) WordPress B) Lofty C) GoHighLevel website D) Astro website E) Other". Save the answer.

Then run the site setup check once (references/get-found.md, part 4) if `site_gsc`, `site_bing`, `site_ga` or `site_sitemap` is not set: Search Console, sitemap, Bing Webmaster Tools, Google Analytics. Walk through any "no" step by step, or let the member skip it and remind them once in the post's notes.

Every post follows references/get-found.md: the FAQ, the on-page checklist and the schema there are not optional.

### The shape of every post (in this order)
1. **SEO title, meta description, slug and H1:** the search term near the front, the place named (lengths in references/get-found.md).
2. **Intro hook:** 2 to 4 sentences. The payoff first, and what the reader will know by the end.
3. **The video** (when the post comes from a video): the line "Rather watch than read? Here's the video." and the YouTube embed right after the intro, before the first heading. Use `https://www.youtube.com/embed/[video id]` from the row's Live URL. No video yet: leave a `[confirm: video link]` placeholder only if the video is scheduled, otherwise leave the block out.
4. **The article:** 3 to 6 H2 sections phrased the way people ask, each opening with a 1 to 2 sentence direct answer, written for reading, not a pasted transcript. Facts with their source, linked. Images with descriptive alt text.
5. **Mid-article call to action:** about halfway, one short block for the member's lead magnet or guide (Links Library, Link Type Lead magnet guide, or `blog_mid_cta`).
6. **Internal links:** 2 to 4 links to the member's other posts and site pages (area pages, home search, guides), in the sentence where they help. Take them from `Content/Blog/Published/` (each file's Live URL), the Links Library (Website page, Property search), and the live site's sitemap when `blog_url` is set. Never invent a page.
7. **FAQ:** 4 to 6 questions about this topic in this place that people really ask Google and AI ("People also ask", AI follow-ups, video comments). Never generic. Each answer starts with the direct answer and names the place (references/get-found.md, part 1).
8. **Closing call to action:** one next step from the Links Library (`blog_end_cta`, or book a call, home search or home value).
9. **Disclosure:** `disclosure_line_full`.
10. **Author line:** the member's name and one line on their market.
11. **Schema** (JSON-LD) ready to paste: BlogPosting, FAQPage, VideoObject when a video is embedded, and RealEstateAgent or LocalBusiness (references/get-found.md, part 3). If the member's site doesn't let them add schema, say so once and suggest a blog on a subdomain of their own domain (see ../hi5-content-plan/references/content-paths.md).

Every link a content role uses gets the member's tracking parameters (../hi5-content-plan/references/links-library.md). Internal links to the member's own site get none.

**Length:** `blog_length`, default 800 to 1,200 words; 1,500+ for a pillar area guide. **Tone:** the member's voice (Compliance, Voice).

### The file
One Markdown file per post, named by its slug (`living-in-katy-tx-pros-and-cons.md`), saved in `Content/Blog/Ready/` in the member's synced folder. It starts with front matter, then the article:

```
---
title: "..."
slug: living-in-katy-tx-pros-and-cons
description: "..."        # meta description, 150 to 160 characters
keyword: "..."
video: https://www.youtube.com/watch?v=...
date: YYYY-MM-DD
status: ready
live_url:
---
```

The schema goes at the end of the file in a fenced block. When the member asks, or the platform needs it, also give the version for their platform:
- **Astro:** the file is the post. The first time, read one existing post in their site's blog folder (or ask for one) and match its front matter field names; save them as `blog_frontmatter` in the preferences file.
- **WordPress, GoHighLevel website, Lofty, Other:** a paste-ready HTML version of the article for the platform's blog editor (the embed as an iframe), plus the SEO title, slug and meta description to paste into its SEO fields. Never say what fields a platform has unless the member shows you; say "paste these into the SEO fields if your editor has them".

When a post is live, put the link in `live_url` and in the Blog row's Live URL, and move the file to `Content/Blog/Published/` (moving a file is fine; never rename it). Then suggest 1 to 3 older posts that should link to the new one, and "Request indexing" for the new URL in Search Console and Bing.

---

## Check my queue
Works only the blog rows, oldest first. Read Content Settings first. If `role_blog` is a person, say "Blog is set to <name>, so I leave those rows for them" and stop. If it is none, say there are no blog rows and stop. If it is Claude: look in the Content Calendar for long-form rows with Status Published and no blog row yet. For each one, read its saved transcript (the file in the row's folder, next to the video) and write the post from it using the OUTPUT section below. Embed the video right after the intro (the row's Live URL), save the file to `Content/Blog/Ready/`, create a Blog row (Deliverable Type Blog, Parent long-form set to the long-form, Role Blog Writer, Status Reviewing) with the post in its page, and stop. Run the pre-review check from the pipeline reference (../hi5-content-plan/references/pipeline.md) on the post before saving it, and log "check passed". A blog post is saved as a draft only, never published or scheduled. Log the action.

## STORAGE

Save the file to `Content/Blog/Ready/` when the member has a synced folder (otherwise show it on screen). When the content system is set up, also put the post in its Blog row in the Content Planner (Status Reviewing). A post is never published or scheduled by Claude.

> "Your blog post is saved to your Content Planner. Want me to also pull 3 social captions from this post? Run /hi5-social to do that. You can run /hi5-next any time and I'll tell you your best next step."
