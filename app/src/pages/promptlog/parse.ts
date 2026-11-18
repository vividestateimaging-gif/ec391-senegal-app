// Splits the Markdown files shown on the Prompt Log page (prompt-log/PROMPTS.md,
// prompt-log/OTHER-TOOLS.md and AI-CHECKS.md) into parts the page can show one
// by one. Nothing is reworded: every part keeps its original Markdown.
//
// Headings inside fenced code blocks are ignored (CommonMark rules for ``` and
// ~~~ fences), so a logged prompt that itself contains "## Your task" never
// starts a new entry.

export interface Block {
  heading: { level: number; text: string } | null
  lines: string[]
}

const FENCE = /^ {0,3}(`{3,}|~{3,})(.*)$/
const ATX = /^ {0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$/
const RULE = /^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$/

function openingFence(line: string): { char: string; len: number } | null {
  const f = FENCE.exec(line)
  if (!f) return null
  // A backtick fence's info string may not contain backticks (CommonMark).
  if (f[1][0] === '`' && f[2].includes('`')) return null
  return { char: f[1][0], len: f[1].length }
}

function closesFence(line: string, fence: { char: string; len: number }): boolean {
  const f = FENCE.exec(line)
  return !!f && f[1][0] === fence.char && f[1].length >= fence.len && f[2].trim() === ''
}

/**
 * Splits Markdown at ATX headings whose level is in `levels`, skipping lines
 * inside fenced code blocks. Text before the first such heading becomes a
 * block whose heading is null.
 */
export function splitBlocks(text: string, levels: number[]): Block[] {
  const lines = text.replace(/\r\n?/g, '\n').split('\n')
  const blocks: Block[] = [{ heading: null, lines: [] }]
  let fence: { char: string; len: number } | null = null
  for (const line of lines) {
    const current = blocks[blocks.length - 1]
    if (fence) {
      if (closesFence(line, fence)) fence = null
      current.lines.push(line)
      continue
    }
    const open = openingFence(line)
    if (open) {
      fence = open
      current.lines.push(line)
      continue
    }
    const h = ATX.exec(line)
    if (h && levels.includes(h[1].length)) {
      const text = (h[2] ?? '').replace(/[ \t]+#+$/, '').replace(/^#+$/, '').trim()
      blocks.push({ heading: { level: h[1].length, text }, lines: [] })
      continue
    }
    current.lines.push(line)
  }
  return blocks
}

/**
 * Joins lines and drops blank lines at both ends, plus a closing thematic
 * break ("---") that only separates one part of the file from the next.
 */
export function tidy(lines: string[]): string {
  const out = [...lines]
  const blank = (s: string | undefined) => s === undefined || s.trim() === ''
  while (out.length && blank(out[0])) out.shift()
  for (;;) {
    while (out.length && blank(out[out.length - 1])) out.pop()
    // A "---" right under a paragraph line is a heading underline, so only a
    // rule with a blank line (or nothing) above it is removed.
    if (out.length && RULE.test(out[out.length - 1]) && blank(out[out.length - 2])) {
      out.pop()
      continue
    }
    break
  }
  return out.join('\n')
}

/** The text inside a body that is exactly one fenced code block, or null. */
export function singleFence(body: string): string | null {
  const lines = body.split('\n')
  if (lines.length < 2) return null
  const open = openingFence(lines[0])
  if (!open || !closesFence(lines[lines.length - 1], open)) return null
  const inner = lines.slice(1, -1)
  // A second fence of the same kind inside would end the block early.
  if (inner.some((l) => closesFence(l, open))) return null
  return inner.join('\n')
}

// ---------------------------------------------------------------------------
// prompt-log/PROMPTS.md
// ---------------------------------------------------------------------------

export type EntryKind = 'human' | 'agent' | 'other'

export interface PromptEntry {
  /** Anchor id on the page, e.g. "prompt-12". */
  id: string
  /** The entry's heading exactly as logged. */
  heading: string
  date: string | null
  time: string | null
  kind: EntryKind
  /** Who wrote or sent the prompt, as logged. */
  from: string
  /** Helper agent type, e.g. "section-analyst" (agent entries only). */
  agent: string | null
  /** Model named in the log, e.g. "fable" (agent entries only). */
  model: string | null
  /** The short task description logged with an agent prompt. */
  description: string | null
  /** The Markdown under the heading (normally one fenced block). */
  body: string
  /** The prompt text when the body is exactly one fenced block. */
  prompt: string | null
  /** The first words of the prompt, on one line. */
  preview: string
  /** The prompt with its whitespace collapsed, used to find word-for-word repeats. */
  normalized: string
  /** Lowercase heading and body, for the search box. */
  haystack: string
}

export interface PromptPart {
  title: string | null
  intro: string
  entries: PromptEntry[]
}

export interface PromptLog {
  /** Everything before the first part or entry (the file's title and intro). */
  preamble: string
  parts: PromptPart[]
  entries: PromptEntry[]
}

const AGENT_ARROW = ' -> subagent '

function previewOf(text: string, max = 180): string {
  const flat = text.replace(/\s+/g, ' ').trim()
  if (flat.length <= max) return flat
  const cut = flat.slice(0, max)
  const space = cut.lastIndexOf(' ')
  return `${(space > max * 0.6 ? cut.slice(0, space) : cut).trimEnd()}…`
}

function makeEntry(heading: string, lines: string[], index: number): PromptEntry {
  const fields = heading.split(' | ').map((s) => s.trim())
  const when = /^(\d{4}-\d{2}-\d{2})(?:\s+(\d{1,2}:\d{2}))?$/.exec(fields[0] ?? '')
  const rest = when ? fields.slice(1) : fields
  const who = rest[0] ?? ''
  let kind: EntryKind = 'other'
  let from = who
  let agent: string | null = null
  let model: string | null = null
  let description: string | null = null
  const arrow = who.indexOf(AGENT_ARROW)
  if (arrow >= 0) {
    kind = 'agent'
    from = who.slice(0, arrow).trim()
    const target = who.slice(arrow + AGENT_ARROW.length).trim()
    agent = /`([^`]+)`/.exec(target)?.[1] ?? target
    model = /\(([^()]*)\)\s*$/.exec(target)?.[1] ?? null
    description = rest[1] || null
  } else if ((rest[1] ?? '').toLowerCase() === 'human prompt') {
    kind = 'human'
  } else {
    description = rest.slice(1).join(' | ') || null
  }
  const body = tidy(lines)
  const prompt = singleFence(body)
  const text = prompt ?? body
  return {
    id: `prompt-${index + 1}`,
    heading,
    date: when ? when[1] : null,
    time: when && when[2] ? when[2] : null,
    kind,
    from,
    agent,
    model,
    description,
    body,
    prompt,
    preview: previewOf(text),
    normalized: text.replace(/\s+/g, ' ').trim(),
    haystack: `${heading}\n${text}`.toLowerCase(),
  }
}

/**
 * Reads PROMPTS.md: "##" headings start parts (for example the cloud session
 * and the Claude Code run), "###" headings start entries. An entry heading
 * looks like "2026-11-08 13:49 | Cayden Khullar | human prompt | session ..."
 * or "... | Claude (directed by ...) -> subagent `section-analyst` (fable) | T2.5 ... | session ...".
 */
export function parsePromptLog(text: string): PromptLog {
  const blocks = splitBlocks(text, [2, 3])
  const parts: PromptPart[] = []
  const entries: PromptEntry[] = []
  for (const b of blocks.slice(1)) {
    if (!b.heading) continue
    if (b.heading.level === 2) {
      parts.push({ title: b.heading.text, intro: tidy(b.lines), entries: [] })
      continue
    }
    if (!parts.length) parts.push({ title: null, intro: '', entries: [] })
    const entry = makeEntry(b.heading.text, b.lines, entries.length)
    parts[parts.length - 1].entries.push(entry)
    entries.push(entry)
  }
  return { preamble: tidy(blocks[0].lines), parts, entries }
}

// ---------------------------------------------------------------------------
// AI-CHECKS.md and prompt-log/OTHER-TOOLS.md
// ---------------------------------------------------------------------------

export interface RecordEntry {
  title: string
  body: string
}

export interface RecordDoc {
  /** The file's title and intro, before its first "##" heading. */
  preamble: string
  templateTitle: string | null
  /** The copy-me template block, without its "##" heading. */
  template: string | null
  /** Text under "## Entries" before the first entry. */
  entriesIntro: string
  entries: RecordEntry[]
  /** Any other "##" section, shown as written after the entries. */
  extra: RecordEntry[]
}

/** A template heading such as "### [YYYY-MM-DD] Short title" is a placeholder, not an entry. */
const PLACEHOLDER = /YYYY-MM-DD/

/**
 * Reads a record file made of an intro, a "## Template" section and the
 * entries. AI-CHECKS.md keeps its entries under "## Entries". OTHER-TOOLS.md has
 * no such heading, so entries pasted under its template count too. Returns null
 * when the file has neither a template nor an entries section, so the page can
 * show the whole file as written instead.
 */
export function parseRecordDoc(text: string): RecordDoc | null {
  const blocks = splitBlocks(text, [2])
  const doc: RecordDoc = {
    preamble: tidy(blocks[0].lines),
    templateTitle: null,
    template: null,
    entriesIntro: '',
    entries: [],
    extra: [],
  }
  let found = false
  for (const b of blocks.slice(1)) {
    if (!b.heading) continue
    const title = b.heading.text
    const subs = splitBlocks(b.lines.join('\n'), [3])
    if (/^template\b/i.test(title)) {
      found = true
      doc.templateTitle = title
      const template = [...subs[0].lines]
      for (const s of subs.slice(1)) {
        if (!s.heading) continue
        if (PLACEHOLDER.test(s.heading.text)) template.push(`### ${s.heading.text}`, ...s.lines)
        else doc.entries.push({ title: s.heading.text, body: tidy(s.lines) })
      }
      doc.template = tidy(template)
    } else if (/^entries\b/i.test(title)) {
      found = true
      doc.entriesIntro = tidy(subs[0].lines)
      for (const s of subs.slice(1)) {
        if (s.heading) doc.entries.push({ title: s.heading.text, body: tidy(s.lines) })
      }
    } else {
      doc.extra.push({ title, body: tidy(b.lines) })
    }
  }
  return found ? doc : null
}
