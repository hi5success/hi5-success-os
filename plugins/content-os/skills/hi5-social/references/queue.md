# Social Media: the queue, statics, and scheduling

Used by `SKILL.md` options C, D, and E, and only for rows when `role_social` is Claude in Content Settings. Social makes statics and carousels, writes captions for every clip, short, reel, and post, and schedules the short-form and social pieces. It never posts anything the member has not reviewed, and it never schedules before Optimizing.

## Your rows
Follow "A queue pass" in the pipeline reference. Read the brand's Style Guide and Edit Log first and apply them. Rows a person edited count too: when video editing is a person, they drop the export, tick Edit done, and set Reviewing, and you pick up those Reviewing rows where Captions drafted is still open (use the transcript file they saved, or write Needs from member for it, and never edit the video). Write the captions, run the pre-review check, and add the Log line "check passed, ready for your review". Your rows: long-form rows with Transcript saved ticked, a non-YouTube platform in Platforms, and Captions drafted open (write those captions from the transcript so they are reviewed with the video). Planned statics and carousels, clip and short rows with Edit done ticked and Captions drafted open, and rows at Optimizing (clips, shorts, statics, and the non-YouTube platforms of a long-form).

## Statics and carousels
They skip Recording. Take a Ready to Edit row with Role Social Media (script ready) to Editing. Build the graphic or each slide from the production notes, the Style Guide, and the Cover Template approach (../hi5-content-plan/references/covers.md), and export a 1080 x 1350 PNG (or the size the Cover Template names) straight into the piece's Export folder in the synced folder. If a photo or screenshot is needed from the member, write it in Needs from member, log it, skip the row, and keep the rest of the queue moving. When the graphic, the cover, and the caption are ready, tick Captions drafted, run the pre-review check from the pipeline reference, log "check passed", and set Reviewing.

## Captions
Write captions for every clip, short, reel, and post from the transcript (never from memory), adjusted for each platform in the row's Platforms field, following the platform rules in this skill. Use the member's voice, the `disclosure_line_short`, and the Style Guide's hashtag rules. Never invent facts, numbers, or results, and run the Fair Housing check on real estate content. Put them in the row's Captions section and tick Captions drafted. Then run the pre-review check from the pipeline reference on everything you wrote (captions, post text, titles, tags, cover text), fix any issue, and log "check passed". Only then set Reviewing, once the video, the cover, and the captions are all ready.

## YouTube Shorts checklist (only if YouTube is a platform)
1. The hook is in the first line and the first seconds.
2. A Shorts title and tags. Use the transcript, any YouTube notes in the row's YouTube notes section, and the channel's stats from youtube_analytics if the YouTube uploader is installed. vidIQ is optional, only if connected.
3. Link the related long-form in YouTube Studio through Claude's built-in browser (ask the member to sign in if needed). If the long-form is not public yet (check with youtube_list_videos, naming the channel), add the Log line "link pending" and link it on the daily check once it is public.

## Clips from a long-form: schedule once the video is scheduled
Don't wait for the YouTube video to go live. Once the long-form is **Scheduled** on YouTube, schedule its clips right away (they're approved by then):
- **The intro clip (Clip 1, the hook) goes first**, on or after the video's publish time, so it never points to a video that isn't live yet. The other clips follow on the posting days from the SOP.
- **Write each clip's details back to its row** (the clip's sub-item under the video): its Publish Date and time, the platforms, and its Live URL once the scheduler confirms the post. The Content Planner always shows every clip's real post date.

## At Optimizing
Take the row's brand (its `Channel`) and read that brand's `ghl_subaccount` and `social_account_ids` (../../hi5-content-plan/references/brands.md). Call list_social_accounts (the ghl-social bridge) and check each of those IDs exists and is not expired for every platform in the row's Platforms field. Confirm by name ("Post to @learnghl on Instagram and Learn GHL on Facebook, Thursday 9:00 AM?"). A platform with no ID for this brand is named in one line and skipped; never use another brand's account. Then schedule the row on those accounts at the same time with create_post (the brand's sub-account and only its account IDs), or through the scheduler named in the SOP (../hi5-content-plan/references/bridges.md). Read the tool's description first and never guess an argument. Use list_posts to confirm each scheduled post. One row is one piece on every platform. For a long-form, the YouTube role handles YouTube and you handle the other platforms. Confirm each scheduled post from the scheduler's response, set the row to Scheduled, and log it. If the scheduler is missing, give the member each post with its time to paste, and mark Scheduled only when they say it is done.

## Revisions
On Revising, fix every item in the Revisions checklist, tick it, log it, ask the learning-edits question once (../hi5-content-plan/references/learning-edits.md), write the answer to the Edit Log, and set Reviewing.
