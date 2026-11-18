// Small helpers for writing the Methods page formulas in MathML, which current
// browsers draw natively. Every formula sits under its plain-words version,
// so the page still reads well where MathML is not supported.

import { Fragment, type ReactNode } from 'react'

const NUMBER = /^[0-9]+(?:\.[0-9]+)?$/

/** One token: a number, a word or a symbol. Words draw upright, single letters in italics. */
export function T({ t }: { t: string }) {
  if (NUMBER.test(t)) return <mn>{t}</mn>
  if (/\s/.test(t)) return <mtext>{t}</mtext>
  return <mi>{t}</mi>
}

/** A comma list for a subscript: "c,k,t" draws as c, k, t. */
function List({ s }: { s: string }) {
  const parts = s.split(',').map((p) => p.trim())
  if (parts.length === 1) return <T t={parts[0]} />
  return (
    <mrow>
      {parts.map((p, i) => (
        <Fragment key={i}>
          {i > 0 && <mo>,</mo>}
          <T t={p} />
        </Fragment>
      ))}
    </mrow>
  )
}

/** A symbol with an optional subscript list (s) and superscript (p). */
export function V({ b, s, p }: { b: string; s?: string; p?: string }) {
  if (s && p) {
    return (
      <msubsup>
        <T t={b} />
        <List s={s} />
        <T t={p} />
      </msubsup>
    )
  }
  if (s) {
    return (
      <msub>
        <T t={b} />
        <List s={s} />
      </msub>
    )
  }
  if (p) {
    return (
      <msup>
        <T t={b} />
        <T t={p} />
      </msup>
    )
  }
  return <T t={b} />
}

/** An operator such as =, +, ×, ≤. */
export function O({ o }: { o: string }) {
  return <mo>{o}</mo>
}

/** A fraction. `full` keeps fractions nested inside it at full size. */
export function Frac({ n, d, full }: { n: ReactNode; d: ReactNode; full?: boolean }) {
  const style = full ? 'true' : undefined
  return (
    <mfrac>
      <mrow displaystyle={style}>{n}</mrow>
      <mrow displaystyle={style}>{d}</mrow>
    </mfrac>
  )
}

export function Paren({ children }: { children: ReactNode }) {
  return (
    <mrow>
      <mo>(</mo>
      {children}
      <mo>)</mo>
    </mrow>
  )
}

/**
 * A named function (ln, exp, arcsin) applied to its argument. A thin space
 * separates the name from an argument without brackets ("ln GDP").
 */
export function Fn({ name, children, bracketed }: { name: string; children: ReactNode; bracketed?: boolean }) {
  return (
    <mrow>
      <mi>{name}</mi>
      <mo>{'⁡'}</mo>
      {!bracketed && <mspace width="0.17em" />}
      {children}
    </mrow>
  )
}

/** A sum with its index under the sign. */
export function Sum({ under, children }: { under: ReactNode; children: ReactNode }) {
  return (
    <mrow>
      <munder>
        <mo>∑</mo>
        <mrow>{under}</mrow>
      </munder>
      {children}
    </mrow>
  )
}

/** Space between two parts of one formula line. */
export function Gap() {
  return <mspace width="1.2em" />
}

/**
 * A boxed display formula. Each item of `lines` is one line. Lines after the
 * first are indented, for an equation that continues.
 */
export function Formula({ lines, label }: { lines: ReactNode[]; label?: string }) {
  return (
    <div className="formula" data-formula={label}>
      {lines.map((line, i) => (
        <math key={i} display="block" className={i > 0 ? 'formula-cont' : undefined}>
          {line}
        </math>
      ))}
    </div>
  )
}

/** A formula inside a sentence. */
export function M({ children }: { children: ReactNode }) {
  return <math>{children}</math>
}
