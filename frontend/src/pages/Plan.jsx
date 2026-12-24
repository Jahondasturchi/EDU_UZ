import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { ChevronRight } from 'lucide-react'
import { api } from '../api.js'
import { Crumbs, Loader, Status, SubjectIcon } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { hueFor } from '../icons.js'
import { useApi } from '../useApi.js'

function Topics({ planId }) {
  const { t } = useLang()
  const state = useApi((signal) => api.plan(planId, signal), [planId])
  return (
    <Loader state={state}>
      {(plan) =>
        plan.sections.map((section) => (
          <div key={section.id} className="section">
            {section.title && (
              <h2>
                {section.title} <span>{t.lessons(section.lessons.length)}</span>
              </h2>
            )}
            <ol className="topics">
              {section.lessons.map((lesson) => (
                <li key={lesson.id}>
                  <Link to={`/dars/${lesson.id}`} className={lesson.is_assessment ? 'exam' : ''}>
                    <span className="num">{lesson.number}</span>
                    <span className="title">{lesson.title}</span>
                    {lesson.is_assessment && <span className="badge warn">{t.assessment}</span>}
                    {lesson.has_material && <span className="badge">{t.ready}</span>}
                    <ChevronRight size={16} className="chev" aria-hidden="true" />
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
          <section style={{ '--hue': hueFor(slug) }}>
            <Crumbs
              items={[
                { label: t.home, to: '/' },
                { label: subject.name, to: `/fan/${slug}` },
                { label: t.grade(grade) },
              ]}
            />
            <div className="page-title">
              <SubjectIcon slug={slug} size={30} />
              <div>
                <h1>
                  {subject.name}, {t.grade(grade)}
                </h1>
                {current && (
                  <p className="muted">
                    {t.topics} · {t.lessons(current.lesson_count)}
                  </p>
                )}
              </div>
            </div>
            {!current ? (
              <Status message={t.noSubjects} />
            ) : (
              <>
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
