import { useMemo, useState } from 'react'
import {
  ArrowLeft, Brain, Grid3x3, Puzzle, RectangleHorizontal, Scissors, Shuffle, Smartphone, Users,
} from 'lucide-react'
import LiveHost from '../live/LiveHost.jsx'
import { Bingo, Domino } from './PrintGames.jsx'
import { Memory, TeamQuiz } from './ScreenGames.jsx'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import Puzzles from './Puzzles.jsx'
import { Sheet, SheetBar, Toggle } from './Sheet.jsx'

function shuffled(items, seed) {
  // Small seeded shuffle so the order stays put between renders and changes on demand.
  const out = [...items]
  let state = seed * 9301 + 49297
  for (let i = out.length - 1; i > 0; i--) {
    state = (state * 9301 + 49297) % 233280
    const j = Math.floor((state / 233280) * (i + 1))
    ;[out[i], out[j]] = [out[j], out[i]]
  }
  return out
}

function Cards({ cards, title, heading }) {
  const { t } = useLang()
  const [seed, setSeed] = useState(1)
  const [answers, setAnswers] = useState(false)
  const pieces = useMemo(() => {
    const all = cards.flatMap((card, i) => [
      { key: `q${i}`, pair: i + 1, kind: 'q', text: card.q },
      { key: `a${i}`, pair: i + 1, kind: 'a', text: card.a },
    ])
    return shuffled(all, seed)
  }, [cards, seed])
  return (
    <>
      <SheetBar>
        <button type="button" className="btn" onClick={() => setSeed((s) => s + 1)}>
          <Shuffle size={18} aria-hidden="true" /> {t.shuffle}
        </button>
        <Toggle checked={answers} onChange={setAnswers}>
          {t.withAnswers}
        </Toggle>
      </SheetBar>
      <Sheet heading={heading} title={`${t.gameTitle}: ${title}`} subtitle={t.gameRules} fields={false}>
        <ul className="cut-cards">
          {pieces.map((piece) => (
            <li key={piece.key} className={piece.kind}>
              <small>
                {piece.kind === 'q' ? t.question : t.answer}
                {answers && ` · ${piece.pair}`}
              </small>
              <span>
                <Tex>{piece.text}</Tex>
              </span>
            </li>
          ))}
        </ul>
      </Sheet>
    </>
  )
}

const GAMES = [
  { key: 'race', Icon: Smartphone, where: 'phone', hue: 172, needs: 'questions' },
  { key: 'quiz', Icon: Users, where: 'screen', hue: 221, needs: 'questions' },
  { key: 'memory', Icon: Brain, where: 'screen', hue: 280, needs: 'cards' },
  { key: 'cards', Icon: Scissors, where: 'print', hue: 14, needs: 'cards' },
  { key: 'bingo', Icon: Grid3x3, where: 'print', hue: 38, needs: 'cards' },
  { key: 'domino', Icon: RectangleHorizontal, where: 'print', hue: 330, needs: 'cards' },
  { key: 'puzzles', Icon: Puzzle, where: 'print', hue: 135, needs: 'cards' },
]

/** All games of a lesson: on pupils' phones, on the projector, or printed and cut out. */
export default function Game({ lesson, counts, cards, terms, title, heading }) {
  const { t } = useLang()
  const [open, setOpen] = useState(null)
  const has = { questions: counts.lesson + counts.upto > 0, cards: cards.length >= 4 }
  if (!open) {
    return (
      <ul className="game-grid no-print">
        {GAMES.map(({ key, Icon, where, hue, needs }) => (
          <li key={key}>
            <button type="button" style={{ '--hue': hue }} disabled={!has[needs]} onClick={() => setOpen(key)}>
              <span className="game-icon">
                <Icon size={28} aria-hidden="true" />
              </span>
              <span className={`game-where ${where}`}>{t.where[where]}</span>
              <strong>{t.games[key].name}</strong>
              <span className="muted">{has[needs] ? t.games[key].text : t.notReady}</span>
            </button>
          </li>
        ))}
      </ul>
    )
  }
  const props = { cards, terms, title, heading }
  return (
    <>
      <button type="button" className="btn back no-print" onClick={() => setOpen(null)}>
        <ArrowLeft size={18} aria-hidden="true" /> {t.allGames}
      </button>
      {open === 'race' && <LiveHost lesson={lesson} counts={counts} mode="race" />}
      {open === 'quiz' && <TeamQuiz lesson={lesson} counts={counts} />}
      {open === 'memory' && <Memory cards={cards} />}
      {open === 'cards' && <Cards {...props} />}
      {open === 'bingo' && <Bingo {...props} />}
      {open === 'domino' && <Domino {...props} />}
      {open === 'puzzles' && <Puzzles {...props} />}
    </>
  )
}
