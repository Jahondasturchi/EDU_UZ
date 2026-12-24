import { useState } from 'react'
import { Link } from 'react-router-dom'
import { ChevronRight, Search } from 'lucide-react'
import { api } from '../api.js'
import { Loader, Status, SubjectIcon } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { hueFor } from '../icons.js'
import { useApi } from '../useApi.js'

export default function Home() {
  const { lang, t } = useLang()
  const [query, setQuery] = useState('')
  const state = useApi((signal) => api.subjects(lang, signal), [lang])
  return (
    <>
      <section className="hero">
        <div>
          <h1>{t.heroTitle}</h1>
          <p>{t.heroText}</p>
        </div>
        <label className="search">
          <Search size={18} aria-hidden="true" />
          <input
            type="search"
            placeholder={t.search}
            aria-label={t.search}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
        </label>
      </section>
      <Loader state={state}>
        {(subjects) => {
          if (!subjects.length) return <Status message={t.noSubjects} />
          const shown = subjects.filter((s) =>
            s.name.toLowerCase().includes(query.trim().toLowerCase()),
          )
          if (!shown.length) return <Status message={t.empty} />
          return (
            <section>
              <h2 className="section-title">
                {t.subjects} <span>{shown.length}</span>
              </h2>
              <ul className="grid">
                {shown.map((s) => (
                  <li key={s.slug}>
                    <Link
                      to={`/fan/${s.slug}`}
                      className="card subject-card"
                      style={{ '--hue': hueFor(s.slug) }}
                    >
                      <SubjectIcon slug={s.slug} />
                      <span className="grow">
                        <strong>{s.name}</strong>
                        <small>
                          {s.grades.length > 1
                            ? t.grade(`${s.grades[0]}–${s.grades.at(-1)}`)
                            : t.grade(s.grades[0])}
                        </small>
                      </span>
                      <ChevronRight size={18} className="chev" aria-hidden="true" />
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          )
        }}
      </Loader>
    </>
  )
}
