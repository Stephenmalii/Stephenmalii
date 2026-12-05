# Category A: exact original prompts

Source for everything on this page: the Claude Code cloud session **"Token-saver mod for Claude Code"**,
`session_01AzP7zXHuGH37xkou71mzm4`, created 2026-10-20 07:00 UTC from claude.ai on the web, read through the
`list_events` session API on 2026-12-05. Text is copied character for character (verified by script from the event JSON).
The complete list of messages is in `raw_evidence/all_user_messages_verbatim.md`.

---

## A1. The prompt that created the token-management system (2026-10-20 07:00:47 UTC, web)

```
Build me a token-saver mod for Claude Code. Start by auditing my setup for token efficiency:

1. Look through my recent sessions and list the 5 tasks where you spend the most tokens. For each, tell me what you were reading (images, video frames, long files, transcripts, web pages) and roughly how many tokens it costs each time.

2. For each one, tell me whether my Mac could do the heavy lifting locally, for free, before you ever read it. Check what's built in first: Apple's Vision framework (text recognition, face detection, person cutouts) through a small Swift script, Spotlight (mdfind) for finding files, and sips for image details. Then free local tools: ffmpeg for one contact sheet instead of separate frames, Whisper for transcripts, and simple scripts that summarize long files.

3. For the top two, build a local prep step that saves a one-page summary and at most two images, so you read that instead of the raw files.

Show me a before-and-after token estimate for each, and wait for my OK before installing anything.
```

Result: the audit table, `prep-design`, `prep-preview`, the hooks module, tests, `install.sh`, README, delivered as `token-saver.zip` (0.1.0).

## A2. Install approval (2026-10-22 06:11:18 UTC, web; repeated 15:46:49 UTC from the desktop app)

```
ok, install it
```

The cloud session could not reach the Mac, so it gave manual steps instead.

## A3. Request for a Dispatch prompt (2026-10-22 15:48:44 UTC, desktop app)

```
ok, give me a prompt i can give dispatch to Run it on my Mac since i have enabled it
```

## A4. The installation prompt Claude wrote for the Mac (assistant-authored, 2026-10-22 15:49:03 UTC)

This is the exact install prompt produced in that session. Dispatch refused it (its sandbox could not reach the Mac's
files), and the user then installed by hand with `bash install.sh` (A6).

```
Install the "token-saver" Claude Code mod on this Mac. I built it in another session and I approve installing it.

1. Find ~/Downloads/token-saver.zip (or ask me where it is). Check that its SHA-256 matches:
   b37ef256321e55e77d69bbc4c3d99e0a565dd5f9457a00be92123a912aab8713
   If it doesn't match, stop and tell me.
2. Unzip it into a fresh folder, ~/Downloads/token-saver-install/. Before running anything, read install.sh and give me a two-line summary of what it will do.
3. Check `xcode-select -p`. If the Command Line Tools are missing, run `xcode-select --install`, wait until I confirm the install finished, then continue.
4. Run: bash ~/Downloads/token-saver-install/token-saver/install.sh
   If the Swift compile fails, show me the exact error and fix it in the .swift file under ~/.claude/token-saver/swift/, then compile again. Don't skip the helpers.
5. Smoke test:
   - Take a screenshot of any web page into ~/Desktop/ts-test.png, then run
     ~/.claude/token-saver/bin/prep-design ~/Desktop/ts-test.png
     and show me ts-test.prep/summary.md. Confirm it contains recognised text, not "OCR unavailable".
   - Save a simple HTML file to ~/Desktop/ts-test.html and run
     ~/.claude/token-saver/bin/prep-preview ~/Desktop/ts-test.html --mobile
     and show me the summary.md it writes.
   - Delete the test files afterwards.
6. Show me the CLAUDE_CODE_PLUGIN_DIRS line now in ~/.claude/settings.json and confirm the backup ~/.claude/settings.json.bak-token-saver exists.
7. Tell me plainly what worked and what didn't. Remind me that new Claude Code sessions will load the mod.
```

(The checksum refers to the 0.1.0 zip of that day and does not apply to this package.)

## A5. Follow-ups (2026-10-22, web)

```
To run it myself, what should I do?
```
```
i can't, find any token-saver.zip in the file card
```
16:43:51, with a screenshot of the user's Terminal after running the installer:
```
this is what i'm seeing
```

## A6. The manual install commands the user ran (assistant-authored, 2026-10-22 16:13:34 UTC)

```
xcode-select -p
cd ~/Downloads && unzip -o token-saver.zip && bash token-saver/install.sh
```
Claude's reply to the screenshot (16:44:01) confirms: "The installer ended with **Done.** and the self-test printed
**Vision OK**", i.e. **0.1.0 was installed on the Mac**.

## A7. The prompt that added video support (2026-10-22 16:46:41 UTC, web)

```
Not just PDFs, i also want to create Motion graphics videos and also edit videos with claude
```

Result: `bin/prep-video`, the video rule in `register.ts`, README/installer updates, delivered as `token-saver.zip` v2.
The transcript does **not** show whether the user re-ran the installer for v2 on the Mac.
