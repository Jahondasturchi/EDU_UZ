import { useState } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../api.js'
import { Loader, Status, hueFor } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useApi } from '../useApi.js'

export default function Home() {
  const { lang, t } = useLang()
  const [query, setQuery] = useState('')
  const state = useApi((signal) => api.subjects(lang, signal), [lang])
  return (
    <section>
      <div className="page-head">
        <div>
          <h1>{t.chooseSubject}</h1>
          <p className="muted">{t.chooseSubjectHint}</p>
        </div>
        <input
          type="search"
          className="search"
          placeholder={t.search}
          aria-label={t.search}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
      </div>
      <Loader state={state}>
        {(subjects) => {
          if (!subjects.length) return <Status message={t.noSubjects} />
          const shown = subjects.filter((s) =>
            s.name.toLowerCase().includes(query.trim().toLowerCase()),
          )
          if (!shown.length) return <Status message={t.empty} />
          return (
            <ul className="grid">
              {shown.map((s) => (
                <li key={s.slug}>
                  <Link
                    to={`/fan/${s.slug}`}
                    className="card subject-card"
                    style={{ '--hue': hueFor(s.slug) }}
                  >
                    <span className="letter" aria-hidden="true">
                      {s.name[0]}
                    </span>
                    <span>
                      <strong>{s.name}</strong>
                      <small>
                        {s.grades.length > 1
                          ? `${t.grade(`${s.grades[0]}–${s.grades.at(-1)}`)}`
                          : t.grade(s.grades[0])}
                      </small>
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          )
        }}
      </Loader>
    </section>
  )
}
