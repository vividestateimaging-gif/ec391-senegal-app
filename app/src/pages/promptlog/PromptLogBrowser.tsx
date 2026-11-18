// Shows prompt-log/PROMPTS.md as a list of entries grouped by part and day,
// with a filter, a search box and an option to hide word-for-word repeats.
// Every entry keeps its full text and the heading exactly as logged.

import { useDeferredValue, useId, useMemo, useState } from 'react'
import { Markdown } from '../../components/Markdown'
import { formatDate } from '../../lib/format'
import { parsePromptLog, type EntryKind, type PromptEntry, type PromptPart } from './parse'

type Filter = 'all' | 'human' | 'agent'

const KIND_LABEL: Record<EntryKind, string> = {
  human: 'Human prompt',
  agent: 'To a helper agent',
  other: 'Entry',
}

const count = (n: number, one: string, many: string) => `${n.toLocaleString('en-US')} ${n === 1 ? one : many}`

function titleOf(e: PromptEntry): string {
  if (e.kind === 'agent') {
    const who = `${e.agent ?? 'helper agent'}${e.model ? ` (${e.model})` : ''}`
    return e.description ? `${who}: ${e.description}` : who
  }
  if (e.kind === 'human') return e.from || 'Unknown author'
  return e.description || e.from || e.heading
}

function EntryView({ entry }: { entry: PromptEntry }) {
  return (
    <details className={`log-entry log-entry-${entry.kind}`} id={entry.id}>
      <summary>
        <span className="log-line">
          {entry.time && <span className="log-time">{entry.time}</span>}
          <span className={`log-kind log-kind-${entry.kind}`}>{KIND_LABEL[entry.kind]}</span>
          <span className="log-title">{titleOf(entry)}</span>
        </span>
        {entry.preview && <span className="log-preview">{entry.preview}</span>}
      </summary>
      <div className="log-entry-body">
        <p className="log-head">
          Logged as <code>{entry.heading}</code>
        </p>
        {entry.prompt !== null ? (
          <pre className="log-pre">
            <code>{entry.prompt}</code>
          </pre>
        ) : (
          <Markdown text={entry.body} headingOffset={3} className="doc-body" />
        )}
      </div>
    </details>
  )
}

function PartView({
  part,
  index,
  visible,
  filtering,
}: {
  part: PromptPart
  index: number
  visible: (e: PromptEntry) => boolean
  filtering: boolean
}) {
  const list = part.entries.filter(visible)
  if (filtering && list.length === 0) return null
  const byDay = new Map<string, PromptEntry[]>()
  for (const e of list) {
    const key = e.date ?? ''
    byDay.set(key, [...(byDay.get(key) ?? []), e])
  }
  const days = [...byDay.entries()]
  const headingId = `log-part-${index + 1}`
  return (
    <section className="log-part" aria-labelledby={part.title ? headingId : undefined}>
      {part.title && (
        <h4 className="log-part-title" id={headingId}>
          {part.title}
        </h4>
      )}
      {part.intro && <Markdown text={part.intro} headingOffset={3} className="doc-body log-part-intro" />}
      {days.map(([day, items]) => (
        <div className="log-day" key={day || 'undated'}>
          <h5 className="log-day-title">
            {day ? formatDate(day) : 'No date'}{' '}
            <span className="log-day-count">{count(items.length, 'entry', 'entries')}</span>
          </h5>
          <ul className="log-list">
            {items.map((e) => (
              <li key={e.id}>
                <EntryView entry={e} />
              </li>
            ))}
          </ul>
        </div>
      ))}
    </section>
  )
}

