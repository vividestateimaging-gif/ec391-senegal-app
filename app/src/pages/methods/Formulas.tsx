// The formulas on the Methods page, each in plain words first and then in
// math. Every formula was read from the script named under it, not written
// from memory. Site text rule: plain English, no em dashes, no semicolons,
// and no file paths in the text: each script is linked under a plain name.

import type { ReactNode } from 'react'
import { Link } from 'react-router'
import { SECTION_PAGES } from '../../lib/pages'
import { Fn, Formula, Frac, Gap, M, O, Paren, Sum, T, V } from './math'
import { RepoLink } from './RepoLink'

/** Link to a section page by its key in lib/pages.ts ("s3", "s9"), named as in the menu unless children are given. */
export function SectionLink({ k, children }: { k: string; children?: ReactNode }) {
  const page = SECTION_PAGES.find((p) => p.key === k)
  if (!page) return <>{children}</>
  return <Link to={page.path}>{children ?? page.navLabel}</Link>
}

function Where({ children }: { children: ReactNode }) {
  return <p className="formula-key">{children}</p>
}

/** A script that computes a measure: its path in the repository (the link target) and its plain name (the link text). */
interface ScriptRef {
  path: string
  name: string
}

/** "Shown on the X page. Computed by our openness script." Each name links to the script in the repository. */
function Made({ k, scripts }: { k: string; scripts: ScriptRef[] }) {
  return (
    <p className="formula-script">
      Shown on the <SectionLink k={k} /> page. Computed by our{' '}
      {scripts.map((s, i) => (
        <span key={s.path}>
          {i > 0 && (i === scripts.length - 1 ? ' and ' : ', ')}
          <RepoLink file={s.path}>{s.name}</RepoLink>
        </span>
      ))}
      .
    </p>
  )
}

