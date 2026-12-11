// The Methods page: how the numbers are built, every formula in plain words
// and math, how ranks are counted, the choices that change what readers see,
// the sources and a data dictionary built from data/MANIFEST.csv, the code
// and how we used AI. Every statement comes from the repository's own files
// (analysis/, DECISIONS.md, SOURCES.md, CLAUDE.md, WORKFLOW.md).
// Site text rule: plain English, no em dashes, no semicolons, no internal ids.

import { Link } from 'react-router'
import { ChartIdLink } from '../components/ChartRef'
import { Markdown } from '../components/Markdown'
import { PageHeader, PrevNext } from '../components/PageParts'
import { loadText } from '../lib/data'
import { useAsync, usePageTitle } from '../lib/hooks'
import { METHODS_PATH, PROMPT_LOG_PATH } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'
import { DataDictionary } from './methods/DataDictionary'
import { Formulas, SectionLink } from './methods/Formulas'
import { STATUS_LABEL } from './methods/manifest'
import { Formula, Frac, O, T, V } from './methods/math'
import { RepoLink } from './methods/RepoLink'
import { REPO_URL, shortRepo } from './repo'
import { useHashScroll } from './useHashScroll'
import './docPages.css'

const ON_THIS_PAGE = [
  { id: 'how-built', label: 'How the numbers are built' },
  { id: 'formulas', label: 'Formulas' },
  { id: 'ranks', label: 'Ranks' },
  { id: 'choices', label: 'Choices we made' },
  { id: 'sources', label: 'Data sources' },
  { id: 'data-dictionary', label: 'Data dictionary' },
  { id: 'code', label: 'Code' },
  { id: 'team', label: 'Team and division of work' },
  { id: 'ai', label: 'How we used AI' },
]

function HowBuilt() {
  return (
    <section className="methods-section" id="how-built" aria-labelledby="how-built-heading">
      <h2 id="how-built-heading">How the numbers are built</h2>
      <div className="prose">
        <p>Every number on this site comes from one chain of files, and none is typed in from memory.</p>
        <ol className="steps">
          <li>
            <strong>Download.</strong> Each raw file is saved unchanged in our{' '}
            <RepoLink folder="data/raw">raw data folder</RepoLink> and logged in our{' '}
            <RepoLink file="data/MANIFEST.csv">data manifest</RepoLink>, a table of every download with its source,
            web address, download date and row count. The <a href="#data-dictionary">data dictionary</a> below is
            built from that table.
          </li>
          <li>
            <strong>Clean.</strong> Scripts turn the raw files into tidy tables in our{' '}
            <RepoLink folder="data/clean">clean data folder</RepoLink>, with one row per country and year, or per
            country, partner, product and year.
          </li>
          <li>
            <strong>Analyze.</strong> For each section, Python scripts in our{' '}
            <RepoLink folder="analysis">analysis folder</RepoLink> compute every number from the clean tables and
            write one chart file per chart to our <RepoLink folder="charts">chart folder</RepoLink>. A chart file holds
            the numbers, axis labels with units, the sources with their links and download dates, a footnote and a
            takeaway. A few dated facts, such as the year an agreement came into force, are quoted from saved source
            documents with the page cited.
          </li>
          <li>
            <strong>Check.</strong> Before every build, our{' '}
            <RepoLink file="scripts/validate_charts.py">chart validator</RepoLink> stops the site from building if a
            chart file misses a required field or cites a website outside our approved list. The one exception is the
            official texts behind three labeled facts in section 7, which it accepts only when the chart carries the
            label (see <a href="#about-our-sources">About our sources</a>). Sections 5, 6, 7 and the case study also
            have a check script that works out the headline numbers a second way and fails if any of them differs.
          </li>
          <li>
            <strong>Publish.</strong> This website draws every chart from those chart files and never changes their
            numbers.
          </li>
        </ol>
        <p>
          Page text cites its evidence. A chart id in parentheses after a claim, such as (
          <ChartIdLink id="s3-openness" />
          ), names the chart that shows the number and links to it. Under each chart, a fold lists its sources with
          their links and download dates, and names the chart file and the script that made it, so any figure can be
          traced back to a raw file. Every analysis script can be run again from the clean data and gives the same
          chart files.
        </p>
      </div>
    </section>
  )
}

