import { useCallback, useEffect, useRef, useState } from 'react'
import { Eraser, Maximize, Minimize, PencilLine, Trash2, Undo2 } from 'lucide-react'
import { useLang } from '../i18n.jsx'
import { useFullscreen } from './useFullscreen.js'

const COLORS = ['#17202a', '#dc2626', '#2563eb', '#16a34a', '#f59e0b']
const DARK_COLORS = ['#ffffff', '#f87171', '#60a5fa', '#4ade80', '#fbbf24']
const SIZES = [3, 6, 12]
const ERASER_SCALE = 6

/** Strokes are stored in units of the canvas width, so they survive resizing, and by
 * palette slot, so they stay visible when the board turns dark. */
function paint(canvas, strokes, palette) {
  const ctx = canvas.getContext('2d')
  const { width, height } = canvas
  ctx.clearRect(0, 0, width, height)
  ctx.lineCap = 'round'
  ctx.lineJoin = 'round'
  for (const stroke of strokes) {
    ctx.globalCompositeOperation = stroke.erase ? 'destination-out' : 'source-over'
    ctx.strokeStyle = palette[stroke.slot]
    ctx.fillStyle = palette[stroke.slot]
    ctx.lineWidth = stroke.size * width
    const [first, ...rest] = stroke.points
    ctx.beginPath()
    if (!rest.length) {
      ctx.arc(first[0] * width, first[1] * width, ctx.lineWidth / 2, 0, Math.PI * 2)
      ctx.fill()
      continue
    }
    ctx.moveTo(first[0] * width, first[1] * width)
    for (const [x, y] of rest) ctx.lineTo(x * width, y * width)
    ctx.stroke()
  }
  ctx.globalCompositeOperation = 'source-over'
}

export default function Whiteboard() {
  const { t } = useLang()
  const canvasRef = useRef(null)
  const strokes = useRef([])
  const current = useRef(null)
  const [count, setCount] = useState(0) // re-render when the number of strokes changes
  const [tool, setTool] = useState('pen')
  const [colorIndex, setColorIndex] = useState(0)
  const [size, setSize] = useState(SIZES[0])
  const [background, setBackground] = useState('plain')
  const [boardRef, fullscreen, toggleFullscreen] = useFullscreen()
  const palette = background === 'dark' ? DARK_COLORS : COLORS

  const redraw = useCallback(() => {
    if (canvasRef.current) paint(canvasRef.current, strokes.current, palette)
  }, [palette])

  useEffect(() => {
    const canvas = canvasRef.current
    const fit = () => {
      const rect = canvas.getBoundingClientRect()
      const ratio = window.devicePixelRatio || 1
      canvas.width = Math.max(1, Math.round(rect.width * ratio))
      canvas.height = Math.max(1, Math.round(rect.height * ratio))
      redraw()
    }
    const observer = new ResizeObserver(fit)
    observer.observe(canvas)
    return () => observer.disconnect()
  }, [redraw])

  const point = (e) => {
    const rect = canvasRef.current.getBoundingClientRect()
    return [(e.clientX - rect.left) / rect.width, (e.clientY - rect.top) / rect.width]
  }

  const start = (e) => {
    if (e.button !== undefined && e.button !== 0) return
    e.currentTarget.setPointerCapture(e.pointerId)
    const rect = canvasRef.current.getBoundingClientRect()
    current.current = {
      erase: tool === 'eraser',
      slot: colorIndex,
      size: (size * (tool === 'eraser' ? ERASER_SCALE : 1)) / rect.width,
      points: [point(e)],
    }
    strokes.current.push(current.current)
    redraw()
  }
  const move = (e) => {
    if (!current.current) return
    current.current.points.push(point(e))
    redraw()
  }
  const end = () => {
    if (!current.current) return
    current.current = null
    setCount(strokes.current.length)
  }
  const undo = () => {
    strokes.current.pop()
    setCount(strokes.current.length)
    redraw()
  }
  const clear = () => {
    strokes.current = []
    setCount(0)
    redraw()
  }

  return (
    <div className={`board board-${background} no-print`} ref={boardRef}>
      <div className="board-tools">
        <div className="group">
          <button
            type="button"
            className={tool === 'pen' ? 'active' : ''}
            aria-pressed={tool === 'pen'}
            onClick={() => setTool('pen')}
            title={t.pen}
          >
            <PencilLine size={18} />
            <span>{t.pen}</span>
          </button>
          <button
            type="button"
            className={tool === 'eraser' ? 'active' : ''}
            aria-pressed={tool === 'eraser'}
            onClick={() => setTool('eraser')}
            title={t.eraser}
          >
            <Eraser size={18} />
            <span>{t.eraser}</span>
          </button>
        </div>
        <div className="group" role="group" aria-label={t.color}>
          {palette.map((color, i) => (
            <button
              key={color}
              type="button"
              className={`swatch ${i === colorIndex && tool === 'pen' ? 'active' : ''}`}
              style={{ '--c': color }}
              aria-label={`${t.color} ${i + 1}`}
              aria-pressed={i === colorIndex}
              onClick={() => {
                setColorIndex(i)
                setTool('pen')
              }}
            />
          ))}
        </div>
        <div className="group" role="group" aria-label={t.thickness}>
          {SIZES.map((s) => (
            <button
              key={s}
              type="button"
              className={`dot ${s === size ? 'active' : ''}`}
              aria-label={`${t.thickness} ${s}`}
              aria-pressed={s === size}
              onClick={() => setSize(s)}
            >
              <i style={{ width: s + 4, height: s + 4 }} />
            </button>
          ))}
        </div>
        <div className="group" role="group" aria-label={t.background}>
          {[
            ['plain', t.bgPlain],
            ['grid', t.bgGrid],
            ['dark', t.bgDark],
          ].map(([value, label]) => (
            <button
              key={value}
              type="button"
              className={background === value ? 'active' : ''}
              aria-pressed={background === value}
              onClick={() => setBackground(value)}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="group end">
          <button type="button" onClick={undo} disabled={!count} title={t.undo}>
            <Undo2 size={18} />
            <span>{t.undo}</span>
          </button>
          <button type="button" onClick={clear} disabled={!count} title={t.clear}>
            <Trash2 size={18} />
            <span>{t.clear}</span>
          </button>
          <button type="button" onClick={toggleFullscreen} title={t.fullscreen}>
            {fullscreen ? <Minimize size={18} /> : <Maximize size={18} />}
            <span>{fullscreen ? t.exitFullscreen : t.fullscreen}</span>
          </button>
        </div>
      </div>
      <canvas
        ref={canvasRef}
        className={tool === 'eraser' ? 'erasing' : ''}
        onPointerDown={start}
        onPointerMove={move}
        onPointerUp={end}
        onPointerCancel={end}
      />
    </div>
  )
}
