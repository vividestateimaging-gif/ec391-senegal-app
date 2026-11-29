// D-AUDIT: page heights if the gravity block moves to its own page, alone and
// combined with the card fold (A) and the cross-check fold (C) from savings.mjs.
// Usage: node reviews/design/scratch/gravity_split.mjs
import fs from 'node:fs'

const rep = JSON.parse(fs.readFileSync('/Users/caydenkhullar/Projects/ec391-senegal-app/reviews/design/scratch/measure.json', 'utf8'))
const SECONDARY = [
  's3-baci-vs-wdi', 's3-structure-2025-comtrade', 's3-fuel-exports-comtrade', 's3-services-balance-peers',
  'gravity-distance-elasticity-by-year', 'gravity-peer-distance-elasticity',
]
const TOGGLE = { 1440: 44, 390: 48 }
const FOLDED_CHART = { 1440: 64, 390: 84 }
// Page header, lead, "On this page", prev and next links and footer that a new page adds.
const NEW_PAGE_FRAME = { 1440: 900, 390: 1300 }

for (const size of ['1440', '390']) {
  const d = rep.s3[size]
  const g = d.gravityBlock
  const vh = size === '1440' ? 900 : 844
  const inGravity = (c) => c.top >= g.top
  let foldTrade = 0
  let foldGrav = 0
  let crossTrade = 0
  let crossGrav = 0
  for (const c of d.charts) {
    const fold = Math.max(0, c.units + c.note + c.sources + c.tableView + c.meta - TOGGLE[size])
    const cross = c.height + 28 - FOLDED_CHART[size]
    if (SECONDARY.includes(c.id)) {
      if (inGravity(c)) crossGrav += cross
      else crossTrade += cross
    } else if (inGravity(c)) foldGrav += fold
    else foldTrade += fold
  }
  const tradeOnly = d.docHeight - g.height
  const gravPage = g.height + NEW_PAGE_FRAME[size]
  const tradeAll = tradeOnly - foldTrade - crossTrade
  const gravAll = gravPage - foldGrav - crossGrav
  console.log(`${size}: /trade now ${d.docHeight} (${(d.docHeight / vh).toFixed(1)} screens)`)
  console.log(`  split only: /trade ${tradeOnly} (${(tradeOnly / vh).toFixed(1)}), /gravity about ${gravPage} (${(gravPage / vh).toFixed(1)})`)
  console.log(`  split + card fold + cross-check fold: /trade ${tradeAll} (${(tradeAll / vh).toFixed(1)}, ${Math.round((100 * (d.docHeight - tradeAll)) / d.docHeight)}% shorter than now), /gravity about ${gravAll} (${(gravAll / vh).toFixed(1)})`)
}
