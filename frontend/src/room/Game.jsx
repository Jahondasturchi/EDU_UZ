import { useMemo, useState } from 'react'
import { Shuffle } from 'lucide-react'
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

/** Offline games of a lesson: cut-out matching cards and a sheet of logic puzzles. */
export default function Game(props) {
  const { t } = useLang()
  const [view, setView] = useState('cards')
  return (
    <>
      <div className="seg no-print" role="tablist">
        {[
          ['cards', t.cardsTab],
          ['puzzles', t.puzzlesTab],
        ].map(([key, label]) => (
          <button
            key={key}
            type="button"
            role="tab"
            aria-selected={view === key}
            className={view === key ? 'active' : ''}
            onClick={() => setView(key)}
          >
            {label}
          </button>
        ))}
      </div>
      {view === 'cards' ? <Cards {...props} /> : <Puzzles {...props} />}
    </>
  )
}
