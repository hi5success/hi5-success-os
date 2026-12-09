# Catch-up: what's new since the member last planned

Hi5 updates add things the content skills now use (the Links Library, tracking, the preferences file, the end screen, the blog setup). A member who set up before an update is missing them, and the work comes out with gaps. This check finds the gaps and fills them before any planning.

**Catch-up version: 2.9.0.** Bump this number when a release adds something to the list below.

## When it runs
- Before A) Plan my month, the monthly research, check my queue, and "set up my content team", when the content system is set up (`content_settings_page_id` in the Page IDs).
- Skip it when the preferences file's `checked_version` is this version or newer.
- Never for a one-off (a single script, research on screen). Those use what exists and put `[confirm: ...]` where something is missing.

## How it runs
1. **Scan first, ask nothing yet.** Read the preferences file (`Content/Brand/Content Preferences - [brand].md`), the Master Profile, Content Settings, the Links Library, the SOPs database, and the brand's Style Guide or Brand folder.
2. **Show one list**, with what is already there marked done and what is missing marked "missing":
   > "Hi5 added a few things since your last plan. Before we plan, here's what I have and what's missing:"
   > A) Fill in the missing ones now, about [N] minutes (my pick: your plan, scripts and posts come out complete)
   > B) Skip for now and plan with placeholders. I'll ask again next time.
3. **One item at a time**, in the order below, with A/B/C options and a recommended pick. Show each change and save it after the member's OK. An item the member says they don't have is saved as `none` (not `[not set]`), so it isn't asked again.
4. **Done:** set `checked_version` in the preferences file to this version and say "All caught up" in one line. Then go on with what the member asked for.
5. **Skipped:** leave `checked_version` as it is, plan with what exists, and put each missing item in Needs from member on the first row that needs it.

## The list
1. **Preferences file.** Missing: build it (option "My preferences" in the skill) from what exists, then go on. An older `Video Preferences.md` or Style Guide is merged in, with the member's OK.
2. **Path and pace.** `content_path` and `posting_goal` (content-paths.md).
3. **Links Library.** The database exists (else offer "update my workspace" through /hi5-setup) and has Active rows for what the plan uses:
   - Real estate: an IDX home search for each service area, saved with the member's search settings (area, price, home type, sort by newest; links-library.md), the home value page, the book-a-call page, and each guide or lead magnet they have.
   - Other industries: the booking page, the lead magnet, and the main offer page.
   Ask one link at a time. Never guess a URL.
4. **Tracking.** `tracking_params` set (the Hi5 starter set, or the member's own names).
5. **Brand look.** Colors, fonts, logo file and 2 to 4 style examples (the Video section). If a brand site or Brand folder has them, read them and only confirm. Members with no video still need colors and logo for covers and graphics.
6. **End screen and contact card.** `end_card_text` (name, phone, email or website, and for real estate the brokerage line from the Compliance page), `name_tag`, and the end screen line. Needed for every video's last 20 seconds.
7. **Blog.** When the plan has blogs: `blog_platform`, `blog_url`, and the mid-article and closing calls to action from the Links Library. Then the site setup check: Google Search Console, a submitted sitemap, Bing Webmaster Tools and Google Analytics (`site_` keys; ../../hi5-blog/references/get-found.md, part 4). Any "no" gets walked through step by step.
8. **SOPs.** Any of the five content SOPs still Sample: say which in one line and offer "set up my content SOPs". Don't run it unless the member says yes.
9. **Content team.** If the member has no Content project yet, offer option K once. Never required.

Hard rules still apply: never invent a link, a fact or a contact detail, and nothing is written without the member's OK.
