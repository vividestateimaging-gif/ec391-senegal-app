// HTML legend used on phones, where Plotly's legend stacks one entry per row.
// Each key mirrors its mark: a line (with its dash) for lines, a square for
// bars, and the marker shape for scatter and radar series.

import type { LegendItem } from '../lib/figure'

const DASH: Record<string, string | undefined> = {
  solid: undefined,
  dash: '5 3',
  dot: '1.5 2.5',
  dashdot: '5 2 1.5 2',
  longdash: '8 3',
  longdashdot: '8 2 1.5 2',
}

function MarkerShape({ symbol, color }: { symbol: string; color: string }) {
  const c = 13
  const open = symbol.endsWith('-open')
  const fill = open ? '#ffffff' : color
  const stroke = open ? color : '#ffffff'
  const base = symbol.replace(/-open$/, '')
  const common = { fill, stroke, strokeWidth: 1.5 }
  switch (base) {
    case 'square':
      return <rect x={c - 4} y={2} width={8} height={8} {...common} />
    case 'diamond':
      return <path d={`M${c} 1 L${c + 5} 6 L${c} 11 L${c - 5} 6 Z`} {...common} />
    case 'triangle-up':
      return <path d={`M${c} 1.5 L${c + 5} 10.5 L${c - 5} 10.5 Z`} {...common} />
    case 'triangle-down':
      return <path d={`M${c} 10.5 L${c + 5} 1.5 L${c - 5} 1.5 Z`} {...common} />
    case 'cross':
      return <path d={`M${c - 1.5} 1 h3 v3.5 h3.5 v3 h-3.5 v3.5 h-3 v-3.5 h-3.5 v-3 h3.5 Z`} {...common} />
    case 'x':
      return <path d={`M${c - 4} 2 L${c + 4} 10 M${c + 4} 2 L${c - 4} 10`} stroke={color} strokeWidth={2.5} />
    case 'star':
      return (
        <path
          d={`M${c} 0.8 L${c + 1.5} 4.4 L${c + 5.2} 4.6 L${c + 2.3} 7 L${c + 3.3} 10.8 L${c} 8.7 L${c - 3.3} 10.8 L${c - 2.3} 7 L${c - 5.2} 4.6 L${c - 1.5} 4.4 Z`}
          {...common}
        />
      )
    default:
      return <circle cx={c} cy={6} r={4.5} {...common} />
  }
}

function Key({ item }: { item: LegendItem }) {
  return (
    <svg className="chart-legend-key" width="26" height="12" viewBox="0 0 26 12" aria-hidden="true">
      {item.kind === 'bar' && <rect x="6" y="0" width="14" height="12" rx="2" fill={item.color} />}
      {item.kind === 'line' && (
        <line x1="1" y1="6" x2="25" y2="6" stroke={item.color} strokeWidth="2.5" strokeDasharray={DASH[item.dash]} />
      )}
      {item.symbol && <MarkerShape symbol={item.symbol} color={item.color} />}
    </svg>
  )
}

export function ChartLegend({ items }: { items: LegendItem[] }) {
  return (
    <ul className="chart-legend" aria-label="Legend">
      {items.map((item, i) => (
        <li key={`${item.name}-${i}`}>
          <Key item={item} />
          {item.name}
        </li>
      ))}
    </ul>
  )
}
