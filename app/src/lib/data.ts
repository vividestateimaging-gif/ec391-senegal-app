// Fetches the files that scripts/prepare-data.mjs copied into public/data.

import type { ChartIndexEntry, SiteIndex } from './types'
import { isObj } from './validate'

const BASE = `${import.meta.env.BASE_URL}data/`

export function dataUrl(path: string): string {
  return BASE + path.split('/').map(encodeURIComponent).join('/')
}

// A static host can answer a missing file with the app's index.html (SPA
// fallback). Treat that as "not found" instead of reading HTML as data.
function looksLikeHtml(text: string): boolean {
  return /^\s*(<!doctype html|<html)/i.test(text)
}

const jsonCache = new Map<string, Promise<unknown>>()
const textCache = new Map<string, Promise<string | null>>()

export function loadJson(path: string): Promise<unknown> {
  let p = jsonCache.get(path)
  if (!p) {
    p = fetch(dataUrl(path)).then(async (res) => {
      if (!res.ok) throw new Error(`${path} could not be loaded (HTTP ${res.status})`)
      const body = await res.text()
      if (looksLikeHtml(body)) throw new Error(`${path} was not found`)
      try {
        return JSON.parse(body) as unknown
      } catch (e) {
        throw new Error(`${path} is not valid JSON (${e instanceof Error ? e.message : String(e)})`)
      }
    })
    jsonCache.set(path, p)
    p.catch(() => jsonCache.delete(path))
  }
  return p
}

/** Text file or null when it does not exist. */
export function loadText(path: string): Promise<string | null> {
  let p = textCache.get(path)
  if (!p) {
    p = fetch(dataUrl(path)).then(async (res) => {
      if (!res.ok) return null
      const body = await res.text()
      return looksLikeHtml(body) ? null : body
    })
    textCache.set(path, p)
    p.catch(() => textCache.delete(path))
  }
  return p
}

const str = (v: unknown): string | null => (typeof v === 'string' ? v : null)
const strList = (v: unknown): string[] => (Array.isArray(v) ? v.filter((x): x is string => typeof x === 'string') : [])

function toEntry(v: unknown): ChartIndexEntry | null {
  if (!isObj(v) || typeof v.id !== 'string' || typeof v.file !== 'string') return null
  return {
    id: v.id,
    file: v.file,
    source: str(v.source) ?? v.file,
    section: v.section === null || v.section === undefined ? null : String(v.section),
    title: str(v.title),
    type: str(v.type),
    peer_switcher: v.peer_switcher === true,
    year_slider: v.year_slider === true,
    mock: v.mock === true,
    fixture: v.fixture === true,
  }
}

export async function loadIndex(): Promise<SiteIndex> {
  const raw = await loadJson('index.json')
  if (!isObj(raw)) throw new Error('index.json is not an object')
  const docs = isObj(raw.docs) ? raw.docs : {}
  return {
    generated: str(raw.generated) ?? '',
    mode: raw.mode === 'mock' ? 'mock' : 'production',
    charts: Array.isArray(raw.charts) ? raw.charts.map(toEntry).filter((e): e is ChartIndexEntry => e !== null) : [],
    content: strList(raw.content),
    config: strList(raw.config),
    docs: {
      prompts: str(docs.prompts),
      other_tools: str(docs.other_tools),
      ai_checks: str(docs.ai_checks),
      manifest: str(docs.manifest),
    },
  }
}

/** Charts for a list of sections, in index order (file-name order). */
export function chartsFor(index: SiteIndex | null, sections: string[]): ChartIndexEntry[] {
  if (!index) return []
  return index.charts.filter((c) => c.section !== null && sections.includes(c.section))
}
