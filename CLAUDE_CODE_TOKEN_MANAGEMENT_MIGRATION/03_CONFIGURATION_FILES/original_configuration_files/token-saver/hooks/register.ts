import type { Register } from 'claude-code'

const HEAVY = /\.(pdf|png|jpe?g|heic|tiff?|webp|gif)$/i
const IMAGE_BYTES = 300_000   // below this a raw image read is cheap enough
const nudged = new Set<string>()

const rules = (root: string) => `# Token saver
Prep heavy inputs locally before reading them; the scripts run on this Mac for free.
- Design screenshot or full-page PDF to replicate: run \`${root}/bin/prep-design "<file>"\`, then Read \`<file>.prep/summary.md\`, \`overview.jpg\` and (if useful) \`detail.jpg\`. Exact copy is in \`text.txt\`. Never slice a PDF into many images.
- Checking a page you built: run \`${root}/bin/prep-preview "<file.html|URL>" [--mobile]\` once, then Read \`<name>.preview/summary.md\` and its one or two images. It reports fonts per role, links, failed images, overflow and console errors from the DOM, so skip screenshot-and-scroll loops in the browser pane.
- Video to edit, or a motion-graphics render to check: run \`${root}/bin/prep-video "<video>"\`, then Read \`<name>.vprep/summary.md\` (shots, silent gaps, loudness, transcript) and \`sheet.jpg\`. To inspect one moment or animation beat, rerun with \`--range START-END\` and Read \`range.jpg\`; never pull frames one by one. Plan cuts from the shot/silence/transcript timestamps, edit with ffmpeg, then check the result with prep-video again.
- Long files: grep/sed the part you need instead of re-reading the whole file; edit with Edit, not a full Write.
- Delivering code: save it to a file, \`pbcopy < file\` so the person can paste it, and send the file; don't repeat the whole file in chat.`

export const register: Register = on => {
  on('prompt.compose', async ($, e, next) => {
    const r = await next(e)
    return { sections: [...r.sections, { id: 'token-saver:rules', text: rules($.plugin.root), scope: 'session' }] }
  })

  // One nudge per file: the first raw Read of a heavy image/PDF is turned back
  // with the prep command; reading it again goes through.
  on('tool.call', { tool: 'Read' }, async ($, e, next) => {
    const path = e.file_path
    if (!HEAVY.test(path) || /\.(prep|preview)\//.test(path) || nudged.has(path)) return next(e)
    const stat = await $.fs.stat(path).catch(() => undefined)
    const isPdf = /\.pdf$/i.test(path)
    if (!stat || (!isPdf && stat.size < IMAGE_BYTES)) return next(e)
    nudged.add(path)
    $.ui.status(`token-saver: prep suggested for ${path.split('/').pop()}`)
    return {
      deny: `token-saver: ${Math.round(stat.size / 1024)} KB ${isPdf ? 'PDF' : 'image'} — prep it first: ` +
        `\`${$.plugin.root}/bin/prep-design "${path}"\` then Read the .prep/summary.md and its images. ` +
        `If you truly need the raw file, Read it again and it will go through.`,
    }
  }).catch(($, e, next) => next(e))   // never block a Read because the nudge itself failed
}
