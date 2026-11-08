// Loads the site index, peers.json and class_links.json once and shares them.
// Read them anywhere with useSiteData() from lib/useSiteData.ts.

import { useEffect, useState, type ReactNode } from 'react'
import { parseClassLinks } from './classLinks'
import { loadIndex, loadJson } from './data'
import { parsePeers } from './peers'
import { initialSiteData, SiteDataContext, type SiteData } from './useSiteData'

async function optionalJson(available: boolean, path: string): Promise<unknown> {
  if (!available) return null
  try {
    return await loadJson(path)
  } catch (e) {
    console.warn(`Optional file ${path} could not be read:`, e)
    return null
  }
}

export function SiteDataProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<SiteData>(initialSiteData)

  useEffect(() => {
    let alive = true
    async function load() {
      try {
        const index = await loadIndex()
        const [peersRaw, linksRaw] = await Promise.all([
          optionalJson(index.config.includes('peers'), 'config/peers.json'),
          optionalJson(index.config.includes('class_links'), 'config/class_links.json'),
        ])
        if (!alive) return
        setState({
          status: 'ready',
          error: null,
          index,
          peers: parsePeers(peersRaw),
          classLinks: parseClassLinks(linksRaw),
        })
      } catch (e) {
        if (!alive) return
        setState({ ...initialSiteData, status: 'error', error: e instanceof Error ? e.message : String(e) })
      }
    }
    void load()
    return () => {
      alive = false
    }
  }, [])

  return <SiteDataContext.Provider value={state}>{children}</SiteDataContext.Provider>
}
