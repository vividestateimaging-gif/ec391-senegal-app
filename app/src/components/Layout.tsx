import { useEffect, useRef, useState, type ReactNode } from 'react'
import { Link, NavLink, useLocation } from 'react-router'
import { formatDate } from '../lib/format'
import { ALL_CHARTS_PATH, METHODS_PATH, PROMPT_LOG_PATH, SECTION_PAGES } from '../lib/pages'
import { useSiteData } from '../lib/useSiteData'

/** Folds that hold page or chart text: opened before printing and closed again after, so a printout has every note and source. */
const PRINT_FOLDS = 'details.chart-more, details.from-class-more, details.page-toc-fold'

function usePrintOpensFolds() {
  useEffect(() => {
    let opened: HTMLDetailsElement[] = []
    const before = () => {
      opened = [...document.querySelectorAll<HTMLDetailsElement>(PRINT_FOLDS)].filter((d) => !d.open)
      opened.forEach((d) => {
        d.open = true
      })
    }
    const after = () => {
      opened.forEach((d) => {
        d.open = false
      })
      opened = []
    }
    window.addEventListener('beforeprint', before)
    window.addEventListener('afterprint', after)
    return () => {
      window.removeEventListener('beforeprint', before)
      window.removeEventListener('afterprint', after)
    }
  }, [])
}

export function Layout({ children }: { children: ReactNode }) {
  const { index, status, error } = useSiteData()
  const [menu, setMenu] = useState({ open: false, path: '' })
  const { pathname } = useLocation()
  const mainRef = useRef<HTMLElement>(null)
  const firstRender = useRef(true)
  // The phone menu counts as open only on the page where it was opened, so it
  // closes by itself after any navigation (links, back and forward buttons).
  const menuOpen = menu.open && menu.path === pathname
  const setMenuOpen = (open: boolean) => setMenu({ open, path: pathname })

  // On page change: go to the top (unless the address has a #anchor) and move focus to the content.
  useEffect(() => {
    if (firstRender.current) {
      firstRender.current = false
      return
    }
    if (!window.location.hash) window.scrollTo(0, 0)
    mainRef.current?.focus({ preventScroll: true })
  }, [pathname])

  usePrintOpensFolds()

  return (
    <div className="site">
      <a className="skip-link" href="#main">
        Skip to content
      </a>
      <header className="site-header">
        <div className="flag-stripe" aria-hidden="true" />
        <div className="site-header-inner">
          <Link to="/" className="brand">
            <span className="brand-star" aria-hidden="true">
              ★
            </span>
            <span className="brand-text">
              <span className="brand-name">Senegal Country App</span>
              <span className="brand-sub">EC391 International Trade, Group 1</span>
            </span>
          </Link>
          <button
            type="button"
            className="menu-toggle"
            aria-expanded={menuOpen}
            aria-controls="site-nav"
            onClick={() => setMenuOpen(!menuOpen)}
          >
            <span className={`menu-icon${menuOpen ? ' is-open' : ''}`} aria-hidden="true" />
            {menuOpen ? 'Close' : 'Menu'}
          </button>
        </div>
      </header>

      <div className="site-body">
        <nav id="site-nav" className={`site-nav${menuOpen ? ' is-open' : ''}`} aria-label="Site">
          <ul>
            <li>
              <NavLink to="/" end>
                <span className="nav-num" aria-hidden="true" />
                Home
              </NavLink>
            </li>
            {SECTION_PAGES.map((p) => (
              <li key={p.key}>
                <NavLink to={p.path}>
                  <span className="nav-num">{p.num ?? ''}</span>
                  {p.navLabel}
                </NavLink>
              </li>
            ))}
            <li className="nav-gap">
              <NavLink to={METHODS_PATH}>
                <span className="nav-num" aria-hidden="true" />
                Methods
              </NavLink>
            </li>
            <li>
              <NavLink to={PROMPT_LOG_PATH}>
                <span className="nav-num" aria-hidden="true" />
                Prompt Log
              </NavLink>
            </li>
          </ul>
        </nav>

        <main id="main" ref={mainRef} tabIndex={-1} className="site-main">
          {index?.mode === 'mock' && (
            <div className="mock-banner" role="note">
              <strong>Preview build with mock charts.</strong> Charts marked MOCK use invented numbers. The real site is
              built with <code>npm run build</code>.
            </div>
          )}
          {status === 'error' && (
            <div className="site-error" role="alert">
              <strong>The site data did not load.</strong> {error} Try reloading the page.
            </div>
          )}
          {children}
          <footer className="site-footer">
            <p>
              Group 1, Senegal. EC391 International Trade, Professor Natalia Ramondo, Boston University, Fall 2026.
            </p>
            <p>
              Every chart on this site is drawn from a chart file that our code built from raw data.{' '}
              <Link to={METHODS_PATH}>Methods</Link> lists every source. <Link to={PROMPT_LOG_PATH}>Prompt Log</Link>{' '}
              shows how we used AI. <Link to={ALL_CHARTS_PATH}>All charts</Link> lists every chart file.
            </p>
            {import.meta.env.VITE_REPO_URL && (
              <p>
                <a href={import.meta.env.VITE_REPO_URL} target="_blank" rel="noopener noreferrer">
                  Code and data on GitHub
                </a>
              </p>
            )}
            {index?.generated && (
              <p className="build-stamp">Data files last copied into the site on {formatDate(index.generated.slice(0, 10))}.</p>
            )}
          </footer>
        </main>
      </div>
    </div>
  )
}
