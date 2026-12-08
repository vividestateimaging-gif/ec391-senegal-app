// Reads data/MANIFEST.csv for the data dictionary on the Methods page and
// groups its rows by who published each file.
//
// The approval lists below mirror the hosts in SOURCES.md (DECISIONS.md
// G3.12): its Approved table, its "Not cleared, fallbacks final" table and
// its Not used list. The fallbacks became final on Tue Dec 8 2026 (DECISIONS.md
// C1 to C4), so the not-cleared hosts are labeled "Not cleared, not used".
// Change SOURCES.md, these lists and APPROVED_DOMAINS in
// scripts/validate_charts.py together.

export interface ManifestRow {
  file: string
  source: string
  url: string
  retrieved: string
  rows: string
  notes: string
}

export type SourceStatus = 'approved' | 'not-cleared' | 'dropped' | 'unlisted' | 'code'

export interface ManifestGroup {
  key: string
  name: string
  status: SourceStatus
  rows: ManifestRow[]
}

export const CODE_GROUP = 'Made by our code'

/**
 * The Approved table of SOURCES.md, one entry per publisher. A host counts
 * with its subdomains (data.worldbank.org is worldbank.org). Only UN Comtrade
 * is approved at the United Nations, so its two hosts are listed instead of
 * all of un.org (comtradeapi.un.org is UN Comtrade's own data service).
 */
const APPROVED = [
  // World Bank: WDI, WGI, B-READY and Doing Business, LPI, WITS, GVC indicators
  'worldbank.org',
  'transparency.org',
  'transparencycdn.org',
  // UNDP Human Development Index
  'undp.org',
  'imf.org',
  'oecd.org',
  // UNCTADstat, the IIA Navigator, the World Investment Report
  'unctad.org',
  // WTO RTA database, documents, Data Portal
  'wto.org',
  'designoftradeagreements.org',
  'comtrade.un.org',
  'comtradeapi.un.org',
  'cepii.fr',
  'oec.world',
  // Penn World Table
  'rug.nl',
  'dataverse.nl',
  // WIOD, Eora and UNCTAD-Eora
  'wiod.org',
  'worldmrio.com',
  'fdimarkets.com',
  // National sources
  'ansd.sn',
  'bceao.int',
]
/**
 * The official texts we did not get cleared (SOURCES.md, "Not cleared,
 * fallbacks final"). Their downloads stay in the list, but no chart or page
 * text uses them. The CEPII Gravity dataset, also not cleared, was never
 * downloaded, and cepii.fr stays approved for BACI.
 */
const NOT_CLEARED = ['ecowas.int', 'au.int', 'au-afcfta.org', 'ustr.gov', 'govinfo.gov', 'faolex.fao.org']
/** Downloaded in the first data pull, then dropped (SOURCES.md, "Not used"). */
const DROPPED = ['wcoomd.org', 'naciscdn.org']

/** Publisher names by web address, most specific first. */
const PUBLISHERS: [string, string][] = [
  ['wits.worldbank.org', 'World Bank WITS (World Integrated Trade Solution)'],
  ['worldbank.org', 'World Bank'],
  ['comtradeapi.un.org', 'UN Comtrade'],
  ['comtrade.un.org', 'UN Comtrade'],
  ['un.org', 'United Nations'],
  ['imf.org', 'International Monetary Fund (IMF)'],
  ['oecd.org', 'OECD'],
  ['unctad.org', 'UNCTAD'],
  ['wto.org', 'World Trade Organization (WTO)'],
  ['cepii.fr', 'CEPII (BACI trade data)'],
  ['designoftradeagreements.org', 'Design of Trade Agreements (DESTA)'],
  ['undp.org', 'UNDP Human Development Report Office'],
  ['transparencycdn.org', 'Transparency International'],
  ['transparency.org', 'Transparency International'],
  ['dataverse.nl', 'Penn World Table'],
  ['rug.nl', 'Penn World Table'],
  ['worldmrio.com', 'UNCTAD-Eora (Eora global supply chain database)'],
  ['bceao.int', 'BCEAO (Central Bank of West African States)'],
  ['ansd.sn', "ANSD (Senegal's national statistics agency)"],
  ['ecowas.int', 'ECOWAS Commission'],
  ['au-afcfta.org', 'African Union and AfCFTA Secretariat'],
  ['au.int', 'African Union and AfCFTA Secretariat'],
  ['ustr.gov', 'US Trade Representative and Federal Register'],
  ['govinfo.gov', 'US Trade Representative and Federal Register'],
  ['faolex.fao.org', "FAOLEX (Senegal's Journal officiel)"],
  ['wcoomd.org', 'World Customs Organization'],
  ['naciscdn.org', 'Natural Earth'],
]

