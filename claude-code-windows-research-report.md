# Claude Code on Windows 10/11: Research Report

**Status:** Research only. Nothing was installed or changed on your computer.
**Date of research:** 5 December 2026.

**Legend**
- ✅ **Verified:** read in official Anthropic documentation during this research.
- ⚠️ **Not verified:** general knowledge or an inference. Check it yourself.
- 💡 **Recommendation:** my judgement, based on the verified facts.

---

## 0. Read this first: what I could and could not do

| Task | Result |
|---|---|
| Look at your open browser and YouTube tabs | ❌ **Not possible.** This session runs in a cloud container. No folders on your computer are shared with it, and no browser tools are connected (Claude in Chrome, the built-in browser and computer use are all missing). **I have not seen your browser.** |
| Watch the 3 videos, or use YouTube's Ask / Summarize | ❌ **Not done.** For the same reason, I haven't watched any video, read any transcript or used any YouTube AI feature. |
| Identify your 3 videos | ⚠️ **Only partly.** A web search found the candidate tutorials listed in section 2. I can't tell which three are open in your browser. |
| Read the official Anthropic documentation | ✅ Done: setup, troubleshooting, security, permissions, sandboxing, settings, Chrome, MCP, VS Code, desktop app and computer use. |

**So sections 2 to 4 and 6 (video findings) are incomplete.** Everything else comes from Anthropic's official documentation as published today. That's the most reliable source in any case, because 5-month-old videos may be out of date.

**To finish the video part, do one of these:**
1. **Paste the three YouTube links** in the chat. That's the quickest option. I can then try to get the transcripts. YouTube often blocks automated access, so if that fails, option 2 is the fallback.
2. **Open each video, click "Show transcript"** under the description, and paste the text in the chat. I'll then extract every command exactly as shown.
3. **Give a Claude session access to your browser.** Run Claude Code on your own computer with Claude in Chrome (sections 8 and 9), or connect this session to your computer through Remote Control in the Claude desktop app (Settings → Claude Code → Remote Control).

---

## 1. Executive summary

💡 **Recommended setup for your goals (research, browser automation, content, files, web development, admin tasks, working with several apps):**

1. **Claude Code, native Windows install** using the official PowerShell installer. You don't need Node.js or WSL for it.
2. **Git for Windows.** It gives Claude Code a Bash shell, and Claude Code then also gets a PowerShell tool.
3. **Claude in Chrome** (the browser extension) in Chrome or Edge. This lets Claude Code use your real browser, with the logins you already have.
4. **The Claude Desktop app for Windows.** Its Code tab is the **only** officially supported way for Claude to control the Windows desktop (open apps, click, type). The Claude Code terminal app can't do this on Windows.
5. **VS Code with the Claude Code extension** (optional). Useful for website development.
6. **WSL2** (optional, later). Use it only if you want command **sandboxing** or Linux tools. Claude in Chrome does **not** work from WSL.

Key facts that may differ from older videos (✅ all verified):
- **WSL is no longer required.** Claude Code runs natively on Windows 10 (version 1809 or later) and Windows 11.
- **Node.js is not needed** for the recommended installer. It's only needed if you install through npm, and then you need Node.js 22 or later.
- **Git for Windows is optional but recommended.** Without it, Claude Code uses PowerShell as its shell.
- **A paid plan is required.** You need Pro, Max, Ultra, Team, Enterprise or a Console (API) account. The free claude.ai plan doesn't include Claude Code.
- **Native Windows has no command sandboxing.** Sandboxing needs WSL2.

---

## 2. The YouTube videos (candidates only; your three are NOT confirmed)

I found these Windows install tutorials through a web search. **I haven't opened them,** so publication date, views, length and creator are **unknown**. Tell me which three are yours, or paste your own links.