function Ranks() {
  return (
    <section className="methods-section" id="ranks" aria-labelledby="ranks-heading">
      <h2 id="ranks-heading">How ranks are counted</h2>
      <div className="prose">
        <p>
          The course asks where Senegal stands in the world and in its region, so most measures come with two ranks.
          They all follow the same rules.
        </p>
        <ul>
          <li>
            <strong>1 is the best,</strong> in the direction each chart states: 1 = most open, 1 = most diversified,
            1 = lowest tariff, and so on. Where a measure has no better or worse direction, such as foreign content in
            exports, 1 is simply the highest, and the chart says so.
          </li>
          <li>
            <strong>Every rank says “of N”.</strong> N is the number of economies with a value that year. World Bank
            aggregates, such as Sub-Saharan Africa or the world, are never ranked.
          </li>
          <li>
            <strong>Two ranks:</strong> one among all economies and one among the World Bank&apos;s Sub-Saharan
            Africa group. The regional N counts only the Sub-Saharan economies with a value.
          </li>
          <li>
            <strong>Ties share the better rank.</strong> Two economies tied for 3rd are both 3rd, and the next one is
            5th. The <SectionLink k="s7">trade policy page</SectionLink> also gives the size of each tie, because
            every country on the ECOWAS common external tariff has the same average tariff.
          </li>
          <li>
            <strong>We compute the ranks ourselves</strong> from the published values. The one exception is the old
            Doing Business rank, which is the World Bank&apos;s own. Governance ranks come from the WGI estimate,
            because the World Bank no longer publishes percentile ranks.
          </li>
          <li>
            <strong>Value chains:</strong> OECD TiVA covers only eight Sub-Saharan economies, so regional ranks there
            are out of 8.
          </li>
          <li>
            <strong>Tariffs:</strong> the European Union counts once, as it does in the WTO&apos;s tariff profiles.
          </li>
        </ul>
        <p>
          In math, an economy&apos;s rank is 1 plus the number of economies with a strictly better value, which is why
          tied economies share the better rank.
        </p>
      </div>
      <Formula
        label="rank"
        lines={[
          <>
            <V b="rank" s="c" />
            <O o="=" />
            <T t="1" />
            <O o="+" />
            <T t="number of economies ahead of c" />
          </>,
        ]}
      />
      <h3 id="top-quarter">Top quarter</h3>
      <div className="prose">
        <p>Senegal is in the top quarter of a ranking when its rank divided by N is 0.25 or less.</p>
      </div>
      <Formula
        label="top-quarter"
        lines={[
          <>
            <Frac n={<V b="rank" s="c" />} d={<T t="N" />} />
            <O o="≤" />
            <T t="0.25" />
          </>,
        ]}
      />
      <h3 id="fdi-rank-rule">The FDI rank rule</h3>
      <div className="prose">
        <p>
          FDI ranks leave out economies with fewer than 1 million people and the 24 financial centres and investment
          hubs that UNCTAD names in its World Investment Report. One project can swing a tiny economy&apos;s ratio,
          and FDI in a hub is mostly money passing through holding companies. The United Kingdom, which UNCTAD calls
          both a large market and a hub, stays in. Every FDI rank is also shown for all economies with no exclusions,
          and the excluded economies are listed with their sources (<ChartIdLink id="s6-rank-exclusions" />).
        </p>
      </div>
    </section>
  )
}

