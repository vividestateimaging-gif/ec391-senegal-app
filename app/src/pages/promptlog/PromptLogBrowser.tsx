// Shows prompt-log/PROMPTS.md as a list of entries grouped by part and day,
// with a filter, a search box and an option to hide word-for-word repeats.
// Every entry keeps its full text and the heading exactly as logged. Each day
// starts folded (its heading gives the date and the number of entries), and
// repeats start hidden, so the page opens short. A search opens every day
// with a match, a link to one entry opens its day, and "Show all entries"
// brings back every entry.

import { useDeferredValue, useId, useMemo, useState } from 'react'
import { useLocation } from 'react-router'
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

/** The fold of one day in one part. */
const dayKey = (partIndex: number, day: string | null | undefined) => `${partIndex}|${day ?? ''}`

function PartView({
  part,
  index,
  visible,
  filtering,
  searching,
  openDays,
  onToggleDay,
}: {
  part: PromptPart
  index: number
  visible: (e: PromptEntry) => boolean
  filtering: boolean
  /** A search is on: every day with a match is open. */
  searching: boolean
  openDays: Set<string>
  onToggleDay: (key: string, open: boolean) => void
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
      {days.map(([day, items]) => {
        const key = dayKey(index, day)
        return (
          <details
            className="log-day"
            key={day || 'undated'}
            open={searching || openDays.has(key)}
            onToggle={(e) => {
              if (!searching) onToggleDay(key, e.currentTarget.open)
            }}
          >
            <summary className="log-day-summary">
              <h5 className="log-day-title">
                {day ? formatDate(day) : 'No date'}{' '}
                <span className="log-day-count">{count(items.length, 'entry', 'entries')}</span>
              </h5>
            </summary>
            <ul className="log-list">
              {items.map((e) => (
                <li key={e.id}>
                  <EntryView entry={e} />
                </li>
              ))}
            </ul>
          </details>
        )
      })}
    </section>
  )
}

export function PromptLogBrowser({ text }: { text: string }) {
  const log = useMemo(() => parsePromptLog(text), [text])
  const { hash } = useLocation()
  const [filter, setFilter] = useState<Filter>('all')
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

  // A link to one entry (/prompt-log#<entry id>) must find it: its day starts
  // open, and repeats start shown when that entry is a repeat.
  const linked = useMemo(() => {
    let id = hash.slice(1)
    try {
      id = decodeURIComponent(id)
    } catch {
      // keep the raw id
    }
    const entry = id ? log.entries.find((e) => e.id === id) : undefined
    if (!entry) return null
    const partIndex = log.parts.findIndex((p) => p.entries.some((e) => e.id === entry.id))
    return { entry, day: dayKey(partIndex, entry.date) }
  }, [hash, log])
  const [hideRepeats, setHideRepeats] = useState(() => !(linked && facts.repeats.has(linked.entry.id)))
  const [openDays, setOpenDays] = useState<Set<string>>(() => new Set(linked ? [linked.day] : []))
  const toggleDay = (key: string, open: boolean) =>
    setOpenDays((s) => {
      if (s.has(key) === open) return s
      const next = new Set(s)
      if (open) next.add(key)
      else next.delete(key)
      return next
    })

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
          {filtering ? `Showing ${count(shown, 'entry', 'entries')} of ${total}. ` : ''}
          Open a day, then an entry, to read the full prompt.
          {filtering && (
            <>
              {' '}
              <button
                type="button"
                className="btn btn-small log-show-all"
                onClick={() => {
                  setFilter('all')
                  setHideRepeats(false)
                  setQuery('')
                }}
              >
                Show all {total} entries
              </button>
            </>
          )}
        </p>
      </div>
      {log.parts.map((part, i) => (
        <PartView
          key={i}
          part={part}
          index={i}
          visible={visible}
          filtering={filtering}
          searching={!!q}
          openDays={openDays}
          onToggleDay={toggleDay}
        />
      ))}
      {filtering && shown === 0 && <p className="placeholder">No entry matches. Clear the search or the filter.</p>}
    </>
  )
}