| # | Title (from search result) | URL |
|---|---|---|
| A | How to Install Claude Code on Windows for Beginners from Scratch | https://www.youtube.com/watch?v=14I2dIOzCqU |
| B | How to Install & Run Claude Code on Windows | https://www.youtube.com/watch?v=lQmsLSR13ac |
| C | How to install Claude Code on Windows 11 (Updated 2026) | https://www.youtube.com/watch?v=8x8Hfwwito8 |
| D | How to Install and Setup Claude Code on Windows 11 (Tutorial) | https://www.youtube.com/watch?v=h2En3EmmeQI |
| E | How to Install Claude Code in Windows 11 | https://www.youtube.com/watch?v=8_q-1Wqv6ao |
| F | How to Install Claude Code Desktop App on Windows 10/11 | https://www.youtube.com/watch?v=NWP-6g15QEQ |
| G | Quickly Install Claude Code on Windows 11 Without Errors (2026) | https://www.youtube.com/watch?v=KlE_cH5SYng |
| H | How to Install Claude Code on Windows 11/10 | https://www.youtube.com/watch?v=H4zZ1TJtgGs |
| I | How to Install Claude Code on Windows: Terminal (Native, NPM & WSL) and Plugins – VS Code & IntelliJ | https://www.youtube.com/watch?v=QMJjLx13eSg |
| J | How to Install Claude Code on Windows 11 (2026) | https://www.youtube.com/watch?v=xUpHwQ7tNJI |

## 3. Individual video summaries

**Pending.** I haven't accessed any video, transcript or YouTube AI summary (see section 0). I'm not going to summarise videos I haven't seen.

## 4. Comparison of the three tutorials

**Pending, for the same reason.** Meanwhile, section 7 compares the **installation methods** the tutorials are likely to use (native, npm, WSL, desktop app), based on the official documentation.

---

## 5. Findings from the official Anthropic documentation (✅ verified)

### 5.1 System requirements
- **OS:** Windows 10 version 1809 or later, or Windows Server 2019 or later. Windows 11 is supported. 32-bit Windows is **not** supported.
- **Hardware:** 4 GB RAM or more, x64 or ARM64 processor.
- **Internet connection,** and you must be in a country Anthropic supports.
- **Shell:** PowerShell or CMD (Bash and Zsh too).
- **Account:** Pro, Max, Ultra, Team, Enterprise or Console. The free plan isn't enough.

### 5.2 Official Windows install methods

| Method | Command | Notes |
|---|---|---|
| **Native, PowerShell (recommended)** | `irm https://claude.ai/install.ps1 \| iex` | No admin rights needed. Updates itself automatically. |
| Native, CMD | `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` | Same installer, run from CMD. |
| WinGet | `winget install Anthropic.ClaudeCode` | **Doesn't** update itself. Update with `winget upgrade Anthropic.ClaudeCode`. |
| npm | `npm install -g @anthropic-ai/claude-code@latest` | Needs **Node.js 22 or later**. |
| WSL | inside WSL: `curl -fsSL https://claude.ai/install.sh \| bash` | Run and use `claude` **inside** WSL. |

To install the "stable" channel (about a week behind the latest), in PowerShell:
`& ([scriptblock]::Create((irm https://claude.ai/install.ps1))) stable`

### 5.3 Git for Windows
- The docs recommend it: "Git for Windows is recommended on native Windows so Claude Code can use the Bash tool. If Git for Windows is not installed, Claude Code uses PowerShell as the shell tool instead."
- With Git for Windows installed, the **PowerShell tool** is also on by default for claude.ai and Console accounts.
- If Git is installed somewhere other than `C:\Program Files\Git`, set its path in `%USERPROFILE%\.claude\settings.json`:
  ```json
  { "env": { "CLAUDE_CODE_GIT_BASH_PATH": "C:\\Program Files\\Git\\bin\\bash.exe" } }
  ```

### 5.4 Windows environment options (from the setup page)

| Environment | Sandboxing | When to use |
|---|---|---|
| Native Windows | **No** | Default choice |
| WSL 2 | Yes | Linux toolchains, or sandboxed commands |
| WSL 1 | No | Only if WSL 2 isn't available |

### 5.5 Sign-in
Run `claude` and follow the prompts in your browser. **Claude in Chrome needs a direct sign-in with `/login`** on a Pro, Max, Ultra, Team or Enterprise plan. Signing in with an API key or a `claude setup-token` token turns the Chrome integration off.

