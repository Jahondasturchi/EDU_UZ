import { useEffect, useState } from 'react'
import QRCode from 'qrcode'
import { Check, Flag, Maximize, Minimize, Play, Plus, QrCode, Timer, Trophy, Users, X } from 'lucide-react'
import { live } from '../api.js'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useFullscreen } from '../room/useFullscreen.js'
import { LIVE_TEXT, clock } from './text.js'
import { useCountdown, usePoll } from './usePoll.js'

const LETTERS = ['A', 'B', 'C', 'D']
const LOCAL = ['localhost', '127.0.0.1', '[::1]']

function useStored(key) {
  const [value, setValue] = useState(() => {
    try {
      return JSON.parse(sessionStorage.getItem(key))
    } catch {
      return null
    }
  })
  const store = (next) => {
    if (next) sessionStorage.setItem(key, JSON.stringify(next))
    else sessionStorage.removeItem(key)
    setValue(next)
  }
  return [value, store]
}

function Setup({ lesson, counts, mode, onCreated }) {
  const { lang } = useLang()
  const t = LIVE_TEXT[lang]
  const race = mode === 'race'
  const [scope, setScope] = useState(counts.lesson ? 'lesson' : 'upto')
  const [count, setCount] = useState(10)
  const [time, setTime] = useState(race ? 20 : 10)
  const [busy, setBusy] = useState(false)
  const [failed, setFailed] = useState(false)
  const available = counts[scope]

  async function open() {
    setBusy(true)
    setFailed(false)
    try {
      const body = { lesson: lesson.id, mode, scope, count: Math.min(count, available) }
      onCreated(await live.create(race ? { ...body, seconds: time } : { ...body, minutes: time }))
    } catch {
      setFailed(true)
      setBusy(false)
    }
  }

  return (
    <div className="live-setup">
      <div className="live-setup-head">
        <span className="live-icon">
          <QrCode size={22} aria-hidden="true" />
        </span>
        <div>
          <h2>{race ? t.onlineRace : t.onlineTest}</h2>
          <p className="muted">{race ? t.raceHint : t.testHint}</p>
        </div>
      </div>
      <div className="test-setup flat">
        <fieldset>
          <legend>{t.scope}</legend>
          {[
            ['lesson', t.scopeLesson],
            ['upto', t.scopeUpto],
          ].map(([value, label]) => (
            <label key={value} className={scope === value ? 'chip active' : 'chip'}>
              <input
                type="radio"
                name={`live-scope-${mode}`}
                checked={scope === value}
                onChange={() => setScope(value)}
              />
              {label} <span>{counts[value]}</span>
            </label>
          ))}
        </fieldset>
        <label className="field">
          {t.count}
          <input
            type="number"
            min="1"
            max={Math.max(1, Math.min(40, available))}
            value={Math.min(count, Math.max(available, 1))}
            onChange={(e) => setCount(Math.max(1, Math.min(40, Number(e.target.value) || 1)))}
          />
          {available > 0 && <small className="field-hint">{t.maxCount(Math.min(40, available))}</small>}
        </label>
        <label className="field">
          {race ? t.perQuestion : t.minutes}
          <input
            type="number"
            min={race ? 5 : 1}
            max={race ? 120 : 90}
            value={time}
            onChange={(e) => setTime(Math.max(1, Number(e.target.value) || 1))}
          />
        </label>
        <button type="button" className="btn primary" onClick={open} disabled={!available || busy}>
          <QrCode size={18} aria-hidden="true" /> {t.open}
        </button>
        {!available && <p className="muted">{t.noQuestions}</p>}
        {failed && <p className="live-error">{t.createError}</p>}
      </div>
    </div>
  )
}