function Choices() {
  return (
    <section className="methods-section" id="choices" aria-labelledby="choices-heading">
      <h2 id="choices-heading">Choices that change what you see</h2>
      <div className="prose">
        <p>Some data questions have more than one reasonable answer. These are the choices we made.</p>
        <ul>
          <li>
            <strong>One GDP for every share of GDP.</strong> Every “% of GDP” uses the World Bank&apos;s GDP,
            including FDI, where we divide UNCTAD&apos;s dollar figures by World Bank GDP. The one exception is the
            case study, where every ratio is the IMF&apos;s, the World Bank&apos;s or BCEAO&apos;s own, on the GDP
            of the source it comes from, with a footnote on each chart.
          </li>
          <li>
            <strong>Trade totals from the World Bank, trade detail from BACI.</strong> Openness and the trade balance
            use World Bank figures. Products, partners, RCA and the gravity regression use CEPII BACI, which starts in
            2003 for Senegal. BACI&apos;s imports for Senegal run well above the World Bank&apos;s (
            <ChartIdLink id="s3-baci-vs-wdi" />
            ), so we use BACI for shares and the World Bank for totals.
          </li>
          <li>
            <strong>2025 FDI is preliminary.</strong> The 2025 FDI value is drawn lighter and marked preliminary until
            the central bank confirms it (<ChartIdLink id="s6-inflows-gdp" />).
          </li>
          <li>
            <strong>Value chains: OECD TiVA first.</strong> TiVA 2025 is the main source for Senegal and Côte
            d&apos;Ivoire. UNCTAD-Eora fills in Ghana and Mali, always with a warning, because its export totals for
            West Africa are far below the World Bank&apos;s. The two sources disagree on whether Senegal sits upstream
            or downstream, so we show both and never call Senegal upstream from Eora alone (
            <ChartIdLink id="s5-sources-disagree" />
            ).
          </li>
          <li>
            <strong>Two poverty lines.</strong> Poverty is shown at the World Bank&apos;s current line of $3.00 a day,
            our main measure, and at the $2.15 line in the course guidelines, in separate charts. The fall from 2011 to
            2018 spans a change of household survey, so it is not a clean trend (
            <ChartIdLink id="s2-poverty-215" />, <ChartIdLink id="s2-poverty-300" />
            ).
          </li>
          <li>
            <strong>Business climate.</strong> The World Bank&apos;s B-READY 2025 is the main measure. It has no
            overall rank, so we show its pillar scores. Doing Business 2020 appears only as old context, because the
            World Bank stopped it in 2021 after data irregularities (<ChartIdLink id="s2-doing-business" />).
          </li>
          <li>
            <strong>Logistics.</strong> Senegal is not in the 2023 Logistics Performance Index, so its latest LPI is
            from 2018 (<ChartIdLink id="s2-lpi-trend" />).
          </li>
          <li>
            <strong>Election details left out.</strong> Vote shares, seats and party names appear only in news
            reports, which we do not use as sources, so the country profile leaves them out and names the president
            from a World Bank source.
          </li>
          <li>
            <strong>Mali stays a comparison country,</strong> with a caveat on its 2003 and 2024 BACI trade figures
            where charts use them.
          </li>
          <li>
            <strong>Gravity distances.</strong> Distances come from World Bank capital coordinates. The few partners
            without coordinates are left out (
            <ChartIdLink id="gravity-coefficients" />
            ). We did not use the CEPII Gravity dataset, as <a href="#about-our-sources">About our sources</a>{' '}
            explains.
          </li>
        </ul>
        <p>
          The <a href="#top-quarter">top quarter rule</a> and the <a href="#fdi-rank-rule">FDI rank rule</a> are under
          How ranks are counted.
        </p>
      </div>
    </section>
  )
}

/** The official texts cited with the label, before the site index has loaded. */
const NO_OFFICIAL_TEXTS: readonly string[] = []

/**
 * manifestPath is undefined while the site index is still loading.
 * officialTexts are the official texts outside the approved list that charts
 * cite with the label (index.json "official_texts").
 */
