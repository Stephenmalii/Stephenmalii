# Resource breakdown

Research date: 2026-12-01. Each resource was investigated independently before the teachings were combined
(see [MASTER_RESEARCH_REPORT.md](MASTER_RESEARCH_REPORT.md)).

Evidence labels used throughout this knowledge base:

- **[DEMONSTRATED]**: shown or said in the original resource (spoken, on screen, or written on the page).
- **[CONFIRMED]**: checked by me against the original source (repo, docs, running the tool).
- **[RECOMMENDATION]**: my own technical judgement.
- **[UNVERIFIED]**: could not be checked; treat with care.

How the videos were "watched": each reel was downloaded with `yt-dlp`, transcribed word-for-word with
faster-whisper (`small` model), and reviewed visually as timestamped contact sheets (one frame every 2 s).
Frames containing prompts or tables were re-extracted at full resolution and read. Transcripts are
machine-made; obvious mis-hearings ("clock" = Claude, "YT DLP" = yt-dlp) are corrected below.

---

## Resource 1: Instagram reel DfaKC58sBsb, "How to make your own AI video editor for free"

| | |
|---|---|
| URL | https://www.instagram.com/reel/DfaKC58sBsb/ |
| Creator | @millee.md (Michael Quoc Ly) |
| Posted | 2026-11-06 · 97.7 s · 1080x1920 · ~12.5k likes, ~4.8k comments (at time of research) |
| Caption | "Save your $$$, here's the free AI video course! And if you want my personal editing style, comment "MOTION" and I'll send it to you." |
| Access | Full video, audio and caption obtained. The "MOTION" personal skill is DM-gated, so it was not obtained. |

**What it teaches** [DEMONSTRATED]: building a free "AI video editor" in Claude Code instead of buying a $90 course.
**Problem solved:** editing short talking-head videos without a manual timeline editor.

### Timeline

| Time | What happens |
|---|---|
| 0:00-0:07 | Hook: creators sell this as a $90 "AI Video Editor Masterclass" (shown as a locked course card). |
| 0:08-0:12 | Use the **Claude desktop app** and switch to the **Claude Code tab**, not regular chat. |
| 0:12-0:16 | On screen, five GitHub repo cards: `remotion-dev/remotion` ("Make videos programmatically with React"), `heygen-com/hyperframes` ("Motion graphics and 3D as HTML"), `FFmpeg/FFmpeg` ("Cut, join and convert any video file"), `ggml-org/whisper.cpp` ("Speech to text, on your own computer"), `yt-dlp/yt-dlp` ("Download videos from YouTube, Instagram and more"). Spoken: "give Claude the links ... and tell it to install them using this prompt". The install prompt itself is **not legible on screen** [UNVERIFIED wording]. |
| 0:16-0:34 | What each does: Remotion + HyperFrames = motion animation with code; FFmpeg = cut, join, convert; Whisper = transcribe into captions; yt-dlp = lets Claude "watch" videos from YouTube/Instagram. |
| 0:34-0:50 | Pick a folder in the Claude Code environment picker (his is called **"Claude Remotion"**). Inside it, create **`public/`** (raw footage, assets, screen recordings, logos, web images) and **`out/`** (finished exports). |
| 0:50-1:05 | "Find your editing style": give Claude links to creators you want to mimic. Avoid "AI slop": overly animated images, italic serif fonts, unnecessary camera movements. |
| 1:04 | **Style prompt** (on screen, verbatim below). Status line: "Watching 3 videos with yt-dlp". |
| 1:06-1:12 | Film raw footage, upload it into `public/`. |
| 1:14 | **Plan prompt** (verbatim below). Result shown: "✓ 47 pauses cut", "✓ Captions and motion graphics planned". |
| 1:16-1:20 | Storyboard UI: per segment, a numbered card with title, timecode/frame range (e.g. "0:12.8 to 0:19.8 · f383 to f595"), the spoken quote, an "ON SCREEN" description, "SOUND" (e.g. "A pop on each tile"), "ASSETS" (image files), and **Keep / Maybe / Drop** buttons plus a notes field. |
| 1:24-1:26 | **Render prompt** (verbatim below). Progress shown: "Rendering frame 177 of 2,930". Spoken: rendering takes 10-20 min, then export and post. |
| 1:32-1:37 | Outro: "$90 saved". CTA: comment MOTION for his personal editing skill. |