export function PromptLogBrowser({ text }: { text: string }) {
  const log = useMemo(() => parsePromptLog(text), [text])
  const [filter, setFilter] = useState<Filter>('all')
  const [hideRepeats, setHideRepeats] = useState(false)
  const [query, setQuery] = useState('')
  const q = useDeferredValue(query.trim().toLowerCase())
  const ids = { search: useId(), repeats: useId(), filter: useId() }

  const facts = useMemo(() => {
    const seen = new Map<string, number>()
    const repeats = new Set<string>()
    for (const e of log.entries) {
      const n = seen.get(e.normalized) ?? 0
      if (n > 0) repeats.add(e.id)
      seen.set(e.normalized, n + 1)
    }
    let top: [string, number] | null = null
    for (const [t, n] of seen) if (!top || n > top[1]) top = [t, n]
    const dates = log.entries.map((e) => e.date).filter((d): d is string => !!d).sort()
    return {
      human: log.entries.filter((e) => e.kind === 'human').length,
      agent: log.entries.filter((e) => e.kind === 'agent').length,
      repeats,
      top,
      first: dates[0] ?? null,
      last: dates[dates.length - 1] ?? null,
    }
  }, [log])

  // A file with no entries in the expected shape is shown as written.
  if (log.entries.length === 0) return <Markdown text={text} headingOffset={2} className="doc-body" />

  const visible = (e: PromptEntry) =>
    (filter === 'all' || e.kind === filter) && (!hideRepeats || !facts.repeats.has(e.id)) && (!q || e.haystack.includes(q))
  const shown = log.entries.filter(visible).length
  const filtering = filter !== 'all' || hideRepeats || !!q
  const total = log.entries.length
  const options: { value: Filter; label: string }[] = [
    { value: 'all', label: `All entries (${total})` },
    { value: 'human', label: `Human prompts (${facts.human})` },
    { value: 'agent', label: `Prompts to helper agents (${facts.agent})` },
  ]

  return (
    <>
      {log.preamble && <Markdown text={log.preamble} headingOffset={2} className="doc-body" />}
      <p className="log-stats">
        {count(total, 'entry', 'entries')}
        {facts.first && facts.last
          ? facts.first === facts.last
            ? ` on ${formatDate(facts.first)}`
            : ` from ${formatDate(facts.first)} to ${formatDate(facts.last)}`
          : ''}
        . Of these, {facts.human.toLocaleString('en-US')} are logged as human prompts and{' '}
        {facts.agent.toLocaleString('en-US')} as prompts Claude sent to a helper agent.
        {facts.top && facts.top[1] >= 3 && facts.top[0].length <= 200 && (
          <>
            {' '}
            The most repeated prompt appears {facts.top[1]} times: “{facts.top[0]}”
          </>
        )}
      </p>
      <div className="log-controls">
        <fieldset className="log-filter">
          <legend id={ids.filter}>Show</legend>
          {options.map((o) => (
            <label key={o.value} className={filter === o.value ? 'is-on' : undefined}>
              <input
                type="radio"
                name={ids.filter}
                value={o.value}
                checked={filter === o.value}
                onChange={() => setFilter(o.value)}
              />
              {o.label}
            </label>
          ))}
        </fieldset>
        <div className="log-search">
          <label htmlFor={ids.search}>Search the prompts</label>
          <input
            id={ids.search}
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="for example gravity or AI-CHECKS"
            autoComplete="off"
          />
        </div>
        {facts.repeats.size > 0 && (
          <label className="log-repeats" htmlFor={ids.repeats}>
            <input
              id={ids.repeats}
              type="checkbox"
              checked={hideRepeats}
              onChange={(e) => setHideRepeats(e.target.checked)}
            />
            Hide word-for-word repeats of an earlier prompt ({facts.repeats.size})
          </label>
        )}
        <p className="log-count" aria-live="polite">
          {filtering ? `Showing ${count(shown, 'entry', 'entries')} of ${total}.` : 'Open an entry to read the full prompt.'}
        </p>
      </div>
      {log.parts.map((part, i) => (
        <PartView key={i} part={part} index={i} visible={visible} filtering={filtering} />
      ))}
      {filtering && shown === 0 && <p className="placeholder">No entry matches. Clear the search or the filter.</p>}
    </>
  )
}