function Sources({
  manifestPath,
  officialTexts,
}: {
  manifestPath: string | null | undefined
  officialTexts: readonly string[]
}) {
  return (
    <section className="methods-section" id="sources" aria-labelledby="sources-heading">
      <h2 id="sources-heading">Data sources</h2>
      <div className="prose">
        <p>
          We use only sources on Professor Ramondo&apos;s approved list for the course, apart from three labeled facts
          explained below. The approved sources we use are
          the World Bank (World Development Indicators, Worldwide Governance Indicators, B-READY and the old Doing
          Business, the Logistics Performance Index and WITS), the IMF, the OECD (including TiVA), UNCTAD
          (UNCTADstat, the World Investment Report, the investment treaty navigator and TRAINS), the WTO, UN Comtrade,
          CEPII BACI, DESTA, the Penn World Table, UNDP, Transparency International, UNCTAD-Eora, and two national
          sources: ANSD, Senegal&apos;s statistics agency, and BCEAO, the central bank of the West African Economic
          and Monetary Union. The class benchmarks in the gravity section, such as her own distance estimates, come
          from her lecture slides. The full list, with what we use each source for, is in our{' '}
          <RepoLink file="SOURCES.md">list of sources</RepoLink>.
        </p>
        <h3 id="about-our-sources">About our sources</h3>
        <p>
          Three facts in section 7 are dates and legal terms taken from official texts that are not on the approved
          list: Senegal&apos;s AfCFTA status, AGOA&apos;s end date and the zone tax. Each is labeled &ldquo;(official
          text, outside the course&apos;s approved source list)&rdquo; wherever it appears, and no number or chart
          value depends on them. Everything else on this site comes from the approved sources above.
        </p>
        <p>
          We did not get six items cleared with Professor Ramondo: five sources outside her list, and which of two
          poverty lines to lead with. This is what the site does about each.
        </p>
        <ul>
          <li>
            <strong>Which poverty line to lead with.</strong> We show both World Bank lines, each in its own chart.
            The World Bank&apos;s current line of $3.00 a day is the main measure, and the $2.15 line in the course
            guidelines is shown alongside (<ChartIdLink id="s2-poverty-300" />, <ChartIdLink id="s2-poverty-215" />
            ).
          </li>
          <li>
            <strong>The CEPII Gravity dataset,</strong> for the gravity regression. Distances are great-circle
            distances between capitals, computed from World Bank coordinates. The dummy for France, the former
            colonial power, is coded from two World Bank reports on Senegal. There is no French-language dummy,
            because no approved file lists official languages (<ChartIdLink id="gravity-coefficients" />
            ).
          </li>
          <li>
            <strong>ECOWAS Commission texts.</strong> The date Burkina Faso, Mali and Niger left ECOWAS comes from the
            BCEAO&apos;s chronology (<ChartIdLink id="s7-agreements" />
            ).
          </li>
          <li>
            <strong>African Union and AfCFTA Secretariat texts.</strong> The WTO&apos;s agreements database shows the
            African Continental Free Trade Area (AfCFTA) in force, with Senegal as a party (
            <ChartIdLink id="s7-agreements" />
            ). We looked in approved sources first, including the IMF&apos;s 2025 paper on WAEMU trade, but none we
            hold gives the date Senegal ratified it or says whether Senegal trades under it yet. So the ratification
            date comes from the African Union&apos;s status list and the trading status from the AfCFTA
            Secretariat&apos;s September 2026 tracker, both labeled (<ChartIdLink id="s7-integration-stages" />,{' '}
            <ChartIdLink id="s7-bloc-members" />
            ).
          </li>
          <li>
            <strong>The US Trade Representative and the Federal Register.</strong> The WTO&apos;s preference database
            lists Senegal as a beneficiary of AGOA, the US African Growth and Opportunity Act (
            <ChartIdLink id="s7-agreements" />
            ). The site cites no text from either. AGOA&apos;s end date comes from the law that extended it, Public
            Law 119-103, a text of the US Congress, labeled (<ChartIdLink id="s7-agreements" />
            ).
          </li>
          <li>
            <strong>Senegal&apos;s official journal, through FAOLEX.</strong> Our description of the special economic
            zone law comes from the WTO&apos;s 2017 trade policy review (<ChartIdLink id="s7-sez-regime" />
            ). Only the zone tax and the rule on withdrawing a firm&apos;s approval come from the zone incentives law
            itself, Law 2017-07, as published in the official journal through FAOLEX, labeled (
            <ChartIdLink id="s7-sez-regime" />
            ).
          </li>
        </ul>
        <p>Every other fact that rested only on those sources is left out.</p>
        <h3 id="not-used">Not used</h3>
        <p>
          Two early downloads were dropped: the World Customs Organization&apos;s HS table (we use the WITS section
          names instead) and Natural Earth (it was only a check on capital coordinates). We never cite news reports or
          Wikipedia, and we never use a number an AI states without a raw file behind it.
        </p>
        <h3 id="data-dictionary">Data dictionary</h3>
        <p>
          This list is built from our <RepoLink file="data/MANIFEST.csv">data manifest</RepoLink> every time the site
          is built, so it always matches the repository. Raw downloads are grouped by who published them, with their
          download dates and each source&apos;s approval status. Files from the sources we did not get cleared are
          listed too. The publishers whose texts back the three labeled facts in section 7 are marked &ldquo;
          {STATUS_LABEL['official-text']}&rdquo;. The others are marked &ldquo;{STATUS_LABEL['not-cleared']}&rdquo;,
          and the site cites none of their files. The last group lists the tidy tables our scripts made from the
          downloads, which the analysis code reads. File names and notes are copied from the manifest word for word.
          Many notes use a short code for the step of our build that saved or changed a file. You can ignore those
          codes.
        </p>
      </div>
      {manifestPath === undefined ? (
        <p className="loading-text">Loading the data file list…</p>
      ) : (
        <DataDictionary path={manifestPath} officialTexts={officialTexts} />
      )}
    </section>
  )
}

