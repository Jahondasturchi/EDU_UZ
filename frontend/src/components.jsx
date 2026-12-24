import katex from 'katex'
import { createElement, Fragment, useMemo } from 'react'
import { Link } from 'react-router-dom'
import { ChevronRight } from 'lucide-react'
import { useLang } from './i18n.jsx'
import { hueFor, iconFor } from './icons.js'

export function Status({ message, children }) {
  return (
    <div className="status">
      <p>{message}</p>
      {children}
    </div>
  )
}

/** Shows loading and error states; renders children once data is there. */
export function Loader({ state, children }) {
  const { t } = useLang()
  if (state.error) {
    return <Status message={state.error.status === 404 ? t.notFound : t.loadError} />
  }
  if (!state.data) return <Status message={t.loading} />
  return children(state.data)
}

export function Crumbs({ items }) {
  return (
    <nav className="crumbs no-print" aria-label="breadcrumb">
      {items.map((item, i) =>
        item.to ? (
          <Fragment key={i}>
            <Link to={item.to}>{item.label}</Link>
            <ChevronRight size={14} aria-hidden="true" />
          </Fragment>
        ) : (
          <span key={i} aria-current="page">
            {item.label}
          </span>
        ),
      )}
    </nav>
  )
}

export function SubjectIcon({ slug, size = 24 }) {
  return (
    <span className="subject-icon" style={{ '--hue': hueFor(slug) }} aria-hidden="true">
      {createElement(iconFor(slug), { size, strokeWidth: 1.8 })}
    </span>
  )
}

/** Text with LaTeX between single dollar signs, e.g. "Kuch: $F = ma$". */
export function Tex({ children }) {
  const parts = useMemo(
    () =>
      String(children ?? '')
        .split(/(\$[^$]+\$)/g)
        .map((part) =>
          part.length > 2 && part.startsWith('$') && part.endsWith('$')
            ? { html: katex.renderToString(part.slice(1, -1), { throwOnError: false }) }
            : { text: part },
        ),
    [children],
  )
  return parts.map((part, i) =>
    part.html ? (
      <span key={i} dangerouslySetInnerHTML={{ __html: part.html }} />
    ) : (
      <Fragment key={i}>{part.text}</Fragment>
    ),
  )
}
