import { useState } from 'react'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { Sheet, SheetBar, Toggle } from './Sheet.jsx'

export default function Handout({ tasks, title, heading }) {
  const { t } = useLang()
  const [answers, setAnswers] = useState(false)
  return (
    <>
      <SheetBar>
        <Toggle checked={answers} onChange={setAnswers}>
          {t.withAnswers}
        </Toggle>
      </SheetBar>
      <Sheet heading={heading} title={title} subtitle={t.worksheet}>
        <ol className="tasks">
          {tasks.map((item, i) => (
            <li key={i}>
              <p>
                <Tex>{item.task}</Tex>
              </p>
              {answers ? (
                <p className="task-answer">
                  <strong>{t.answer}:</strong> <Tex>{item.answer}</Tex>
                </p>
              ) : (
                <div className="work-space" aria-hidden="true" />
              )}
            </li>
          ))}
        </ol>
      </Sheet>
    </>
  )
}
