# CapCut on a Mac: install test (the real installer)

This tests the real Hi5 CapCut connector on a Mac, the way a member will set it up. It takes about 20 minutes. It makes one project called **Hi5 Test** in CapCut and changes none of your own projects.

## Before you start
- The Claude desktop app is installed and you are signed in. The Hi5 plugins are added, including Connectors OS.
- CapCut is installed. Open CapCut once, make any new project, then quit CapCut.
- If you still have a **Hi5 Test** or **Hi5 Video Test** project from an earlier try, delete it in CapCut first.

## Step 1: Ask Claude to install it
Open Claude, go to the Code tab, start a new chat, and type:

```
/hi5-connector
```

Claude checks your Mac and tells you what it found. When it asks which connector to install, answer **CapCut bridge**.

- If Claude asks to install Python, Node.js, or FFmpeg for you, say yes. If it says Homebrew is missing, do what it says, then tell Claude you are done.
- If your Mac shows a pop-up asking to let Python accept connections or open a folder such as Movies, click **Allow**. If it offers to install "command line developer tools", click **Not Now** and tell us it appeared.
- Installing takes about 10 minutes (it downloads a speech model of about 500 MB). Wait until Claude says it is installed.

## Step 2: Quit Claude completely
Click **Claude** in the menu bar at the top of the screen and choose **Quit Claude** (or press Command and Q). Closing the window is not enough. Then open Claude again and start a new chat in the Code tab.

## Step 3: Make the test project
Type this into the new chat:

```
Make a test CapCut project called Hi5 Test with the words Hello in the middle.
```

Then quit CapCut if it is open, open it again, and look for **Hi5 Test** in your projects. Open it and check that you see Hello.

## Step 4: Add a video and a transcript
Put any short video (under a minute, with someone talking) in your **Movies** folder. Then type this into the same chat, using the video's real name:

```
Make a CapCut project called Hi5 Video Test with Movies/<video name> on the timeline, then make a transcript of that video.
```

Claude may say the transcript is still running: wait a minute and ask "Is the transcript done?". Then quit and reopen CapCut and check that **Hi5 Video Test** plays the video.

## Send back
1. A screenshot of what Claude said at the end of Step 1.
2. A screenshot of Claude's answer in Step 3.
3. A screenshot of CapCut's project list, and say whether Hi5 Test opens with Hello on screen and whether Hi5 Video Test plays the video.
4. A screenshot of Claude's answer about the transcript (or any error it showed).
5. A screenshot of any pop-up that appeared.

## Afterwards
You can delete Hi5 Test and Hi5 Video Test in CapCut, and the transcript files next to your video. The connector stays installed; to remove it, delete the folder `.hi5-connector` in your home folder.
