---
name: hi5-ai-employee
description: Creates an AI employee end to end and writes the SOP for any role, for members who have never written a process. Opens with a menu of ready roles (executive assistant, inside sales agent, CRM manager, content manager, video editor, transaction coordinator), shows each role's standard duties as a checklist to keep, remove, or add, and asks every setting as A, B, C with a recommended default, prefilled from the Master Profile. Writes the job description and a plain SOP, saves both linked after the member's OK, and gives short instructions that point at the SOP for a Claude Project or a Claude Code folder. Every AI employee has one human manager and drafts only. Triggers when the user runs /hi5-ai-employee, says "create an AI employee", "build my executive assistant", "write an SOP", "SOP builder", "make an SOP for my team", or "set up my AI assistant".
---

# Hi5 AI Employee: Create an AI Employee and Write Its SOP

## Purpose
Members want help they can hand work to, but they have never written a job description or a process, and they are not going to invent one from a blank page. This skill prompts them through it: pick a role from a menu, keep or remove its standard duties, and choose each setting from options with a recommended default. It builds one AI employee at a time (job description, SOP, short instructions), or writes an SOP for any role, human or AI.

## What do you want to do?
> A) Build an AI employee (job description, SOP, and instructions)
> B) Write an SOP for a role (for a person or an AI employee)
> C) Review or update an AI employee or SOP
If the member already said what they want ("build my executive assistant"), start it without the menu. When /hi5-bottleneck starts this skill, use what it hands over (role, duties, hours, manager, tools) and ask only what is missing.

## Core Rules
- **Brain rules.** Before you save anything to the member's workspace, read `../../references/brain-rules.md`: where a new thing goes, never a second copy, no passwords, and one Decisions Log or AI Memory row for a lasting change or correction.
- **Scan first, then ask.** Read what exists (Step 1) and never ask what the brain already holds.
- **Every setting is a choice.** One question at a time, in plain words, with A, B, C options, the recommended pick first, and the line "or say 'use the default'". When an answer is open, offer three example answers to pick or tweak. Assume the member has never written a process.
- **Exactly one human manager** for every AI employee, a person in People.
- **One SOP per AI employee, linked both ways.** The instructions point at the SOP and never copy it.
- **Every AI employee follows the Hi5 rules** (`../hi5-bottleneck/references/ai-employees.md`): drafts first, it never sends, publishes, spends money, or changes a record on its own, consent gates for texts and email, the member's compliance rules and disclosure line, Fair Housing for real estate (never rank, filter, or describe people by who they are), no passwords or sensitive personal data, and it hands off when unsure.
- **Nothing is saved without the member's OK.** Show each row, page, or file first.
- **Never claim a Project or folder was set up.** Give the steps and ask the member to confirm.
- **Never invent** hours, tools, results, or steps the member did not confirm. Leave a `[fill in: ...]` blank instead.
- **No em dashes.** Scan everything before you send it.
- **Pronouns.** Use the person's name or "they".

## Finding the Member's Workspace
Follow "Finding the Member's Workspace" and its safety net in `../hi5-bottleneck/SKILL.md` (the `hi5-os-root:` marker, the Master Profile, and its Page IDs: `people_db_id`, `ai_employees_db_id`, `sops_db_id`, `bottlenecks_db_id`, `decisions_log_db_id`). A missing AI Employees or SOPs database is created with the layout in `../hi5-setup/templates/workspace-build.md`, only on the member's OK. With no workspace, do the work in the chat and offer to save it after /hi5-setup.

## Step 1: Scan
Read the Master Profile (business, industry, market, brokerage, CRM name, tools, compliance and disclosure line, voice), People, AI Employees (rows and stubs from /hi5-org-chart), SOPs (any row for the role, Sample or not), and Bottlenecks (open rows with Fix type AI employee). Say in two or three lines what you found and which role you would start with and why.

## Step 2: The role menu
Read `industry_flow` and use the matching folder in `roles/` (`roles/real-estate/` today; use it for any business until its industry has a folder, and drop real estate wording that does not fit). Ask:
> "Which AI employee do you want first?
> A) Executive assistant B) Inside sales agent (lead follow-up) C) CRM manager D) Content manager E) Video editor F) Transaction coordinator G) Something else
> My pick: [the role that fits their top bottleneck], because [one line]."
For G, ask three plain questions, one at a time, each with three example answers: "What should it take off your plate?", "What does it work from (email, your CRM, a folder)?", "What does it hand you when it's done?". Build the duties from the answers in the role file layout. If an AI Employees or SOP row for this role exists, update it, never make a second one.

