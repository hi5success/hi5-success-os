# CapCut on a Mac: 10-minute test (test kit, not the installer)

Thank you for helping. This test tells us whether Claude can build CapCut projects on a Mac. It is safe: it makes one test project called **Hi5 Mac Test** with the word Hello on screen. It installs nothing on your Mac, changes none of your projects, and never asks for a password.

## What you need
- A Mac with CapCut installed. Open CapCut once, make any new project, and close CapCut before you start (this creates CapCut's projects folder).
- About 10 minutes and an internet connection.
- Python 3 (the test checks this and tells you if it is missing; it is free from python.org).

## Step 1: Open Terminal
Press Command and Space together, type **Terminal**, and press Return. A window with a blinking cursor opens.

## Step 2: Paste one line
Copy this whole line, click in the Terminal window, paste it (Command and V), and press Return:

```
curl -fsSL https://raw.githubusercontent.com/hi5success/hi5-success-os/main/plugins/connectors-os/mac-test/run-test.sh | sh
```

## Step 3: Wait
It checks your Mac, then sets up a few helper files in a temporary folder (a minute or two) and makes the test project. The last line says **DONE**, or **NOT READY** with what to do next, or **FAILED** with the reason.
- **NOT READY:** do the step it names (for example "Install Python 3.12 from python.org"), then paste the line again.
- **A macOS pop-up appears:** read it. If it asks to let Terminal access a folder (such as Movies), click **Allow** or **OK**. If it offers to install "command line developer tools", click **Not Now** or **Cancel** (the test does not need them) and tell us it appeared. Take a screenshot of any pop-up you are unsure about and send it with the results.

## Step 4: Look in CapCut
Open CapCut. If it was already open, quit it first (CapCut menu, Quit) and open it again. Look in your projects for **Hi5 Mac Test**.
- If it is there, open it and check that you see the word Hello.
- If it is not there, that is a useful result too.

## Step 5: Send back
1. A screenshot of CapCut's project list (press Command, Shift, and 4, then drag around the list). Say whether you see Hi5 Mac Test, and whether it opens with Hello on screen.
2. The file **report.txt** from the **Hi5-Mac-Test** folder on your Desktop.
3. A screenshot of any pop-up that appeared.

The report shows your Mac's version, chip, which programs it found, and what happened. It never includes passwords, and your user name is replaced with ~.

## Afterwards
You can delete the Hi5 Mac Test project in CapCut and the Hi5-Mac-Test folder on your Desktop. Nothing else was left behind.