function Code() {
  return (
    <section className="methods-section" id="code" aria-labelledby="code-heading">
      <h2 id="code-heading">Code</h2>
      <div className="prose">
        <p>
          The code, the chart files, the clean data and the manifest of raw files are in our project repository:{' '}
          <a href={REPO_URL} target="_blank" rel="noopener noreferrer">
            {shortRepo()}
          </a>
          .
        </p>
        <ul>
          <li>
            The analysis scripts are in our <RepoLink folder="analysis">analysis folder</RepoLink>, with one folder
            per section. Each section folder also has a takeaways file that answers the course questions in plain
            words.
          </li>
          <li>
            One script in each section folder rebuilds all of that section&apos;s charts from the clean data, such as
            the <RepoLink file="analysis/s3/run_all.py">one for openness and trade</RepoLink>. Our{' '}
            <RepoLink file="analysis/gravity/gravity.py">gravity regression script</RepoLink> rebuilds the gravity
            charts. Run them with Python from the top folder of the repository. The Python packages they need are in
            our <RepoLink file="requirements.txt">package list</RepoLink>. Then the{' '}
            <RepoLink file="scripts/validate_charts.py">chart validator</RepoLink> checks every chart file, and our{' '}
            <RepoLink file="app/README.md">website guide</RepoLink> explains how to build this site.
          </li>
          <li>
            The largest raw downloads, such as the CEPII BACI trade archive, are too big to keep in the repository.
            The manifest still lists their web addresses, so they can be downloaded again.
          </li>
        </ul>
      </div>
    </section>
  )
}

