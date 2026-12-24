import { useMemo, useState } from 'react'
import { QrCode, Shuffle } from 'lucide-react'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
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

export default function Game({ cards, title, heading }) {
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
      <p className="soon-note no-print">
        <QrCode size={18} aria-hidden="true" /> {t.onlineSoon}
      </p>
    </>
  )
}
