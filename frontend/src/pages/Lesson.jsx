import { Link, useParams, useSearchParams } from 'react-router-dom'
import {
  ArrowLeft, ArrowRight, ClipboardCheck, FileText, Gamepad2, PencilLine, Presentation,
} from 'lucide-react'
import { api } from '../api.js'
import { Crumbs, Loader, Status, SubjectIcon } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { hueFor } from '../icons.js'
import LiveHost from '../live/LiveHost.jsx'
import Game from '../room/Game.jsx'
import Handout from '../room/Handout.jsx'
import SlideDeck from '../room/SlideDeck.jsx'
import TestBuilder from '../room/TestBuilder.jsx'
import Whiteboard from '../room/Whiteboard.jsx'
import { useApi } from '../useApi.js'

const TABS = [
  ['slides', Presentation],
  ['handout', FileText],
  ['game', Gamepad2],
  ['test', ClipboardCheck],
  ['board', PencilLine],
]

function Room({ lesson }) {
  const { t } = useLang()
  const [params, setParams] = useSearchParams()
  const tab = TABS.some(([key]) => key === params.get('tab')) ? params.get('tab') : 'slides'
  const state = useApi((signal) => api.material(lesson.id, signal), [lesson.id])
  const heading = `${lesson.plan.subject.name} · ${t.grade(lesson.plan.grade)}`
  return (
    <div className="room">
      <div className="room-tabs no-print" role="tablist">
        {TABS.map(([key, Icon]) => (
          <button
            key={key}
            type="button"
            role="tab"
            aria-selected={tab === key}
            className={tab === key ? 'active' : ''}
            onClick={() => setParams({ tab: key }, { replace: true })}
          >
            <Icon size={18} aria-hidden="true" />
            {t.tabs[key]}
          </button>
        ))}
      </div>
      {tab === 'board' ? (
        <Whiteboard />
      ) : (
        <Loader state={state}>
          {(material) => {
            if (tab === 'test') {
              return (
                <>
                  <LiveHost lesson={lesson} counts={material.question_count} mode="test" />
                  <TestBuilder lesson={lesson} counts={material.question_count} heading={heading} />
                </>
              )
            }
            const race = tab === 'game' && (
              <LiveHost lesson={lesson} counts={material.question_count} mode="race" />
            )
            if (!material.ready) {
              return (
                <>
                  {race}
                  <Status message={t.notReady}>
                    <p className="muted">{t.notReadyHint}</p>
                  </Status>
                </>
              )
            }
            const sample = material.source === 'demo' && (
              <p className="sample-note no-print">{t.sample}</p>
            )
            return (
              <>
                {race}
                {sample}
                {tab === 'slides' && <SlideDeck slides={material.slides} />}
                {tab === 'handout' && (
                  <Handout blocks={material.worksheet} title={lesson.title} heading={heading} />
                )}
                {tab === 'game' && (
                  <Game cards={material.cards} terms={material.terms} title={lesson.title} heading={heading} />
                )}
              </>
            )
          }}
        </Loader>
      )}
    </div>
  )
}

export default function Lesson() {
  const { id } = useParams()
  const { t } = useLang()
  const state = useApi((signal) => api.lesson(id, signal), [id])
  return (
    <Loader state={state}>
      {(lesson) => {
        const { plan } = lesson
        return (
          <section style={{ '--hue': hueFor(plan.subject.slug) }}>
            <Crumbs
              items={[
                { label: t.home, to: '/' },
                { label: plan.subject.name, to: `/fan/${plan.subject.slug}` },
                { label: t.grade(plan.grade), to: `/fan/${plan.subject.slug}/${plan.grade}` },
                { label: t.lessonNo(lesson.number) },
              ]}
            />
            <header className="lesson-head no-print">
              <SubjectIcon slug={plan.subject.slug} size={30} />
              <div>
              <p className="muted">
                {t.lessonNo(lesson.number)}
                {lesson.section && ` · ${lesson.section}`}
                {plan.variant && ` · ${plan.variant}`}
                {lesson.is_assessment && <span className="badge warn">{t.assessment}</span>}
              </p>
              <h1>{lesson.title}</h1>
              </div>
            </header>

            {/* Keyed so that tool state (current slide, drawn test) resets per lesson. */}
            <Room key={lesson.id} lesson={lesson} />

            <nav className="pager no-print">
              {lesson.previous ? (
                <Link to={`/dars/${lesson.previous.id}`}>
                  <small>
                    <ArrowLeft size={14} aria-hidden="true" /> {t.previous}
                  </small>
                  <span>{lesson.previous.title}</span>
                </Link>
              ) : (
                <span />
              )}
              {lesson.next && (
                <Link to={`/dars/${lesson.next.id}`} className="next">
                  <small>
                    {t.next} <ArrowRight size={14} aria-hidden="true" />
                  </small>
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
