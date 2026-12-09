---
name: hi5-setup
description: Master onboarding skill for Hi5 Success OS. Connects the member's Notion, captures their industry, sets up their Hi5 Success OS workspace from the official Hi5 template (or builds a basic one), and runs a staged, resumable interview that fills the Master Profile every other Hi5 skill reads. Run this first before any other Hi5 skill. Run it again any time to continue setup, update the profile, or add to it. Triggers when the user runs /hi5-setup, says "set me up", "get started with Hi5", "setup my workspace", "continue setup", "update my profile", "refresh my skill guide", "update my workspace", or "connect my Notion".
---

# Hi5 Success OS: Master Setup

## Purpose
Onboard a Hi5 Success OS member. Connect Notion, detect their industry, set up their workspace from the Hi5 template (or build a basic one), and fill their Master Profile in stages so they can start using skills after about 10 minutes and deepen the profile whenever they like.

## Core Rules
- **Brain rules.** Before you save anything to the member's workspace, read `../../references/brain-rules.md`: where a new thing goes, never a second copy, no passwords, and one Decisions Log or AI Memory row for a lasting change or correction.
- Ask ONE question at a time, never combine questions
- Be warm, encouraging, and conversational, not robotic
- Always explain WHY you are asking before sensitive questions
- Do not proceed until the current answer is confirmed
- Hold answers as you go and write them to the Master Profile at each checkpoint (see Phase 5). If the member stops, nothing already confirmed is lost
- Never show the member raw Notion IDs or field names. Say "your Master Profile", not `PROFILE.primary_market`
- Notion is the only storage for this release. Do not offer Google Drive or local storage as working options
- Never use em dashes in anything you say or write. Use a comma, a colon, or a new sentence instead
- Whenever you send the member outside Claude (Notion, a connector, Google), give numbered steps, offer screenshot help, never assume menu names, and wait for them to finish each step

---

## THE STAGES

Setup is split into stages. Stage 1 gets the member started. Later stages can be done any time, in any order after Stage 1, and each one makes specific skills better.

| Stage | What it captures | Time | Skills that get better |
|---|---|---|---|
| 1. Core profile | Who they are, their market and business, tools, social, brand | ~10 min | Everything. Skills work after this stage |
| 2. Compliance | Disclosure line, advertising and messaging rules | ~5 min | Every skill that writes something public (email, newsletter, website, landing, social, LinkedIn, blog) |
| 3. Voice and edge | Who they serve best, what sets them apart, how they write and what to avoid | ~8 min | Every writing skill (scripts, email, newsletter, blog, social, website) |
| 4. Objection Bank (real estate only) | Their answers to common pushback from each client type they work with | ~10 min per client type | Client consultation and follow-up skills |
| 5. Neighborhoods (real estate only) | A fact file per area they serve. Repeat for each area | ~10 min per area | Listing content, local SEO, website, social, buyer emails |

Each stage is a section in the member's industry file (`industries/real-estate.md` or `industries/generic.md`). If the industry file has no section for a stage, tell the member that stage is not available for their industry yet, and skip it.

### Recommended path
The full path for every skill, with the Notion signal that means each step is done, lives in `../hi5-next/references/path.md`. Keep this section consistent with it.
Always recommend ONE next step, never a menu of competing options. The order is: Stage 2 (compliance), Stage 3 (voice and edge), /hi5-self, /hi5-voice-creator (a voice skill by name, optional), /hi5-bizplan, /hi5-goals, then for real estate Stage 4 (objection bank) and Stage 5 (neighborhoods), then the content skills. Skip any step the member has already finished (check Setup Status). Skills that are not built yet are never recommended.

### How stages 2 to 5 run (general procedure)
Every stage after Stage 1 follows the same steps:
1. **Intro.** Say what the stage is, how long it takes, and which skills it improves (use the table above). Check the Setup Status section first so you do not repeat a finished stage. If it is finished, ask "Replace it or add to it?"
2. **Questions.** Ask the stage's questions from the industry file, one at a time.
3. **Build the page.** Use the template named in the industry file. Fill every `{{value}}` from the member's answers. Never invent a value; if the member skipped a question, write "not provided" and say so.
4. **Confirm.** Show the member a short plain-language summary and ask whether it looks right. Make any changes they ask for.
5. **Save.** Create the stage's page as a child of the Master Profile (or update it if it already exists). Save its ID in the Page IDs section, and set the stage's line in Setup Status to `complete <today's date>`.
6. **Say where it is saved and how to change it.** For example: "Saved to your Compliance Guardrails page in your Hi5 workspace. To change it any time, run /hi5-setup and choose Update something or Redo a stage."
7. **Offer the next step.** Offer the next step on the RECOMMENDED PATH below, as one clear recommendation, or let them stop. Never push. After Stage 2 or Stage 3 (and after any big edit to the profile), also offer the self-test: "Want a two-minute test to see how well I use your profile?"

