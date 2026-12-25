import { useState } from 'react'
import { RefreshCw } from 'lucide-react'
import { api } from '../api.js'
import { Status, Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { Sheet, SheetBar, Toggle } from './Sheet.jsx'

const LETTERS = ['A', 'B', 'C', 'D']

export default function TestBuilder({ lesson, counts, heading }) {
  const { t } = useLang()
  const [scope, setScope] = useState(counts.lesson ? 'lesson' : 'upto')
  const [count, setCount] = useState(10)
  const [test, setTest] = useState(null)
  const [busy, setBusy] = useState(false)
  const [failed, setFailed] = useState(false)
  const [answers, setAnswers] = useState(false)
  const available = counts[scope]

  async function build() {
    setBusy(true)
    setFailed(false)
    try {
      setTest(await api.test(lesson.id, { count: Math.min(count, available), scope }))
    } catch {
      setFailed(true)
    } finally {
      setBusy(false)
    }
  }

  return (
    <>
      <div className="test-setup no-print">
        <fieldset>
          <legend>{t.testScope}</legend>
          {[
            ['lesson', t.scopeLesson],
            ['upto', t.scopeUpto],
          ].map(([value, label]) => (
            <label key={value} className={scope === value ? 'chip active' : 'chip'}>
              <input
                type="radio"
                name="scope"
                value={value}
                checked={scope === value}
                onChange={() => {
                  setScope(value)
                  setTest(null)
                }}
              />
              {label} <span>{counts[value]}</span>
            </label>
          ))}
        </fieldset>
        <label className="field">
          {t.testCount}
          <input
            type="number"
            min="1"
            max={Math.max(available, 1)}
            value={Math.min(count, Math.max(available, 1))}
            onChange={(e) => setCount(Math.max(1, Number(e.target.value) || 1))}
          />
          {available > 0 && <small className="field-hint">{t.maxCount(available)}</small>}
        </label>
        <button type="button" className="btn primary" onClick={build} disabled={!available || busy}>
          <RefreshCw size={18} aria-hidden="true" /> {test ? t.newVariant : t.buildTest}
        </button>
        {!available && <p className="muted">{t.noQuestions}</p>}
        {available > 0 && count > available && <p className="limit-note">{t.limited(available)}</p>}
      </div>

      {failed && <Status message={t.loadError} />}
      {test && test.questions.length > 0 && (
        <>
          <SheetBar>
            <Toggle checked={answers} onChange={setAnswers}>
              {t.answerKey}
            </Toggle>
          </SheetBar>
          <Sheet
            heading={heading}
            title={`${t.testTitle}: ${scope === 'lesson' ? lesson.title : t.scopeUpto}`}
          >
            <ol className="test-questions">
              {test.questions.map((q) => (
                <li key={q.id}>
                  <p>
                    <Tex>{q.text}</Tex>
                  </p>
                  <ul>
                    {q.options.map((option, i) => (
                      <li key={i}>
                        <b>{LETTERS[i]})</b> <Tex>{option}</Tex>
                      </li>
                    ))}
                  </ul>
                </li>
              ))}
            </ol>
            {answers && (
              <section className="answer-key">
                <h3>{t.answerKey}</h3>
                <ol>
                  {test.questions.map((q) => (
                    <li key={q.id}>
                      <b>{LETTERS[q.answer]}</b>
                      {q.explanation && (
                        <>
                          {' — '}
                          <Tex>{q.explanation}</Tex>
                        </>
                      )}
                    </li>
                  ))}
                </ol>
              </section>
            )}
          </Sheet>
        </>
      )}
    </>
  )
}
