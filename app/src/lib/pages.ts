// The pages of the site, their routes, and which chart sections and
// content/<name>.md files each one shows. Site text here follows the project
// rule: plain English, no em dashes, no semicolons.

export interface PageBlock {
  /** Anchor id on the page. */
  id: string
  /** Optional subheading for a second block on the same page (the fallback when headingFromText finds none). */
  heading?: string
  /**
   * Use the text's first "## " heading as the block's heading, shown at the
   * top of the block instead of where it stands, so the block is not titled
   * twice. The From class box takes the heading's old place.
   */
  headingFromText?: boolean
  /** Sub-headings ("### ...") in the text that show as a box with the paragraph under them. */
  boxes?: string[]
  /** Chart "section" values shown in this block (charts/SCHEMA.md). */
  sections: string[]
  /** Page text file name in content/ without ".md". */
  content: string
}

export interface PageDef {
  key: string
  path: string
  /** Number shown before the nav label, e.g. "3". */
  num?: string
  navLabel: string
  kicker: string
  title: string
  lead: string
  blocks: PageBlock[]
}

export const HOME_PAGE: PageDef = {
  key: 'home',
  path: '/',
  navLabel: 'Home',
  kicker: 'EC391 International Trade, Boston University, Fall 2026',
  title: 'Senegal: trade and foreign direct investment',
  lead: 'A data-driven look at how Senegal trades with the world and who invests there. Every chart is built by our own code from raw data.',
  blocks: [{ id: 'overview', sections: ['home'], content: 'home' }],
}

export const SECTION_PAGES: PageDef[] = [
  {
    key: 's1',
    path: '/profile',
    num: '1',
    navLabel: 'Country profile',
    kicker: 'Section 1',
    title: 'Country profile',
    lead: 'Where Senegal is, who lives there, how its economy developed, and how it does on human development compared with the region.',
    blocks: [{ id: 'profile', sections: ['1'], content: 's1' }],
  },
  {
    key: 's2',
    path: '/macro',
    num: '2',
    navLabel: 'Macro and governance',
    kicker: 'Section 2',
    title: 'Macroeconomy, business climate and governance',
    lead: 'Growth, income, poverty and inequality, and where Senegal ranks on business climate, governance, corruption and logistics.',
    blocks: [{ id: 'macro', sections: ['2'], content: 's2' }],
  },
  {
    key: 's3',
    path: '/trade',
    num: '3',
    navLabel: 'Openness and trade',
    kicker: 'Section 3',
    title: 'Openness and trade patterns',
    lead: 'How open Senegal is to trade, what it buys and sells, who it trades with, and whether its trade follows the gravity model.',
    blocks: [
      { id: 'trade', sections: ['3'], content: 's3' },
      // content/gravity.md starts with its method paragraph, then "## 3.7 Does
      // Senegal's trade follow gravity?", which becomes this block's heading.
      {
        id: 'gravity',
        heading: 'Does trade follow gravity?',
        headingFromText: true,
        sections: ['gravity'],
        content: 'gravity',
      },
    ],
  },
  {
    key: 's4',
    path: '/comparative-advantage',
    num: '4',
    navLabel: 'Comparative advantage',
    kicker: 'Section 4',
    title: 'Specialization and comparative advantage',
    lead: 'Which products Senegal has a revealed comparative advantage in, how that changed over the past decade, and whether it fits its factor endowments.',
    blocks: [{ id: 'comparative-advantage', sections: ['4'], content: 's4' }],
  },
  {
    key: 's5',
    path: '/value-chains',
    num: '5',
    navLabel: 'Value chains',
    kicker: 'Section 5',
    title: 'Position in global value chains',
    lead: "How much foreign value sits inside Senegal's exports, how much of Senegal's value travels inside other countries' exports, and where it sits in the chain.",
    // "The sources disagree" box (DECISIONS.md G1.2): TiVA and Eora split Senegal's position.
    blocks: [{ id: 'value-chains', sections: ['5'], content: 's5', boxes: ['The sources disagree'] }],
  },
  {
    key: 's6',
    path: '/fdi',
    num: '6',
    navLabel: 'FDI',
    kicker: 'Section 6',
    title: 'Foreign direct investment',
    lead: 'How much foreign investment Senegal attracts, where it comes from, which sectors it goes to, and whether Senegal invests abroad.',
    blocks: [{ id: 'fdi', sections: ['6'], content: 's6' }],
  },
  {
    key: 's7',
    path: '/trade-policy',
    num: '7',
    navLabel: 'Trade policy',
    kicker: 'Section 7',
    title: 'Trade policy and major agreements',
    lead: 'Tariffs, trade agreements, regional blocs, non-tariff measures, investment treaties and special economic zones.',
    blocks: [{ id: 'trade-policy', sections: ['7'], content: 's7' }],
  },
  {
    key: 's9',
    path: '/case-study',
    navLabel: 'Case study',
    kicker: 'Case study',
    title: 'Case study',
    lead: 'One policy, shock or episode that is distinctive to Senegal, argued with our own data.',
    blocks: [{ id: 'case-study', sections: ['9'], content: 's9' }],
  },
]

