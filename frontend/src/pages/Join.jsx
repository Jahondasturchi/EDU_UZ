import { useEffect, useState } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { Check, Clock, Timer, Trophy, X } from 'lucide-react'
import { live } from '../api.js'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { LIVE_TEXT, clock } from '../live/text.js'
import { useCountdown, usePoll } from '../live/usePoll.js'

const LETTERS = ['A', 'B', 'C', 'D']

function CodeForm({ t }) {
  const navigate = useNavigate()
  const [code, setCode] = useState('')
  return (
    <form
      className="join-card"
      onSubmit={(e) => {
        e.preventDefault()
        if (code.trim()) navigate(`/j/${code.trim().toUpperCase()}`)
      }}
    >
      <h1>{t.enterCode}</h1>
      <input
        className="join-input code"
        value={code}
        onChange={(e) => setCode(e.target.value.toUpperCase().slice(0, 6))}
        autoCapitalize="characters"
        autoComplete="off"
        autoFocus
        aria-label={t.enterCode}
      />
      <button type="submit" className="btn primary big" disabled={code.trim().length < 6}>
        {t.go}
      </button>
    </form>
  )
}

function NameForm({ info, t, onJoined }) {
  const [name, setName] = useState('')
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  async function submit(e) {
    e.preventDefault()
    setBusy(true)
    setError(null)
    try {
      onJoined((await live.join(info.code, name)).token)
    } catch (err) {
      setError(t.errors[err.code] ?? t.errors.other)
      setBusy(false)
    }
  }
  return (
    <form className="join-card" onSubmit={submit}>
      <p className="muted">
        {info.subject} · {info.grade}
      </p>
      <h1>{info.title}</h1>
      {info.status === 'finished' ? (
        <p className="live-error">{t.errors.finished}</p>
      ) : (
        <>
          <input
            className="join-input"
            value={name}
            onChange={(e) => setName(e.target.value)}
            maxLength={40}
            placeholder={t.yourName}
            aria-label={t.yourName}
            autoComplete="name"
            autoFocus
          />
          {error && <p className="live-error">{error}</p>}
          <button type="submit" className="btn primary big" disabled={busy || name.trim().length < 2}>
            {t.join}
          </button>
        </>
      )}
    </form>
  )
}

function Options({ question, chosen, reveal, disabled, onPick }) {
  return (
    <ul className="play-options">
      {question.options.map((option, i) => {
        let cls = chosen === i ? 'picked' : ''
        if (reveal != null) cls = i === reveal ? 'right' : chosen === i ? 'wrong' : ''
        return (
          <li key={i}>
            <button type="button" className={cls} disabled={disabled} onClick={() => onPick(i)}>
              <b>{LETTERS[i]}</b>
              <span>
                <Tex>{option}</Tex>
              </span>
            </button>
          </li>
        )
      })}
    </ul>
  )
}

/** Self-paced test: move freely between questions, change answers, then hand in. */
function TestPlay({ code, token, state, t, refresh }) {
  const [answers, setAnswers] = useState(state.answers)
  const [index, setIndex] = useState(0)
  const [confirm, setConfirm] = useState(false)
  const left = useCountdown(state.remaining)
  const total = state.total
  const missing = total - Object.keys(answers).length
  const pick = (choice) => {
    setAnswers((old) => ({ ...old, [index]: choice }))
    live.answer(code, token, index, choice).catch(refresh)
  }
  const handIn = () => live.done(code, token).then(refresh, refresh)
  return (
    <div className="play">
      <header className="play-head">
        <span>{t.questionOf(index + 1, total)}</span>
        <span className={left < 30 ? 'live-timer low' : 'live-timer'}>
          <Timer size={18} aria-hidden="true" /> {clock(left ?? 0)}
        </span>
      </header>
      <ol className="play-dots">
        {state.questions.map((_, i) => (
          <li key={i}>
            <button
              type="button"
              className={`${i === index ? 'current' : ''} ${answers[i] != null ? 'filled' : ''}`}
              onClick={() => setIndex(i)}
              aria-label={t.questionOf(i + 1, total)}
            >
              {i + 1}
            </button>
          </li>
        ))}
      </ol>
      <p className="play-question">
        <Tex>{state.questions[index].text}</Tex>
      </p>
      <Options question={state.questions[index]} chosen={answers[index]} onPick={pick} />
      {confirm ? (
        <div className="play-confirm">
          <p>{t.confirmSubmit(missing)}</p>
          <button type="button" className="btn" onClick={() => setConfirm(false)}>
            {t.back}
          </button>
          <button type="button" className="btn primary" onClick={handIn}>
            {t.yes}
          </button>
        </div>
      ) : (
        <div className="play-nav">
          {index + 1 < total ? (
            <button type="button" className="btn primary big" onClick={() => setIndex(index + 1)}>
              {t.next}
            </button>
          ) : (
            <span />
          )}
          <button
            type="button"
            className={index + 1 < total ? 'btn big' : 'btn primary big'}
            onClick={() => (missing > 0 ? setConfirm(true) : handIn())}
          >
            {t.submit}
          </button>
        </div>
      )}
    </div>
  )
}