### 5.6 Checking it works
- `claude --version` should print something like `2.1.211 (Claude Code)`.
- `claude doctor` shows the health of the install and of your settings, read-only.
- `where.exe claude` shows whether there's more than one install.

### 5.7 Updates and uninstall
- The native install updates itself. To update by hand, run `claude update`.
- To uninstall the native install, in PowerShell:
  ```powershell
  Remove-Item -Path "$env:USERPROFILE\.local\bin\claude.exe" -Force
  Remove-Item -Path "$env:USERPROFILE\.local\share\claude" -Recurse -Force
  ```

---

## 6. Differences between the videos and the current docs

**I can't fill this in without the videos.** These are the points I'll check each video against once I have them. Each is a common way older guides now differ from the docs:

| Topic | What older guides often say | What the docs say today (✅) |
|---|---|---|
| WSL | "Claude Code doesn't run natively on Windows; install WSL" | Native Windows is supported; WSL is optional |
| Node.js | "Install Node.js, then run `npm install -g`" | The native installer needs no Node.js. If you use npm, you need Node 22 or later |
| Git | "Git is required" | Git is optional but recommended (for the Bash tool) |
| Execution policy | "Run `Set-ExecutionPolicy RemoteSigned`" | The docs mention it only to fix the npm error `running scripts is disabled`. The docs don't list it for the native `irm … \| iex` installer |
| Updates | "Run `npm update -g`" | Native installs update themselves; the docs advise **against** `npm update -g` |

---

## 7. Comparison of installation methods and environments

| Criterion | Native (PowerShell) | npm | WSL2 | Desktop app (Code tab) | VS Code extension |
|---|---|---|---|---|---|
| Ease of install | ★★★★★ one command | ★★★ needs Node 22+ | ★★ WSL setup, a reboot, a Linux shell | ★★★★★ normal installer | ★★★★ install from the Marketplace |
| Windows 10 (1809+) | ✅ | ✅ | ⚠️ needs a WSL2-capable build | ✅ | ✅ |
| Windows 11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Auto-updates | ✅ | ❌ manual | ✅ (inside WSL) | ✅ ⚠️ (I didn't check the desktop app's update docs) | via VS Code |
| Claude in Chrome | ✅ | ✅ | ❌ **not supported in WSL** | Has its own built-in Browser pane, plus Chrome | ✅ (`@browser`) |
| Windows files | Direct | Direct | Through `/mnt/c/...` (slower ⚠️) | Direct | Direct |
| Terminal | PowerShell + Git Bash | Same | Linux bash | Built-in terminal | VS Code terminal |
| Control the Windows desktop (computer use) | ❌ (not on Windows in the CLI) | ❌ | ❌ | ✅ **Pro, Max, Ultra** (beta on Team/Enterprise) | ❌ |
| Command sandboxing | ❌ | ❌ | ✅ | ⚠️ not documented for Windows | as for the CLI |
| Maintenance | Easy | Manual updates | Two operating systems to maintain | Easy | Easy |

💡 **Verdict:** Use **native Windows plus the Desktop app plus Claude in Chrome**. Add VS Code for web development. Skip WSL for now. You'd lose Chrome control in WSL, and your goals rely on the browser.

---

## 8. Complete installation guide (for when you approve)

> Do these in order. Use a **normal** (non-administrator) PowerShell window unless a step says otherwise.

---

### STEP 1: Check your Windows version and plan
- **What:** Confirm your computer and Claude account meet the requirements.
- **Where:** Press **Win + R**, type `winver`, and press Enter.
- **What should happen:** A window shows your version. On **Windows 10** you need **version 1809 or later**. Any **Windows 11** version works.
- **Also check:** At https://claude.ai → Settings → Billing, you need **Pro, Max, Ultra, Team or Enterprise**.
- **Check it's 64-bit:** In PowerShell:
  ```powershell
  [Environment]::Is64BitOperatingSystem
  ```
  It must print `True`.
- **Problems:** An older Windows 10 version needs Windows Update first (Settings → Update & Security → Windows Update). A free plan needs upgrading before Claude Code will work.

---