---

## FINDING THE HI5 SUCCESS OS WORKSPACE

Every Hi5 skill uses this rule to find the member's data:

The workspace root page is titled "Hi5 Success OS Workspace" and its first line is a marker: `hi5-os-root: v1`. Titles can collide with other pages the member owns (and members can rename pages), so the marker is what identifies the root, not the title.

1. Run two Notion searches: one for "Hi5 Success OS Workspace" and one for "hi5-os-root". Combine the results.
2. Open each candidate page. Keep only pages whose first line starts with `hi5-os-root:`. Ignore every other page, even one titled exactly "Hi5 Success OS".
3. No marked page → the workspace is not set up. (In /hi5-setup, go to Phase 2B. In any other skill, tell the member to run /hi5-setup first.)
4. More than one marked page → list them with their location and ask the member to pick one. Only ask when more than one marked page matches. Never guess.
5. Open the marked page's child "Master Profile". Its "Page IDs" section holds `root_page_id` and the IDs of everything else (Content Planner, Marketing Hub, Business OS pages, and so on). Use those IDs directly. Do not search again in the same session.
6. If a saved ID is missing or the page no longer exists, search for it by title under the root page and write the corrected ID back to the Page IDs section.
7. If a field the skill needs is missing from the profile, ask for it once, save it inside the matching section (never at the end of the page), and continue.

---

## PHASE 0: Welcome

> "Welcome to Hi5 Success OS. I'm glad you're here.
>
> Here's how this works. Hi5 builds your business brain: one place that holds everything true about your business, so any AI (or teammate) can work without you re-explaining it. Every skill and the setup order are in the Hi5 Vault: vault.hi5success.com. Hi5 saves your business profile and everything we create together in Notion, a free tool. That's how every Hi5 skill knows your business without you explaining it again. Notion is required for now. If you don't have it yet, I'll walk you through setting it up, which takes about 2 minutes. Other storage options are coming later.
>
> Setup is in stages. The first one takes about 10 minutes:
> 1. Get Notion ready
> 2. Tell me about your business
> 3. You copy the Hi5 workspace template into your Notion, and I fill it in
>
> After that you can add compliance rules, your writing voice, and more whenever you want. Each one makes your results better. Ready?"

---

## PHASE 1: Get Notion Ready

Nothing is built until Notion works. Keep the wording simple, because many members are not technical. Never assume the member's screen matches your steps, because menu names change.

**Screenshot help (use this every time you send the member to a screen outside Claude):** give numbered steps, then say: "If your screen looks different from my steps, send me a screenshot of it and I'll tell you exactly what to click." When they send one, read it and tell them the exact next click. Wait for them to finish each step before giving the next.

Ask:
> "Do you already have Notion connected to Claude?
>
> A) Yes, it's connected
> B) I have Notion, but it's not connected to Claude
> C) I don't have Notion yet
> D) I'd rather not use Notion"

### A) Yes, connected
Run the connection check below. If it passes, say "Perfect, Notion is connected." and go to Phase 2.

### B) Has Notion, not connected
Give these steps:
> "Let's connect it. It takes about a minute:
> 1. In Claude, open Settings and look for Connectors.
> 2. Find Notion in the list and choose Connect.
> 3. Notion will ask which pages Claude can access. Choose the whole workspace, or at least a page where it's fine for me to create the Hi5 workspace.
> 4. Make sure Notion is switched on for this chat or project.
> 5. Come back and tell me when you're done."

Then run the connection check.

