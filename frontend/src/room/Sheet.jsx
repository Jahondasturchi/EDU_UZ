import { Printer } from 'lucide-react'
import { useLang } from '../i18n.jsx'

/** Toolbar above a printable sheet. */
export function SheetBar({ children }) {
  const { t } = useLang()
  return (
    <div className="sheet-bar no-print">
      {children}
      <button type="button" className="btn primary" onClick={() => window.print()}>
        <Printer size={18} aria-hidden="true" /> {t.print}
      </button>
    </div>
  )
}

/** A4-like page: looks like paper on screen and prints without the site chrome. */
export function Sheet({ heading, title, subtitle, fields = true, children }) {
  const { t } = useLang()
  return (
    <article className="sheet">
      <header>
        <small>{heading}</small>
        <h2>{title}</h2>
        {subtitle && <p>{subtitle}</p>}
        {fields && (
          <div className="sheet-fields">
            <span>{t.nameLine}: </span>
            <span>{t.classLine}: </span>
            <span>{t.dateLine}: </span>
          </div>
        )}
      </header>
      {children}
    </article>
  )
}

export function Toggle({ checked, onChange, children }) {
  return (
    <label className="toggle">
      <input type="checkbox" checked={checked} onChange={(e) => onChange(e.target.checked)} />
      {children}
    </label>
  )
}
