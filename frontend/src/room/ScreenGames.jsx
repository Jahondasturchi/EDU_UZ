import { useEffect, useMemo, useState } from 'react'
import { Check, ChevronRight, Eye, Maximize, Minimize, Minus, Plus, RotateCcw } from 'lucide-react'
import { api } from '../api.js'
import { Status, Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useFullscreen } from './useFullscreen.js'

const LETTERS = ['A', 'B', 'C', 'D']
const TEAM_HUES = [221, 14, 160, 280]

function Stage({ title, children, actions }) {
  const { t } = useLang()
  const [ref, full, toggle] = useFullscreen()
  return (
    <div className="live-stage game-stage no-print" ref={ref}>
      <header>
        <strong>{title}</strong>
        <span className="grow" />
        {actions}
        <button type="button" className="btn icon" onClick={toggle} aria-label={t.fullscreen} title={t.fullscreen}>
          {full ? <Minimize size={18} aria-hidden="true" /> : <Maximize size={18} aria-hidden="true" />}
        </button>
      </header>
      <div className="live-body">{children}</div>
    </div>
  )
}

function Teams({ scores, setScores, turn }) {
  const { t } = useLang()
  const bump = (i, by) => setScores((old) => old.map((s, k) => (k === i ? Math.max(0, s + by) : s)))
  return (
    <ul className="teams">
      {scores.map((score, i) => (
        <li key={i} style={{ '--hue': TEAM_HUES[i] }} className={turn === i ? 'turn' : ''}>
          <span>{t.team(i + 1)}</span>
          <strong>{score}</strong>
          <span className="team-buttons">
            <button type="button" onClick={() => bump(i, -1)} aria-label="−1">
              <Minus size={16} aria-hidden="true" />
            </button>
            <button type="button" onClick={() => bump(i, 1)} aria-label="+1">
              <Plus size={16} aria-hidden="true" />
            </button>
          </span>
        </li>
      ))}
    </ul>
  )
}

function TeamPicker({ count, onChange }) {
  const { t } = useLang()
  return (
    <span className="seg small">
      {[2, 3, 4].map((n) => (
        <button key={n} type="button" className={count === n ? 'active' : ''} onClick={() => onChange(n)}>
          {t.teams(n)}
        </button>
      ))}
    </span>
  )
}

/** Team quiz on the projector: the class answers aloud, the teacher gives points. */
export function TeamQuiz({ lesson, counts }) {
  const { t } = useLang()
  const scope = counts.lesson ? 'lesson' : 'upto'
  const [questions, setQuestions] = useState(null)
  const [failed, setFailed] = useState(false)
  const [index, setIndex] = useState(0)
  const [shown, setShown] = useState(false)
  const [scores, setScores] = useState([0, 0])
  const [round, setRound] = useState(0)

  useEffect(() => {
    const controller = new AbortController()
    api.test(lesson.id, { count: 12, scope }, controller.signal).then(
      (data) => setQuestions(data.questions),
      (error) => error.name !== 'AbortError' && setFailed(true),
    )
    return () => controller.abort()
  }, [lesson.id, scope, round])

  if (failed) return <Status message={t.loadError} />
  if (!questions) return <Status message={t.loading} />
  if (questions.length === 0) return <Status message={t.noQuestions} />
  const over = index >= questions.length
  const q = questions[Math.min(index, questions.length - 1)]
  const restart = () => {
    setIndex(0)
    setShown(false)
    setScores((old) => old.map(() => 0))
    setRound((r) => r + 1)
  }
  return (
    <Stage
      title={t.games.quiz.name}
      actions={
        <>
          <TeamPicker count={scores.length} onChange={(n) => setScores(Array(n).fill(0))} />
          <button type="button" className="btn" onClick={restart}>
            <RotateCcw size={18} aria-hidden="true" /> {t.playAgain}
          </button>
        </>
      }
    >
      <Teams scores={scores} setScores={setScores} turn={over ? -1 : index % scores.length} />
      {over ? (
        <p className="game-over">
          {t.winner}: {t.team(scores.indexOf(Math.max(...scores)) + 1)}
        </p>
      ) : (
        <>
          <p className="muted">{t.questionN(index + 1, questions.length)}</p>
          <p className="quiz-question">
            <Tex>{q.text}</Tex>
          </p>
          <ul className="quiz-options">
            {q.options.map((option, i) => (
              <li key={i} className={shown && i === q.answer ? 'right' : ''}>
                <b>{LETTERS[i]}</b>
                <span>
                  <Tex>{option}</Tex>
                </span>
                {shown && i === q.answer && <Check size={22} aria-hidden="true" />}
              </li>
            ))}
          </ul>
          <div className="quiz-actions">
            {!shown ? (
              <button type="button" className="btn primary big" onClick={() => setShown(true)}>
                <Eye size={20} aria-hidden="true" /> {t.showAnswer}
              </button>
            ) : (
              <button
                type="button"
                className="btn primary big"
                onClick={() => {
                  setShown(false)
                  setIndex(index + 1)
                }}
              >
                {t.nextQuestion} <ChevronRight size={20} aria-hidden="true" />
              </button>
            )}
          </div>
        </>
      )}
    </Stage>
  )
}

