import { useState } from 'react'
import {
  Brain, Calculator, HelpCircle, Home, Lightbulb, ListChecks, PencilRuler, Shuffle, Sparkles,
} from 'lucide-react'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { SheetBar, Toggle } from './Sheet.jsx'

// Colour and icon of every block kind; the hue also tints the block on paper.
const KINDS = {
  calc: { hue: 205, Icon: Calculator },
  find: { hue: 330, Icon: HelpCircle },
  draw: { hue: 135, Icon: PencilRuler },
  truefalse: { hue: 265, Icon: ListChecks },
  life: { hue: 38, Icon: Home },
  logic: { hue: 160, Icon: Lightbulb },
  create: { hue: 285, Icon: Sparkles },
  match: { hue: 12, Icon: Shuffle },
}

function Doodles() {
  // Small hand-drawn marks in the header, like stickers on a real worksheet.
  return (
    <>
      <svg className="ws-doodle left" viewBox="0 0 60 60" aria-hidden="true">
        <path d="M24 8l5 12 13 1-10 9 3 13-11-7-11 7 3-13-10-9 13-1z" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinejoin="round" />
        <circle cx="50" cy="46" r="4" fill="currentColor" />
      </svg>
      <svg className="ws-doodle right" viewBox="0 0 60 60" aria-hidden="true">
        <path d="M32 16c-7-11-22 0-11 11l11 10 11-10c11-11-4-22-11-11z" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinejoin="round" />
        <path d="M6 50c5-6 10 6 15 0s10 6 15 0" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" />
      </svg>
    </>
  )
}

function Block({ block, number, answers, t }) {
  const { hue, Icon } = KINDS[block.kind] ?? KINDS.calc
  const title = block.title || t.blocks[block.kind]
  const sticker = t.stickers[(number - 1) % t.stickers.length]
  return (
    <section className={`ws-block ws-${block.kind}`} style={{ '--hue': hue }}>
      <header>
        <span className="ws-num">{number}</span>
        <h3>{title}</h3>
        <Icon size={22} aria-hidden="true" />
      </header>
      {block.intro && (
        <p className="ws-intro">
          <Tex>{block.intro}</Tex>
        </p>
      )}
      {block.kind === 'truefalse' ? (
        <table className="ws-table">
          <thead>
            <tr>
              <th>{t.statements}</th>
              <th>{t.trueWord}</th>
              <th>{t.falseWord}</th>
            </tr>
          </thead>
          <tbody>
            {block.items.map((item, i) => (
              <tr key={i}>
                <td>
                  {i + 1}. <Tex>{item.task}</Tex>
                </td>
                <td>{answers && item.truth ? '✓' : ''}</td>
                <td>{answers && !item.truth ? '✓' : ''}</td>
              </tr>
            ))}
          </tbody>
        </table>
      ) : block.kind === 'match' ? (
        <div className="ws-match">
          <ol>
            {block.items.map((item, i) => (
              <li key={i}>
                <Tex>{item.task}</Tex>
              </li>
            ))}
          </ol>
          <ol type="A">
            {/* The right column is rotated so that pairs do not sit side by side. */}
            {block.items.map((_, i) => {
              const k = (i + 2) % block.items.length
              return (
                <li key={i}>
                  <Tex>{block.items[k].answer}</Tex>
                  {answers && <b> ({k + 1})</b>}
                </li>
              )
            })}
          </ol>
        </div>
      ) : (
        <ol className="ws-items">
          {block.items.map((item, i) => (
            <li key={i}>
              <Tex>{item.task}</Tex>
              {answers && item.answer ? (
                <span className="ws-answer">
                  <Tex>{item.answer}</Tex>
                </span>
              ) : (
                (block.kind === 'draw' || block.kind === 'create') && <span className="ws-grid" aria-hidden="true" />
              )}
            </li>
          ))}
        </ol>
      )}
      <span className="ws-sticker" aria-hidden="true">
        {sticker}
      </span>
    </section>
  )
}

/** Colourful printable worksheet built from blocks: compute, find, true or false, real life… */
export default function Handout({ blocks, title, heading }) {
  const { t } = useLang()
  const [answers, setAnswers] = useState(false)
  return (
    <>
      <SheetBar>
        <Toggle checked={answers} onChange={setAnswers}>
          {t.withAnswers}
        </Toggle>
      </SheetBar>
      <article className="sheet worksheet">
        <header className="ws-head">
          <Doodles />
          <small>{heading}</small>
          <h2>{title}</h2>
          <p>
            <Brain size={16} aria-hidden="true" /> {t.worksheetMotto}
          </p>
          <div className="sheet-fields">
            <span>{t.nameLine}: </span>
            <span>{t.classLine}: </span>
            <span>{t.dateLine}: </span>
          </div>
        </header>
        <div className="ws-blocks">
          {blocks.map((block, i) => (
            <Block key={i} block={block} number={i + 1} answers={answers} t={t} />
          ))}
        </div>
        <footer className="ws-foot">✦ {t.worksheetFoot} ✦</footer>
      </article>
    </>
  )
}
