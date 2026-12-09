# Content Preferences: the shared file

One plain text file per brand holds how the member likes their content made. Every content skill reads it before it works and writes to it when the member tells it something lasting. /hi5-content-plan creates it; /hi5-video-edit, /hi5-social, /hi5-youtube and /hi5-blog read it and add their own lines.

## Where it lives
`Content/Brand/Content Preferences - [brand].md` in the member's synced folder (`synced_folder_path` in Content Settings: Google Drive for desktop, Dropbox, OneDrive, or a plain folder). Skills on the member's computer read it straight from disk. In the Notion brain, the Master Profile and the Brain Index hold a link to it, never a second copy. For a team editor, it lives in that client's `Content/Brand/` folder.

## Rules of the format
- Plain text. Line 1 is `hi5-prefs: v1`, then `brand:` and `updated: YYYY-MM-DD`.
- `##` sections. One setting per line as `key: value`. Lists are separated by `;`.
- `[not set]` marks a blank. Never guess a blank: ask, or use the Hi5 default and say so in one line.
- Rules are one per line with the reason: `- Max 6 words on screen: hard to read on a phone.  (from: [piece], [date])`
- Show the change and get the member's OK before writing a line, except the design picks /hi5-video-edit learns on its own (it logs them in `design-log.md` and the member can say "undo that").
- Never remove a line without the member's OK. Update `updated:` on every write.
- Never passwords, logins, account numbers, client names, or personal details.
- Voice stays in the Voice Profile or Voice Library. This file only links to it (`voice_source`).
- Older files: if `Content/Brand/Video Preferences.md` or the brand's Style Guide page exists, the first skill to run offers once to merge them into this file. It shows the merged file, writes it after the member's OK, and adds a line at the top of the old file pointing here. It never deletes the old file.

## Sections and keys
Keep these names exactly: other skills read them. A filled-in example with made-up data: `sample-content-preferences.md` beside this file.

```
hi5-prefs: v1
brand: [name]
updated: YYYY-MM-DD

## About
market: [city, area]
service_areas: [from setup]
niche: [one line]
voice_source: [link to Voice Profile or Voice Library entry]
compliance_source: [link to Compliance page]
links_library: [link to the Links Library]
tracking_params: source={platform}; type={long-form|short-form}; video={id}; campaign={slug}
content_path: [youtube-first | shorts-first | no-video | youtube-plus]
posting_goal: [5 a week | daily | 3 to 5 a day]

## Research
goal: [leads | known in my area | recruit | other]
direction: [areas, situations, what they want to be known for]
posting_now: [regularly | now and then | not yet]
publish_days: [e.g. Tue; Fri 9:00 AM]
competitors_admired: [channel links the member admires]
own_audit: [link, date]
competitors_local: [channel links]
competitors_comparable: [channel links, comparable markets only]
market_map: [link, date]
trend_check: [weekly | daily | off]
coach_checkins: [biweekly | monthly | off]
area_focus: [one area deep | rotate areas]

## Hooks
hooks_that_worked: [hook line | result vs usual | date]
hook_notes: [what they like or never want in a hook]

## Scripts
script_depth: [detailed talking points | word-for-word]
length_long_form: [...]
length_short: [...]
cta_options: [subscribe; comment; guide; call]
next_video_rule: one specific video, never a list
end_screen: 20s; member framed left; watch-this-video and contact right
show_sources: [description | say in video | both | no]
words_never: [...]
refresh_weeks: 12

## Video
brand_site: [url]
colors: [#hex; #hex; #hex]
font_heading: [...]
font_body: [...]
logo_file: [path in Content/Brand/]
style_refs: [paths]
name_tag: [text]
brokerage_line: [text]
end_card_text: [...]
captions_long_form: no
captions_shorts: yes
music: yes
ok_stops: storyboard; look-first-time; final-preview
edit_mode: clip-by-clip
computer_profile: [light | standard | full]
video_tools: [set by /hi5-video-edit]
series: [names]
series_default: [name]
design_log: Content/Brand/Video Look/design-log.md
level: [beginner | pro]
broll_library: [path]
media_permission_log: [path]

## Social
caption_length: [...]
emoji: [...]
hashtags: [...]
ig_positioning: [the chosen bio line]
ig_pillars: [pillar and share, e.g. Teach 40; Show 30; Relate 30]
ig_trial_reels: [yes | no]
ig_keywords: [search words for the area and topics]

## Blog
blog_platform: [wordpress | lofty | ghl | astro | other]
blog_url: [the blog's address, e.g. mysite.com/blog]
blog_length: [800 to 1,200 words]
blog_mid_cta: [the Links Library row for the mid-article offer]
blog_end_cta: [the Links Library row for the closing call to action]
blog_frontmatter: [Astro only: the site's front matter field names]
site_gsc: [yes | no | skipped: Google Search Console verified]
site_sitemap: [the sitemap URL, submitted yes or no]
site_bing: [yes | no | skipped: Bing Webmaster Tools]
site_ga: [yes | no | skipped: the GA4 Measurement ID]
site_gbp: [yes | no | n/a: website linked on the Google Business Profile]

## Catch-up
checked_version: [the content-os version whose catch-up the member finished, e.g. 2.9.0]

## Rules learned
- [rule]: [reason]  (from: [piece], [date])
```

## Who owns which lines
- /hi5-content-plan: About, Research, Hooks, Scripts, and `ig_positioning`, `ig_pillars` and `ig_trial_reels` in Social. It creates the file.
- /hi5-video-edit: Video (it sets `video_tools` and `edit_mode` itself).
- /hi5-social: the rest of Social.
- /hi5-blog: Blog.
- /hi5-content-plan: Catch-up (after the first-run catch-up, `catch-up.md`).
- Any skill: Rules learned, for a lasting correction (see ../skills/hi5-content-plan/references/learning-edits.md).

## Another AI
Only if the member asks (for example "ChatGPT writes better scripts for me"), give them the script brief and this file as one block to paste. Don't offer it otherwise: members work in Claude.
