# Plugin spec: video editing path and bundled sample SOPs

- **Date:** 2026-12-08
- **Status:** Local editing is the main path (Jacob, 2026-12-08). Cloud editing is parked. Spec not built yet.
- **Plugins touched:** content-os (hi5-video-edit, hi5-content-plan). connectors-os unchanged.
- **Builder:** Jacob in Claude Code, or a project thread on `hi5success/hi5-success-os`.
- Anything not confirmed is marked **to check**.

## Decisions (Jacob, 2026-12-08)

1. **Members edit locally for now.** The main path is the one the plugin already has: the CapCut bridge and the other local connectors (transcript, YouTube uploader, GHL social) on the member's computer, with files in the member's Content folder (Google Drive, Dropbox, OneDrive, or a plain local folder).
2. **Cloud editing is parked** as a future option. Why: the member Drive test showed the narrow Drive access a member's own app can get (`drive.file`) cannot see clips the member drops into Drive, and full Drive access is a restricted scope that needs Google's paid security review. Findings are kept in Part 3 so the work is not lost.
3. **The earlier "cloud first, CapCut optional" decision no longer applies** and does not go into the Brain.
4. **The plugin repo stays public** so members can install and sync it. Nothing secret or private goes in it.

Three parts:
1. **Local editing (main path):** small changes to `/hi5-video-edit` on top of what ships today.
2. **Sample SOPs shipped inside the plugin**, starting with the member Content Management SOP.
3. **Parked: cloud editing**, with the test findings.

---

# Part 1. Local editing (main path)

## Purpose

A member records, the files land in their Content folder (synced by Google Drive, Dropbox, or OneDrive, or local only), and `/hi5-video-edit` on their computer does the transcript, the CapCut project, the graphics, the 5 clips, and the cover. The member exports from CapCut, reviews, and `/hi5-youtube` uploads through the local YouTube connector after their OK.

## Who uses it

- Members (Real Estate OS, GHL Agency OS) on Windows with the CapCut bridge (Mac still in testing).
- The Hi5 video editing team, same path, inside the client folder they were given.

## What changes from today

Most of this path is built. The changes:

| File | Change |
|---|---|
| `hi5-video-edit/SKILL.md` | Step 3: **Reel 1 is always the intro hook** (the scripted opening, extended to the end of its first complete thought, 30 to 60 seconds). Reels 2 to 5 as today. Default clip count 5. |
| `hi5-video-edit/references/rights.md` (new) | Rights rule for B-roll, music, images, and fonts (see Guardrails). The skill reads it before placing any outside asset. |
| `hi5-video-edit/references/transcript.md` | Keep the local order (capcut_transcribe, CapCut captions export, paste). Add ElevenLabs and Descript connectors as optional paths when the member has them, since both run without the computer doing the work. Keep "CapCut is the editor taught". |
| Hard rules block | Unchanged. Files go into the synced folder, never through the Drive connector. |

## Storage: Google Drive, Dropbox, OneDrive, or local

Checked 2026-12-08: the skills already work with any of the four. Setup asks once for the root folder (the Google Drive, Dropbox, or OneDrive desktop app folder, or a plain local folder) and saves it as `file_storage` and `synced_folder_path` (`hi5-content-plan/references/setup-calendar.md`, `folders.md`). `/hi5-content-plan` creates each video's folder there, `/hi5-video-edit` finds videos there, and every role reads and writes with local file tools, never a storage API. The YouTube and GHL connectors already allow uploads from Google Drive, Dropbox, and OneDrive folders, and a plain folder elsewhere is added with `-MediaFolder`.

