// Fallback renderer when the macOS WebKit helper isn't built: uses Playwright's Chromium.
//   node _snap_playwright.mjs <url|file> <out.png> <width> <report.js>
import { createRequire } from 'module'
import fs from 'fs'
import path from 'path'
import { pathToFileURL } from 'url'

const require = createRequire(import.meta.url)
const { chromium } = require('playwright')
const [target, out, width, reportPath] = process.argv.slice(2)
const url = /^(https?|file):/.test(target) ? target : pathToFileURL(path.resolve(target)).href   // 0.2.0: correct file:/// URL on Windows

const browser = await chromium.launch()
const page = await browser.newPage({ viewport: { width: Number(width), height: 900 } })
await page.addInitScript(() => {
  window.__tsErrs = []
  window.addEventListener('error', e => window.__tsErrs.push(e.message || 'failed to load ' + (e.target?.src || e.target?.href)), true)
})
page.on('console', m => m.type() === 'error' && page.evaluate(t => window.__tsErrs?.push(t), m.text()).catch(() => {}))
await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 }).catch(e => console.error(e.message))
await page.waitForTimeout(800)
await page.screenshot({ path: out, fullPage: true })
console.log(await page.evaluate(fs.readFileSync(reportPath, 'utf8')))
await browser.close()