### STEP 2: Install Git for Windows (recommended)
- **Where:** https://git-scm.com/downloads/win
- **What to download:** "Git for Windows/x64 Setup" (or ARM64 if your laptop has an ARM processor).
- **What to click:** Run the installer and keep the **default options** (installs to `C:\Program Files\Git`). Windows will ask for permission (UAC); click **Yes**. That's normal for installing software.
- **Alternative:** In PowerShell:
  ```powershell
  winget install --id Git.Git -e
  ```
  ⚠️ The Git package ID comes from general knowledge, not from Anthropic's docs.
- **Check:** Open a **new** PowerShell window and run:
  ```powershell
  git --version
  ```
  It should print a version such as `git version 2.x`.
- **Problems:** "git is not recognized" means you need to close and reopen PowerShell. If you installed Git somewhere other than the default, set `CLAUDE_CODE_GIT_BASH_PATH` (section 5.3).

---

### STEP 3: Install Claude Code (native installer)
- **Where:** Start menu → type **PowerShell** → open **Windows PowerShell** (not as Administrator).
- **What to type:**
  ```powershell
  irm https://claude.ai/install.ps1 | iex
  ```
- **What should happen:** The script downloads Claude Code to `%USERPROFILE%\.local\bin\claude.exe` and reports that it finished.
- **Check:** Close PowerShell, open a new window, and run:
  ```powershell
  claude --version
  ```
  ```powershell
  claude doctor
  ```
- **Problems (✅ from the official troubleshooting page):**
  - **`'claude' is not recognized`:** the install folder isn't on your PATH. Run these two lines, then open a new terminal:
    ```powershell
    $currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
    [Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
    ```
    These change your **user** PATH only. They need no admin rights.
  - **`irm is not recognized` / `'&&' is not a valid statement separator`:** you're in the wrong shell. Use the PowerShell command in PowerShell and the CMD command in CMD.
  - **`Could not create SSL/TLS secure channel`** (older PowerShell 5.1): run this first, then retry the install:
    ```powershell
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    ```
  - **The installer prints HTML, or curl shows a `403` error:** a network, proxy or region problem. Try `winget install Anthropic.ClaudeCode` instead.
  - **`The process cannot access the file`:** antivirus is scanning the file, or another installer is running. Wait, then run:
    ```powershell
    Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\downloads"
    ```
    and install again.
  - **Typing `claude` opens Claude Desktop instead:** update the Claude Desktop app.

---

### STEP 4: Make a work folder and sign in
- **What to type:**
  ```powershell
  mkdir $env:USERPROFILE\ClaudeWork
  ```
  ```powershell
  cd $env:USERPROFILE\ClaudeWork
  ```
  ```powershell
  claude
  ```