export const STATUS_LABEL: Record<SourceStatus, string> = {
  approved: 'Approved',
  'not-cleared': 'Not cleared, not used',
  dropped: 'Dropped, not used',
  unlisted: 'Not on the approved list',
  code: 'Our code',
}

const STATUS_ORDER: SourceStatus[] = ['approved', 'not-cleared', 'dropped', 'unlisted', 'code']

export const isWebLink = (url: string) => /^https?:\/\//i.test(url)

function hostOf(url: string): string | null {
  if (!isWebLink(url)) return null
  try {
    return new URL(url).hostname.toLowerCase().replace(/^www\./, '')
  } catch {
    return null
  }
}

const within = (host: string, domain: string) => host === domain || host.endsWith(`.${domain}`)

function statusOf(host: string): SourceStatus {
  if (APPROVED.some((d) => within(host, d))) return 'approved'
  if (NOT_CLEARED.some((d) => within(host, d))) return 'not-cleared'
  if (DROPPED.some((d) => within(host, d))) return 'dropped'
  return 'unlisted'
}

/** The site's main domain: api.worldbank.org and data.worldbank.org both count as worldbank.org. */
export function siteOf(url: string): string | null {
  const host = hostOf(url)
  if (!host) return null
  const parts = host.split('.')
  return parts.length > 2 ? parts.slice(-2).join('.') : host
}

export function toRows(csv: string[][]): ManifestRow[] {
  const [header, ...rows] = csv
  if (!header) return []
  const col = (name: string) => header.findIndex((h) => h.trim().toLowerCase() === name)
  const idx = {
    file: col('file'),
    source: col('source'),
    url: col('url'),
    retrieved: col('retrieved'),
    rows: col('rows'),
    notes: col('notes'),
  }
  const at = (r: string[], i: number) => (i >= 0 ? (r[i] ?? '').trim() : '')
  return rows.map((r) => ({
    file: at(r, idx.file),
    source: at(r, idx.source) || 'Source not given',
    url: at(r, idx.url),
    retrieved: at(r, idx.retrieved),
    rows: at(r, idx.rows),
    notes: at(r, idx.notes),
  }))
}

/**
 * One group per publisher (raw downloads), then one group for the files our
 * scripts made, whose "url" column holds a script path instead of a web link.
 */
export function groupRows(rows: ManifestRow[]): ManifestGroup[] {
  const groups = new Map<string, ManifestGroup>()
  for (const r of rows) {
    const host = hostOf(r.url)
    let key: string
    let name: string
    let status: SourceStatus
    if (!host) {
      key = CODE_GROUP
      name = CODE_GROUP
      status = 'code'
    } else {
      const known = PUBLISHERS.find(([d]) => within(host, d))
      name = known ? known[1] : (siteOf(r.url) ?? host)
      key = name
      status = statusOf(host)
    }
    const g = groups.get(key)
    if (g) {
      g.rows.push(r)
      // A publisher with any unapproved address shows the less approved status.
      if (STATUS_ORDER.indexOf(status) > STATUS_ORDER.indexOf(g.status)) g.status = status
    } else {
      groups.set(key, { key, name, status, rows: [r] })
    }
  }
  return [...groups.values()].sort(
    (a, b) => STATUS_ORDER.indexOf(a.status) - STATUS_ORDER.indexOf(b.status) || a.name.localeCompare(b.name),
  )
}

const SCRIPT_PATH = /\b(?:scripts|analysis)\/[\w./-]+\.py\b/

/** What made a file in the code group: its script path, or the manifest's own words. */
export function madeBy(r: ManifestRow): string {
  if (r.url && r.url !== '(local)') return r.url
  const script = SCRIPT_PATH.exec(r.source)?.[0] ?? SCRIPT_PATH.exec(r.notes)?.[0]
  return script ?? r.source
}

/** "2026-11-07" or a range "2026-11-07 to 2026-11-09" in words. */
export function dateRange(rows: ManifestRow[], format: (iso: string) => string): string {
  const dates = [...new Set(rows.map((r) => r.retrieved).filter(Boolean))].sort()
  if (!dates.length) return 'date not given'
  if (dates.length === 1) return format(dates[0])
  return `${format(dates[0])} to ${format(dates[dates.length - 1])}`
}

/** Source names often contain commas themselves, so they are separated by a middle dot. */
export function listNames(names: string[], max = 3): string {
  if (names.length <= max) return names.join(' · ')
  return `${names.slice(0, max).join(' · ')} and ${names.length - max} more`
}

/** "443509" becomes "443,509". Anything else stays as written. */
export function formatRows(v: string): string {
  return /^\d+$/.test(v) ? Number(v).toLocaleString('en-US') : v
}