export function Formulas() {
  return (
    <div className="formulas">
      <h3 id="f-openness">Trade openness</h3>
      <p>
        Exports plus imports of goods and services, divided by GDP. A higher ratio means trade is larger relative to
        the economy. We use the ratio the World Bank publishes in the World Development Indicators (series
        NE.TRD.GNFS.ZS, current prices) and compute the ranks ourselves.
      </p>
      <Formula
        label="openness"
        lines={[
          <>
            <V b="Openness" s="c,t" />
            <O o="=" />
            <Frac
              n={
                <>
                  <V b="X" s="c,t" />
                  <O o="+" />
                  <V b="M" s="c,t" />
                </>
              }
              d={<V b="GDP" s="c,t" />}
            />
            <O o="×" />
            <T t="100" />
          </>,
        ]}
      />
      <Where>
        <M>
          <V b="X" s="c,t" />
        </M>{' '}
        and{' '}
        <M>
          <V b="M" s="c,t" />
        </M>{' '}
        are country <M><T t="c" /></M>&apos;s exports and imports of goods and services in year <M><T t="t" /></M>.
      </Where>
      <Made k="s3" scripts={[{ path: 'analysis/s3/openness.py', name: 'openness script' }]} />

      <h3 id="f-rca">Revealed comparative advantage (Balassa RCA)</h3>
      <p>
        A product&apos;s share in a country&apos;s exports, divided by that product&apos;s share in world exports.
        Above 1, the country exports relatively more of the product than the world does, which reveals a comparative
        advantage. Below 1, it exports relatively less.
      </p>
      <Formula
        label="rca"
        lines={[
          <>
            <V b="RCA" s="c,k,t" />
            <O o="=" />
            <Frac
              full
              n={
                <Paren>
                  <Frac n={<V b="x" s="c,k,t" />} d={<V b="x" s="c,t" />} />
                </Paren>
              }
              d={
                <Paren>
                  <Frac n={<V b="x" s="W,k,t" />} d={<V b="x" s="W,t" />} />
                </Paren>
              }
            />
          </>,
        ]}
      />
      <Where>
        <M>
          <V b="x" s="c,k,t" />
        </M>{' '}
        is country <M><T t="c" /></M>&apos;s exports of product <M><T t="k" /></M> in year <M><T t="t" /></M>,{' '}
        <M>
          <V b="x" s="c,t" />
        </M>{' '}
        its exports of all products, and <M><T t="W" /></M> the world, meaning every exporter in CEPII BACI. Products
        are HS 2002 chapters and our broad product groups. A second version leaves fuels (HS chapter 27) out of all
        four terms, to show how first oil in 2024 moves every other ratio through the denominator.
      </Where>
      <Made k="s4" scripts={[{ path: 'analysis/s4/rca.py', name: 'RCA script' }]} />

      <h3 id="f-hhi">Partner concentration (Herfindahl-Hirschman index)</h3>
      <p>
        The HHI adds up the squared share of each partner in a country&apos;s exports, or in its imports. It is close
        to 0 when trade is spread over many partners and equals 1 when all trade goes to one partner. One divided by
        the HHI is the number of equal-sized partners that would give the same concentration.
      </p>
      <Formula
        label="hhi"
        lines={[
          <>
            <V b="HHI" s="c,t" />
            <O o="=" />
            <Sum under={<T t="p" />}>
              <V b="s" s="c,p,t" p="2" />
            </Sum>
            <Gap />
            <T t="with" />
            <Gap />
            <V b="s" s="c,p,t" />
            <O o="=" />
            <Frac
              n={<V b="x" s="c,p,t" />}
              d={
                <Sum under={<T t="q" />}>
                  <V b="x" s="c,q,t" />
                </Sum>
              }
            />
          </>,
        ]}
      />
      <Where>
        <M>
          <V b="s" s="c,p,t" />
        </M>{' '}
        is partner <M><T t="p" /></M>&apos;s share of country <M><T t="c" /></M>&apos;s exports (or imports) in
        year <M><T t="t" /></M>, from the CEPII BACI bilateral totals. The effective number of partners is{' '}
        <M>
          <Frac n={<T t="1" />} d={<V b="HHI" s="c,t" />} />
        </M>
        . Ranks put 1 for the most diversified economy, the one with the lowest HHI.
      </Where>
      <Made k="s3" scripts={[{ path: 'analysis/s3/partners.py', name: 'trading partners script' }]} />

      <h3 id="f-gvc">Value chains: backward and forward participation</h3>
      <p>
        A country&apos;s gross exports split into value added at home and foreign value added, which came in as
        imported inputs. Backward participation is the foreign share of the country&apos;s exports. Forward
        participation is the country&apos;s own value added that other countries use as inputs in their exports, as
        a share of the country&apos;s gross exports. GVC participation is the sum of the two. When backward is above
        forward, the country leans downstream: it processes imported inputs. When forward is above backward, it leans
        upstream: it sells inputs that others process and export again.
      </p>
      <Formula
        label="gvc"
        lines={[
          <>
            <V b="EXGR" s="c,t" />
            <O o="=" />
            <V b="DVA" s="c,t" />
            <O o="+" />
            <V b="FVA" s="c,t" />
          </>,
          <>
            <V b="Backward" s="c,t" />
            <O o="=" />
            <Frac n={<V b="FVA" s="c,t" />} d={<V b="EXGR" s="c,t" />} />
            <O o="×" />
            <T t="100" />
          </>,
          <>
            <V b="Forward" s="c,t" />
            <O o="=" />
            <Frac n={<V b="DVX" s="c,t" />} d={<V b="EXGR" s="c,t" />} />
            <O o="×" />
            <T t="100" />
          </>,
          <>
            <V b="Participation" s="c,t" />
            <O o="=" />
            <V b="Backward" s="c,t" />
            <O o="+" />
            <V b="Forward" s="c,t" />
          </>,
        ]}
      />
      <Where>
        EXGR is gross exports, DVA the domestic value added in them, FVA the foreign value added in them, and DVX the
        country&apos;s value added carried inside other countries&apos; exports. OECD TiVA 2025 publishes both shares
        directly and is our main source for Senegal and Côte d&apos;Ivoire. UNCTAD-Eora is used only for Ghana and
        Mali, which TiVA does not cover, and always with a warning.
      </Where>
      <p>
        The World Bank&apos;s forwardness index gives a second reading of upstream or downstream from its own split of
        trade. It runs from -1 to 1, and a value above 0 leans upstream.
      </p>
      <Formula
        label="forwardness"
        lines={[
          <>
            <V b="Forwardness" s="c,t" />
            <O o="=" />
            <Frac
              n={
                <>
                  <T t="pure forward" />
                  <O o="−" />
                  <T t="pure backward" />
                </>
              }
              d={<T t="GVC-related trade" />}
            />
          </>,
        ]}
      />
      <Where>
        The two families of measures use different formulas, so we compare values only within one family.
      </Where>
      <Made
        k="s5"
        scripts={[
          { path: 'analysis/s5/tiva.py', name: 'TiVA script' },
          { path: 'analysis/s5/sources.py', name: 'source comparison script' },
        ]}
      />

      <h3 id="f-gravity">The gravity equation</h3>
      <p>
        We test whether Senegal sells more to bigger and closer partners, following Professor Ramondo&apos;s Problem
        Set 1 template. The data are Senegal&apos;s goods exports to every partner in CEPII BACI from 2003 to 2024,
        with partner GDP from the World Bank. Both estimators use the same right-hand side:
      </p>
      <Formula
        label="gravity"
        lines={[
          <>
            <V b="Z" s="j,t" />
            <O o="=" />
            <V b="α" s="t" />
            <O o="+" />
            <V b="β" s="1" />
            <Fn name="ln">
              <V b="GDP" s="j,t" />
            </Fn>
            <O o="+" />
            <V b="β" s="2" />
            <Fn name="ln">
              <V b="Dist" s="j" />
            </Fn>
          </>,
          <>
            <O o="+" />
            <V b="γ" s="1" />
            <V b="Border" s="j" />
            <O o="+" />
            <V b="γ" s="2" />
            <V b="France" s="j" />
          </>,
          <>
            <O o="+" />
            <V b="γ" s="3" />
            <V b="ECOWAS" s="j" />
            <O o="+" />
            <V b="γ" s="4" />
            <V b="WAEMU" s="j" />
          </>,
        ]}
      />
      <p>
        <strong>OLS, the headline result:</strong> the log of exports on that right-hand side, for partner-years with
        positive exports.
      </p>
      <Formula
        label="gravity-ols"
        lines={[
          <>
            <Fn name="ln">
              <V b="X" s="j,t" />
            </Fn>
            <O o="=" />
            <V b="Z" s="j,t" />
            <O o="+" />
            <V b="ε" s="j,t" />
          </>,
        ]}
      />
      <p>
        <strong>PPML, the robustness check:</strong> Poisson pseudo-maximum likelihood on exports in levels, which
        keeps the partner-years with zero exports and gives large flows more weight.
      </p>
      <Formula
        label="gravity-ppml"
        lines={[
          <>
            <V b="X" s="j,t" />
            <O o="=" />
            <Fn name="exp" bracketed>
              <Paren>
                <V b="Z" s="j,t" />
              </Paren>
            </Fn>
            <O o="·" />
            <V b="η" s="j,t" />
          </>,
        ]}
      />
      <Where>
        <M>
          <V b="X" s="j,t" />
        </M>{' '}
        is Senegal&apos;s exports to partner <M><T t="j" /></M> in year <M><T t="t" /></M>,{' '}
        <M>
          <V b="GDP" s="j,t" />
        </M>{' '}
        the partner&apos;s GDP in current US dollars, and{' '}
        <M>
          <V b="Dist" s="j" />
        </M>{' '}
        the distance from Dakar to the partner&apos;s capital in km. Border, France, ECOWAS and WAEMU equal 1 for a
        partner that shares a land border with Senegal, for France as the former colonial power, and for members of
        ECOWAS and of WAEMU. Every WAEMU partner also uses the CFA franc, so one dummy carries both.{' '}
        <M>
          <V b="α" s="t" />
        </M>{' '}
        is a year effect, which absorbs Senegal&apos;s own GDP and shocks common to all partners.
      </Where>
      <ul className="formula-notes">
        <li>
          OLS drops the zeros, because the log of zero is undefined. Standard errors are clustered by partner. France
          is a single partner, so its row uses heteroskedasticity-robust errors instead.
        </li>
        <li>
          There are no importer fixed effects. With Senegal as the only exporter, they would absorb distance and every
          other partner-level variable.
        </li>
        <li>
          <strong>Reading the coefficients.</strong> For a variable in logs, a partner with 10% more of it buys{' '}
          <M>
            <Paren>
              <V b="1.1" p="β" />
              <O o="−" />
              <T t="1" />
            </Paren>
            <O o="×" />
            <T t="100" />
          </M>{' '}
          percent more. For a dummy, the partner buys{' '}
          <M>
            <V b="e" p="γ" />
          </M>{' '}
          times what its size and distance predict. How far a partner sits from the model is e raised to its residual,
          the ratio of actual to predicted exports.
        </li>
      </ul>
      <p>
        <strong>Distance.</strong> The great-circle distance between Dakar (D) and each partner&apos;s capital, from
        World Bank coordinates. φ is latitude, λ is longitude, h is a helper term (the haversine of the angle between
        the two cities) and R = 6,371 km is the mean radius of the Earth:
      </p>
      <Formula
        label="distance"
        lines={[
          <>
            <V b="Dist" s="j" />
            <O o="=" />
            <T t="2" />
            <T t="R" />
            <Fn name="arcsin" bracketed>
              <Paren>
                <msqrt>
                  <V b="h" s="j" />
                </msqrt>
              </Paren>
            </Fn>
          </>,
          <>
            <V b="h" s="j" />
            <O o="=" />
            <msup>
              <mi>sin</mi>
              <mn>2</mn>
            </msup>
            <Paren>
              <Frac
                n={
                  <>
                    <V b="φ" s="j" />
                    <O o="−" />
                    <V b="φ" s="D" />
                  </>
                }
                d={<T t="2" />}
              />
            </Paren>
          </>,
          <>
            <O o="+" />
            <Fn name="cos">
              <V b="φ" s="D" />
            </Fn>
            <Fn name="cos">
              <V b="φ" s="j" />
            </Fn>
            <msup>
              <mi>sin</mi>
              <mn>2</mn>
            </msup>
            <Paren>
              <Frac
                n={
                  <>
                    <V b="λ" s="j" />
                    <O o="−" />
                    <V b="λ" s="D" />
                  </>
                }
                d={<T t="2" />}
              />
            </Paren>
          </>,
        ]}
      />
      <Where>
        Partners without World Bank coordinates are left out. We did not use the CEPII Gravity dataset, because it is
        not on the course&apos;s approved list. That is also why the regression has no French-language dummy: no
        approved file lists official languages.
      </Where>
      <Made k="s3" scripts={[{ path: 'analysis/gravity/gravity.py', name: 'gravity regression script' }]} />

      <h3 id="f-fdi">FDI relative to GDP</h3>
      <p>
        FDI flows and stocks come from UNCTAD in US dollars. We divide them by the World Bank&apos;s GDP in current US
        dollars, so every share of GDP on the site uses the same GDP. For Sub-Saharan Africa we add up the
        region&apos;s FDI and divide by the region&apos;s GDP, using the same economies in both sums.
      </p>
      <Formula
        label="fdi"
        lines={[
          <>
            <V b="FDI share" s="c,t" />
            <O o="=" />
            <Frac n={<V b="FDI" s="c,t" />} d={<V b="GDP" s="c,t" p="WDI" />} />
            <O o="×" />
            <T t="100" />
          </>,
          <>
            <V b="FDI share" s="SSA,t" />
            <O o="=" />
            <Frac
              n={
                <Sum
                  under={
                    <>
                      <T t="c" />
                      <O o="∈" />
                      <T t="SSA" />
                    </>
                  }
                >
                  <V b="FDI" s="c,t" />
                </Sum>
              }
              d={
                <Sum
                  under={
                    <>
                      <T t="c" />
                      <O o="∈" />
                      <T t="SSA" />
                    </>
                  }
                >
                  <V b="GDP" s="c,t" p="WDI" />
                </Sum>
              }
            />
            <O o="×" />
            <T t="100" />
          </>,
        ]}
      />
      <Where>
        The same rule applies to inflows, outflows, inward and outward stocks and announced greenfield projects. Where
        UNCTAD&apos;s own published share of GDP differs from ours, the chart footnote says so.
      </Where>
      <Made
        k="s6"
        scripts={[
          { path: 'analysis/s6/common.py', name: 'shared FDI code' },
          { path: 'analysis/s6/inflows.py', name: 'FDI inflows script' },
        ]}
      />
    </div>
  )
}