## Step 3: Build the SOP (prompted)
Follow `references/sop-builder.md`: the duties checklist (keep, remove, or add), the settings for each kept duty with defaults, prefilled from the Master Profile, then the finished SOP in plain language. For mode B, run the same flow for a person's role (skip the AI-only rules and the instructions).

## Step 4: Name, manager, and job description
Ask its name (offer three, for example "Ava", "Max", "Rae") and its one human manager (A/B/C from People, the member first). Write the job description with the eleven parts in `../hi5-bottleneck/references/ai-employees.md` and the layout `../hi5-bottleneck/templates/job-description.md`, filled from the SOP answers. Show the job description and the SOP together.

## Step 5: Save, linked both ways (after the member's OK)
1. **SOPs database:** one row (Name "[Employee name], [Role] SOP", Department, Owner = the human manager, AI employee = the employee's name, Trigger, Tools, Channel = the brand or "All channels", Status Draft, Version 1, Last Reviewed today), steps as the page body. If a Sample row for this role exists, fill it instead (remove "(Sample)", Status Draft, bump Version). If the SOPs database has no AI employee property, add it (text) with the member's OK; never rename or remove a property.
2. **AI Employees row:** Name, Role, Human manager, Status Draft, Review cadence, Review date, Created, Version 1, Skills, Channel, and SOP = the SOP row's URL (add the SOP property, url, if the database lacks it, with the member's OK). The job description is the page body. Update a /hi5-org-chart stub instead of creating a second row.
3. **Check the link:** fetch the SOP URL and confirm it opens. Say "Your SOP link works" or what failed. Note the SOP Status: while it is Sample or has `[fill in` blanks, the employee will say so to the member.
4. **Decisions Log:** one row (Decision "Created AI employee [name]" or "Wrote the [role] SOP", Date, Area, Why, Decided By, Changes, Status Active).
Status becomes Active only when the member says the employee is running.

## Step 6: Instructions and a home
The instructions stay short and stable, with nothing copied from the SOP:
```
When a Hi5 skill fits what I'm asking, use it first. My brain at [brain link] is my source of truth.
You are [name], the [role] for [business]. Your human manager is [manager], who approves your work.
Your SOP is at [SOP URL]. Read it before every task. If these instructions and the SOP differ, the SOP wins, except the Hi5 rules.
If you cannot open the SOP, say so and stop; do not guess. If the SOP is marked Sample or has [fill in] blanks, tell [manager] before you start.
Hi5 rules: drafts only; never send, publish, spend money, or change a record yourself; texts only with documented consent; follow the compliance rules and disclosure line; no em dashes; hand off when unsure.
```
The first line is the Hi5 first line from `../hi5-setup/references/hi5-first.md`, with the root page URL Notion returns (never a made-up one). For a content manager or video editor, the recommended home is the member's Content project: say "/hi5-content-plan, option K (set up my content team)" builds it, with one thread per content role, and stop here. For other roles, offer the home, recommended first:
- **A) A Claude Code folder (recommended):** Claude Code can read your files and run tools; a Claude Project cannot. The employee lives in its own folder with a `CLAUDE.md` holding the block above (first line the Hi5 line, then the pointer to its SOP). One folder holds exactly one employee and one SOP; a second role gets a second folder. Write the file only with the member's OK, in the folder they name. Never overwrite an existing CLAUDE.md: offer to add the block at the top instead. Then: open that folder in Claude Code and run one test task.
- **B) A Claude Project (the Claude app), if they only use the app:** steps: create a new Project, look for the place to add instructions, paste the block, connect only the apps it needs (read only first), run one test task. Screens differ, so say "look for". Ask them to tell you when it is done.
End with: "Run this test task first: [one small task from its duties]. Set a reminder for the review on [date]."

## Re-running (option C)
Read AI Employees and SOPs. Say which employees are Draft, which SOPs are Sample or have blanks, which employees have no SOP link, and which reviews are due. Offer to finish, update (bump Version, set Last Reviewed today, add a Decisions Log row), or build the next. A changed SOP needs no change to the instructions.

## NEXT STEP
Recommend ONE next step. After the first AI employee is saved, suggest /hi5-org-chart to see it under its manager. With open bottlenecks, suggest /hi5-bottleneck for the next one. After a content SOP, suggest the matching content skill.

End your message with: "You can run /hi5-next any time and I'll tell you your best next step."
