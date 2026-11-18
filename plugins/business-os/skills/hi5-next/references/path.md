# The Hi5 Success OS Path

The single source of truth for what /hi5-next recommends. Every release that adds or ships a skill MUST update this file, the README, and the Dashboard text in `hi5-setup/templates/workspace-build.md`. CI fails if a skill folder is missing from the table below, or if a skill is listed as `coming` after it has shipped.

## How to read the table
- **Skill:** the command. Every skill folder must have a row.
- **Status:** `live` means it has shipped. `coming` means it is planned or a stub. Never recommend a `coming` skill.
- **Path stage:** where it sits on the path.
- **Done when:** the signal /hi5-next reads from Notion. Treat a signal it cannot read as not done.
- **Why it matters:** one sentence, in plain words, for the recommendation.

## The path, in order
1. **Foundation:** Setup Stage 1, Stage 2, Stage 3, /hi5-self, /hi5-voice-creator (optional, never blocks the next step), /hi5-dashboard (optional, after setup and the voice step, never blocks the next step), /hi5-bottleneck (optional, after setup, the voice step, and the dashboard, never blocks the next step), /hi5-bizplan, /hi5-goals, /hi5-bizreview, then for real estate Setup Stage 4 and Stage 5
2. **Content strategy:** /hi5-content-plan (setup, the monthly plan, research, and scripts. The Notion content calendar is optional and never blocks the next step)
3. **Create:** /hi5-social, /hi5-blog, and for members whose calendar gives Claude those roles /hi5-video-edit and /hi5-youtube
4. **Get found:** /hi5-seo, /hi5-site-audit, /hi5-website
5. **Nurture:** /hi5-email, /hi5-newsletter
6. **Grow:** /hi5-landing, /hi5-funnel, /hi5-casestudy

Anytime (never part of the path, offer only when it fits): /hi5-linkedin, /hi5-ai-employee (offer when the member wants to hand off a role, asks for an SOP, or /hi5-bottleneck points to an AI employee), /hi5-org-chart (suggest it right after the first AI employee row exists in the AI Employees database and the member has no org chart yet), /hi5-library (offer when the member mentions saved posts they learn from), /hi5-advisor (offer when the member wants outside perspective or follows mentors), /hi5-board (offer when the member faces a big decision), /hi5-connector (offer when the member wants Claude to edit in CapCut, post to GHL, or upload to YouTube and those tools are missing, or to check for connector updates)

Real estate members with Real Estate OS installed (never part of the main path, offer only when it fits): /hi5-re-crm, /hi5-re-listing-appt, /hi5-re-listing-launch, /hi5-re-seller-updates, /hi5-re-transaction, /hi5-re-daily, /hi5-re-sphere, /hi5-re-prospect, /hi5-re-buyer, /hi5-re-ads, /hi5-re-roleplay, /hi5-re-rental, /hi5-re-investor, /hi5-re-commercial, /hi5-re-land-newbuild, /hi5-re-neighborhood

## Skills