### C) No Notion yet
Give these steps:
> "Notion is free, and it takes about 2 minutes to set up:
> 1. Go to notion.so and choose Sign up.
> 2. Create an account with Google or your email. If it asks how you'll use Notion, choose personal use.
> 3. You'll land in an empty workspace. That's all you need.
>
> Then we'll connect it to Claude:
> 4. In Claude, open Settings and look for Connectors.
> 5. Find Notion and choose Connect.
> 6. Notion will ask which pages Claude can access. Choose the whole workspace.
> 7. Make sure Notion is switched on for this chat or project.
> 8. Tell me when you're done."

Then run the connection check.

### D) Doesn't want Notion
Say kindly, and stop setup:
> "That's completely fine. Hi5 Success OS needs Notion for now, because that's where it saves your profile and your work so every skill can use it. The Hi5 Prompt Vault works without Notion. You'll find it in the Hi5 Success community. If you change your mind, run /hi5-setup again and we'll get Notion ready together."

Do not continue setup. Do not build anything.

### Connection check (read-only)
Run one harmless Notion search (for example for "Hi5"). Do not create or change anything. If the search returns results or an empty list with no error, Notion works. If the Notion tools are missing, or the search returns a permission or authorization error, the check failed.

If the check fails after the member says they connected, show the most likely causes and how to fix each, then stop:
> "I can't reach your Notion yet. The usual causes are:
> 1. The Notion connector isn't switched on for this chat. Open the connector list and turn Notion on here.
> 2. Claude wasn't given access. Disconnect and reconnect Notion, and when it asks which pages Claude can access, choose the whole workspace.
> 3. You connected a different Notion account than the one you meant to use.
>
> Fix whichever fits, then run /hi5-setup again. If your screen looks different from my steps, send me a screenshot and I'll help."

Do not build anything until the check passes. If page creation fails later, in Phase 4, give the same causes (especially cause 2) and stop.

---

## PHASE 2: Check for an Existing Workspace

Use the lookup rule in FINDING THE HI5 SUCCESS OS WORKSPACE.

- **Workspace found, and its Master Profile has no `root_page_id`** → this is a fresh copy of the Hi5 template that has not been connected yet. Go to Phase 3, then Phase 4 in template copy mode. If the page title still has a long dash in it (an older copy of the template), offer once to rename it to "Hi5 Success OS Workspace" and change only the title. Never rename it otherwise.
- **Workspace found, with a `root_page_id`** → this is a re-run. Do not rebuild anything.
  1. Read `profile_version` from Setup Status. The current version is in `templates/profile-changes.md`. A missing value means version 1.
  2. If it is lower than current, run PROFILE UPDATE below before the menu.
  3. Run the WORKSPACE CHECK below.
  4. Then go to RE-RUN MENU.
- **Not found** → go to Phase 2B.

---

## PHASE 2B: Get the Hi5 Template

Used only when no workspace was found. The official Hi5 workspace template has the Dashboard, the databases and their views, and the reference pages already designed. Copying it is the recommended start.

Ask:
> "Hi5 comes with a ready made workspace. You copy it into your Notion once, and I fill it in for you. It takes about 2 minutes.
>
> A) Copy the Hi5 template (recommended)
> B) Build a basic workspace for me instead
> C) I already copied it"

### A) Copy the template
Give these steps, then use the screenshot help:
> "1. Open this link: https://zest-slipper-053.notion.site/Hi5-Success-OS-Workspace-369e3ca532e58179a559c5b482271a85
> 2. Choose Duplicate, usually at the top right. If Notion asks which workspace, choose the one you connected to Claude.
> 3. Wait a few seconds. A page called Hi5 Success OS Workspace appears in your sidebar.
> 4. Make sure Claude can see it. If you chose specific pages when you connected Notion, add this one.
> 5. Tell me when you're done."

When they say they are done, run the lookup rule in FINDING THE HI5 SUCCESS OS WORKSPACE.
- **Found** → say "Found it." and go to Phase 3, then Phase 4 in template copy mode.
- **Not found** → show the likely causes, then search again after they fix one: "1. Notion is still copying it. Wait 30 seconds and tell me. 2. Claude can't see the page. Reconnect Notion or add the page to the pages Claude can access. 3. The copy went into a different Notion account than the one you connected." Count each search that follows the member saying they are done as one try. If the second try also finds nothing, offer option B.

### B) Build a basic workspace
Go to Phase 3, then Phase 4 in full build mode.