- **What should happen:** Claude Code asks whether you trust this folder (say yes for your own folder), then opens your browser to sign in. Sign in with your **Claude subscription account**, not an API key, so that Claude in Chrome will work.
- **Check:** Type `/status` inside Claude Code to see the account you're signed in with. ⚠️ I didn't verify `/status` in this research.
- **Problems:** "Claude Code access has not been granted for this account" means your plan doesn't include Claude Code.
- 💡 **Why a dedicated folder:** Claude Code's file tools work freely only inside the folder you start it in (section 11). Don't start it from `C:\` or from your whole user folder.

---

### STEP 5: Install Claude in Chrome (browser control)
- **Where:** Chrome or Edge → https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn
- **What to click:** **Add to Chrome**, then sign in to the extension with the **same** Claude account. You need version **1.0.36 or later**.
- **What to type** (in PowerShell, in your work folder):
  ```powershell
  claude --chrome
  ```
  Or, inside a session, type `/chrome` to connect, check the status, or turn it on by default.
- **What should happen:** When Claude first acts on a site, Chrome shows a **"Claude in Chrome wants to"** permission prompt. Claude opens **new tabs** in your normal, visible Chrome and **uses the logins you already have**.
- **Check:** Inside Claude Code, run `/mcp`. `claude-in-chrome` should be listed as connected.
- **Problems:** Doesn't work from WSL. Doesn't work with API-key sign-in. On Windows, the docs cover a named-pipe `EADDRINUSE` error and the native-messaging-host registry key (`HKCU\Software\Google\Chrome\NativeMessagingHosts\`). Fully restart Chrome after installing the extension.

---

### STEP 6: Install the Claude Desktop app (Windows desktop control)
- **Where:** https://claude.com/download ⚠️ (the docs page links to "Download for Windows" and "Download for Windows ARM64"; I didn't open the download page itself).
- **What to click:** Download the Windows (x64) version, or ARM64 if you have an ARM laptop. Install it and sign in. Open the **Code** tab.
- **Turn on computer use:** Desktop → Settings → **"Enable computer use"**. Windows needs no extra operating-system permission (✅ support article). On Team or Enterprise plans, an organisation Owner must enable it first (beta).
- **What should happen:** Claude can take screenshots and click and type in apps. Each app has an access level: **view only** for browsers and trading platforms, **click only** for terminals and IDEs, and **full access** for most other apps. Press **Esc** to stop it at any time.
- **Check:** In the Code tab, ask "Take a screenshot and tell me what apps are open".

---

### STEP 7 (optional): VS Code extension, for website work
- **Where:** VS Code (version 1.94.0 or later) → Extensions (**Ctrl+Shift+X**) → search **"Claude Code"** (publisher `anthropic.claude-code`) → **Install**.
- **Note:** The extension does **not** add `claude` to your PATH. That's why Step 3 is still needed. Type `@browser` in the Claude panel to use Chrome.
- **Check:** The Claude icon appears in VS Code. Press **Alt+Y** to focus the Claude panel.

---

### STEP 8 (optional, advanced): WSL2 for sandboxing
Only if you want shell commands sandboxed. Claude in Chrome **won't** work in that WSL session.
```powershell
wsl --install
```
⚠️ This command comes from Microsoft, not Anthropic, and I didn't verify it here. It needs **administrator PowerShell** and a reboot. Then, inside Ubuntu:
```bash
curl -fsSL https://claude.ai/install.sh | bash
```
```bash
sudo apt-get install bubblewrap socat
```
Then turn on sandboxing inside Claude Code with `/sandbox`.

---

## 9. Browser integration explained

| Method | Uses your logged-in browser? | Official? | What it is |
|---|---|---|---|
| **Claude in Chrome** (extension) | ✅ **Yes.** "shares your browser's login state" | ✅ Anthropic | **Browser automation:** navigate, click, fill forms, read pages and the console, upload files (up to 10 MB each), record GIFs, take screenshots |
| **Desktop app Browser pane** | ❌ Starts with a clean profile | ✅ Anthropic | A built-in browser for previews and browsing |
| **WebFetch / WebSearch tools** | ❌ | ✅ Built into Claude Code | **Browser research only:** reads public pages; no clicking, no logins |
| **Playwright or Chrome DevTools MCP servers** | Depends on the server | ⚠️ Third party; not in the Anthropic pages I read | Added with `claude mcp add ...` |
| **Computer use** (Desktop app) | Can *see* a browser, but browsers are **view-only** | ✅ Anthropic | **Computer control,** not browser automation |

**What you asked about, with Claude in Chrome:**
- Open sites, navigate, search Google or YouTube, read pages, click, fill forms, upload files: ✅ documented.
- Logged-in sites (Gmail, Google Docs, Notion are named in the docs): ✅
- It **pauses at login pages and CAPTCHAs** so you can deal with them yourself.
- Downloads: ⚠️ not explicitly documented.
- Social media: ✅ technically possible on any site you're logged into. ⚠️ Automating actions on social platforms may break their terms of service, so check each platform's rules. 💡 Use Claude for research and drafting, and do the posting yourself.

---

## 10. Windows computer-access capabilities

### A. Files
- ✅ Claude reads files without asking **inside the folder you started it in** (and any added folders). Edits need your approval in Manual mode.
- ✅ To work in other folders such as Downloads, start Claude with an extra folder:
  ```powershell
  claude --add-dir "$env:USERPROFILE\Downloads"
  ```
  Or add one during a session with `/add-dir`, or permanently with `additionalDirectories` in settings.
- ✅ Claude can read images you give it, such as screenshots. ⚠️ For Word, PDF or Excel files, Claude usually writes and runs Python or PowerShell scripts to process them. This works, but you need those tools installed.
- ✅ Network shares (`\\server\share`) can't be added as working folders. Map the share to a drive letter instead, then `claude --add-dir Z:\`.

### B. Terminal
- ✅ Claude runs PowerShell, plus Bash if Git for Windows is installed.
- ✅ It can run scripts, Python, `npm`, `winget` and development servers. **Each command needs your approval** in Manual mode, except a small set of read-only commands such as `ls` and `git status`.
- ⚠️ Risk: "a Bash command you approve can still write anywhere your user account can." Read commands before you approve them.

### C. Browser
See section 9.

### D. The Windows desktop (GUI)
- ✅ **Only through the Claude Desktop app's Code tab** (Pro, Max, Ultra; beta on Team and Enterprise).
- ❌ "Computer use in the CLI is not available on Linux or Windows."
- Browsers are view-only for computer use (use Claude in Chrome to act in a browser). Terminals and IDEs are click-only. Other apps get full access. You can deny apps.

---

## 11. Permissions and security configuration

### Permission modes (✅)

| Mode | Behaviour | 💡 Use it for |
|---|---|---|
| `default` (Manual) | Asks before most edits, commands and network requests | Learning, and sensitive work |
| `acceptEdits` | Accepts file edits and `mkdir`/`mv`/`cp` in your folders automatically | Day-to-day document and website work |
| `plan` | Reads files and plans; edits nothing | Planning large tasks |
| `auto` | A background safety classifier checks each action instead of you | Long independent tasks |
| `bypassPermissions` | Skips nearly all prompts | ❌ **Don't use on your laptop.** The docs say to use it only "in isolated environments like containers or VMs" |

⚠️ The security page is inconsistent. It says Claude Code "starts with read-only permissions" (Manual), but also that "Auto mode is the built-in starting permission mode" for terminal and VS Code. Check which mode you start in: it's shown in the session, and you cycle modes with **Shift+Tab** (⚠️ that shortcut is general knowledge).

### 💡 Starter settings file
Create `%USERPROFILE%\.claude\settings.json`. Every rule below uses syntax from the docs. The **choice** of rules is my recommendation.
```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(git status *)",
      "Bash(npm run *)",
      "WebFetch"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(~/.ssh/**)"
    ]
  }
}
```
- Rules are checked **deny first, then ask, then allow**.
- Deny rules on commands are **not a security boundary**, because the same program can be run another way.

### Security rules for your laptop
- ✅ **Don't run Claude Code as Administrator.** The installer doesn't need it, and there's no documented reason to.
- ✅ **Keep Windows Defender and UAC on.** Nothing in the docs asks you to turn them off.
- ✅ **Native Windows has no sandbox.** Approved commands run with your full user rights.
- ✅ **Don't enable WebDAV**, and don't let Claude access `\\*` paths. The docs warn this can bypass permissions.
- ✅ **Prompt injection:** web pages can contain hidden instructions. The docs suggest using VMs for risky work with untrusted web content. 💡 When browsing untrusted sites, use Manual mode, not auto.
- 💡 Use a **separate Chrome profile** for automation, logged in only to accounts Claude needs. That limits what a malicious page could reach.

---

## 12. Final capability matrix (after the recommended setup)

| Capability | Required tool or integration | Additional permission | Expected functionality |
|---|---|---|---|
| Read project files | Claude Code (native) | None inside the work folder | ✅ Works out of the box |
| Edit documents | Claude Code | Approve each edit, or use `acceptEdits` | ✅ Text, code and markdown directly. Office and PDF files through scripts ⚠️ |
| Access Downloads | Claude Code + `--add-dir` | Add the folder | ✅ Once you add it |
| Execute PowerShell | Claude Code (PowerShell tool) | Approve each command, or allow rules | ✅ |
| Browse YouTube | Claude in Chrome (or WebFetch for public pages) | Site permission prompt | ✅ Navigate, search and read pages. ⚠️ Video *content* analysis isn't documented; transcripts can be read from the page |
| Control Chrome | Claude in Chrome (CLI, VS Code or Desktop) | Site permission, plus `/login` with a subscription | ✅ Clicks, forms, uploads, console |
| Work with logged-in websites | Claude in Chrome | Site permission. Pauses at login and CAPTCHA | ✅ Uses your existing sessions |
| Create folders | Claude Code | Approval, or automatic in `acceptEdits` | ✅ |
| Install software | Claude Code running `winget` or `npm` | Approval per command. UAC prompts still appear for you | ✅ With your approval. 💡 Never approve while Claude is running as admin |
| Interact with Windows applications | **Claude Desktop app, Code tab, computer use** | Turn on "Enable computer use"; access level per app | ✅ Pro, Max, Ultra (Team/Enterprise in beta). ❌ Not from the CLI on Windows |
| Sandboxed commands | WSL2 + bubblewrap | `/sandbox` | ✅ WSL2 only. ❌ Not on native Windows |

---

## 13. Troubleshooting guide

| Symptom | Fix (✅ official) |
|---|---|
| `'claude' is not recognized` | Add `%USERPROFILE%\.local\bin` to your user PATH (Step 3), then reopen the terminal and editor |
| `claude` stops working after an update | `Get-ChildItem "$env:USERPROFILE\.local\bin\claude.exe.old.*" \| Sort-Object Name \| Select-Object -Last 1 \| Rename-Item -NewName claude.exe` |
| `running scripts is disabled` (npm install) | `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`, or use the native installer |
| `Claude Code on Windows requires either Git for Windows (for bash) or PowerShell` | Install Git for Windows |
| TLS or SSL error during install | `[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12` |
| `CRYPT_E_NO_REVOCATION_CHECK` (CMD) | `curl --ssl-revoke-best-effort -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` |
| Behind a corporate proxy | `$env:HTTPS_PROXY = 'http://proxy.example.com:8080'` before installing |
| Two different `claude` installs conflict | `where.exe claude`, then remove the extra one |
| Chrome won't connect | Check you're signed in with `/login` on a subscription, not WSL, extension version 1.0.36 or later, and Chrome fully restarted |
| General health check | `claude doctor` |

---

## 14. Official reference links
- Overview: https://code.claude.com/docs/en/overview
- Setup and install: https://code.claude.com/docs/en/setup
- Install troubleshooting: https://code.claude.com/docs/en/troubleshoot-install
- Security: https://code.claude.com/docs/en/security
- Permissions: https://code.claude.com/docs/en/permissions
- Sandboxing: https://code.claude.com/docs/en/sandboxing
- Settings: https://code.claude.com/docs/en/settings
- Claude in Chrome: https://code.claude.com/docs/en/chrome
- MCP: https://code.claude.com/docs/en/mcp
- VS Code: https://code.claude.com/docs/en/vs-code
- Desktop app: https://code.claude.com/docs/en/desktop
- Computer use (CLI): https://code.claude.com/docs/en/computer-use
- Computer use for Team and Enterprise: https://support.claude.com/en/articles/18483812-set-up-computer-use-for-team-and-enterprise-plans
- Claude in Chrome extension: https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn
- Git for Windows: https://git-scm.com/downloads/win

---

## 15. Final checklist
- [ ] Windows 10 version 1809 or later, or Windows 11, 64-bit (`winver`)
- [ ] Paid Claude plan (Pro, Max, Ultra, Team or Enterprise)
- [ ] Git for Windows installed (`git --version`)
- [ ] Claude Code installed natively (`claude --version`, `claude doctor`)
- [ ] Signed in with `/login` using your subscription
- [ ] Work folder created; Claude started from inside it
- [ ] Claude in Chrome extension installed and connected (`/chrome`, `/mcp`)
- [ ] Claude Desktop installed, with computer use turned on in the Code tab (if you want desktop control)
- [ ] VS Code extension (optional)
- [ ] `settings.json` with deny rules for secrets
- [ ] **Not** running as Administrator; Defender and UAC still on
- [ ] **Pending:** you send the 3 YouTube links or transcripts so I can finish sections 2 to 4 and 6