| Skill | Plugin | Status | Path stage | Done when | Why it matters |
|---|---|---|---|---|---|
| `/hi5-setup` | business-os | live | Foundation | Setup Status `stage_1_core_profile` is complete | Every other skill reads your profile, so you never re-explain your business. |
| `/hi5-self` | business-os | live | Foundation | The Self Profile section has a `behavioral_style` | It lets everything I write match how you think and communicate, and you can build a profile for each teammate so messages fit how they read best. |
| `/hi5-voice-creator` | business-os | live | Foundation | The Voice Library has an entry whose For is Self | It creates a voice skill that writes like you, or like a teammate or a client, so every draft sounds like the right person. |
| `/hi5-dashboard` | business-os | live | Foundation | The Dashboards database has an entry with Status Active | It builds live dashboards from what you need to see and act on each day, a Command Center plus CRM, Content, Money, and industry dashboards you pick, using your own apps, with email that opens inside the dashboard and turns into tasks. |
| `/hi5-bottleneck` | business-os | live | Foundation | The Bottlenecks database has at least one row | It finds what is slowing you down and fixes it with the lightest right tool: a simpler step, a Hi5 skill, platform automation, AI help, or an AI employee. |
| `/hi5-ai-employee` | business-os | live | Anytime | An AI Employees row has Status Active and a linked SOP | It builds an AI employee from a ready role (executive assistant, lead follow-up, CRM, content, video, transactions) and writes its SOP with you, one choice at a time, so you can hand work off without writing a process from scratch. |
| `/hi5-org-chart` | business-os | live | Anytime | The member's own People page has an `Org chart:` link under Notes | It shows your humans and AI employees in one picture, so every AI employee has one human owner and nothing is left without an owner. |
| `/hi5-library` | business-os | live | Anytime | The Coach Library has at least one row | It turns the posts you already save into a searchable library of hooks, pitches, and lessons, and feeds your Master Coach. |
| `/hi5-advisor` | business-os | live | Anytime | The Advisory Board has at least one Active row | It builds a board of advisors you trust, from ready-made roles, the mentors you learn from, and your own saved posts. |
| `/hi5-board` | business-os | live | Anytime | Never done, always available | It runs any decision past your board and gives you each advisor's view and a clear recommended call. |
| `/hi5-connector` | connectors-os | live | Anytime | Never done, always available | It installs and updates the local connectors, so Claude can build your CapCut projects, post to GHL, and upload to YouTube with files from your computer. |
| `/hi5-bizplan` | business-os | live | Foundation | Business Numbers has `last_plan_date` | It turns your goals into numbers and a 90 day roadmap, and other skills read those numbers. |
| `/hi5-goals` | business-os | live | Foundation | Business Numbers `current_quarter` is the quarter we are in, and the Quarterly Goals page has a section for it | It breaks your plan into this quarter's targets and a 13 week plan, and a weekly check-in keeps you on track. |
| `/hi5-bizreview` | business-os | live | Foundation | Business Numbers has `last_review_date` | It compares your results with your plan by client type and lead source, shows your take-home, and tells you what to adjust. |
| `/hi5-next` | business-os | live | Anytime | Never done, always available | It tells you the best next step any time you are unsure. |
| `/hi5-content-plan` | content-os | live | Content strategy | A Content Profile section exists, or the Content Planner has a row with Status Planned, Scheduled, or Published | It plans all your content in one place: research, scripts, a monthly plan, recording days, and your Notion content calendar, so every video and post keeps moving. |
| `/hi5-video-edit` | content-os | live | Create | A Content Planner row has Status Reviewing, Finalizing, Optimizing, Scheduled, or Published and its Deliverable Type is Long Form or Clip | It edits your videos, finds the clips, saves the transcripts, and makes the covers, so you only record and review. |
| `/hi5-youtube` | content-os | live | Create | A Content Planner row with Deliverable Type Long Form has Status Optimizing, Scheduled, or Published | It writes the YouTube title, description, chapters, and tags from the transcript and schedules the upload. |
| `/hi5-social` | content-os | live | Create | A Content Planner row has Deliverable Type Social Post, or Repurpose Status Captions Written or Posted | It writes platform specific captions and turns one piece of content into short form scripts, quotes, and posts, so you stay visible. |
| `/hi5-blog` | content-os | live | Create | A Content Planner row has Deliverable Type Blog | A blog post gives your content a home on your website and helps people find you on Google. |
| `/hi5-seo` | marketing-os | live | Get found | The Marketing Hub has a row of Type SEO Strategy | It shows how to get found on Google in your market. |
| `/hi5-site-audit` | marketing-os | live | Get found | The Marketing Hub has a row of Type SEO Audit | It checks your website page by page and gives you a short, prioritized fix list. |
| `/hi5-website` | marketing-os | live | Get found | The Marketing Hub has a row of Type Website Copy | Clear website copy turns visitors into leads. |
| `/hi5-email` | marketing-os | live | Nurture | The Marketing Hub has a row of Type Email Sequence | A nurture sequence follows up with leads so they do not go cold. |
| `/hi5-newsletter` | marketing-os | live | Nurture | The Marketing Hub has a row of Type Newsletter | A newsletter keeps you top of mind with your list. |
| `/hi5-landing` | marketing-os | live | Grow | The Marketing Hub has a row of Type Landing Page | A focused page for one offer turns traffic into leads. |
| `/hi5-funnel` | marketing-os | live | Grow | The Marketing Hub has a row of Type Funnel | It builds a whole funnel for one offer: the message, ads, landing page, thank-you page, and follow-up emails. |
| `/hi5-casestudy` | marketing-os | live | Grow | The Marketing Hub has a row of Type Case Study | A real client story builds trust and referrals. |
| `/hi5-linkedin` | marketing-os | live | Anytime | The Marketing Hub has a row of Type LinkedIn Posts | LinkedIn reaches referral partners and professionals. |
| `/hi5-re-crm` | real-estate-os | live | Real estate | The Master Profile Page IDs has `crm_map_page_id` | It lets you run your CRM by chat: log leads and showings, turn contracts and leases into updates, and see your pipeline, with your OK before anything changes. |
| `/hi5-re-listing-appt` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Listing Appointment | It prepares you for a listing appointment and follows up until the seller decides. |
| `/hi5-re-listing-launch` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Listing Launch | It writes the listing copy, graphics brief, 30-day calendar, open house kit, and the just-sold, under contract, and price improvement posts, with Fair Housing built in. |
| `/hi5-re-seller-updates` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Seller Update | It keeps sellers informed from signing to closing, presents offers, and rescues listings that stall. |
| `/hi5-re-transaction` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Transaction | It runs a file from signed contract or lease to keys: the checklist, the key dates, client updates, repair and appraisal messages, and closing day. |
| `/hi5-re-sphere` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Sphere Plan | It keeps past clients and your sphere close: the touch plan, the 12 month post-close plan, past client reconnect, referral and review asks, and the milestone calendar, with texting consent checked on every touch. |
| `/hi5-re-prospect` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Prospecting | It runs your own prospecting to expireds, FSBOs, and a farm, with Do Not Call and texting-consent checks on every touch. |
| `/hi5-re-buyer` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Buyer | It guides buyers and renters from the first conversation to an offer: the consultation, the needs brief, the agreement conversation, search and showing plans, offer strategy, and nurture for buyers who are not ready yet. |
| `/hi5-re-ads` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Ad Campaign | It writes Meta and Google ad packs as drafts that follow the Housing Special Ad Category, plus the setup steps and the 5-minute follow-up for ad leads. It never connects to an ad account. |
| `/hi5-re-roleplay` | real-estate-os | live | Real estate | Never done, always available | It lets you practice a hard conversation, such as the fee talk, a listing appointment, or a cold call, then scores you and shows a stronger answer in your voice. Practice only. |
| `/hi5-re-rental` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Property Plan | It runs the landlord side of a rental: rent pricing from your comps, written screening criteria, the listing plan, lease-up, renewals, and move-out. |
| `/hi5-re-investor` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Property Plan | It works with investor clients: the buy box, a worksheet for the investor's own numbers, property comparisons, and the due diligence checklist. |
| `/hi5-re-commercial` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Property Plan | It supports commercial sales and leases: requirements, occupancy cost comparisons, a letter of intent outline for the attorney, and the due diligence checklist. |
| `/hi5-re-land-newbuild` | real-estate-os | live | Real estate | The Marketing Hub has a row of Type Property Plan | It supports land and new construction: due diligence for land, builder contract questions, selections and inspections, and comparisons from the builders' own materials. |
| `/hi5-re-neighborhood` | real-estate-os | live | Real estate | Never done, always available | It keeps your area fact files current and trustworthy, with a source and a date on every fact, and no description of who lives there. |
| `/hi5-re-daily` | real-estate-os | live | Real estate | Never done, always available | It shows what matters today and this week from your CRM, inbox, and calendar: who to call, which deals are at risk, and what is due. It only reads. |