export const METHODS_PATH = '/methods'
export const PROMPT_LOG_PATH = '/prompt-log'
export const ALL_CHARTS_PATH = '/charts'
/** "Answers by question": every numbered question of the course guidelines and where the site answers it. */
export const ANSWERS_PATH = '/answers'

/**
 * Cross-check charts shown folded, as one "More detail: <title>" line that
 * draws the chart when opened (components/ChartFold.tsx). These are the ten
 * the grader named as making pages heavy. Each question keeps its main charts
 * in view, the paragraphs about these charts stay as written, and a link to
 * one of them opens its fold. Take an id out of this list to show it in full.
 */
export const MORE_DETAIL_CHARTS: ReadonlySet<string> = new Set([
  's3-baci-vs-wdi',
  's3-structure-2025-comtrade',
  's3-fuel-exports-comtrade',
  's3-services-balance-peers',
  'gravity-distance-elasticity-by-year',
  'gravity-peer-distance-elasticity',
  's6-stock-source-mirror',
  's6-rank-exclusions',
  's5-eora-gap-check',
  's5-export-coverage',
])

/**
 * Page sections shown folded, closed at first: a "## " heading that starts
 * with "A note on" ("A note on the data" on pages 3 to 7, "A note on sources"
 * on the case study). The heading stays in view, in "On this page" and in
 * the side navigation, and a link to it, or to a chart inside it, opens the
 * fold (DECISIONS.md G3.17, components/PageParts.tsx TextFold).
 */
export const FOLDED_SECTION = /^A note on\b/i
export const isFoldedSection = (title: string) => FOLDED_SECTION.test(title.trim())

/** The anchor of a section page's group on the answers page ("answers-s3"). */
export const answersGroupId = (page: PageDef) => `answers-${page.key}`
/** The label of a section page in short lists ("3 Openness and trade", "Case study"). */
export const shortPageLabel = (page: PageDef) => (page.num ? `${page.num} ${page.navLabel}` : page.navLabel)

/** Reading order used for the previous and next links at the bottom of pages. */
export const READING_ORDER: { path: string; label: string }[] = [
  { path: HOME_PAGE.path, label: 'Home' },
  ...SECTION_PAGES.map((p) => ({ path: p.path, label: p.num ? `${p.num} ${p.navLabel}` : p.navLabel })),
  { path: METHODS_PATH, label: 'Methods' },
  { path: PROMPT_LOG_PATH, label: 'Prompt Log' },
]

/** Which page shows a given chart section. */
export function pageForSection(section: string | null): PageDef | null {
  if (section === null) return null
  if (HOME_PAGE.blocks.some((b) => b.sections.includes(section))) return HOME_PAGE
  return SECTION_PAGES.find((p) => p.blocks.some((b) => b.sections.includes(section))) ?? null
}
