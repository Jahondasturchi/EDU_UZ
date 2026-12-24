import { Link, useParams } from 'react-router-dom'
import { api } from '../api.js'
import { Crumbs, Loader } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useApi } from '../useApi.js'

export default function Lesson() {
  const { id } = useParams()
  const { t } = useLang()
  const state = useApi((signal) => api.lesson(id, signal), [id])
  return (
    <Loader state={state}>
      {(lesson) => {
        const { plan } = lesson
        return (
          <section>
            <Crumbs
              items={[
                { label: t.home, to: '/' },
                { label: plan.subject.name, to: `/fan/${plan.subject.slug}` },
                { label: t.grade(plan.grade), to: `/fan/${plan.subject.slug}/${plan.grade}` },
                { label: t.lessonNo(lesson.number) },
              ]}
            />
            <p className="muted">
              {t.lessonNo(lesson.number)}
              {lesson.section && ` · ${lesson.section}`}
              {plan.variant && ` · ${plan.variant}`}
            </p>
            <h1>{lesson.title}</h1>

            <h2 className="room-title">{t.room}</h2>
            <ul className="grid tool-grid">
              {t.tools.map(([name, hint]) => (
                <li key={name}>
                  <div className="card tool-card">
                    <strong>{name}</strong>
                    <span>{hint}</span>
                    <span className="badge">{t.soon}</span>
                  </div>
                </li>
              ))}
            </ul>

            <nav className="pager">
              {lesson.previous ? (
                <Link to={`/dars/${lesson.previous.id}`}>
                  <small>← {t.previous}</small>
                  <span>{lesson.previous.title}</span>
                </Link>
              ) : (
                <span />
              )}
              {lesson.next && (
                <Link to={`/dars/${lesson.next.id}`} className="next">
                  <small>{t.next} →</small>
                  <span>{lesson.next.title}</span>
                </Link>
              )}
            </nav>
          </section>
        )
      }}
    </Loader>
  )
}
