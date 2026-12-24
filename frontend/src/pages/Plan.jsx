import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api } from '../api.js'
import { Crumbs, Loader, Status } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useApi } from '../useApi.js'

function Topics({ planId }) {
  const { t } = useLang()
  const state = useApi((signal) => api.plan(planId, signal), [planId])
  return (
    <Loader state={state}>
      {(plan) =>
        plan.sections.map((section) => (
          <div key={section.id} className="section">
            {section.title && <h2>{section.title}</h2>}
            <ol className="topics">
              {section.lessons.map((lesson) => (
                <li key={lesson.id}>
                  <Link to={`/dars/${lesson.id}`} className={lesson.is_assessment ? 'exam' : ''}>
                    <span className="num">{lesson.number}</span>
                    <span className="title">{lesson.title}</span>
                    {lesson.is_assessment && <span className="badge">{t.assessment}</span>}
                  </Link>
                </li>
              ))}
            </ol>
          </div>
        ))
      }
    </Loader>
  )
}

export default function Plan() {
  const { slug, grade } = useParams()
  const { lang, t } = useLang()
  const [chosen, setChosen] = useState(null)
  const state = useApi((signal) => api.plans(slug, grade, lang, signal), [slug, grade, lang])
  return (
    <Loader state={state}>
      {({ subject, plans }) => {
        const current = plans.find((p) => p.id === chosen) ?? plans[0]
        return (
          <section>
            <Crumbs
              items={[
                { label: t.home, to: '/' },
                { label: subject.name, to: `/fan/${slug}` },
                { label: t.grade(grade) },
              ]}
            />
            <h1>
              {subject.name}, {t.grade(grade)}
            </h1>
            {!current ? (
              <Status message={t.noSubjects} />
            ) : (
              <>
                <p className="muted">
                  {t.topics} · {t.lessons(current.lesson_count)}
                </p>
                {plans.length > 1 && (
                  <div className="tabs" role="tablist" aria-label={t.direction}>
                    {plans.map((p) => (
                      <button
                        key={p.id}
                        type="button"
                        role="tab"
                        aria-selected={p.id === current.id}
                        className={p.id === current.id ? 'active' : ''}
                        onClick={() => setChosen(p.id)}
                      >
                        {p.variant || subject.name}
                      </button>
                    ))}
                  </div>
                )}
                <Topics planId={current.id} />
              </>
            )}
          </section>
        )
      }}
    </Loader>
  )
}