function deal(cards, round) {
  // Six pairs, shuffled with a seed so a re-render keeps the board and a new round changes it.
  let state = (round + 1) * 7919
  const rnd = () => {
    state = (state * 1103515245 + 12345) % 2147483648
    return state / 2147483648
  }
  const mix = (items) => {
    const out = [...items]
    for (let i = out.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1))
      ;[out[i], out[j]] = [out[j], out[i]]
    }
    return out
  }
  const pairs = mix(cards.map((card, i) => ({ ...card, pair: i }))).slice(0, 6)
  return mix(pairs.flatMap((p) => [
    { id: `q${p.pair}`, pair: p.pair, text: p.q, side: 'q' },
    { id: `a${p.pair}`, pair: p.pair, text: p.a, side: 'a' },
  ]))
}

/** Memory game on the projector: teams take turns opening a question and its answer. */
export function Memory({ cards }) {
  const { t } = useLang()
  const [round, setRound] = useState(0)
  const tiles = useMemo(() => deal(cards, round), [cards, round])
  const [open, setOpen] = useState([])
  const [found, setFound] = useState([])
  const [scores, setScores] = useState([0, 0])
  const [turn, setTurn] = useState(0)
  const over = found.length === tiles.length / 2

  function flip(tile) {
    if (open.length === 2 || open.includes(tile.id) || found.includes(tile.pair)) return
    const next = [...open, tile.id]
    setOpen(next)
    if (next.length < 2) return
    const first = tiles.find((x) => x.id === next[0])
    if (first.pair === tile.pair) {
      setTimeout(() => {
        setFound((old) => [...old, tile.pair])
        setScores((old) => old.map((s, i) => (i === turn ? s + 1 : s)))
        setOpen([])
      }, 700)
    } else {
      setTimeout(() => {
        setOpen([])
        setTurn((old) => (old + 1) % scores.length)
      }, 1600)
    }
  }
  const restart = (teams = scores.length) => {
    setRound((r) => r + 1)
    setOpen([])
    setFound([])
    setScores(Array(teams).fill(0))
    setTurn(0)
  }
  return (
    <Stage
      title={t.games.memory.name}
      actions={
        <>
          <TeamPicker count={scores.length} onChange={restart} />
          <button type="button" className="btn" onClick={() => restart()}>
            <RotateCcw size={18} aria-hidden="true" /> {t.playAgain}
          </button>
        </>
      }
    >
      <Teams scores={scores} setScores={setScores} turn={over ? -1 : turn} />
      {over && (
        <p className="game-over">
          {t.winner}: {t.team(scores.indexOf(Math.max(...scores)) + 1)}
        </p>
      )}
      <ul className="memory">
        {tiles.map((tile, i) => {
          const up = open.includes(tile.id) || found.includes(tile.pair)
          return (
            <li key={tile.id}>
              <button
                type="button"
                className={`${up ? 'up' : ''} ${found.includes(tile.pair) ? 'found' : ''} ${tile.side}`}
                onClick={() => flip(tile)}
                aria-label={up ? undefined : t.cardN(i + 1)}
              >
                {up ? <Tex>{tile.text}</Tex> : <span className="back">{i + 1}</span>}
              </button>
            </li>
          )
        })}
      </ul>
    </Stage>
  )
}
