// Shows a record file (AI-CHECKS.md or prompt-log/OTHER-TOOLS.md): its intro,
// every entry in full, and the template folded away. With no entries yet it
// says so plainly and never makes one up.

import { useMemo, type ReactNode } from 'react'
import { Markdown } from '../../components/Markdown'
import { parseRecordDoc } from './parse'

export function RecordView({
  text,
  empty,
  entryLabel = 'entries',
}: {
  text: string
  /** What to say when the file has no entries yet. */
  empty: ReactNode
  entryLabel?: string
}) {
  const doc = useMemo(() => parseRecordDoc(text), [text])
  // A file without the usual template and entries sections is shown as written.
  if (!doc) return <Markdown text={text} headingOffset={2} className="doc-body" />

  const n = doc.entries.length
  return (
    <>
      {doc.preamble && <Markdown text={doc.preamble} headingOffset={2} className="doc-body" />}
      <h3 className="record-heading">
        {n === 0 ? `No ${entryLabel} yet` : `${n.toLocaleString('en-US')} ${n === 1 ? entryLabel.replace(/ies$/, 'y').replace(/s$/, '') : entryLabel}`}
      </h3>
      {doc.entriesIntro && <Markdown text={doc.entriesIntro} headingOffset={2} className="doc-body" />}
      {n === 0 ? (
        <div className="record-empty">{empty}</div>
      ) : (
        <ol className="record-list">
          {doc.entries.map((e, i) => (
            <li key={i} className="record-entry">
              <Markdown text={`### ${e.title}\n\n${e.body}`} headingOffset={1} className="doc-body" />
            </li>
          ))}
        </ol>
      )}
      {doc.extra.map((x, i) => (
        <Markdown key={i} text={`## ${x.title}\n\n${x.body}`} headingOffset={1} className="doc-body" />
      ))}
      {doc.template && (
        <details className="record-template">
          <summary>The template each entry follows</summary>
          <Markdown text={doc.template} headingOffset={2} className="doc-body" />
        </details>
      )}
    </>
  )
}
