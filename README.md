# Hi5 Success OS

Hi5 Success OS is a set of Claude plugins that gives you a business operating system: setup, personality profiling, business planning, content creation, and marketing. It saves everything to your own Notion workspace, so every skill already knows your business and you never re-explain it.

It works for any industry. It is strongest for real estate agents, teams, and brokers, and real estate members get extra setup steps for their client types and market.

---

## What you need

- **Claude** (the Cowork plugin marketplace)
- **Notion** (free at [notion.so](https://www.notion.so)). Notion is required for now, because that is where your profile and your work are saved. If you don't have it, `/hi5-setup` walks you through creating a free account and connecting it, which takes about 2 minutes.
- **A YouTube Data API key** (free), only if you use the YouTube research skills. the setup in `/hi5-content-plan` walks you through getting one.

---

## How to install

> **[PLACEHOLDER: Cowork install steps. To be filled in with the exact clicks.]**
>
> Marketplace link to add: `https://github.com/hi5success/hi5-success-os`
>
> Plugins to install: Business OS, Content OS, and Marketing OS. Business OS comes first, because it holds `/hi5-setup`.
>
> **Real estate members also install Real Estate OS.** It is a separate install and it works only for real estate. It adds `/hi5-re-crm`, `/hi5-re-listing-appt`, `/hi5-re-listing-launch`, `/hi5-re-seller-updates`, `/hi5-re-transaction`, `/hi5-re-daily`, `/hi5-re-sphere`, `/hi5-re-prospect`, `/hi5-re-buyer`, `/hi5-re-ads`, `/hi5-re-roleplay`, `/hi5-re-rental`, `/hi5-re-investor`, `/hi5-re-commercial`, `/hi5-re-land-newbuild`, and `/hi5-re-neighborhood`.

---

## Your Hi5 workspace template

Hi5 Success OS saves everything to a Notion workspace you copy once. `/hi5-setup` walks you through it, or you can copy it yourself first: open the link, choose Duplicate, and then run `/hi5-setup`.

Template link: https://zest-slipper-053.notion.site/Hi5-Success-OS-Workspace-369e3ca532e58179a559c5b482271a85

---

## Your first 10 minutes

1. In Claude, type `/hi5-setup`.
2. Claude gets Notion ready and helps you copy the Hi5 workspace template into your Notion (the link is above). It asks about your industry and then asks about 20 questions about you and your business, one at a time.
3. When it finishes, you can start using any skill right away.

Setup is in stages, and you can stop and pick up later by running `/hi5-setup` again. Each stage after the first makes specific skills better:

| Stage | What it adds | Time |
|---|---|---|
| 1. Core profile | Who you are, your market and business, tools, social links | about 10 min |
| 2. Compliance | Your disclosure line and advertising and messaging rules, so everything is ready to publish | about 5 min |
| 3. Voice and edge | Who you serve best, what sets you apart, and how you write | about 8 min |
| 4. Objection bank (real estate) | Your answers to common pushback from each client type | about 10 min per client type |
| 5. Neighborhoods (real estate) | A fact file for each area you serve | about 10 min per area |

Then run `/hi5-self` (a 30 question personality profile, so everything is written for you) and `/hi5-bizplan` (your business plan).

**Not sure what to do next at any point? Run `/hi5-next`.** It reads your progress and tells you your best next step, with two alternatives. It never changes anything in your Notion.

---

## The skills

### Business OS
| Command | What it does |
|---|---|
| `/hi5-next` | Tells you your best next step, based on what you have finished. Run it any time you are unsure. It only reads your Notion and never changes it |
| `/hi5-setup` | Gets Notion ready, helps you copy the Hi5 workspace template into it, and fills your Master Profile in stages. Run it again any time to continue, update, or add a neighborhood |
| `/hi5-self` | A 30 question assessment of how you work, communicate, and decide. Accepts results you already have from DISC, Human Design, Enneagram, 16 Personalities, CliftonStrengths, Kolbe, and others. Also builds a profile for a teammate (best: they answer a copy-paste question set themselves), saved in a People database, so writing skills can shape messages to how that person reads best |
| `/hi5-voice-creator` | Creates a voice skill that writes like one specific person (your own, a teammate's, or a client's), so you can call it by name, like jacobs-voice. Built from your real writing and speaking samples, saved in a Voice Library in Notion, installable as a real skill, with a downloadable backup. It keeps learning from your corrections. Every Hi5 writing skill can use it. |
| `/hi5-bottleneck` | Finds what is slowing you down and fixes it with the lightest tool that works, in this order: simplify the step, an existing Hi5 skill or dashboard widget, platform automation, AI help, an AI employee, or keep it human. Works on one task or the whole business, owner only or the whole team. Ranks bottlenecks by hours, pain, and how automatable they are, shows estimated hours saved as a range, builds the safe Claude side pieces with your OK, gives exact steps for platforms it never touches, and writes AI employee job descriptions with one human manager each. Saves what it finds in a Bottlenecks database and reviews progress on the next run |
| `/hi5-ai-employee` | Creates an AI employee from a ready role (executive assistant, inside sales, CRM manager, content manager, video editor, transaction coordinator) and writes its SOP with you, every setting a choice with a recommended default. Saves the job description and one SOP linked both ways, and gives short instructions that point at the SOP for a Claude Project or a Claude Code folder. Drafts only, one human manager |
| `/hi5-org-chart` | Builds, shows, and edits the org chart of your people and your AI employees from the People and AI Employees databases. Every AI employee has exactly one human manager, and each human is shown with their AI team beneath them. Gives you a clean, mobile friendly chart, edits by chat after your OK, and highlights humans with no AI help yet, overloaded people, AI employees with no manager or review date, and roles nobody owns |
| `/hi5-library` | Builds your Coach Library, a Notion swipe file of the social posts and videos you learn from. Logs a link, a batch, or a whole saved folder from Instagram, TikTok, Facebook, or YouTube in your own logged-in browser (read only), saves the hook, main point, lesson, and pitch, and lets you search it for hooks and ideas |
| `/hi5-advisor` | Builds your personal advisory board: ready-made roles, custom roles, simulated mentors built from the public content of creators you follow, and a Master Coach built from your own saves. Every advisor built from a real person is a labeled simulation for your own use |
| `/hi5-board` | Runs a decision past your board. Each advisor gives an independent view, then you get a group summary, a recommended call, the biggest risk, and next steps. Meetings are saved to Notion, and decisions are reviewed at their follow-up date |
| `/hi5-dashboard` | Builds live dashboards for any business, each as its own Claude artifact. After scanning your profile and connected apps it shows a menu (Command Center, CRM, Content, Money, and an industry one such as Transactions) and builds only what you pick. The Command Center is the daily feed (today, email, tasks, and a card for each other dashboard). Email opens inside the dashboard with an auto-drafted reply in your voice, every email that needs a reply becomes a task in your own task tool, and you send each reply with one click. Real estate adds potential revenue, clients by stage, and transactions |
| `/hi5-bizplan` | Builds your business plan with the math shown step by step, using your own split, fees, and goals. Works for any brokerage or business |
| `/hi5-goals` | Breaks your plan into this quarter's targets and a 13 week plan, shows the math from your own numbers, and runs a weekly check-in. Never assumes anyone's commission rules |
| `/hi5-bizreview` | Reviews how you are doing against your plan for this quarter, last quarter, or the year to date. Compares actual with plan by client type or offer and by lead source, shows take-home using your own fees, finds the bottleneck, and gives up to three adjustments. Saves each review to your Business Reviews page. Works for any business |

### Content OS
| Command | What it does |
|---|---|
| `/hi5-content-plan` | The Content Manager. Sets up your content calendar in Notion, builds your monthly plan for long-form videos, reels, statics, carousels, and blogs, researches topics and YouTube keywords, writes scripts and production notes, and sets your recording days. Research and scripts also work on their own with no setup |
| `/hi5-video-edit` | The Video Editor. Edits on your computer with free tools it installs and tests for you (Whisper cuts by the words, HyperFrames adds captions and graphics, Remotion makes market report and listing videos), finds the clips, saves the transcript of every video and clip, makes covers from your cover template, and exports to the right folder |
| `/hi5-youtube` | The YouTube Manager, for long-form. Writes the title, description, chapters, and tags from the transcript, uploads and schedules through the YouTube uploader from Connectors OS (always naming the channel, never public unless you say post now), and leaves YouTube notes for social |
| `/hi5-blog` | Writes an SEO blog post from a video, script, or topic |
| `/hi5-social` | The Social Media Manager. Writes captions and posts for every platform, turns one video or script into short form scripts, quotes, and snippets, makes static posts and carousels, and schedules them |

### Marketing OS
| Command | What it does |
|---|---|
| `/hi5-email` | Writes any kind of email or sequence for any business, by the type you name (welcome, nurture, launch, event reminders, after a purchase, win-back, review ask, announcement), in your own voice. Briefs from your profile first, shows the sequence plan for your OK, drafts with the right style and rules, and checks every draft before you see it. Can also audit an email you paste. Drafts only, it never sends |
| `/hi5-newsletter` | Writes a weekly or monthly newsletter issue |
| `/hi5-seo` | Builds a local SEO and Google Business Profile plan |
| `/hi5-site-audit` | Audits your live website page by page: titles, descriptions, headings, schema, speed, links, languages, and Fair Housing language. Gives a prioritized fix list with steps for your platform, and compares with your last audit |
| `/hi5-linkedin` | Writes LinkedIn posts from your existing content |
| `/hi5-website` | Writes website page copy |
| `/hi5-landing` | Writes landing page copy for a single offer |
| `/hi5-funnel` | Builds a complete funnel for any offer in any industry: an Offer Brief, one core message, compliant ads, the landing page, the thank-you page, and follow-up emails, plus step by step build instructions for your platform. Can also audit a page, ad, or email. Drafts only |
| `/hi5-casestudy` | Turns a client win into a case study |

### Real Estate OS (real estate members only, a separate install)
| Command | What it does |
|---|---|
| `/hi5-re-crm` | Runs your CRM by conversation, GoHighLevel first with a paste mode for any other CRM. Tests the connection, maps your CRM, logs leads, showings, and appointments, turns contracts and leases into CRM updates, books meetings, moves and cleans up deals, closes or loses deals, forecasts your pipeline, runs a CRM tune-up from the gaps you confirm, and drafts and sends one message at a time. Covers every client type. Shows a plan and waits for your OK before any change or send, checks texting consent, and keeps Fair Housing out of every record |
| `/hi5-re-listing-appt` | Prepares you for a listing appointment and follows up after it. Builds the game plan, the pre-appointment intake, a CMA from comps you export from your own MLS (or an optional browser-assisted search on your own login), the pricing conversation, objection answers, and the follow-up sequence. Works for home sellers, landlords, investors, 55+ community sellers, luxury, and land, new construction, and commercial. Never quotes a standard commission. Drafts only |
| `/hi5-re-listing-launch` | Launches a listing: MLS remarks and a social version, caption angles, a ten-post content pack, a just-listed email, a graphics brief (with an optional build in your own Canva as drafts), a 30-day marketing calendar, an open house kit, and the just-sold, under contract, and price improvement posts. Works for homes, rentals, investor properties, 55+ communities, luxury, and land, new construction, and commercial. Every draft goes through a Fair Housing scan, and nothing is posted or sent for you |
| `/hi5-re-seller-updates` | Keeps sellers informed from signing to closing and rescues listings that stall: prep plan, honest weekly updates (including slow weeks), showing feedback requests, offer presentations, the final two weeks to closing, the review and referral ask, price adjustment cases, stalled listing diagnoses, condition plans, withdraw and relaunch plans, hard seller conversations, and re-earning an expired listing. Filters steering remarks out of showing feedback. Drafts only |
| `/hi5-re-transaction` | Runs a file from signed contract or lease to keys. Reads the executed document, builds the phase-by-phase checklist and the key dates calendar, writes the weekly client status update, offer acknowledgments and buyer cover letters, inspection repair requests and responses, appraisal gap briefs, the final walkthrough sheet, the closing day message, and the message after a deal falls apart. Works for buyers, sellers, tenants, landlords, investors, 55+ resales, new construction, land, and commercial files. Every date comes from the executed document, and nothing is sent or changed without your OK |
| `/hi5-re-daily` | Shows what matters today and this week from your CRM, inbox, and calendar, read only: a morning briefing, who to call today, who needs attention this week, a Friday deal rescue review, an end-of-day shutdown, week-ahead calendar prep, and inbox triage that rescues forgotten leads. Optional browser-assisted jobs on your own MLS login (market pulse, active listing pricing check, buyer alert matching, and competing listing positioning), with export or paste as the fallback. Never writes or sends anything |
| `/hi5-re-sphere` | Keeps past clients and your sphere close: a database touch plan, the 12 month post-close plan, past client reconnect as Gmail drafts, no-agenda check-in texts, the home anniversary note, referral and review asks, a milestone calendar, closing gift ideas and card notes, and handwritten notes. Texting consent and do-not-contact status are checked on every touch, and nothing of value is ever tied to a referral or a review. |
| `/hi5-re-prospect` | Runs your own prospecting to expireds, FSBOs, and a farm: ranks expired listings from an export or an optional browser-assisted review on your own MLS login, writes the comeback and FSBO sequences, farm plans and letters, door-knock and call scripts, and equity conversation questions. Works with lists from your own data vendor. It never skip traces, never bulk texts, and checks Do Not Call and texting consent on every touch. |
| `/hi5-re-buyer` | Guides buyers and renters from the first conversation to an offer: the consultation game plan, a one-page Buyer Brief built on property needs only, the buyer agreement conversation (compensation is set by agreement, never a standard rate), search and showing plans, after-showing follow-up, offer strategy and multiple-offer prep, weekly buyer updates, nurture for buyers who are not ready yet, and answers to "I want to wait". Covers first-time, move-up, relocation, investor, luxury, 55+ community, new construction, land, and tenant representation. Drafts only. |
| `/hi5-re-ads` | Writes Meta and Google ad packs as drafts that follow the Meta Housing Special Ad Category (no age, gender, or ZIP targeting, a radius of at least 15 miles, no lookalikes). Campaign brief and setup steps, seller ads, listing and open house ads, buyer and relocation ads, retargeting, Google search ads, the 5-minute follow-up for ad leads with texting consent checked, a weekly ad review, and an audit of an ad you already have. It never connects to an ad account and never launches anything. |
| `/hi5-re-roleplay` | Practice a hard conversation before it counts: a listing appointment, the fee conversation, a buyer who wants to wait, a multiple-offer talk, a cold call to an expired or FSBO owner, an investor, a tenant, or a steering request. It plays the other person, scores you, quotes where you lost them, and rewrites your weakest answer in your voice. Practice only, nothing is sent. |
| `/hi5-re-rental` | Runs the landlord side of a rental: a rent pricing brief from rental comps you supply, written screening criteria applied the same way to every applicant, the rental listing plan, an anonymous applications tracker and decision script, the renewal plan, the move-out checklist, and a monthly owner update. Leases, notices, and adverse-action wording stay with the owner and their attorney. |
| `/hi5-re-investor` | Works with investor clients: the buy box, a deal numbers worksheet where the investor supplies every figure and the math is shown, side by side property comparisons, the due diligence checklist, the portfolio sale and exchange timeline, and investor updates. It never states or promises a return. |
| `/hi5-re-commercial` | Supports commercial sales and leases: the requirements intake, a total occupancy cost comparison from the documents, a letter of intent outline for the client and attorney to complete, tenant rep and landlord rep talk tracks, the due diligence and lease review checklist, and the weekly client update. Attorney review is a step in every phase. |
| `/hi5-re-land-newbuild` | Supports land and new construction: a land due diligence plan, the new construction buyer guide (builder contract questions, selections tracker, inspections, punch list), builder and community comparisons from the builders' own materials, and the timeline. It never states what can be built or a cost to build. |
| `/hi5-re-neighborhood` | Builds and keeps current the neighborhood fact file for each area you serve, the reference page the other skills read. Every fact carries a source and a date, stale or unverified facts get refreshed, and a where-to-verify sheet points to official sources. It describes the place, the homes, and the amenities only, never who lives there, and never rates schools or safety. |

### Connectors OS (Windows, a separate install)
| Command | What it does |
|---|---|
| `/hi5-connector` | Installs, checks, and updates the local connectors on your computer: GHL social posting with photos and videos from your computer, and the YouTube uploader on your own free Google project (upload, schedule, edit, thumbnails, and analytics, always on the channel you name). One installer does the work, your GHL token and YouTube sign-ins are saved encrypted, and it tells you when an update is ready. |

---

## How it stays current

Your Master Profile records the version of the Hi5 layout it was built with. When the plugin adds something new, `/hi5-setup` offers to fill in only what is new. It never overwrites or removes what you already saved.

---

## Questions or support

Visit [hi5success.com](https://hi5success.com) or ask in the Hi5 Success community.