/** Race: one question at a time against the clock; the answer is shown straight away. */
function RacePlay({ code, token, state, t, refresh }) {
  const first = state.questions.findIndex((_, i) => !(String(i) in state.answers))
  const [index, setIndex] = useState(first < 0 ? state.total : first)
  const [result, setResult] = useState(null) // {chosen, answer, right}
  const [score, setScore] = useState(state.score)
  const [left, setLeft] = useState(state.seconds)
  const question = state.questions[index]

  const send = (choice) => {
    if (result) return
    setResult({ chosen: choice, answer: null, right: null })
    live.answer(code, token, index, choice).then(
      (data) => {
        setResult({ chosen: choice, answer: data.answer, right: data.right })
        setScore(data.score)
      },
      () => refresh(),
    )
  }

  useEffect(() => {
    if (result || !question) return undefined
    setLeft(state.seconds)
    const started = Date.now()
    const id = setInterval(() => {
      const remaining = state.seconds - (Date.now() - started) / 1000
      setLeft(Math.max(0, Math.ceil(remaining)))
      if (remaining <= 0) {
        clearInterval(id)
        send(null)
      }
    }, 200)
    return () => clearInterval(id)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [index, Boolean(result)])

  if (!question) return null
  const next = () => {
    setResult(null)
    if (index + 1 >= state.total) refresh()
    setIndex(index + 1)
  }
  return (
    <div className="play">
      <header className="play-head">
        <span>{t.questionOf(index + 1, state.total)}</span>
        <span className="live-pill">{score}</span>
      </header>
      <div className="play-clock" aria-hidden="true">
        <i style={{ width: `${(left / state.seconds) * 100}%` }} />
      </div>
      <p className="play-question">
        <Tex>{question.text}</Tex>
      </p>
      <Options
        question={question}
        chosen={result?.chosen}
        reveal={result?.answer}
        disabled={Boolean(result)}
        onPick={send}
      />
      {result?.answer != null && (
        <div className={result.right ? 'play-verdict right' : 'play-verdict wrong'}>
          <strong>
            {result.right ? <Check size={20} aria-hidden="true" /> : <X size={20} aria-hidden="true" />}
            {result.right ? t.right : result.chosen == null ? t.timeUp : t.wrong}
          </strong>
          <button type="button" className="btn primary big" onClick={next} autoFocus>
            {index + 1 >= state.total ? t.results : t.next}
          </button>
        </div>
      )}
    </div>
  )
}

function Review({ state, t }) {
  const race = state.mode === 'race'
  return (
    <div className="play">
      <div className="play-result">
        <Trophy size={30} aria-hidden="true" />
        <p className="muted">
          {state.name} · {t.yourResult}
        </p>
        <strong>
          {state.correct} / {state.total}
        </strong>
        {race && (
          <span className="live-pill">
            {t.score}: {state.score}
          </span>
        )}
        <p>{state.status === 'finished' ? t.yourPlace(state.rank, state.players) : t.waitOthers}</p>
      </div>
      {state.top && (
        <>
          <h2>{t.top}</h2>
          <ol className="play-top">
            {state.top.map((p, i) => (
              <li key={i} className={p.name === state.name ? 'me' : ''}>
                <b>{i + 1}</b>
                <span>{p.name}</span>
                <em>{race ? p.score : `${p.correct} / ${state.total}`}</em>
              </li>
            ))}
          </ol>
        </>
      )}
      <h2>{t.mistakes}</h2>
      <ol className="play-review">
        {state.review.map((q, i) => {
          const right = q.chosen === q.answer
          return (
            <li key={i} className={right ? 'right' : 'wrong'}>
              <p>
                <b>{i + 1}.</b> <Tex>{q.text}</Tex>
              </p>
              {!right && (
                <p className="yours">
                  {t.yourAnswer}:{' '}
                  {q.chosen == null ? t.skipped : <Tex>{`${LETTERS[q.chosen]}) ${q.options[q.chosen]}`}</Tex>}
                </p>
              )}
              <p className="correct">
                {t.rightAnswer}: <Tex>{`${LETTERS[q.answer]}) ${q.options[q.answer]}`}</Tex>
              </p>
              {!right && q.explanation && (
                <p className="muted">
                  <Tex>{q.explanation}</Tex>
                </p>
              )}
            </li>
          )
        })}
      </ol>
    </div>
  )
}

function Play({ code, token, t, onGone }) {
  const { data: state, error, refresh } = usePoll((signal) => live.play(code, token, signal), 2500)
  useEffect(() => {
    if (error && (error.status === 403 || error.status === 404)) onGone()
  }, [error, onGone])
  if (!state) return null
  if (state.status === 'lobby') {
    return (
      <div className="join-card">
        <Clock size={34} aria-hidden="true" />
        <h1>{state.name}</h1>
        <p>{t.waitStart}</p>
        <span className="pulse" aria-hidden="true" />
      </div>
    )
  }
  if (state.done && state.review) return <Review state={state} t={t} />
  if (!state.questions) return null
  return state.mode === 'race' ? (
    <RacePlay code={code} token={token} state={state} t={t} refresh={refresh} />
  ) : (
    <TestPlay code={code} token={token} state={state} t={t} refresh={refresh} />
  )
}

function Room({ code }) {
  const { lang, setLang } = useLang()
  const key = `live-player-${code}`
  const [token, setToken] = useState(() => localStorage.getItem(key))
  const [info, setInfo] = useState(null)
  const [missing, setMissing] = useState(false)
  const [gone, setGone] = useState(false)
  useEffect(() => {
    const controller = new AbortController()
    live.info(code, controller.signal).then(
      (data) => {
        setInfo(data)
        if (data.language !== lang) setLang(data.language) // pupils get the language of the class
      },
      (err) => err.name !== 'AbortError' && setMissing(true),
    )
    return () => controller.abort()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [code])
  const t = LIVE_TEXT[lang]
  if (missing) {
    return (
      <div className="join-card">
        <p className="live-error">{t.notFound}</p>
        <CodeForm t={t} />
      </div>
    )
  }
  if (!info) return null
  if (!token) {
    return (
      <>
        {gone && <p className="live-error center">{t.removed}</p>}
        <NameForm
          info={info}
          t={t}
          onJoined={(value) => {
            localStorage.setItem(key, value)
            setGone(false)
            setToken(value)
          }}
        />
      </>
    )
  }
  return (
    <Play
      code={code}
      token={token}
      t={t}
      onGone={() => {
        localStorage.removeItem(key)
        setGone(true)
        setToken(null)
      }}
    />
  )
}

export default function Join() {
  const { code } = useParams()
  const { lang } = useLang()
  return (
    <section className="join">
      {code ? <Room key={code} code={code.toUpperCase()} /> : <CodeForm t={LIVE_TEXT[lang]} />}
    </section>
  )
}
