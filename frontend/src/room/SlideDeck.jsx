import { useCallback, useEffect, useState } from 'react'
import { ChevronLeft, ChevronRight, Maximize, Minimize } from 'lucide-react'
import { Tex } from '../components.jsx'
import { useLang } from '../i18n.jsx'
import { useFullscreen } from './useFullscreen.js'
import Visual from '../visual/Visual.jsx'

function Slide({ slide, index, total }) {
  return (
    <div className={`slide slide-${slide.kind}${slide.visual ? ' has-visual' : ''}`}>
      <div className="slide-text">
        <h2>
          <Tex>{slide.title}</Tex>
        </h2>
        {slide.formula && (
          <div className="slide-formula">
            <Tex>{slide.formula}</Tex>
          </div>
        )}
        {slide.points.length > 0 && (
          <ul>
            {slide.points.map((point, i) => (
              <li key={i} style={{ '--i': i }}>
                <Tex>{point}</Tex>
              </li>
            ))}
          </ul>
        )}
      </div>
      {slide.visual && <Visual key={index} visual={slide.visual} />}
      <span className="slide-count">
        {index + 1} / {total}
      </span>
    </div>
  )
}

export default function SlideDeck({ slides }) {
  const { t } = useLang()
  const [index, setIndex] = useState(0)
  const [ref, fullscreen, toggleFullscreen] = useFullscreen()
  const last = slides.length - 1
  const go = useCallback(
    (step) => setIndex((i) => Math.min(Math.max(i + step, 0), last)),
    [last],
  )

  useEffect(() => {
    const onKey = (e) => {
      if (e.target.closest?.('input, textarea, select')) return
      if (['ArrowRight', 'PageDown', ' '].includes(e.key)) go(1)
      else if (['ArrowLeft', 'PageUp'].includes(e.key)) go(-1)
      else if (e.key === 'f' || e.key === 'F') toggleFullscreen()
      else return
      e.preventDefault()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [go, toggleFullscreen])

  const slide = slides[index]
  return (
    <div className="deck-wrap no-print">
      {/* Slides are shown, not handed out: no download, no text selection, no context menu. */}
      <div className="deck" ref={ref} onContextMenu={(e) => e.preventDefault()}>
        <div className="stage" onClick={() => go(1)}>
          <Slide key={index} slide={slide} index={index} total={slides.length} />
        </div>
        <div className="deck-bar" onClick={(e) => e.stopPropagation()}>
          <button type="button" onClick={() => go(-1)} disabled={index === 0} aria-label={t.previous}>
            <ChevronLeft size={20} />
          </button>
          <span aria-live="polite">{t.slideOf(index + 1, slides.length)}</span>
          <button type="button" onClick={() => go(1)} disabled={index === last} aria-label={t.next}>
            <ChevronRight size={20} />
          </button>
          <button type="button" className="wide" onClick={toggleFullscreen}>
            {fullscreen ? <Minimize size={18} /> : <Maximize size={18} />}
            {fullscreen ? t.exitFullscreen : t.fullscreen}
          </button>
        </div>
      </div>
      {slide.note && (
        <p className="teacher-note">
          <strong>{t.teacherNote}:</strong> <Tex>{slide.note}</Tex>
        </p>
      )}
      <ol className="thumbs">
        {slides.map((s, i) => (
          <li key={i}>
            <button
              type="button"
              className={i === index ? 'active' : ''}
              aria-current={i === index}
              onClick={() => setIndex(i)}
            >
              <span>{i + 1}</span>
              {s.title}
            </button>
          </li>
        ))}
      </ol>
      <p className="muted hint">{t.keysHint}</p>
    </div>
  )
}
