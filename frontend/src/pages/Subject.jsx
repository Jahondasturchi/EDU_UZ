import { Link, useParams } from 'react-router-dom'
import { api } from '../api.js'
import { Crumbs, Loader, Status, SubjectIcon } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { hueFor } from '../icons.js'
import { useApi } from '../useApi.js'

export default function Subject() {
  const { slug } = useParams()
  const { lang, t } = useLang()
  const state = useApi((signal) => api.subjects(lang, signal), [lang])
  return (
    <Loader state={state}>
      {(subjects) => {
        const subject = subjects.find((s) => s.slug === slug)
        if (!subject) {
          return (
            <section>
              <Crumbs items={[{ label: t.home, to: '/' }, { label: slug }]} />
              <Status message={t.noSubjects} />
            </section>
          )
        }
        return (
          <section style={{ '--hue': hueFor(slug) }}>
            <Crumbs items={[{ label: t.home, to: '/' }, { label: subject.name }]} />
            <div className="page-title">
              <SubjectIcon slug={slug} size={30} />
              <div>
                <h1>{subject.name}</h1>
                <p className="muted">{t.chooseGrade}</p>
              </div>
            </div>
            <ul className="grid grade-grid">
              {subject.grades.map((grade) => (
                <li key={grade}>
                  <Link to={`/fan/${slug}/${grade}`} className="card grade-card">
                    <span className="grade-number">{grade}</span>
                    <span>{t.gradeWord}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </section>
        )
      }}
    </Loader>
  )
}