const DIVISION_PHASES = [
  {
    phase: '1. Planning',
    cayden: 'Designed the app structure, data workflow, and deployment approach.',
    jae: 'Planned the country profile, macro, and institutions analysis.',
    ayush: 'Planned the trade patterns and comparative advantage analysis.',
    xuanyi: 'Planned the GVC and FDI analysis.',
    oumou: 'Planned the trade policy and Senegal case study analysis.',
  },
  {
    phase: '2. Source collection',
    cayden: 'Set up shared data formats and chart requirements.',
    jae: 'Gathered approved sources for Sections 1 to 2 and regional/global comparisons.',
    ayush: 'Gathered trade-flow, RCA, and factor-endowment sources for Sections 3 to 4.',
    xuanyi: 'Gathered value-added trade, GVC, and FDI sources for Sections 5 to 6.',
    oumou: 'Gathered WTO/UNCTAD policy sources and case study evidence for Sections 7 and 9.',
  },
  {
    phase: '3. Data work',
    cayden: 'Built the Python pipeline that turns supplied data into original charts and tables.',
    jae: 'Prepared the HDI, GDP, poverty, governance, CPI, and LPI series and rankings.',
    ayush: 'Calculated openness, trade balances, partner/product patterns, and peer RCAs.',
    xuanyi: 'Prepared backward/forward GVC measures, value-added trade figures, and FDI trends and breakdowns.',
    oumou: 'Prepared tariff, agreement, NTM, BIT, and SEZ data and case study evidence.',
  },
  {
    phase: '4. Analysis and writing',
    cayden: 'Built the React interface and placed the team’s analysis and figures into the app.',
    jae: 'Wrote the country context and explained what development and institutional measures imply for trade and investment.',
    ayush: 'Wrote the gravity, trade evolution, RCA, and H-O interpretations.',
    xuanyi: 'Wrote the GVC positioning and inward/outward FDI interpretations.',
    oumou: 'Wrote the trade policy analysis and connected the Senegal case study to course concepts.',
  },
  {
    phase: '5. Review and release',
    cayden: 'Integrated revisions, fixed app and chart issues, compiled the Markdown prompt log, tested, and deployed the final site.',
    jae: 'Checked Sections 1 to 2 against sources, calculations, charts, and citations.',
    ayush: 'Checked Sections 3 to 4 against sources, calculations, charts, and citations.',
    xuanyi: 'Checked Sections 5 to 6 against sources, calculations, charts, and citations.',
    oumou: 'Checked Sections 7 and 9 against sources, calculations, charts, and citations, and reviewed rubric coverage.',
  },
]