### Prompts (verbatim from screen) [DEMONSTRATED]

Style:
```text
Learn my editing style from these videos:
[PASTE VIDEO LINK 1]
[PASTE VIDEO LINK 2]
[PASTE VIDEO LINK 3]
1. Watch each one with yt-dlp.
2. Note the fonts, captions, cuts, pacing, music and motion graphics.
3. Avoid AI slop: no overly animated images, italic serif fonts or unnecessary camera moves.
4. Write it all into a brand sheet I can review.
Once I approve it, follow it every time you edit for me.
```

Plan:
```text
Plan the edit for my new video:
[FILE NAME] in my public folder
1. Cut every pause longer than 0.1 seconds.
2. Add captions, music and motion graphics in my brand sheet's style.
3. Storyboard it: one short clip per segment, each with Keep, Change and Drop.
Don't render the full video until I approve the storyboard.
```

Render:
```text
I'm done with my notes. Render the video:
1. Apply every note from the storyboard.
2. Export it in full quality, 1080×1920, to my out folder.
3. Check the captions and the audio before you tell me it's done.
```

### Assessment

- Tools: Claude desktop app (Code tab), Remotion, HyperFrames, FFmpeg, whisper.cpp, yt-dlp.
- Files: project folder with `public/` and `out/` (this is Remotion's own convention: `staticFile()` reads from `public/`) [CONFIRMED].
- Claude Code capabilities used: shell tool installs, yt-dlp downloads, writing a brand sheet, a storyboard
  review artefact, Remotion rendering.
- Limitations: "cut every pause longer than 0.1 s" is very aggressive. Natural speech has 0.1-0.3 s gaps
  between words, and video-use's rules pad cuts by 30-200 ms [CONFIRMED in video-use SKILL.md]. In practice
  ~0.25-0.4 s is a safer threshold [RECOMMENDATION]. Instagram downloads via yt-dlp are frequently
  rate-limited without cookies [CONFIRMED during this research].
- Manual: filming, choosing reference creators, storyboard review, final approval, posting.

---

## Resource 2: NextWork library → "Edit Videos with AI" (cooked.)

| | |
|---|---|
| URL | https://nextwork.ai/portfolio/content_beige_silly_sage/library |
| What the page is | A NextWork learner portfolio ("NextWork Learner", 0 authored projects). Its only content is **1 liked project**: |
| Project | "Edit Videos with AI" by Maximus Soares, https://nextwork.ai/projects/5610da9c-bb29-42b6-a4a4-e30420ec671d (published 2026-10-13, refreshed 2026-11-13, v12) |
| Facts | Intermediate · 55 min · cost "$0.01 – $20.00" · Mac/Windows/Linux tabs · 2 completions |
| Code | https://github.com/nextwork-projects/ai-video-editor-cooked (MIT) |
| Access | The page is a JavaScript app. It was rendered in headless Chromium and read in full (all 5 steps). Quiz and secret-mission details need a NextWork login, so they were not obtained. |

**What it teaches** [DEMONSTRATED]: turning one phone talking-head clip into a styled short. You measure an
editing style from **six reference videos of one format**, cut through the transcript, and iterate with
**timestamped feedback** in a browser editor called **cooked.** that runs on Claude Code.

### Steps

0. **Before we start:** pick one source clip (MP4/MOV), six short-video links sharing one editing format, and a one-sentence target.
1. **Set up cooked.**
   - Install Claude Code: `irm https://claude.ai/install.ps1 | iex` (Windows) or `curl -fsSL https://claude.ai/install.sh | bash` (macOS/Linux). Check with `claude --version`. The free Claude plan does not include Claude Code.
   - Make a library folder, e.g. `Desktop/cooked video library`, then run `claude` inside it.
   - `/plugin marketplace add nextwork-projects/ai-video-editor-cooked`, then `/plugin install ai-editor@nextwork` (user scope).
   - Optionally turn on marketplace auto-update in `/plugin` → Marketplaces → nextwork. Then `/plugin marketplace update nextwork`, `/plugin update ai-editor@nextwork`, `/reload-plugins`.
   - Say **`edit my video`** → "Open the home page" → **Set up**. This installs Python, FFmpeg, Node, a transcription model and the renderer (about 1.5 GB). Approve cooked.'s own commands with "Yes, and don't ask again".
   - Optional keys, entered only in cooked. Settings (never in chat): **Gemini** (visual analysis of fonts, colours, graphics; otherwise a Claude fallback) and **ElevenLabs** (better um/retake detection; otherwise local Whisper).
   - Reopen later with `nextwork-editor` in a terminal, or `/ai-editor:start` inside Claude Code.
2. **Analyse and save a style:** My styles → + New style → Analyse a format → paste the 6 links. The resulting style card measures, for example, "a cut every 3.1 s, 3.4 zooms per minute, four-word captions". Inspect and correct its five areas: **Captions, Zooms, Cut, Cards, Sound**.
3. **First cut:** + New video → drop the clip → Tall/Wide → optional script → pick the style → **Make my video**. The review page shows "This is the cut": the transcript marks suggested cuts as **Filler, Retake, False start, Pause**. Tick to keep a cut, cross to restore. Select words to Cut/Restore (Backspace works, Cmd/Ctrl+Z undoes), Preview, then Apply. Pause on a moment and leave a timestamped note (e.g. "keep this sentence"), then Send notes. When it sounds right, **Approve the cut and add captions**.
4. **Styled edit:** review the **stills sheet** (caption readability, card accuracy, logos/page captures, safe area), approve it, then choose **render on your laptop** (free) or the cloud (costs). Watch the full first render and leave specific timestamped notes, e.g. "captions too small", "move these captions higher", "this card is wrong, show the real page here", "fewer zooms after this point", "music is too loud under my voice". Avoid "make it better". Resolved notes turn green with Claude's replies. Approve, then Download.
5. **Secret mission:** turn reusable feedback into rules on the saved style, leaving out one-off corrections.
6. **Clean-up:** keep, pause or delete the library (`~/Movies/AI Editor` on Mac, `~/Videos/AI Editor` on Windows/Linux by default, or the chosen Desktop folder).

### Assessment

- The most product-like workflow of the five: a GUI over Claude Code with measurable style parameters, word-level transcript editing and a feedback loop.
- Requirements: paid Claude plan or API key. A desktop browser is needed for the UI. Gemini and ElevenLabs keys are optional.
- Cost range "$0.01 – $20" reflects optional cloud rendering and API keys. Local rendering is free [DEMONSTRATED].
- Limitations: the UI is designed for a local desktop and is not a good fit for a headless cloud container. The plugin moves fast (v2.7.21 in the course screenshots, **v2.7.67** on 2026-12-01) [CONFIRMED].

---

## Resource 3: The Great Ola, "Let Claude edit your videos"

| | |
|---|---|
| URL | https://thegreatola.com/resources/let-claude-edit-your-videos |
| Author | Olamilekan Majekodunmi (@thegreatola). The related video is on X: https://x.com/thegreatola/status/2116882388638982300 (x.com is not reachable from this environment, so that video was not watched). |
| Access | Full article read, plus the linked sub-resource "Turn X pages into skills" (https://thegreatola.com/resources/turn-x-pages-into-skills). |

**Claim** [DEMONSTRATED]: a raw 1:39 clip became a finished 0:52 edit (1080x1920 @ 60 fps) with captions,
12 animated concept illustrations, 62 sound effects timed to motion, a -14 LUFS mix, a colour grade and a cover.
No CapCut. The user's part was notes ("change this motion, redo the cover, fix the ending, use my real
profile picture, export at 60 fps"). For the profile picture, Claude opened the author's X page in Chrome
(Claude in Chrome extension).

### How to use it

1. Install Claude Code and open it in a new, empty folder.
2. Install the video skills: **Remotion's official skills** (`npx skills add remotion-dev/skills`) and **video-use by Browser Use** (https://github.com/browser-use/video-use). "Install the skills from [GitHub link] into .claude/skills in this folder."
3. Optional: point Claude at a creator you like and turn their methods into skills (separate prompt, below).
4. Paste the setup prompt. It installs Remotion, ffmpeg and Whisper and renders a 5-second demo.
5. Paste the edit prompt with your clip, hook and the words to illustrate.
6. Check the still frames it shows you and give editor-style notes.
7. Post the final 1080x1920 60 fps file. Use the small preview for checking only.

**Needs:** Claude Code (desktop or terminal) with a paid plan or API key. A raw vertical clip at 1080p or 4K
("higher resolution keeps zooms sharp"). Disk space for renders. Optionally Chrome with the Claude in Chrome extension.

### Setup prompt (verbatim) [DEMONSTRATED]
```text
Build me a video editing toolkit with Remotion and set it up end to end.
First install these skills into .claude/skills: Remotion's official skills (npx skills add remotion-dev/skills) and video-use from https://github.com/browser-use/video-use. Read them before building anything.
Goal: I send a raw vertical talking-head clip, you return a finished 1080x1920 edit.
Pipeline:
1. Transcribe with Whisper (word-level timestamps). Fix misheard words.
2. Cut pauses and retakes with ffmpeg.
3. Write an edit plan (JSON) from the transcript:
   - hook title over the first line, also used as the cover frame
   - key phrases big in an accent colour
   - negative phrases struck through in red
   - every concept I name gets its own animated illustration
4. Captions: one fixed position for the whole video, short phrases synced to my voice. When an animation already explains a sentence, leave that caption off.
5. Sound: a short effect on the exact frame each motion starts. No background music unless I give you a track, because I add my own.
6. Even colour grade across the whole frame with light sharpening and no vignette. Mix to -14 LUFS. The final file is always 1080x1920 at 60 fps: if my clip is any other frame rate, rebuild it to 60 with ffmpeg motion interpolation (minterpolate, mci mode) before rendering, then check still frames for warping. Render with Remotion at 60 fps at a high bitrate (H.264, CRF 16 or lower, AAC 320k). Keep my clip's extra resolution until the final render so zooms stay sharp. Never export below 1080p.
7. End on my profile card with a cursor tapping Follow.
Fonts: choose a type style that suits me. Don't default to italic serif headlines.
Rules: show me still frames before the full render, never cover my face, show one thing at a time, and save every technique as a reusable skill in .claude/skills so the next video is faster.
Install what's needed (Node, ffmpeg, Python, Remotion), then make a 5-second demo to prove it works.
```

### Edit prompt (verbatim) [DEMONSTRATED]
```text
Here is my raw clip: [PATH TO YOUR VIDEO].
Edit it with the toolkit. My hook is: [YOUR FIRST LINE OR TITLE].
The words I want illustrated are: [CONCEPTS YOU MENTION].
End on my profile: [YOUR NAME AND HANDLE].
Show me still frames first. After I approve, render the full video at 1080x1920 and 60 fps, with sound effects and no background music. Put the final file in its own folder and tell me exactly where it is.
```

### Final touches, tokens and time [DEMONSTRATED]

- Fonts that fit you (Claude defaults to italic serif headlines). Even grade, light sharpening, no vignette. One caption position. One thing at a time. SFX need music under them, so add your own licensed track afterwards.
- Every call ran on Claude Opus 5.5. Each round of notes took 9-21 calls. A 2-day-old session re-read ~800-900k tokens per call, so one round cost ~8-18 M input tokens (mostly prompt-cache reads).
- Rendering used no tokens. On a MacBook, rebuilding to 60 fps took ~30 min and the final render ~10 min for 52 s.
  **Start a new Claude Code session for each video.** Skills and style live in files, so they carry over.
- Before posting: verify 1080x1920 @ 60 fps. Upload the 1080x1920 file, not a 720p preview. On Instagram, turn on *Settings → Data usage and media quality → Upload at highest quality*.

### "Turn X pages into skills" prompt (summary; full text in [VIDEO_EDITING_COMMANDS.md](VIDEO_EDITING_COMMANDS.md))

An access check comes first ("reading a post is not watching it"). Then pick up to 15 original videos across
5 formats (product launch, talking head, B-roll, text-over-video, silhouette) and analyse each: first 3 seconds,
audience, script/scene development, pacing/visuals/text/sound, ending/CTA. Back observations with timestamps,
and separate evidence from interpretation. Extract repeatable methods without copying signature phrases or visuals.
Output a `SKILL.md` plus a source reference file. The skill asks for topic/audience/platform/tone/resources
and returns 3 concepts, a recommended concept, script, timed storyboard and shot list, filming/editing directions,
sound direction, caption + CTA, and a simpler version. It supports 15/30/60-second lengths.

---

## Resource 4: Instagram reel Dee5ObigMNa, "1 prompt edit with Claude"

| | |
|---|---|
| URL | https://www.instagram.com/reel/Dee5ObigMNa/ |
| Creator | @paytkaleiwahea (Payton Kaleiwahea) |
| Posted | 2026-10-14 · 85.1 s · ~3.8k likes |
| Access | Full video, audio and caption obtained. "No DM for resources, everything you need is right here." |

**What it teaches** [DEMONSTRATED]: the "one prompt edit". Give Claude Code the open-source tools, show it
a reel whose style you like, send your footage, review by voice, then save the process as a skill.

### Steps (caption + on-screen handwritten board, 0:10-1:10)

1. Install Claude Code ("Codex works too"). Download the desktop app.
2. Open it. It starts in Chat, so switch to **Code**.
3. Make a folder (his: **"My Boss Editor"**).
4. Select it: **Local → Open folder**. That is the workspace.
5. Copy these repos. The on-screen table (0:28-0:34) says:

   | Tool | What it does in this workflow | Repo |
   |---|---|---|
   | FFmpeg | Every cut, crop, mix, mute and render | github.com/FFmpeg/FFmpeg |
   | faster-whisper | Word-level transcription, which every cut is placed against | github.com/SYSTRAN/faster-whisper |
   | Whisper (the model it runs) | OpenAI's speech model; faster-whisper is a faster runtime for it | github.com/openai/whisper |
   | yt-dlp | Downloading the YouTube source | github.com/yt-dlp/yt-dlp |
   | OpenCV (+ contrib) | Following whoever is talking in the vertical crop (the CSRT tracker is in contrib) | github.com/opencv/opencv, github.com/opencv/opencv_contrib |
   | Puppeteer | Drives headless Chrome to render the HTML captions and titles to video, and took the GitHub screenshots | github.com/puppeteer/puppeteer |
   | HyperFrames (HeyGen) | Agent-built motion graphics from HTML ("the junior editor video's graphics") | github.com/heygen-com/hyperframes |

6. Prompt: **"You are my short form editor. Here are all the GitHub links to help you do your job."**
7. Find an edit you like: **"I like the style of this reel. Can we duplicate this style and use it for a video of mine?"** (his reference: instagram.com/reels/DeUaQltipWC by @brock11johnson, a list-format reel: "For every Reel: 1. Trial Reel 2. Feed Reel 3. Mirrored Trial Reel").
8. Shoot your video.
9. Send it to Claude: copy the file path and paste it in (shown: `"C:\Users\payto\Downloads\2026-10-14 11-08-12.mp4" Here is my video`).
10. Review it and use your voice to edit (the desktop app's mic button).
   Bonus: **"Hey, turn this into a skill."** Next time it knows the process.

On-screen Claude replies show his setup is more elaborate than the caption suggests [DEMONSTRATED, details
**[UNVERIFIED]/private**]: a repo called "Media Assembly Agents", a "post-production agent's style-capture
route", a "mam-style-capture" study (frames, word-level transcript, motion strips), a proposed style pack
"list-builder", a "graphics off face" rule, and a personal brand ("BBM look: Schibsted Grotesk, ink, red
highlight"). Claude asked two clarifying questions: which video, and "their look or your brand?".
These assets are not public.

**Assessment:** the clearest statement of the agentic pattern (tools + reference + footage + voice notes +
skill). The tool list is solid: faster-whisper over Whisper for speed, OpenCV CSRT for speaker-following
crops (relevant to landscape→vertical reframing). "One prompt" understates the setup work.

---

## Resource 5: Instagram reel DgXQSxvN7VU, "15 GitHub repos for animations that don't look like AI"

| | |
|---|---|
| URL | https://www.instagram.com/reel/DgXQSxvN7VU/ |
| Creator | @moresaraev ("Follow for more AI news"). The list and video are credited to **@woodxbt on X** (X post ~229k views). |
| Posted | 2026-11-30 · 45.4 s |
| Access | Full video, audio and caption obtained. **Only 7 of the 15 repos are named**. The full list is in the X post, which is unreachable from here (x.com is not on the network allowlist). |

Repos named, verified on GitHub [CONFIRMED, stats on 2026-12-01]:

| Named in reel | Repo | What it is | Stars / licence / last push |
|---|---|---|---|
| anidoodle | [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) | Code-drawn illustration and animation in 32 styles (pencil, watercolour, cut paper ...), drawing timelapses, films; ships as Claude skills/plugins | 2.5k · Apache-2.0 · 2026-11-05 |
| papercraft | probably [xikhar/papercraft](https://github.com/xikhar/papercraft) **[UNVERIFIED match]** | "Agent skill to build games, interactive scenes, web pages and animations in a handcrafted" paper style | 2.4k |
| mg-styles-15 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 15 motion-design styles, each a 10-s film made by Claude writing code (SVG/Canvas/WebGL/Three.js, Blender for 3D) with the full prompt, source and a review rubric | 4.3k · MIT · 2026-11-29 |
| Blender MCP | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) (formerly `blender-mcp`) | MCP server + Blender add-on so Claude drives Blender (3D scenes) | 36.6k · GPL-3.0 · 2026-12-01 |
| HyperFrames | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML → deterministic MP4 framework + agent skills; "create, edit, remake any video" | 94k · Apache-2.0 · 2026-12-01 |
| rembg | [danielgatis/rembg](https://github.com/danielgatis/rembg) | Background removal for images | 25.9k · MIT · 2026-11-24 |
| Real-ESRGAN | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Image/video super-resolution ("makes blurry clips sharp again") | 37.8k · BSD-3 · last push 2024-08 (**not actively maintained**) |

**Assessment:** this is a discovery list for motion-graphics *styles*, not a workflow. The reel itself is an
example of the format (talking head + glowing repo cards + serif captions with accent words). Most useful
for this toolkit: HyperFrames (installed), mg-styles-15 (prompt library to borrow styles from) and anidoodle
(hand-drawn look). Blender MCP needs a desktop Blender install. Real-ESRGAN is stale, so prefer Topaz-style
tools or keep source resolution high instead [RECOMMENDATION].
