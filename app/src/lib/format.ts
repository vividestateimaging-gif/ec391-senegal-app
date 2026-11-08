// Number and date formatting shared by tooltips, tables and captions.

const MONTHS = [
  'January',
  'February',
  'March',
  'April',
  'May',
  'June',
  'July',
  'August',
  'September',
  'October',
  'November',
  'December',
]

export const MISSING = 'n/a'

/** Readable number: thousands separators, fewer decimals for bigger numbers. */
export function formatNumber(v: number | null | undefined): string {
  if (v === null || v === undefined || !Number.isFinite(v)) return MISSING
  const a = Math.abs(v)
  if (a === 0) return '0'
  if (a >= 1000) return v.toLocaleString('en-US', { maximumFractionDigits: 0 })
  if (a >= 100) return v.toLocaleString('en-US', { maximumFractionDigits: 1 })
  if (a >= 1) return v.toLocaleString('en-US', { maximumFractionDigits: 2 })
  return v.toLocaleString('en-US', { maximumSignificantDigits: 3 })
}

export function isYearLike(v: unknown): boolean {
  const n = typeof v === 'string' && /^\d{4}$/.test(v.trim()) ? Number(v) : v
  return typeof n === 'number' && Number.isInteger(n) && n >= 1800 && n <= 2100
}

/**
 * Format one table cell. Years and text stay as written. Other numbers get
 * thousands separators.
 */
export function formatCell(v: unknown, columnName = ''): string {
  if (v === null || v === undefined || v === '') return MISSING
  if (typeof v === 'number') {
    if (/year/i.test(columnName) || isYearLike(v)) return String(v)
    return formatNumber(v)
  }
  return String(v)
}

/** "2026-11-10" becomes "November 10, 2026". Anything else is returned unchanged. */
export function formatDate(iso: string): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso)
  if (!m) return iso
  const month = MONTHS[Number(m[2]) - 1]
  if (!month) return iso
  return `${month} ${Number(m[3])}, ${m[1]}`
}

export function ordinal(n: number): string {
  const mod100 = n % 100
  if (mod100 >= 11 && mod100 <= 13) return `${n}th`
  switch (n % 10) {
    case 1:
      return `${n}st`
    case 2:
      return `${n}nd`
    case 3:
      return `${n}rd`
    default:
      return `${n}th`
  }
}

/** Escape text before it goes into a Plotly label (Plotly reads a few HTML tags). */
export function escapePlotly(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
}
