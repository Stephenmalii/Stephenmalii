import { expect, test } from 'claude-code/testing'

test('a big image is turned back once with the prep command, then reads', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 650_000, mtimeMs: 0, isLink: false } }))
  on('ui.status', () => ({ value: undefined }))
  on('tool.call', () => ({ result: {} }))

  const first = await $.tool.call({ tool: 'Read', file_path: '/Users/u/Downloads/design.png' })
  expect(first.deny).toMatch(/prep-design/)

  const second = await $.tool.call({ tool: 'Read', file_path: '/Users/u/Downloads/design.png' })
  expect(second.deny).toBeUndefined()
})

test('small images, prepped output and code files read straight through', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 40_000, mtimeMs: 0, isLink: false } }))
  on('tool.call', () => ({ result: {} }))

  for (const file_path of ['/x/icon.png', '/x/design.prep/overview.jpg', '/x/page.html']) {
    expect((await $.tool.call({ tool: 'Read', file_path })).deny).toBeUndefined()
  }
})

test('the rules section is added to the system prompt', async ($, on) => {
  on('prompt.compose', () => ({ sections: [{ id: 'intro', text: 'hi', scope: 'shared' }] }))
  const r = await $.prompt.compose({ model: 'm', promptModel: 'm', surfaces: ['terminal'], tools: ['Read'], outputStyle: null, traits: [] })
  const mine = r.sections.find(s => s.id === 'token-saver:rules')
  expect(mine?.text).toMatch(/prep-preview/)
  expect(mine?.text).toMatch(/prep-video/)
})

test('Windows paths: a big image is nudged, prepped output in .prep/.vprep reads through', async ($, on) => {
  on('fs.stat', () => ({ value: { kind: 'file', size: 650_000, mtimeMs: 0, isLink: false } }))
  on('ui.status', () => ({ value: undefined }))
  on('tool.call', () => ({ result: {} }))

  const first = await $.tool.call({ tool: 'Read', file_path: 'C:\\Users\\u\\Downloads\\design.png' })
  expect(first.deny).toMatch(/prep-design/)
  for (const file_path of ['C:\\x\\design.prep\\overview.jpg', 'C:\\x\\clip.vprep\\sheet.jpg', '/x/clip.vprep/sheet.jpg']) {
    expect((await $.tool.call({ tool: 'Read', file_path })).deny).toBeUndefined()
  }
})
