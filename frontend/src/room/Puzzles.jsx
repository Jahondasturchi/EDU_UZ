import { useMemo, useState } from 'react'
import { RefreshCw } from 'lucide-react'
import { useLang } from '../i18n.jsx'
import { Sheet, SheetBar, Toggle } from './Sheet.jsx'

const ALPHABET = {
  uz: 'ABDEFGHIJKLMNOPQRSTUVXYZ',
  ru: 'АБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЫЭЮЯ',
}
const SHAPES = ['circle', 'triangle', 'square', 'star']

function random(seed) {
  // Small seeded generator: the same seed prints the same sheet, a new seed a new variant.
  let state = seed * 2654435761 % 4294967296
  return () => {
    state = (state * 1664525 + 1013904223) % 4294967296
    return state / 4294967296
  }
}
const shuffle = (items, rnd) => {
  const out = [...items]
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1))
    ;[out[i], out[j]] = [out[j], out[i]]
  }
  return out
}

/** Words for the puzzles: the lesson's key terms, or short card answers for old materials. */
function termsOf(terms, cards, lang) {
  if (terms.length >= 4) return terms
  const letters = lang === 'ru' ? /^[а-яё]+$/i : /^[a-z]+$/i
  const words = new Set()
  for (const card of cards) {
    const parts = String(card.a).replace(/[‘’ʻ']/g, '').split(/\s+/)
    if (parts.length > 2) continue
    for (const word of parts) {
      if (word.length >= 4 && word.length <= 12 && letters.test(word)) words.add(word.toUpperCase())
    }
  }
  return [...words]
}

function buildSearch(words, size, rnd, lang) {
  const grid = Array.from({ length: size }, () => Array(size).fill(''))
  const placed = []
  const dirs = [[0, 1], [1, 0], [1, 1]]
  for (const word of words) {
    for (let attempt = 0; attempt < 60; attempt++) {
      const [dr, dc] = dirs[Math.floor(rnd() * dirs.length)]
      const r = Math.floor(rnd() * (size - dr * (word.length - 1)))
      const c = Math.floor(rnd() * (size - dc * (word.length - 1)))
      const fits = [...word].every((ch, i) => ['', ch].includes(grid[r + dr * i][c + dc * i]))
      if (!fits) continue
      const cells = []
      ;[...word].forEach((ch, i) => {
        grid[r + dr * i][c + dc * i] = ch
        cells.push(`${r + dr * i}-${c + dc * i}`)
      })
      placed.push({ word, cells })
      break
    }
  }
  const pool = ALPHABET[lang]
  const filled = grid.map((row) => row.map((ch) => ch || pool[Math.floor(rnd() * pool.length)]))
  return { grid: filled, placed, hits: new Set(placed.flatMap((p) => p.cells)) }
}

function buildSudoku(rnd) {
  // A valid 4×4 base, then rows within bands, columns within stacks and symbols are permuted.
  const base = [[0, 1, 2, 3], [2, 3, 0, 1], [1, 0, 3, 2], [3, 2, 1, 0]]
  const rows = [...shuffle([0, 1], rnd), ...shuffle([2, 3], rnd)]
  const cols = [...shuffle([0, 1], rnd), ...shuffle([2, 3], rnd)]
  const symbols = shuffle([0, 1, 2, 3], rnd)
  const solved = rows.map((r) => cols.map((c) => symbols[base[r][c]]))
  const hidden = new Set(shuffle([...Array(16).keys()], rnd).slice(0, 8))
  return { solved, hidden }
}

function buildPattern(rnd) {
  // Three rows, each a repeating cycle with its own step; two cells per row are left blank.
  return [0, 1, 2].map((row) => {
    const order = shuffle([0, 1, 2, 3], rnd).slice(0, row === 0 ? 2 : 3)
    const cells = Array.from({ length: 8 }, (_, i) => order[i % order.length])
    const blanks = new Set(shuffle([3, 4, 5, 6, 7], rnd).slice(0, 2))
    return { cells, blanks }
  })
}

function Shape({ kind }) {
  const common = { fill: 'none', stroke: 'currentColor', strokeWidth: 2.4, strokeLinejoin: 'round' }
  return (
    <svg viewBox="0 0 32 32" className="shape" aria-label={kind}>
      {kind === 'circle' && <circle cx="16" cy="16" r="10" {...common} />}
      {kind === 'triangle' && <path d="M16 5l11 21H5z" {...common} />}
      {kind === 'square' && <rect x="6" y="6" width="20" height="20" rx="1.5" {...common} />}
      {kind === 'star' && (
        <path d="M16 4l3.5 8 8.5.8-6.4 5.7 1.9 8.5L16 22.600l-7.500 4.400 1.900-8.500L4 12.800l8.500-.8z" {...common} />
      )}
    </svg>
  )
}

/** Printable logic games made from the words of the lesson. Every variant is generated here. */
export default function Puzzles({ cards, terms = [], title, heading }) {
  const { t, lang } = useLang()
  const [seed, setSeed] = useState(1)
  const [answers, setAnswers] = useState(false)
  const data = useMemo(() => {
    const rnd = random(seed)
    const words = shuffle(termsOf(terms, cards, lang), rnd).slice(0, 8)
    return {
      search: buildSearch([...words].sort((a, b) => b.length - a.length), 12, rnd, lang),
      scrambled: words.slice(0, 6).map((word) => {
        let mixed = word
        for (let i = 0; i < 5 && mixed === word; i++) mixed = shuffle([...word], rnd).join('')
        return { word, mixed }
      }),
      sudoku: buildSudoku(rnd),
      pattern: buildPattern(rnd),
    }
  }, [cards, terms, lang, seed])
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
      <Sheet heading={heading} title={`${t.puzzlesTitle}: ${title}`}>
        <div className="puzzles">
          {data.search.placed.length > 2 && (
            <section className="puzzle wide" style={{ '--hue': 205 }}>
              <h3><span>1</span>{t.wordSearch}</h3>
              <p>{t.wordSearchRule}</p>
              <div className="search">
                <table>
                  <tbody>
                    {data.search.grid.map((row, r) => (
                      <tr key={r}>
                        {row.map((ch, c) => (
                          <td key={c} className={answers && data.search.hits.has(`${r}-${c}`) ? 'hit' : ''}>
                            {ch}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
                <ul>
                  {data.search.placed.map((p) => (
                    <li key={p.word}>{p.word}</li>
                  ))}
                </ul>
              </div>
            </section>
          )}
          <section className="puzzle" style={{ '--hue': 330 }}>
            <h3><span>2</span>{t.sudoku}</h3>
            <p>{t.sudokuRule}</p>
            <table className="sudoku">
              <tbody>
                {data.sudoku.solved.map((row, r) => (
                  <tr key={r}>
                    {row.map((s, c) => {
                      const blank = data.sudoku.hidden.has(r * 4 + c)
                      return (
                        <td key={c} className={blank ? 'blank' : ''}>
                          {(!blank || answers) && <Shape kind={SHAPES[s]} />}
                        </td>
                      )
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
          <section className="puzzle" style={{ '--hue': 135 }}>
            <h3><span>3</span>{t.pattern}</h3>
            <p>{t.patternRule}</p>
            <table className="sudoku pattern">
              <tbody>
                {data.pattern.map((row, r) => (
                  <tr key={r}>
                    {row.cells.map((s, c) => {
                      const blank = row.blanks.has(c)
                      return (
                        <td key={c} className={blank ? 'blank' : ''}>
                          {(!blank || answers) && <Shape kind={SHAPES[s]} />}
                        </td>
                      )
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
          {data.scrambled.length > 2 && (
            <section className="puzzle wide" style={{ '--hue': 38 }}>
              <h3><span>4</span>{t.scramble}</h3>
              <p>{t.scrambleRule}</p>
              <ul className="scramble">
                {data.scrambled.map((item) => (
                  <li key={item.word}>
                    <b>{item.mixed.split('').join(' ')}</b>
                    <span>{answers ? item.word : ''}</span>
                  </li>
                ))}
              </ul>
            </section>
          )}
        </div>
      </Sheet>
    </>
  )
}