function TeamWork() {
  return (
    <section className="methods-section" id="team" aria-labelledby="team-heading">
      <h2 id="team-heading">Team and division of work</h2>
      <div className="prose">
        <p>
          Group 1 has five members: Cayden, Jae, Ayush, Xuanyi Jiang, and Oumou. Cayden led the technical build, AI
          workflow, Python chart pipeline, React interface, and deployment. Jae, Ayush, Xuanyi Jiang, and Oumou each
          owned a block of sections across planning, source collection, data work, economic interpretation, and final
          verification. Full contribution records are in{' '}
          <RepoLink file="TEAM.md">TEAM.md</RepoLink> and{' '}
          <RepoLink file="CONTRIBUTIONS.md">CONTRIBUTIONS.md</RepoLink>.
        </p>
      </div>
      <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th scope="col">Phase</th>
              <th scope="col">Cayden</th>
              <th scope="col">Jae</th>
              <th scope="col">Ayush</th>
              <th scope="col">Xuanyi Jiang</th>
              <th scope="col">Oumou</th>
            </tr>
          </thead>
          <tbody>
            {DIVISION_PHASES.map((row) => (
              <tr key={row.phase}>
                <th scope="row">{row.phase}</th>
                <td>{row.cayden}</td>
                <td>{row.jae}</td>
                <td>{row.ayush}</td>
                <td>{row.xuanyi}</td>
                <td>{row.oumou}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  )
}

function HowWeUsedAI() {
  return (
    <section className="methods-section" id="ai" aria-labelledby="ai-heading">
      <h2 id="ai-heading">How we used AI</h2>
      <div className="prose">
        <p>
          AI agents supported the data pipeline, analysis scripts, drafting, and website build under Cayden&apos;s
          direction. Cayden approved key technical decisions at review gates and integrated revisions, while Jae
          (Sections 1 to 2), Ayush (Sections 3 to 4), Xuanyi Jiang (Sections 5 to 6), and Oumou (Sections 7 and 9)
          owned section-level source verification, data and interpretation checks, and final sign-off. The first data
          pull ran in a Claude.ai session and subsequent engineering builds ran in Claude Code, on Anthropic&apos;s
          Claude models: Opus 5.5 for most tasks and Fable 5.1 for the deepest analysis.
        </p>
        <ul>
          <li>
            <strong>Every prompt is logged.</strong> A hook adds every prompt typed into Claude Code, and every prompt
            Claude sends to a helper agent, to our <RepoLink file="prompt-log/PROMPTS.md">prompt log</RepoLink>, a
            Markdown file, with the time and the author. A work queue script starts each round of agents with the same
            one-line prompt, so that line appears many times. Prompts used in other AI tools are pasted by hand into a{' '}
            <RepoLink file="prompt-log/OTHER-TOOLS.md">separate log</RepoLink>.
          </li>
          <li>
            <strong>Written rules for every agent.</strong> Every number must trace to a raw file, only approved
            sources may be used, every chart must pass the validator, and agents never sign in anywhere.
          </li>
          <li>
            <strong>Checks on AI output.</strong> The validator and the check scripts test the work as it is built,
            and independent checker agents test it again before we submit. AI mistakes we catch are written up, and
            after Cayden&apos;s review they go into our <RepoLink file="AI-CHECKS.md">AI checks file</RepoLink> with
            our own take on each one.
          </li>
        </ul>
        <p>
          All three files are on the <Link to={PROMPT_LOG_PATH}>Prompt Log</Link> page, which also explains{' '}
          <Link to={`${PROMPT_LOG_PATH}#how-we-check`}>how we check AI output</Link>. You can read our{' '}
          <Link to={`${PROMPT_LOG_PATH}#ai-checks`}>AI checks</Link> there and download every file.
        </p>
      </div>
    </section>
  )
}

export function MethodsPage() {
  usePageTitle('Methods')
  const { index } = useSiteData()
  // Optional extra text from content/methods.md, shown above the sections when the file exists.
  const hasText = !!index?.content.includes('methods')
  const text = useAsync(() => (hasText ? loadText('content/methods.md') : Promise.resolve(null)), [hasText])
  useHashScroll(!!index)

  return (
    <article className="page page-methods">
      <PageHeader
        kicker="Methods"
        title="Methods and data"
        lead="How we built every chart on this site: where the data come from, how each measure is computed, how ranks are counted, and how we used AI."
      />
      {text.status === 'ready' && text.value && <Markdown text={text.value} />}
      <nav className="toc" aria-label="On this page">
        <ul>
          {ON_THIS_PAGE.map((s) => (
            <li key={s.id}>
              <a href={`#${s.id}`}>{s.label}</a>
            </li>
          ))}
        </ul>
      </nav>

      <HowBuilt />
      <section className="methods-section" id="formulas" aria-labelledby="formulas-heading">
        <h2 id="formulas-heading">Formulas</h2>
        <div className="prose">
          <p>
            Each measure in plain words, then in math. Under each formula: what the symbols mean, the page that shows
            the measure and the script that computes it.
          </p>
        </div>
        <Formulas />
      </section>
      <Ranks />
      <Choices />
      <Sources
        manifestPath={index ? index.docs.manifest : undefined}
        officialTexts={index ? index.official_texts : NO_OFFICIAL_TEXTS}
      />
      <Code />
      <TeamWork />
      <HowWeUsedAI />

      <PrevNext path={METHODS_PATH} />
    </article>
  )
}
