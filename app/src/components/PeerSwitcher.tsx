// Country picker for comparison charts (charts with "peer_switcher": true).
// The selection logic lives in lib/peerSelection.ts. The picker sits between
// the chart title and the plot, so it never covers the axis labels, the
// takeaway, the rank line, the units, the note or the sources.

import { useId, useState } from 'react'
import type { PeerGroup, PeerSelection } from '../lib/peerSelection'

const GROUP_LABEL: Record<Exclude<PeerGroup, 'region'>, string> = {
  waemu: 'WAEMU members',
  ecowas: 'Other ECOWAS members',
  other: 'Other countries',
}
const GROUP_ORDER: PeerGroup[] = ['waemu', 'ecowas', 'other', 'region']

function joinNames(names: string[]): string {
  if (names.length <= 1) return names.join('')
  return `${names.slice(0, -1).join(', ')} and ${names[names.length - 1]}`
}

interface Props {
  selection: PeerSelection
  focusName: string
  colorOf: (key: string) => string | undefined
  defaultOpen: boolean
}

export function PeerSwitcher({ selection, focusName, colorOf, defaultOpen }: Props) {
  const [open, setOpen] = useState(defaultOpen)
  const hintId = useId()
  const groupId = useId()
  const chosen = selection.options.filter((o) => selection.selected.has(o.key)).map((o) => o.name)
  const groups = GROUP_ORDER.map((g) => ({ g, options: selection.options.filter((o) => o.group === g) })).filter(
    (x) => x.options.length > 0,
  )
  const atLimit = selection.options.some((o) => !selection.canAdd(o.key))
  const hint = atLimit
    ? `That is the most extra countries at once (${selection.extraLimit}). Remove one to add another.`
    : selection.hasExtras
      ? `Add up to ${selection.extraLimit} more countries at a time.`
      : 'Untick a country to hide it.'

  return (
    <details className="peer-switcher" open={open} onToggle={(e) => setOpen(e.currentTarget.open)}>
      <summary>
        <span className="peer-summary-label">Compare {focusName} with:</span>{' '}
        <span className="peer-summary-names">{chosen.length ? joinNames(chosen) : `${focusName} only`}</span>
        <span className="peer-summary-action" aria-hidden="true">
          {open ? 'Hide' : selection.hasExtras ? 'Add or remove countries' : 'Change'}
        </span>
      </summary>
      <fieldset aria-describedby={hintId}>
        <legend className="sr-only">Countries shown next to {focusName}</legend>
        {groups.map(({ g, options }) => {
          const label = g === 'region' ? selection.regionLabel : GROUP_LABEL[g]
          return (
            <div className="peer-group" key={g} role="group" aria-labelledby={`${groupId}-${g}`}>
              <span className="peer-group-label" id={`${groupId}-${g}`}>
                {label}
              </span>
              <div className="peer-chips">
                {options.map((o) => {
                  const on = selection.selected.has(o.key)
                  const disabled = !selection.canAdd(o.key)
                  const color = on ? colorOf(o.key) : undefined
                  return (
                    <label key={o.key} className={`chip${on ? ' is-on' : ''}${disabled ? ' is-disabled' : ''}`}>
                      <input
                        type="checkbox"
                        checked={on}
                        disabled={disabled}
                        onChange={() => selection.toggle(o.key)}
                        data-iso3={o.key}
                      />
                      <span className="chip-swatch" style={color ? { background: color } : undefined} aria-hidden="true" />
                      {o.name}
                    </label>
                  )
                })}
              </div>
            </div>
          )
        })}
        <div className="peer-actions">
          <button type="button" className="btn btn-quiet" onClick={selection.reset}>
            Default view
          </button>
          <button type="button" className="btn btn-quiet" onClick={selection.focusOnly}>
            {focusName} only
          </button>
          <span id={hintId} className={`peer-hint${atLimit ? ' is-limit' : ''}`} aria-live="polite">
            {hint}
          </span>
        </div>
      </fieldset>
    </details>
  )
}