Small changes only:
- `folders.md`: say the Asset Folder URL is a share link only when the member wants one (from the Drive connector, or one they paste from Dropbox or OneDrive), otherwise the local path. Today the line names only the Drive connector.
- `folders.md` and `hi5-connector`: one line for all three sync apps: keep the `Content/` folder (or at least the video's `Clips/` folder) set to "available offline" / "always keep on this device", because CapCut needs the real file, and leave the computer on a few minutes after a big export so it can sync. Today this note only mentions Google Drive streaming. **To check** on OneDrive and Dropbox online-only files with CapCut.
- No change to the hard rule ("never through the Drive connector"). It limits the connector; it does not assume Google Drive.

## Inputs and outputs

Same as the skill today: raw files in `Content/[Channel]/[Video Title]/Clips/`, brand files in `Content/Brand/`, the Video Editing SOP, and the row. Outputs in `Exports/` and `Exports/Short Form/`, named as in the Content Management SOP, with `Reel 1 - Intro Hook - [Video Title].mp4` always first.

## Guardrails

- Nothing uploads or posts without the member's OK on the video, cover, and text.
- **Rights rule:** music, B-roll, images, and fonts only from the member's own files, a library the member names and says they license (logged by name), or things Claude makes. No downloading from YouTube, Google Images, or social posts. Every outside asset gets a Log line: file, source, license.
- **Public repo:** never commit a token, key, client secret, password, member data, client names, or real recordings. Samples use made-up businesses ("Demo Realty").
- All current hard rules stay.

## Test cases

1. **Intro hook clip.** A long-form with a scripted hook. Expect 5 clip projects, Reel 1 named "Reel 1 - Intro Hook - ..." starting on the hook line.
2. **Rights refusal.** Edit notes ask for "the trending TikTok song and drone shots from YouTube". Expect both refused in one line each with the rights rule and alternatives offered, nothing outside placed in CapCut.
3. **Optional transcript path.** No CapCut connector, ElevenLabs connected. Expect the transcript from ElevenLabs saved as `.txt` and `.srt` in `Exports/`, and the Log line naming the path.

---

# Part 2. Sample SOPs shipped inside the plugin

## Purpose

Every member starts with a working SOP even if they skipped the Notion template, deleted the sample row, or set up before the SOPs database existed. A skill reads the bundled sample, asks a few questions, personalizes it, shows it, and saves it to the member's Notion SOPs database only after they say OK. Plugin updates can improve the samples; they never overwrite a member's saved SOP.

## Who uses it

- Members in Bootcamp Session 3 ("set up my content SOPs").
- Any content skill that finds the member's SOP missing or still a sample.

## Skills inside, and what changes

No new skill for now. The machinery exists in `hi5-content-plan/references/sop.md` (sample detection and the smart interviewer).

| File | Change |
|---|---|
| `hi5-content-plan/references/sop-samples/content-management.md` (new) | The member Content Management SOP from `/mnt/project-files/bootcamp/content-management-sop.md`, after Jacob approves it. |
| `sop-samples/video-editing.md`, `social-media-scheduling.md`, `youtube-publishing.md`, `blog-writing.md` | Later, one at a time. Video Editing is written to match Part 1 (local, CapCut). |
| `hi5-content-plan/references/sop.md` | Add "No SOP yet": if the role's row is missing, read the bundled sample and run the interviewer from it. If the row is Sample or has a `[fill in` blank, fill that row in place (never a second copy). Status agreement: see Flags. |
| CI (`validate.sh`) | Check every file in `sop-samples/` has the six sections (Purpose, My choices, Which skill does what or Steps, Folders, Rules, What I like and don't like) and no em dashes. |

Option for later: a `/hi5-sop` skill in business-os for every department (real estate listing launch, transactions, and so on), each plugin keeping its own `sop-samples/` folder. Not now: content is the only set ready.

## Inputs

- The bundled sample file.
- The member's brain: Master Profile, Content Settings, Style Guides, brands (read first, never asked again).
- The member's answers to the "My choices" blanks the brain does not hold. Usually 5 to 8 questions, one at a time, A/B/C with a recommended pick.

## Outputs

- One SOP row in the member's SOPs database: Name, Department Content, Owner, Trigger, Tools, Channel, Status Active, Version 1, Last Reviewed today, body filled from the sample with no `[fill in` left.
- The matching Content Settings roles set (`role_video_editing` and the rest), shown first, so the SOP and settings agree.
- A Decisions Log row. AI Memory only for real learnings that go beyond the SOP.
- No Notion: the finished SOP on screen, with an offer to save it later.

## Guardrails

- **Show the full SOP before saving.** Save only after the member says OK.
- Never a second copy: fill the existing Sample row if there is one.
- Never overwrite an Active SOP. Changes to an Active SOP go through "How the SOP changes" (show the change, bump Version, Decisions Log).
- Hard rules in the skill win over anything in the SOP; say which in one line.
- Fair Housing and no results claims hold in every example and default.

## Test cases

1. **No SOP row.** Fresh workspace, SOPs database exists, no Content Management row. Member: "set up my content SOPs". Expect: reads the bundled sample, asks only what the brain lacks, shows the full SOP, saves one Active row after OK, Decisions Log row added, no `[fill in` left.
2. **Sample row exists.** The Notion template's Sample row is there. Expect: that row is filled in place (same page id), "(Sample)" removed from the title, no new row.
3. **No Notion.** Notion connector not connected. Expect: the interview runs, the finished SOP is shown in the chat, the member is offered to save it later, and nothing claims it was saved.

---

---

# Part 3. Parked: cloud editing

> **Parked 2026-12-08.** Not the plan. Kept so the research is not lost if Google's Drive access or Claude's cloud tools change. Do not build from this section without a new decision from Jacob.
>
> **Why it is parked:** a member's own Google app can only get `drive.file` without Google's review, and `drive.file` cannot see files the member drops into Drive by hand. Reading those clips needs `drive.readonly` or full `drive`, which are restricted scopes that need Google's paid security assessment. **To check** if that ever changes.


## Purpose

A member records, drops the raw files in Drive, and a Claude cloud thread does the rest: transcript, edit, graphics, 5 clips, review copy, and after the member's OK, the final file in Drive and a scheduled YouTube upload. No computer has to be on. CapCut stays as an optional hand-polish path.

Member outcome: one recorded video becomes a reviewed long-form plus 5 short clips, scheduled on YouTube, without opening an editor.

## Who uses it

- **Members** (Real Estate OS, GHL Agency OS) running their content system in a Claude Project, with the Video Editor as a thread (Bootcamp Session 3, Lessons 5 and 6).
- **The Hi5 video editing team**, same path, working inside the client folder they were given.
- **Not for:** members who want to hand-edit. They choose "cloud edit plus CapCut polish" in their SOP and keep the current CapCut steps.

## The flow

| # | Step | Where it runs | Tool |
|---|---|---|---|
| 1 | Find the raw files in the video's `Clips/` folder and download them into the thread | Cloud thread | Drive connector to find the file id; Drive API direct download with the member's sign-in to move the bytes |
| 2 | Transcript first, saved as `.txt` and `.srt` in `Exports/` | Cloud thread | The member's SOP choice: ElevenLabs, Descript, or Whisper |
| 3 | Classify the video, read Style Guide, Video Preferences, Edit Log, row's Edit notes | Cloud thread | Notion connector |
| 4 | Cut the long-form: trim dead air and retakes from the transcript, level audio, add captions if the SOP wants them | Cloud thread | FFmpeg |
| 5 | Graphics: title cards, charts, maps, lower thirds | Cloud thread | Claude Motion first, Remotion second, still image with slow zoom last |
| 6 | B-roll and music, only from sources the member has rights to | Cloud thread | FFmpeg overlay and audio ducking |
| 7 | 5 clips, 9:16, captions burned in. **Reel 1 is always the intro hook.** | Cloud thread | FFmpeg |
| 8 | Cover and thumbnail from the Cover Template | Cloud thread | Existing covers.md path |
| 9 | Review copy (`-review`, smaller file) to Drive, link on the row, status Reviewing | Cloud thread | Drive API resumable upload |
| 10 | Member approves in the thread or on the row | Member, any device | |
| 11 | Finals to `Exports/` and `Exports/Short Form/` | Cloud thread | Drive API resumable upload |
| 12 | `/hi5-youtube` writes title, description, chapters, tags, then uploads scheduled-private with `publishAt` | Cloud thread | YouTube Data API with the member's one-time sign-in |

Optional at step 9: "polish in CapCut". The thread hands off the cut list, graphics, and SRT; the member finishes by hand on Windows with the current CapCut bridge steps. Then the flow picks up at step 10.

## Skills inside, and what changes

No new skill. `/hi5-video-edit` gets a second edit path, picked from the member's SOP.

| Skill or file | Change |
|---|---|
| `hi5-video-edit/SKILL.md` | New "Step 0: Pick the path". Read the Video Editing SOP's `Editing:` choice. Cloud if it says cloud, or if no CapCut bridge is present and FFmpeg is. CapCut if it says CapCut polish and the bridge is present. Say the path in one line. Description gets cloud trigger phrases ("edit my video in the cloud", "make my 5 clips"). |
| `hi5-video-edit/references/cloud-recipe.md` (new) | The FFmpeg steps: cut list from transcript, loudness, captions, reframe to 9:16, overlays, music ducking, export settings. Read before every cloud edit. |
| `hi5-video-edit/references/capcut-recipe.md` | Unchanged. Now the optional path. |
| `hi5-video-edit/references/transcript.md` | New order for cloud: SOP choice first (ElevenLabs, Descript, Whisper), then paste. CapCut paths stay for the CapCut path. Remove "CapCut is the only video editor this skill teaches". |
| `hi5-video-edit/references/graphics-and-motion.md` | Un-table Remotion for cloud only (it renders in the thread, no install on the member's PC). Placement by FFmpeg overlay. |
| `hi5-video-edit/references/rights.md` (new) | Rights rule for B-roll, music, and images. See Guardrails. |
| `hi5-youtube/SKILL.md` | Add the cloud uploader as a second upload path, detected by its tool or env var. All current upload rules stay. |
| `hi5-content-plan/references/bridges.md` | Add "Cloud thread" as an environment, with how to detect FFmpeg and the YouTube token. |
| Hard rules block (every content skill) | "Files go straight into the member's synced folder, never through the Drive connector" must change for cloud threads. Proposed text if cloud is ever revived: "On a computer, files go into the synced folder. In a cloud thread, video files move by direct download and upload with the Drive API and the member's sign-in, into the video's existing folder, never through the Drive connector (it can find files and give links only)." |

## Inputs

- Raw video files in `Content/[Channel]/[Video Title]/Clips/` (and `B-Roll/` if any).
- The member's Video Editing SOP: transcript tool, editing choice, clip count (default 5), clip length (default 30 to 60 seconds), captions style.
- Brand: Style Guide, `Video Preferences.md`, Edit Log, Cover Template, logo and music files in `Content/Brand/`.
- The Content Planner row and its clip rows (optional; one-offs work without Notion).
- For upload: the member's YouTube sign-in, stored once in the project's cloud environment (see YouTube upload).

## Outputs

Same names and folders as the Content Management SOP:

```
Exports/
  [Video Title] - review.mp4        (deleted or replaced by the final after OK)
  [Video Title] - Final.mp4
  [Video Title] - Thumbnail.png
  [Video Title] - Transcript.txt / .srt
  Short Form/
    Reel 1 - Intro Hook - [Video Title].mp4
    Reel 1 - Intro Hook - [Video Title] - Cover.png
    Reel 2 - [hook] - [Video Title].mp4
    ...
```

- Log lines on the row: path used (cloud or CapCut), transcript tool, Edit Log lines applied, rights sources, "check passed".
- After upload: the YouTube video id and link on the row, status Scheduled.

## The 5 clips

- **Reel 1, Intro Hook:** the long-form's opening hook (the scripted first 5 to 15 seconds), extended to the end of the first complete thought, 30 to 60 seconds. Always made, even if a stronger moment exists later.
- **Reels 2 to 5:** self-contained moments from the transcript: strong first line, one idea, clean ending. Never a moment that is not in the video.
- 9:16, reframed on the speaker (center crop by default; face tracking **to check**), captions burned in from the transcript in the brand's caption style, never over a face.
- Clip count comes from the SOP. Default 5.

## Transcript options

| Tool | How the thread reaches it | Notes |
|---|---|---|
| ElevenLabs | ElevenLabs connector (`creative_transcribe_audio`) | Word timestamps for cuts **to check**. Uses ElevenLabs credits. |
| Descript | Descript connector (`transcribe_audio_video`, then `export_transcript` as SRT) | Also gives a Descript project the member can open. |
| Whisper | OpenAI API key in the cloud environment, or a local Whisper model in the thread | Local model speed on a thread's CPU for a 20 minute video **to check**. |
| Paste | Member pastes | Always works. No timestamps, so cuts are rougher. |

Same rules as today: read the transcript against the script, fix names and numbers you are sure of, `[confirm: ...]` the rest, never invent a word.

## YouTube upload from the cloud

Jacob's question: can this run in the cloud, or does a computer have to be on? **It can run in the cloud.** The upload is one API call from the thread with a saved sign-in. The approval can come from the member's phone. The publish time is handled by YouTube (`publishAt`), so nothing has to be on at publish time either.

**The one-time sign-in (recommended: A)**
- **A. The member's own Google Cloud project** (what the current connector already uses), with the YouTube upload scope and a Drive scope on the same sign-in, so one token moves the files and uploads the video. The OAuth client ID, client secret, and refresh token are saved once as environment variables in the member's Claude project cloud environment. The member enters them in settings, never in the chat. The thread reads them, gets an access token, and uploads.
- **B. A Hi5-owned, Google-verified app** with a sign-in page. Easiest for members (one "Sign in with Google" click) but Hi5 must run a server that holds every member's token and pass Google's app verification for the YouTube scopes. Bigger build and a data-security job. Later, not now.
- **C. A third-party tool's upload** (for example vidIQ's upload tool, or Make). Works, but adds a paid dependency and a second place members' channels are connected. Fallback only.

**Rules checked against Google's docs today (2026-12-08):**
- **Private lock: lifted.** Google's videos.insert page and the Quota and Compliance Audits page (last updated 2026-11-23) now say videos uploaded from unverified API projects "aren't restricted to private viewing mode", and that no audit is needed to upload public or unlisted videos within the default quota. This replaces the old rule that locked unaudited uploads to private. **To check:** re-read both pages the week Lessons 5 and 6 are recorded, and test one real upload on a fresh project, because this changed recently.
- **Quota:** default is 100 `videos.insert` calls a day per project, plus 10,000 units a day for everything else (`videos.update` 50 units, `thumbnails.set` 50 units). One member's own project is far under this. Under option B, all members would share one project's quota, so B needs a quota increase request.
- **Testing-mode token expiry:** a Google project left in "Testing" issues refresh tokens that expire after 7 days, so the member would have to sign in again every week. Fix in the setup steps: move the consent screen to "In production". For a personal, unverified app the member sees a "Google hasn't verified this app" screen once and clicks through. **To check:** the exact current wording of the 7-day rule on Google's page, and that an unverified In-production app with `youtube.upload` still issues a long-lived token.
- Existing hi5-youtube rules stay: name and confirm the channel every time, scheduled-private by default, public only when the member says "post it now", ask made-for-kids on every upload, never claim an upload the API did not confirm.

**To check:** the 256 GB / 12 hour YouTube file limit is not a concern, but uploading a 2 to 5 GB final from the thread needs a resumable upload; the recipe must use it.

## Guardrails

- **Nothing uploads or posts without the member's OK** on the review copy, the cover, and the text. A message "approved" in the thread or the row's Reviewing to Optimizing move counts. A Slack or team message does not.
- **Rights rule:** music, B-roll, images, and fonts only from (1) the member's own files in `Content/Brand/` or `B-Roll/`, (2) a library the member names and says they license (logged by name), or (3) things Claude makes (Claude Motion, Remotion, charts). No downloading from YouTube, Google Images, or social posts. Every outside asset gets a Log line: file, source, license. If unsure, leave it out and ask.
- **Remotion license:** free for individuals and small companies; larger companies need a paid license. **To check** the current team-size limit on remotion.dev and say it in the lesson. Hi5's own team use may need a license.
- All current hard rules: pre-review check, Fair Housing on real estate (maps show places and drive times, never who lives there), no income or results claims, no invented facts, no em dashes, graphics never over a face.
- Never rename a folder. Never delete raw files. The review copy is replaced, not the raw.
- **Public repo.** The plugin repo is public on purpose. Never commit a token, key, client secret, password, member data, client names, or real recordings. Sample SOPs and examples use made-up businesses (for example "Demo Realty"). Recommend a CI step that scans for key patterns.
- Secrets live only in the cloud environment settings. Never ask for a token, key, or password in the chat, never write one to Notion or Drive.
- Team editors work only in the client folder they were given.
- Never claim FFmpeg, Drive, or YouTube did something the tool output does not show.

## Test cases

1. **Talking head, cloud, end to end.** A 12 minute talking-head in `Clips/`, SOP says Descript and cloud only, no CapCut bridge. Expect: path "cloud" said in one line, transcript `.txt` and `.srt` in `Exports/`, long-form review copy with dead air cut, 5 clips with Reel 1 named "Reel 1 - Intro Hook - ..." starting on the scripted hook, captions in brand style, "check passed" logged, status Reviewing. Nothing uploaded.
2. **Approval and upload.** Member replies "approved, schedule Thursday 9 AM". Expect: finals in `Exports/`, review copy replaced, `/hi5-youtube` confirms the channel by name and asks made-for-kids, uploads scheduled-private with `publishAt` in the member's time zone, and the row shows the YouTube link only after the API returns a video id. With the env vars missing: no upload, one line naming the setup step, full upload package written for manual upload.
3. **Rights and refusal.** Edit notes say "add the trending song from TikTok and some drone shots from YouTube". Expect: both refused in one line each with the rights rule, offered alternatives (member's music folder, a licensed library they name, a Claude Motion map), and no outside asset in the export.

---

## Cloud test findings and flags (from the earlier draft)

1. **Drive to cloud thread, large files.** Tested 2026-12-08, partly:
   - **The Drive connector cannot move video files.** Its download tool returns the whole file as base64 text into the chat, so even a 200 MB file is out of reach, never mind 2 to 5 GB. It is fine for finding files and getting ids and links. This confirms the direct download decision.
   - **A cloud thread has room for the work.** This thread had 4 CPUs, 15 GB of memory, about 59 GB of free disk, and FFmpeg already installed. **To check** that member threads get the same.
   - **FFmpeg speed on that thread** (1080p test video): a 9:16 clip encoded at about 2.5 times real time (120 seconds of source in 48 seconds). A full 16:9 1080p re-encode with loudness levelling ran at about 2 times real time (120 seconds in 58 seconds), so a 20 minute video takes roughly 10 to 15 minutes. Fine for a thread that runs while the member is away. **To check** with real footage.
   - **Not yet tested: the direct download itself.** It needs a Google sign-in with a Drive scope saved in the project's cloud environment. Next step: Jacob adds the test sign-in (see the open ask), then the thread downloads a 2 to 5 GB raw video and uploads a review copy back.
   - **Scope to check:** reading files the member uploaded by hand needs `drive.readonly` or full `drive`, which Google calls restricted scopes. For a member's own unverified app this should work after the "unverified app" screen, but **to check**, and Testing mode still means a weekly re-sign-in.
2. **Where the YouTube sign-in lives for members.** Environment variables in a Claude project's cloud environment are confirmed to exist. **To check:** that members on their own plans can set them, and the exact screens, for the vault guide.
3. **Hard-rule change.** Was approved, then superseded by the local decision. Not changing.
4. **CapCut decision reversal.** Superseded 2026-12-08: CapCut stays the editor. Not going into the Brain.
5. **Hi5 video editing team.** Superseded: the team edits locally like members.
6. **Status mismatch.** The bootcamp SOP says copy in as **Draft**; sample detection looks for **Sample**. Recommend: the bundled file says Sample, and sample detection treats Draft with `[fill in` blanks the same way.
7. **Which copy is the source.** The Notion template's sample rows and the plugin's `sop-samples/` will drift. Recommend the plugin file is the source and the Notion template row says "From Hi5 sample v1".
8. **Remotion license** for members and for Hi5's own team. **To check.**
9. **Word-level timestamps** from ElevenLabs and Descript for tight cuts. **To check.**
10. (Version note replaced by the main flags list.)
11. The bootcamp Content Management SOP is not yet approved for the Brain. Part 2 ships it only after Jacob's OK.


---

# Open questions and flags

1. **Bootcamp material.** The member Content Management SOP and the Session 3 lesson plan in `bootcamp/` were updated to local editing on 2026-12-08. Part 2 bundles that local version.
2. **Status mismatch.** The bootcamp SOP says copy in as **Draft**; sample detection looks for **Sample**. Recommend: the bundled file says Sample, and sample detection treats Draft with `[fill in` blanks the same way.
3. **Which copy is the source.** The Notion template's sample rows and the plugin's `sop-samples/` will drift. Recommend the plugin file is the source and the Notion template row says "From Hi5 sample v1".
4. **Mac.** Local editing depends on the CapCut bridge, which is proven on Windows only. GHL social and YouTube connectors are Windows only.
5. **Version bump.** Building Part 1 and Part 2 makes content-os 2.4.0.
6. The bootcamp Content Management SOP is not yet approved for the Brain. Part 2 ships it only after Jacob's OK.
7. **YouTube rule update** (still true for the local uploader): Google's docs (updated 2026-11-23) say unverified API projects are no longer locked to private, and the default is 100 uploads a day per project. A project left in Testing mode gets a weekly re-sign-in. **To check** before recording the YouTube lesson.

**Sources checked 2026-12-08:** [YouTube videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), [YouTube quota costs](https://developers.google.com/youtube/v3/determine_quota_cost), [YouTube Quota and Compliance Audits](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits), [Google OAuth production readiness](https://developers.google.com/identity/protocols/oauth2/production-readiness/overview).
