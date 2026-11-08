// Shared site data (index, peers.json, class_links.json) loaded once by
// SiteDataProvider in lib/siteData.tsx.

import { createContext, useContext } from 'react'
import type { ClassLink } from './classLinks'
import type { PeersConfig } from './peers'
import type { SiteIndex } from './types'

export interface SiteData {
  status: 'loading' | 'ready' | 'error'
  error: string | null
  index: SiteIndex | null
  peers: PeersConfig | null
  /** null when config/class_links.json is missing or unreadable. */
  classLinks: ClassLink[] | null
}

export const initialSiteData: SiteData = { status: 'loading', error: null, index: null, peers: null, classLinks: null }

export const SiteDataContext = createContext<SiteData>(initialSiteData)

export function useSiteData(): SiteData {
  return useContext(SiteDataContext)
}