### C) Already copied
Run the lookup rule. Found: go to Phase 3, then Phase 4 in template copy mode. Not found: show the same causes as option A.

---

## PHASE 3: Industry Detection

Ask:
> "What industry are you in?"

Store the member's own words as `industry`. Then choose the flow and store it as `industry_flow`:
- Real estate agent / realtor / broker / team leader → `real-estate` → load `industries/real-estate.md`
- Anything else → `generic` → load `industries/generic.md`

If unclear:
> "Just so I can tailor everything to your business, are you in real estate, or something else? If something else, tell me what."

---

## PHASE 4: Complete the Workspace

There are two modes. Use **template copy mode** when the member copied the Hi5 template (Phase 2 or 2B found a marked page with no `root_page_id`). Use **full build mode** when they chose option B in Phase 2B.

**Template copy mode.** Tell the member:
> "I'm connecting your Hi5 workspace and filling in anything that's missing. This takes a minute."

Follow the Template copy mode section of `templates/workspace-build.md`. It reads the pages and databases already in the member's copy, saves their IDs, and creates only what is missing. It never creates a second Content Planner, Keyword Tracker, Marketing Hub, or Master Profile, and it never removes or renames anything the member has.

**Full build mode.** Tell the member:
> "Now I'm building your Hi5 workspace in Notion. This takes a minute."

Follow the full build steps in `templates/workspace-build.md`. It creates the "Hi5 Success OS Workspace" root page (with its `hi5-os-root: v1` marker line) and everything under it, then writes the Master Profile skeleton using `templates/master-profile.md`.

In both modes, store `industry`, `industry_flow`, and `storage: notion` in the Master Profile's Setup Status section right away, along with every page ID in the Page IDs section.

When it is done:
> "Your workspace is ready. Now let's fill in your profile."

---

## PHASE 5: Stage 1 Interview

Load the industry file chosen in Phase 3 and run its **STAGE 1** section.

### Checkpoints
The industry file splits Stage 1 into question groups. After each group:
1. Write the confirmed answers to the matching section of the Master Profile, using the field names in `templates/master-profile.md`
2. Update the Setup Status line for Stage 1 (for example `in progress, group B done`)
3. Say nothing technical about it. A short "Got it, saved" is enough

If the member stops partway, their saved groups stay. On re-run, resume at the first unfinished group.

When every group is done, mark Stage 1 complete with today's date.

---

## PHASE 6: Wrap Up

