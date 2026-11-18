// MathML elements for JSX. React renders them in the MathML namespace, and
// every current browser draws them, but @types/react 19 does not list them
// yet. Only the elements the Methods page uses are declared here.

import type { DetailedHTMLProps, HTMLAttributes } from 'react'

type MathMLProps = DetailedHTMLProps<HTMLAttributes<HTMLElement>, HTMLElement> & {
  display?: 'block' | 'inline'
  displaystyle?: 'true' | 'false'
  mathvariant?: 'normal'
  form?: 'prefix' | 'infix' | 'postfix'
  stretchy?: 'true' | 'false'
}

declare module 'react' {
  namespace JSX {
    interface IntrinsicElements {
      math: MathMLProps
      mrow: MathMLProps
      mi: MathMLProps
      mn: MathMLProps
      mo: MathMLProps
      mtext: MathMLProps
      mspace: MathMLProps & { width?: string }
      mfrac: MathMLProps
      msqrt: MathMLProps
      msub: MathMLProps
      msup: MathMLProps
      msubsup: MathMLProps
      munder: MathMLProps
    }
  }
}
