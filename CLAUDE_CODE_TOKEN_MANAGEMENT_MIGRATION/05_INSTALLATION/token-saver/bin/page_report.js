// Evaluated inside the rendered page (WebKit on macOS, Chromium elsewhere).
// Returns a JSON string: what a reviewer would otherwise squint at screenshots for.
(() => {
  const vis = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 }
  const txt = el => (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim()
  const clip = (s, n) => (s.length > n ? s.slice(0, n - 1) + '…' : s)
  const tail = (s, n) => (s.length > n ? '…' + s.slice(-(n - 1)) : s)
  const H = document.documentElement.scrollHeight

  // font usage per role, grouped so inconsistencies stand out
  const roles = { h1: 'h1', h2: 'h2', h3: 'h3', h4: 'h4', p: 'p', a: 'a', button: 'button, .btn, [class*=button], [class*=btn]', li: 'li' }
  const fonts = {}
  for (const [role, sel] of Object.entries(roles)) {
    const seen = {}
    for (const el of document.querySelectorAll(sel)) {
      if (!vis(el) || !txt(el)) continue
      const cs = getComputedStyle(el)
      const key = `${cs.fontFamily.split(',')[0].replace(/["']/g, '').trim()} ${cs.fontSize}/${cs.fontWeight}`
      ;(seen[key] = seen[key] || { n: 0, color: cs.color, eg: clip(txt(el), 40) }).n++
    }
    if (Object.keys(seen).length) fonts[role] = seen
  }

  const links = [...document.querySelectorAll('a[href]')].filter(vis).slice(0, 40)
    .map(a => ({ text: clip(txt(a), 40), href: a.getAttribute('href'), y: Math.round(a.getBoundingClientRect().top + scrollY) }))

  const images = [...document.images].map(i => ({
    src: tail(i.currentSrc || i.src, 70),
    ok: i.complete && i.naturalWidth > 0,
    natural: `${i.naturalWidth}x${i.naturalHeight}`,
    shown: `${Math.round(i.getBoundingClientRect().width)}x${Math.round(i.getBoundingClientRect().height)}`,
    alt: i.alt ? clip(i.alt, 30) : '',
  }))
  const bgImages = [...document.querySelectorAll('*')].map(el => getComputedStyle(el).backgroundImage)
    .filter(b => b && b.startsWith('url(')).slice(0, 10).map(b => tail(b, 70))

  const overflow = [...document.querySelectorAll('body *')].filter(el => {
    const r = el.getBoundingClientRect(); return r.right > innerWidth + 1 && r.width > 0
  }).slice(0, 6).map(el => `${el.tagName.toLowerCase()}${el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : ''} → right edge ${Math.round(el.getBoundingClientRect().right)}px`)

  const headings = [...document.querySelectorAll('h1,h2,h3')].filter(vis).slice(0, 25)
    .map(h => `${h.tagName.toLowerCase()} @${Math.round((h.getBoundingClientRect().top + scrollY) / H * 100)}%: ${clip(txt(h), 70)}`)

  return JSON.stringify({
    title: document.title, viewport: innerWidth, height: H,
    headings, fonts, links, images, bgImages, overflow,
    errors: (window.__tsErrs || []).slice(0, 10),
  })
})()