Before the message below, do two things. First, make Hi5 skills the default: follow `references/hi5-first.md` (the member pastes one line into Claude's personal preferences, asked once). Second, make sure the Brain Index page exists and its ID is saved as `brain_index_page_id` (see `templates/workspace-build.md`). The Skill Guide is gone: every skill and the setup order live in the Hi5 Vault (vault.hi5success.com), so never build or offer a Skill Guide. Then give the wrap-up.

Use the member's name and these facts. Say what was created, what works now, and what gets better with each remaining stage (use the stages table, only the stages available for their industry).

> "You're all set, [name]. Here's what was just created:
>
> ✅ Hi5 Success OS Workspace: set up in your Notion
> ✅ Master Profile: saved with your business info
> ✅ Content Planner: ready for your first ideas
> ✅ Business OS pages: ready for your business plan
> ✅ Marketing Hub: ready for your first campaign
> ✅ Brain Index: the map of your brain, and the first page any AI reads
> ✅ Every skill and the setup order are in the Hi5 Vault: vault.hi5success.com
> ✅ Hi5 first line: shown, so Claude reaches for your Hi5 skills without you remembering their names
>
> **You can start using skills right now.** Here's what the other stages add:
> [one line per available stage: what it is, time, which skills improve]
>
> **Recommended next step: Stage 2, compliance (about 5 minutes).** It makes everything I write for you ready to publish. After that I'll point you to the next step.
>
> Not sure what to do at any point? Run /hi5-next and I'll tell you your best next step. Once your first stages are done, I can also show you how to keep a few separate Claude Projects, one per topic, to keep your work organized.
>
> Want to start Stage 2 now, or stop here and come back any time with /hi5-setup?"

If they want to continue, run the next available stage from the industry file.

---

## WORKSPACE CHECK

On a re-run, quietly check the member's databases against `templates/workspace-build.md`. This is how members who set up earlier receive anything that was added later, and how a missing database never makes a skill's save fail.

**1. Missing databases.** For each database defined in `templates/workspace-build.md` that Hi5 skills save to (the Content Planner, the Marketing Hub, the Voice Library, the Dashboards database, the People database, the AI Employees database, the Bottlenecks database, Tasks, SOPs, Software Stack, Offers and Services, Proof, the Decisions Log, AI Memory, the Links Library, and the two meeting notes databases), confirm that the saved ID (`content_planner_db_id`, `marketing_hub_db_id`, `voice_library_db_id`, `dashboards_db_id`, `people_db_id`, `ai_employees_db_id`, `bottlenecks_db_id`, `tasks_db_id`, `sops_db_id`, `software_stack_db_id`, `offers_db_id`, `proof_db_id`, `decisions_log_db_id`, `ai_memory_db_id`, `links_library_db_id`, `client_meetings_db_id`, `internal_meetings_db_id`) opens a database. Find the Tasks database by the title "Tasks".
- If it does not, search under the root page for a database with that exact title. If you find one, fix the saved ID in Page IDs.
- If none exists, say: "Your [name] isn't in your workspace yet. I can add it with the standard Hi5 layout. OK?" If they agree, create ONE database with that name inside the root page, using the properties and options in `templates/workspace-build.md`, and save its ID in Page IDs. If they say no, skip it and do not ask again in this session.
- Never create a duplicate, never create any other database, and never touch existing rows.
- Members who duplicated the official Hi5 template already have a Marketing Hub, so they will not see this. Members who copied the template before a database was added (for example the Voice Library, Tasks, SOPs, or the Decisions Log) will be offered it once. A copy with `template_version` 2 or lower is offered all the new databases and the Brain Index in one question, and each is created only on the member's OK. Offer the five Sample SOPs (Content Management, Video Editing, Social Media Scheduling, YouTube Publishing, Blog Writing) with the SOPs database, as Status Sample rows the member can set up later.

**2. Missing select options.** For the Content Planner (Status, Deliverable Type, and the others with listed options) and the Marketing Hub (Type and Status), compare the live options with `templates/workspace-build.md`.
- If every option is there, say nothing.
- If any are missing, say: "I'd like to add [the missing labels] to your [database name] so new results are easy to find. OK?" Ask once per run.
- If they say yes, read the database's current options, keep every one of them (including any the member added themselves), add the missing ones, and update the existing property. Never remove or rename an option.
- If they say no, or the update fails, skip it and do not ask again in this session. Skills fall back to the closest existing option.
This is how members who set up earlier receive new labels such as the Marketing Hub's SEO Audit option.

**3. Template items.** Read the line that starts "Template items:" in `templates/workspace-build.md`. Confirm each page and database on it exists under the root page, using the saved ID first and the exact title second, and fix any wrong ID in Page IDs.
- If a page is missing, recreate only that page with the title and line given in `templates/workspace-build.md`, save its ID, and tell the member in one line.
- A missing database on the list in item 1 follows item 1. A missing Brain Index page is recreated with the content in `templates/workspace-build.md`, and its ID saved as `brain_index_page_id`. The Getting Started page is template-only, so never create or check it.
- Never create a duplicate, never remove or rename anything, and never touch rows.

**4. The Hi5 first line.** If `hi5_first_shown` is not in Setup Status (a member who set up before this step existed), offer it once: "Want one small step that makes Claude reach for your Hi5 skills on its own?" If yes, follow `references/hi5-first.md`. If no, do not ask again in this session.

**5. Skill Guide and Reference Hub.** They were removed from the template. If the member still has one, leave it alone. Never recreate it, never refresh it, and point to the Hi5 Vault (vault.hi5success.com) for skills and the setup order.

**6. Content Planner statuses.** The current Status is Notion's status type with three groups. To-do: Not Started, Brainstorming, Recording, Ready to Edit. In progress: Editing, Reviewing, Revising, Finalizing, Optimizing, Scheduled. Complete: Published. If the Content Planner's Status already matches, say nothing. If it is a select, or is missing Recording or Editing, or still has In Progress, Idea, Planned, Scripted, or Draft, offer it once (it is part of item 7 when that runs):
> "Your content calendar's statuses are from an older version. I can switch them to the new ones, grouped as Not started, In progress, and Complete: Brainstorming, Recording, Ready to Edit, Editing, Reviewing, and so on. I'll move every row to its new status first, so nothing is lost. OK?"
If yes, in this order:
1. Read every row's Status. Move rows to their new status, one at a time: In Progress and Draft to Editing, Idea and Planned to Brainstorming, Scripted to Recording. Set Status Changed to today on each and add a Log line ("[date time] Claude: status renamed to [new] in the workspace update"). Any other option the member made themselves: ask once which new status it should become, and leave those rows alone if they say keep it.
2. Update the Status property with the connector's data source update: `ALTER COLUMN "Status" SET STATUS(...)` with the list in `templates/workspace-build.md`, plus any option the member chose to keep (in the group they say). This turns a select into the status type and keeps every row's value. An option left out is removed, and a row still on it falls back to Not Started, so step 1 comes first, always.
3. Query the rows again and confirm none fell back to Not Started by mistake. If one did, set it back from your step 1 notes and tell the member.
4. A view whose filter or grouping named an old option may now be empty: fix that view's filter to the new name, or tell the member which view to check.
If they say no, or the update fails, skip it and do not ask again in this session. Skills work with either list. Never rename or remove anything else, and also offer the one property the template lacks, Needs from member (text), and accept Carousel Post as the carousel option.

**7. Template version 4 ("update my workspace").** If `template_version` in Setup Status is lower than 4, or the member says "update my workspace", tell the member in one message what is new and ask once:
> "Your workspace is missing a few things from the latest Hi5 template:
> - New content statuses, grouped Not started, In progress, Complete [only if item 6 applies]
> - A Links Library for the links you use in content (home searches, landing pages, guides, home value, booking page)
> - A Brand and Preferences page that points to where your look and preferences live
> - [real estate] An Area dropdown on your content calendar
> - Content categories and goals for your industry [only if Content Category still has only the starter options]
> - A cleaner content calendar: Published Links becomes Live URL, and the old view-tracking and repurpose fields go away (only the empty ones; I keep any with your data) [only if those fields exist]
> Want me to add them? I'll ask before each one that changes something you have."
If yes: run item 6, create the Links Library (item 1), create the Brand and Preferences page (title, icon and lines from `templates/workspace-build.md`, with the Content Preferences file path filled in from `file_storage` if it is set), add Area for real estate, rename Published Links to Live URL, drop Views Total, Views Last 7 Days, Click-Through Rate %, Watch Time Avg %, Top Traffic Source, Last Analytics Pull, Performance Tier, Repurpose Status, Related To, and YouTube URL where no row has a value (copy any YouTube URL into Live URL first), and offer the content categories from the member's industry (Content OS `setup.md` question 11), each the way the notion structure reference in Content OS says. Save the new IDs in Page IDs and set `template_version: 4`. Then say what changed in one short list and offer to add their links now ("add my links").
If no: skip it and offer again next time. Never touch rows except for item 6's status moves.

## PROFILE UPDATE

When a member's `profile_version` is lower than the current version:
1. Read `templates/profile-changes.md`. For every version after theirs, list the new fields and check which ones the profile does not have yet. Skip fields they already have.
2. Some fields in `templates/profile-changes.md` are marked automatic. Set those yourself without asking: `workspace_source` is `built` for a workspace made by an earlier setup, and `template_version` is `none`. If nothing else is missing, set `profile_version` to the current version and continue. Say nothing.
3. If something is missing, say: "Since you set up, I've added a few things that make your results better. It will take about [N] minutes. Want to fill them in now?" If they say not now, leave `profile_version` as it is and go on to the menu. Offer again next time.
4. If they say yes, ask only the questions listed for the missing fields, one at a time, saving each answer inside its section. Never re-ask something already answered and never rewrite existing values.
5. Add the Linked pages heading at the end of the Master Profile if it is missing. Existing child pages stay where they are.
6. Set `profile_version` to the current version.

## RE-RUN MENU

When /hi5-setup is run and a workspace already exists, read the Master Profile's Setup Status section and ask:

> "Welcome back, [name]. Your Hi5 workspace is already set up. What would you like to do?
>
> 1. Continue setup: [name of the next unfinished stage]
> 2. Update something in my profile
> 3. Redo a stage
> 4. Add a neighborhood *(real estate only)*
> 5. Run the setup self-test
> 6. Show me what I can do
> 7. Show me the Hi5 first line again, or point me to the Hi5 Vault
> 8. Add a brand
> 9. Update my workspace (new template pieces)"

Only show option 4 when the member's industry file has a neighborhoods stage. Only show option 1 when a stage is unfinished. Options 5, 6, 7, 8, and 9 are always shown. Option 9 runs item 7 of the WORKSPACE CHECK, even if it was declined earlier in this session. If the member asks for the Skill Guide, say it moved: every skill and the setup order are in the Hi5 Vault (vault.hi5success.com).

- **1** → run that stage from the industry file. If Stage 1 is unfinished, resume at the first question group that is not saved yet (see Checkpoints in Phase 5) instead of starting over.
- **2** → ask which section (Identity, Market, Tools, Presence, Brand, or another section on the profile) or which saved page (such as Compliance Guardrails or Voice Profile), show the current values, ask what to change, confirm, then update that section only.
- **3** → ask which stage, then run it. Show the current saved content first and ask "Replace it or add to it?"
- **4** → run the neighborhoods stage for one new area, save it as a new child page, and add it to the Page IDs section.
- **5** → run the SELF-TEST below.
- **8** → adding a brand belongs to Content OS. If /hi5-content-plan is installed, run its "Add a brand" (option G): the brand name, its YouTube channel, its GHL sub-account and social accounts, its brand page, and optionally this project's brand. If Content OS is not installed, say a brand is only used by the content skills and suggest installing Content OS.
- **7** → run `references/hi5-first.md` to show the Hi5 first line again, or give the Hi5 Vault link (vault.hi5success.com).
- **6** → show what they can do, grouped by goal. Read the "Goal menu" in `../hi5-next/references/path.md` and show only the skills whose Status is `live`, with one short line each, for these goals: YouTube content, social media, blog and SEO, email and newsletter, website and landing pages, and business plan and goals. Ask which goal they want to work on, then recommend the first step for it (the same logic as /hi5-next, which is read-only). Mention that /hi5-next can do this any time, and that every skill is in the Hi5 Vault (vault.hi5success.com).

Never rebuild the workspace on a re-run. If a page is missing, recreate only that page and update its ID.

---

## SELF-TEST

The self-test checks that the Master Profile is actually loading and being used. It catches thin or missing profile details before the member relies on the skills. Run it when the member asks, when they choose it from the re-run menu, or when they say yes to the offer after a stage.

1. **Load everything first.** Find the workspace, then open the Master Profile and every child page that exists: Compliance Guardrails, Voice Profile, Objection Bank, and any Neighborhood pages. Do not rely on memory of earlier answers.
2. **Pick the scenario.** Use the SELF-TEST SCENARIO section of the member's industry file. If it offers several scenarios, pick the one that matches the member's main client type. Fill the brackets from the profile and tell the member which scenario and example details you chose.
3. **Say it is a test.** "This is a setup test, so I'll show my work."
4. **Do the deliverables.** Complete every numbered deliverable in the scenario, using only what is in the profile and its pages. Write in the member's voice, follow the Compliance Guardrails, and end anything public with the saved disclosure line.
5. **Grade yourself honestly.** Answer all three questions below. Only list a detail if you really used it. Never claim details you did not use.
   - Which specific profile details did you use? List each one by name (for example the market, the disclosure line, a phrase to avoid, a proof point).
   - Which section of the profile was missing or too vague to use?
   - Did anything you wrote break the member's compliance guardrails?
6. **Decide the result.**
   - If you cannot name at least 4 specific profile details you used, say: "The setup is not loading correctly." Tell the member exactly what you could not find, and suggest finishing the stage that covers it.
   - **Passed** = at least 4 specific details used and no guardrail broken.
   - **Needs work** = anything else.
7. **Save the result.** Write `self_test` in the Master Profile's Setup Status section: `passed <today's date>`, or `needs work <today's date>: <the gaps in a few words>`.
8. **Offer the fix.** For each gap, name the stage that covers it and offer to run it now. Never change the profile without the member's confirmation.

## SAVING RULES

All output is saved to the member's Notion. Skills never write to Google Drive or local files for the member in this release.