## Setup stages
These are not separate commands. They are stages of /hi5-setup. Recommend them as "run /hi5-setup and choose Continue setup". Real estate only means skip for other industries.

| Stage | Done when | Why it matters |
|---|---|---|
| Stage 2: Compliance | Setup Status `stage_2_compliance` is complete | It makes everything I write ready to publish, with your disclosure line and rules built in. |
| Stage 3: Voice and edge | Setup Status `stage_3_voice` is complete | It makes my writing sound like you and shows what sets you apart. |
| Stage 4: Objection bank (real estate only) | Setup Status `stage_4_objection_bank` is complete | It gives you answers to common pushback from each kind of client. |
| Stage 5: Neighborhoods (real estate only) | Setup Status `stage_5_neighborhoods` is complete | It gives me real local detail for listings, posts, and emails. |

## Goal menu
Used by /hi5-next ("Show me everything") and by the "Show me what I can do" option in /hi5-setup. Show only `live` skills.

| Goal | Skills |
|---|---|
| A content pipeline that runs from my Notion calendar | /hi5-content-plan |
| YouTube content | /hi5-content-plan, /hi5-video-edit, /hi5-youtube |
| Social media | /hi5-social, /hi5-linkedin |
| Blog and SEO | /hi5-blog, /hi5-seo |
| Better decisions, with advisors I trust | /hi5-advisor, /hi5-board |
| Save and search the posts I learn from | /hi5-library |
| Email and newsletter | /hi5-email, /hi5-newsletter |
| Website and landing pages | /hi5-website, /hi5-landing |
| Business plan and goals | /hi5-self, /hi5-bizplan |
| A voice skill that writes like me, a teammate, or a client | /hi5-voice-creator |
| A live dashboard of what I need to see and act on | /hi5-dashboard |
| Create an AI employee or write an SOP | /hi5-ai-employee |
| My team and AI employees in one org chart | /hi5-org-chart |
| Find what is slowing me down and fix it with automation, AI help, or an AI employee | /hi5-bottleneck |
| Proof and trust | /hi5-casestudy |
| Run my CRM by chat (real estate) | /hi5-re-crm |
| Listing appointments (real estate) | /hi5-re-listing-appt |
| Launch a listing (real estate) | /hi5-re-listing-launch |
| Keep sellers informed and rescue a stalled listing (real estate) | /hi5-re-seller-updates |
| Run a file from contract to keys (real estate) | /hi5-re-transaction |
| Plan my day and week from my CRM, inbox, and calendar (real estate) | /hi5-re-daily |
| Work with a buyer or renter (real estate) | /hi5-re-buyer |
| Write compliant Meta and Google ads (real estate) | /hi5-re-ads |
| Practice a hard conversation (real estate) | /hi5-re-roleplay |
| Lease and manage a rental for an owner (real estate) | /hi5-re-rental |
| Work with an investor client (real estate) | /hi5-re-investor |
| Commercial sales and leases (real estate) | /hi5-re-commercial |
| Land and new construction (real estate) | /hi5-re-land-newbuild |
| Keep my area fact files current (real estate) | /hi5-re-neighborhood |
| Stay in touch with past clients and my sphere (real estate) | /hi5-re-sphere |
| Prospect expireds, FSBOs, and a farm (real estate) | /hi5-re-prospect |

