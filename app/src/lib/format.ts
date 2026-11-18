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

/**
 * Dates as written in chart files: "2024-06-11" becomes "June 11, 2024",
 * "2025-05" becomes "May 2025". Anything else ("18 Dec 1980", "1960") is kept.
 */
export function formatDateText(s: string): string {
  const day = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s)
  if (day) return formatDate(s)
  const month = /^(\d{4})-(\d{2})$/.exec(s)
  if (month) {
    const name = MONTHS[Number(month[2]) - 1]
    return name ? `${name} ${month[1]}` : s
  }
  return s
}

/** "2025", "2024 and 2025", "2025 to 2028" (a run of years), or "2019, 2021 and 2025". */
export function listValues(values: (string | number)[]): string {
  const uniq = [...new Set(values.map(String))]
  const years = uniq.every((v) => isYearLike(v))
  if (years) uniq.sort((a, b) => Number(a) - Number(b))
  if (years && uniq.length >= 3) {
    const nums = uniq.map(Number)
    if (nums.every((n, i) => i === 0 || n === nums[i - 1] + 1)) return `${uniq[0]} to ${uniq[uniq.length - 1]}`
  }
  if (uniq.length <= 1) return uniq.join('')
  return `${uniq.slice(0, -1).join(', ')} and ${uniq[uniq.length - 1]}`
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
