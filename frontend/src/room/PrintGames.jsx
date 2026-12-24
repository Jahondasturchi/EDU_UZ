import { useMemo, useState } from 'react'
import { RefreshCw } from 'lucide-react'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { Sheet, SheetBar, Toggle } from './Sheet.jsx'

function mixer(seed) {
  let state = seed * 48271 + 11
  const rnd = () => {
    state = (state * 1103515245 + 12345) % 2147483648
    return state / 2147483648
  }
  return (items) => {
    const out = [...items]
    for (let i = out.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1))
      ;[out[i], out[j]] = [out[j], out[i]]
    }
    return out
  }
}

/** Bingo: every pupil gets a different card of answers; the teacher reads the questions. */
export function Bingo({ cards, title, heading }) {
  const { t } = useLang()
  const [seed, setSeed] = useState(1)
  const [count, setCount] = useState(8)
  const sheets = useMemo(() => {
    const mix = mixer(seed)
    return Array.from({ length: count }, () => {
      const cells = mix(cards).slice(0, 8).map((card) => card.a)
      cells.splice(4, 0, null) // free centre
      return cells
    })
  }, [cards, seed, count])
  return (
    <>
      <SheetBar>
        <button type="button" className="btn" onClick={() => setSeed((s) => s + 1)}>
          <RefreshCw size={18} aria-hidden="true" /> {t.newPuzzle}
        </button>
        <label className="field inline">
          {t.bingoCards}
          <input
            type="number"
            min="2"
            max="40"
            step="2"
            value={count}
            onChange={(e) => setCount(Math.max(2, Math.min(40, Number(e.target.value) || 2)))}
          />
        </label>
      </SheetBar>
      <Sheet heading={heading} title={`${t.games.bingo.name}: ${title}`} subtitle={t.bingoRules} fields={false}>
        <h3 className="call-title">{t.bingoCalls}</h3>
        <ol className="call-list">
          {cards.map((card, i) => (
            <li key={i}>
              <Tex>{card.q}</Tex> <b>→ <Tex>{card.a}</Tex></b>
            </li>
          ))}
        </ol>
        <div className="bingo-sheets">
          {sheets.map((cells, n) => (
            <div key={n} className="bingo-card" style={{ '--hue': (n * 67) % 360 }}>
              <strong>B I N G O</strong>
              <ul>
                {cells.map((cell, i) => (
                  <li key={i} className={cell === null ? 'free' : ''}>
                    {cell === null ? '★' : <Tex>{cell}</Tex>}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </Sheet>
    </>
  )
}

/** Domino: each tile carries an answer and the next question, so the tiles form one chain. */
export function Domino({ cards, title, heading }) {
  const { t } = useLang()
  const [seed, setSeed] = useState(1)
  const [answers, setAnswers] = useState(false)
  const tiles = useMemo(() => {
    const chain = mixer(seed)(cards)
    const made = chain.map((card, i) => ({
      order: i + 1,
      left: i === 0 ? null : chain[i - 1].a,
      right: card.q,
    }))
    made.push({ order: chain.length + 1, left: chain[chain.length - 1].a, right: null })
    // Printed in mixed order; the answer key shows each tile's place in the chain.
    return mixer(seed + 99)(made)
  }, [cards, seed])
  return (
    <>
      <SheetBar>
        <button type="button" className="btn" onClick={() => setSeed((s) => s + 1)}>
          <RefreshCw size={18} aria-hidden="true" /> {t.newPuzzle}
        </button>
        <Toggle checked={answers} onChange={setAnswers}>
          {t.withAnswers}
        </Toggle>
      </SheetBar>
      <Sheet heading={heading} title={`${t.games.domino.name}: ${title}`} subtitle={t.dominoRules} fields={false}>
        <ul className="domino">
          {tiles.map((tile) => (
            <li key={tile.order}>
              <span className={tile.left === null ? 'edge' : ''}>
                {tile.left === null ? t.dominoStart : <Tex>{tile.left}</Tex>}
              </span>
              <span className={tile.right === null ? 'edge' : ''}>
                {tile.right === null ? t.dominoEnd : <Tex>{tile.right}</Tex>}
              </span>
              {answers && <b>{tile.order}</b>}
            </li>
          ))}
        </ul>
      </Sheet>
    </>
  )
}
