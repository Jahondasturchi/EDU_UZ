import { useEffect, useState } from 'react'
import { api } from '../api.js'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import Handout from './Handout.jsx'
import { Sheet, SheetBar } from './Sheet.jsx'

/** One-page summary of the lesson built from its slides, for pupils' notebooks. */
function Notes({ slides, title, heading }) {
  const { t } = useLang()
  const parts = slides.filter((s) => !['title', 'question'].includes(s.kind))
  return (
    <>
      <SheetBar />
      <Sheet heading={heading} title={`${t.notesTitle}: ${title}`} subtitle={t.notesHint} fields={false}>
        <div className="notes">
          {parts.map((slide, i) => (
            <section key={i} className={`note note-${slide.kind}`} style={{ '--hue': (205 + i * 47) % 360 }}>
              <h3>
                <Tex>{slide.title}</Tex>
              </h3>
              {slide.formula && (
                <p className="note-formula">
                  <Tex>{slide.formula}</Tex>
                </p>
              )}
              <ul>
                {slide.points.map((point, k) => (
                  <li key={k}>
                    <Tex>{point}</Tex>
                  </li>
                ))}
              </ul>
            </section>
          ))}
        </div>
      </Sheet>
    </>
  )
}

/** Exit tickets: three quick questions per pupil, four tickets on a page. */
function ExitTickets({ lesson, heading }) {
  const { t } = useLang()
  const [questions, setQuestions] = useState(null)
  useEffect(() => {
    const controller = new AbortController()
    api.test(lesson.id, { count: 3, scope: 'lesson' }, controller.signal).then(
      (data) => setQuestions(data.questions),
      () => {},
    )
    return () => controller.abort()
  }, [lesson.id])
  if (!questions) return null
  return (
    <>
      <SheetBar />
      <article className="sheet tickets">
        {[0, 1, 2, 3].map((n) => (
          <section key={n} className="ticket">
            <header>
              <small>{heading}</small>
              <strong>{t.exitTitle}</strong>
              <span>{t.nameLine}: ____________________</span>
            </header>
            <ol>
              {questions.map((q) => (
                <li key={q.id}>
                  <Tex>{q.text}</Tex>
                  <span className="ticket-options">
                    {q.options.map((option, i) => (
                      <span key={i}>
                        <b>{'ABCD'[i]})</b> <Tex>{option}</Tex>
                      </span>
                    ))}
                  </span>
                </li>
              ))}
            </ol>
            <p>
              {t.exitFeel} <span className="faces">😀 🙂 😐 🙁</span>
            </p>
            <p>{t.exitQuestion} ______________________________</p>
          </section>
        ))}
      </article>
    </>
  )
}

/** Everything printable for pupils: the worksheet, a summary sheet and exit tickets. */
export default function Handouts({ lesson, material, heading }) {
  const { t } = useLang()
  const [view, setView] = useState('work')
  return (
    <>
      <div className="seg no-print" role="tablist">
        {['work', 'notes', 'exit'].map((key) => (
          <button
            key={key}
            type="button"
            role="tab"
            aria-selected={view === key}
            className={view === key ? 'active' : ''}
            onClick={() => setView(key)}
          >
            {t.sheetTabs[key]}
          </button>
        ))}
      </div>
      {view === 'work' && <Handout blocks={material.worksheet} title={lesson.title} heading={heading} />}
      {view === 'notes' && <Notes slides={material.slides} title={lesson.title} heading={heading} />}
      {view === 'exit' && <ExitTickets lesson={lesson} heading={heading} />}
    </>
  )
}