function Lobby({ state, url, t, onStart, onKick }) {
  const [qr, setQr] = useState('')
  useEffect(() => {
    QRCode.toDataURL(url, { margin: 1, width: 640, color: { dark: '#0b1220' } }).then(setQr)
  }, [url])
  const local = LOCAL.includes(window.location.hostname)
  return (
    <div className="live-lobby">
      <div className="live-qr">
        {qr && <img src={qr} alt="QR" width="320" height="320" />}
        <p>{t.scan}</p>
      </div>
      <div className="live-join">
        <p className="muted">{t.orOpen}</p>
        <p className="live-url">{url.replace(/^https?:\/\//, '')}</p>
        <p className="live-code" aria-label={t.code}>
          {state.code.split('').map((ch, i) => (
            <span key={i}>{ch}</span>
          ))}
        </p>
        {local && <p className="live-warning">{t.localWarning}</p>}
        <h3>
          <Users size={18} aria-hidden="true" /> {t.joined(state.players.length)}
        </h3>
        {state.players.length === 0 ? (
          <p className="muted">{t.waiting}</p>
        ) : (
          <ul className="live-names">
            {state.players.map((p) => (
              <li key={p.id}>
                {p.name}
                <button type="button" onClick={() => onKick(p.id)} aria-label={`${t.remove}: ${p.name}`} title={t.remove}>
                  <X size={14} aria-hidden="true" />
                </button>
              </li>
            ))}
          </ul>
        )}
        <button
          type="button"
          className="btn primary big"
          onClick={onStart}
          disabled={state.players.length === 0}
        >
          <Play size={20} aria-hidden="true" /> {t.start}
        </button>
      </div>
    </div>
  )
}

function Board({ state, t }) {
  const race = state.mode === 'race'
  if (state.players.length === 0) return <p className="muted">{t.nobody}</p>
  return (
    <ol className="live-board">
      {state.players.map((p, i) => (
        <li key={p.id} className={p.finished ? 'done' : ''}>
          <span className={`rank r${i + 1}`}>{i + 1}</span>
          <span className="who">{p.name}</span>
          <span className="bar" aria-hidden="true">
            <i style={{ width: `${(p.answered / state.total) * 100}%` }} />
          </span>
          <span className="num">
            {p.finished && <Check size={16} aria-hidden="true" />}
            {state.status === 'finished' || race
              ? race
                ? `${p.score} · ${p.correct}/${state.total}`
                : `${p.correct} / ${state.total}`
              : `${p.answered} / ${state.total}`}
          </span>
        </li>
      ))}
    </ol>
  )
}

function Results({ state, t }) {
  const top = state.players.slice(0, 3)
  const order = [1, 0, 2].filter((i) => top[i])
  const race = state.mode === 'race'
  return (
    <>
      {top.length > 0 && (
        <div className="podium">
          {order.map((i) => (
            <div key={top[i].id} className={`step s${i + 1}`}>
              {i === 0 && <Trophy size={28} aria-hidden="true" />}
              <strong>{top[i].name}</strong>
              <span>{race ? top[i].score : `${top[i].correct} / ${state.total}`}</span>
              <b>{i + 1}</b>
            </div>
          ))}
        </div>
      )}
      <h3>{t.results}</h3>
      <Board state={state} t={t} />
      {state.questions && state.players.length > 0 && (
        <>
          <h3>{t.byQuestion}</h3>
          <ol className="live-stats">
            {state.questions.map((q, i) => {
              const share = q.right / state.players.length
              return (
                <li key={i}>
                  <p>
                    <b>{i + 1}.</b> <Tex>{q.text}</Tex>
                  </p>
                  <p className="muted">
                    {LETTERS[q.answer]}) <Tex>{q.options[q.answer]}</Tex>
                  </p>
                  <span className={share < 0.5 ? 'share low' : 'share'}>
                    <i style={{ width: `${share * 100}%` }} />
                    <em>{t.rightOf(q.right, state.players.length)}</em>
                  </span>
                </li>
              )
            })}
          </ol>
        </>
      )}
    </>
  )
}

function Running({ code, token, onClose }) {
  const { lang } = useLang()
  const t = LIVE_TEXT[lang]
  const [ref, full, toggleFull] = useFullscreen()
  const { data: state, error, refresh } = usePoll((signal) => live.host(code, token, signal), 2000)
  const left = useCountdown(state?.remaining ?? null)
  useEffect(() => {
    if (error && (error.status === 403 || error.status === 404)) onClose()
  }, [error, onClose])
  if (!state) return <div className="live-stage" />
  const act = (action, extra) => live.hostAction(code, token, action, extra).then(refresh, refresh)
  const url = `${window.location.origin}/j/${state.code}`
  return (
    <div className="live-stage" ref={ref}>
      <header>
        <div>
          <small>{state.mode === 'race' ? t.onlineRace : t.onlineTest}</small>
          <strong>{state.title}</strong>
        </div>
        {state.status === 'running' && (
          <span className={left < 30 ? 'live-timer low' : 'live-timer'}>
            <Timer size={20} aria-hidden="true" /> {clock(left ?? 0)}
          </span>
        )}
        {state.status !== 'lobby' && <span className="live-pill">{state.code}</span>}
        <span className="grow" />
        {state.status === 'running' && (
          <button type="button" className="btn" onClick={() => act('finish')}>
            <Flag size={18} aria-hidden="true" /> {t.finish}
          </button>
        )}
        {state.status === 'finished' && (
          <button type="button" className="btn" onClick={onClose}>
            <Plus size={18} aria-hidden="true" /> {t.newSession}
          </button>
        )}
        {state.status === 'lobby' && (
          <button type="button" className="btn" onClick={() => act('finish').then(onClose)}>
            <X size={18} aria-hidden="true" /> {t.close}
          </button>
        )}
        <button type="button" className="btn icon" onClick={toggleFull} aria-label={t.fullscreen} title={t.fullscreen}>
          {full ? <Minimize size={18} aria-hidden="true" /> : <Maximize size={18} aria-hidden="true" />}
        </button>
      </header>
      <div className="live-body">
        {state.status === 'lobby' && (
          <Lobby
            state={state}
            url={url}
            t={t}
            onStart={() => act('start')}
            onKick={(player) => act('kick', { player })}
          />
        )}
        {state.status === 'running' && <Board state={state} t={t} />}
        {state.status === 'finished' && <Results state={state} t={t} />}
      </div>
    </div>
  )
}

/** Teacher's side of a live test or race: set it up, show the QR code, follow the results. */
export default function LiveHost({ lesson, counts, mode }) {
  const [session, setSession] = useStored(`live-host-${mode}-${lesson.id}`)
  return (
    <section className="live no-print">
      {session ? (
        <Running code={session.code} token={session.token} onClose={() => setSession(null)} />
      ) : (
        <Setup lesson={lesson} counts={counts} mode={mode} onCreated={setSession} />
      )}
    </section>
  )
}
