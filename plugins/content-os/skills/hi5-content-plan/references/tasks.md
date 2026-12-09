# Optional Scheduled Tasks

Two ways to run the pipeline: the member says "check my queue", or optional scheduled tasks during working hours. Setup offers the tasks and never forces them. Create a task only with the member's OK, using a scheduling feature that is available in this session (say which one). Show the schedule and the prompt first. Never claim to have scheduled something you did not.

## One hourly task per role set to Claude (during working hours from Content Settings)
Each task prompt: "Read the Content Settings, the SOP for the role (the SOPs database, or the Content SOP page), and the brand's Style Guide and Edit Log. Check the Content Calendar for rows that need the [role]. Do the [role] steps for each, one at a time, in publish-date order. Update the status, the handoff checklist, and the Log. Never schedule before Optimizing. Never post anything the member has not reviewed. Skip any row that needs something from the member and note it. Stop and report one line when done."
- Content Manager: no hourly task (it runs in the monthly session).
- Video editing: Ready to Edit rows and clips of a Finalizing long-form.
- Social media: captions, statics, carousels, and scheduling at Optimizing.
- YouTube long-form: title, description, chapters, tags, and the upload and schedule at Optimizing (only if YouTube is used).
- Blog: Published long-forms with no blog draft.

## One daily task: the daily content check (always offered; the Content Manager sets it up itself)
Members don't update Notion. They talk to the Content Manager, and it keeps the Content Planner true. This check is how it confirms things went out. Set it for one time each day in the member's working hours (default: an hour after their usual posting time), with the member's OK, from the Content Manager chat.

"Read the Content Planner. Then:
1. **Today's posts.** For each short, reel, static or post due today or earlier that is Scheduled, check the scheduler (list_posts on ghl-social, or the member's scheduler) for whether it went out. Confirmed: set the row to Published, put the link in Live URL, and log it.
2. **Long-form on its publish date.** For each long-form whose publish time has passed, check YouTube (youtube_list_videos, naming the channel it was scheduled on). Confirmed live: set it to Published with its Live URL, then link its shorts to it (hi5-youtube, Step 4b: set each short's Related video if YouTube Studio can be reached, otherwise put the list and steps in the report) and start its Blog thread when the blog role is Claude.
3. **Keep statuses true.** Any row whose status no longer matches what happened (the member said it was recorded, approved, or posted by hand in chat) is moved to match, with Status Changed set and a Log line.
4. **Stuck check.** Flag any row that is past its date and not confirmed, any row sitting in one status longer than the SOP's stuck threshold (default 3 days; pipeline.md), and any day with nothing going out when the posting pace says something should.
Report to the member in a few lines: what went out, what's live, what's stuck and what you need from them. Never mark a row Published on a guess; if it can't be confirmed, leave it, log 'past due, not confirmed', and ask."

## Optional: the trending check (weekly, or daily for a busy market)
"Run 'What's happening locally' (research.md, step 6b) for the member's service areas. Add each new item worth a quick reel as a Content Planner row (Status Brainstorming, Deliverable Type Short Form, Content Type Trending, with the source and date in the notes). Report one line: what was added. Never post."

## Optional: the coaching check-in (every two weeks for the first two months, then monthly)
"Run the coaching check-in in discovery.md, section 5: what went out, what waits on the member, one win from the live numbers, one thing to try next. Report it to the member. Never invent a result."

## Rules
- Only roles set to Claude get a task. A role set to a person or to nobody gets none.
- Tasks run only inside the member's working hours.
- A task never decides a status the member owns (Ready to Edit, Revising, Finalizing approval). The Content Manager sets those when the member says so in chat ("I recorded it", "approved", "change this"); the member never has to open Notion.
- Turning tasks on or off is recorded in Content Settings (scheduled_tasks).
