import { Link } from 'react-router-dom'
import { useLang } from './i18n.jsx'

export function Status({ message }) {
  return <p className="status">{message}</p>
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
    <nav className="crumbs" aria-label="breadcrumb">
      {items.map((item, i) =>
        item.to ? (
          <span key={i}>
            <Link to={item.to}>{item.label}</Link>
            <span aria-hidden="true"> / </span>
          </span>
        ) : (
          <span key={i} aria-current="page">
            {item.label}
          </span>
        ),
      )}
    </nav>
  )
}

const HUES = [172, 199, 221, 262, 291, 330, 12, 32, 84, 142]

/** A stable colour per subject so cards are easy to recognise. */
export function hueFor(slug) {
  let sum = 0
  for (const ch of slug) sum = (sum * 31 + ch.charCodeAt(0)) % 997
  return HUES[sum % HUES.length]
}
