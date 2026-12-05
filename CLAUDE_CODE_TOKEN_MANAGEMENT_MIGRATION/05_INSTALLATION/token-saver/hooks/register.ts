import type { Register } from 'claude-code'

// token-saver 0.2.0 (cross-platform port of the original macOS 0.1.0 mod).
// Changes from 0.1.0: Windows paths (drive letters, backslashes) are recognised,
// the .vprep/ output folder is exempt like .prep/ and .preview/, the prep commands
// are spelled `python "<root>/bin/prep-x"` on Windows (no shebang support there),
// and the clipboard tip names the Windows command. On macOS/Linux the text and
// behaviour are the same as 0.1.0.

const HEAVY = /\.(pdf|png|jpe?g|heic|tiff?|webp|gif)$/i
const PREPPED = /\.(prep|preview|vprep)[\\/]/i
const IMAGE_BYTES = 300_000   // below this a raw image read is cheap enough
const nudged = new Set<string>()

const isWindowsRoot = (root: string) => /^[A-Za-z]:[\\/]/.test(root) || root.includes('\\')
const fwd = (p: string) => p.replace(/\\/g, '/')

// How to call a prep script on this OS. Forward slashes work in Git Bash,
// PowerShell and cmd alike.
const cmd = (root: string, name: string) =>
  isWindowsRoot(root) ? `python "${fwd(root)}/bin/${name}"` : `${root}/bin/${name}`

const rules = (root: string) => {
  const win = isWindowsRoot(root)
  return `# Token saver
Prep heavy inputs locally before reading them; the scripts run on this ${win ? 'PC' : 'Mac'} for free.
- Design screenshot or full-page PDF to replicate: run \`${cmd(root, 'prep-design')} "<file>"\`, then Read \`<file>.prep/summary.md\`, \`overview.jpg\` and (if useful) \`detail.jpg\`. Exact copy is in \`text.txt\`. Never slice a PDF into many images.
- Checking a page you built: run \`${cmd(root, 'prep-preview')} "<file.html|URL>" [--mobile]\` once, then Read \`<name>.preview/summary.md\` and its one or two images. It reports fonts per role, links, failed images, overflow and console errors from the DOM, so skip screenshot-and-scroll loops in the browser pane.
- Video to edit, or a motion-graphics render to check: run \`${cmd(root, 'prep-video')} "<video>"\`, then Read \`<name>.vprep/summary.md\` (shots, silent gaps, loudness, transcript) and \`sheet.jpg\`. To inspect one moment or animation beat, rerun with \`--range START-END\` and Read \`range.jpg\`; never pull frames one by one. Plan cuts from the shot/silence/transcript timestamps, edit with ffmpeg, then check the result with prep-video again.
- Long files: grep/sed the part you need instead of re-reading the whole file; edit with Edit, not a full Write.
- Delivering code: save it to a file, ${win ? '`Get-Content -Raw <file> | Set-Clipboard` (PowerShell) or `clip < <file>` (cmd/Git Bash)' : '`pbcopy < file`'} so the person can paste it, and send the file; don't repeat the whole file in chat.`
}

export const register: Register = on => {
  on('prompt.compose', async ($, e, next) => {
    const r = await next(e)
    return { sections: [...r.sections, { id: 'token-saver:rules', text: rules($.plugin.root), scope: 'session' }] }
  })

  // One nudge per file: the first raw Read of a heavy image/PDF is turned back
  // with the prep command; reading it again goes through.
  on('tool.call', { tool: 'Read' }, async ($, e, next) => {
    const path = e.file_path
    if (!HEAVY.test(path) || PREPPED.test(path) || nudged.has(path)) return next(e)
    const stat = await $.fs.stat(path).catch(() => undefined)
    const isPdf = /\.pdf$/i.test(path)
    if (!stat || (!isPdf && stat.size < IMAGE_BYTES)) return next(e)
    nudged.add(path)
    $.ui.status(`token-saver: prep suggested for ${path.split(/[\\/]/).pop()}`)
    return {
      deny: `token-saver: ${Math.round(stat.size / 1024)} KB ${isPdf ? 'PDF' : 'image'} — prep it first: ` +
        `\`${cmd($.plugin.root, 'prep-design')} "${path}"\` then Read the .prep/summary.md and its images. ` +
        `If you truly need the raw file, Read it again and it will go through.`,
    }
  }).catch(($, e, next) => next(e))   // never block a Read because the nudge itself failed
}