## Skip rules
- **Real estate only steps:** skip Stage 4 and Stage 5 when `industry_flow` is not `real-estate`.
- **The content calendar:** /hi5-content-plan stays available even without a YouTube channel, because it plans every kind of content. If the Master Profile has `content_settings_page_id`, read `role_video_editing`, `role_social`, `role_youtube`, and `role_blog` in Content Settings. Recommend /hi5-video-edit, /hi5-social, /hi5-youtube, or /hi5-blog from the calendar only for a role set to Claude, and skip the roles set to a person or to nobody.
- **Members with no YouTube channel:** if the member said they have no channel and are not planning one (`youtube_url` says so), skip /hi5-youtube and the YouTube parts of /hi5-content-plan. In the Create stage, point to /hi5-blog and /hi5-social instead. If they have not answered yet, or said they are interested in starting a channel, keep YouTube in the path.
- **Not installed:** only recommend a skill that is in your available skills list. If the next step is in a plugin that is not installed, name the plugin and say to install it from the Hi5 marketplace.
- **Real estate stage:** /hi5-re-crm, /hi5-re-listing-appt, /hi5-re-listing-launch, /hi5-re-seller-updates, /hi5-re-transaction, /hi5-re-daily, /hi5-re-sphere, /hi5-re-prospect, /hi5-re-buyer, /hi5-re-ads, /hi5-re-roleplay, /hi5-re-rental, /hi5-re-investor, /hi5-re-commercial, /hi5-re-land-newbuild, and /hi5-re-neighborhood are for real estate members only. Skip them when `industry_flow` is not `real-estate`, and when Real Estate OS is not installed, say it is a separate install from the Hi5 marketplace. They are never the main recommendation unless the member asks for one of them or Step 4 says so.
- **Never recommend `coming` skills.**
